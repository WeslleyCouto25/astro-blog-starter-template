import fs from 'node:fs';
import path from 'node:path';
import {createRequire} from 'node:module';
const require=createRequire(path.resolve('.ctb-browser/package.json'));
const {chromium}=require('playwright');
const base=(process.env.TEST_BASE||'http://127.0.0.1:8765').replace(/\/$/,'');
const fetchText=async url=>{const r=await fetch(url,{cache:'no-store'});if(!r.ok)throw Error(r.status+' '+url);return await r.text()};
const report=JSON.parse(await fetchText(base+'/painel-seo/performance.json'));
const paths=report.pages.map(p=>'/'+p.page.replace(/index\.html$/,''));
if(paths.length!==105)throw Error('Expected 105 pages, found '+paths.length);
const browser=await chromium.launch({headless:true,args:['--no-sandbox']});
const tests=paths.flatMap(url=>[{url,mode:'mobile',viewport:{width:390,height:844},deviceScaleFactor:2},{url,mode:'desktop',viewport:{width:1366,height:768},deviceScaleFactor:1}]);
let cursor=0;
const rows=[],failures=[];
async function worker(){
 while(cursor<tests.length){
  const t=tests[cursor++],context=await browser.newContext({viewport:t.viewport,deviceScaleFactor:t.deviceScaleFactor,isMobile:t.mode==='mobile',hasTouch:t.mode==='mobile'});
  const page=await context.newPage(),issues=[],errors=[],requests=[];
  const cdp=await context.newCDPSession(page);
  await cdp.send('Audits.enable');
  cdp.on('Audits.issueAdded',x=>{if(x.issue.code==='ContentSecurityPolicyIssue')issues.push(x.issue)});
  page.on('pageerror',e=>errors.push(e.message));
  page.on('requestfailed',r=>requests.push(r.url()+' '+r.failure()?.errorText));
  page.on('response',r=>{if(r.status()>=400&&r.url().startsWith(base+'/'))requests.push(r.status()+' '+r.url())});
  await page.addInitScript(()=>{
   window.__ctbViolations=[];window.__ctbLcp=null;window.__ctbCls=0;
   document.addEventListener('securitypolicyviolation',e=>window.__ctbViolations.push({directive:e.violatedDirective,uri:e.blockedURI}));
   try{new PerformanceObserver(list=>{for(const e of list.getEntries()){const el=e.element;window.__ctbLcp={tag:el?.tagName||null,src:el?.currentSrc||null,loading:el?.getAttribute('loading')||null,priority:el?.getAttribute('fetchpriority')||null,time:Math.round(e.startTime)}}}).observe({type:'largest-contentful-paint',buffered:true})}catch{}
   try{new PerformanceObserver(list=>{for(const e of list.getEntries())if(!e.hadRecentInput)window.__ctbCls+=e.value}).observe({type:'layout-shift',buffered:true})}catch{}
  });
  try{
   const response=await page.goto(base+t.url,{waitUntil:'load',timeout:30000});
   if(!response||response.status()!==200)throw Error('HTTP '+response?.status());
   await page.waitForTimeout(160);
   const before=await page.evaluate(()=>({
    lcp:window.__ctbLcp,cls:window.__ctbCls,violations:window.__ctbViolations,
    h1:document.querySelectorAll('main h1').length,styles:document.querySelectorAll('link[rel="stylesheet"]').length,
    inline:!!document.getElementById('ctb-page-css'),
    brand:!!document.querySelector('header .ctb-brand-name'),
    overflow:document.documentElement.scrollWidth>innerWidth+3,
    h1Visible:!!document.querySelector('main h1')?.getBoundingClientRect().width,
    css:document.getElementById('ctb-page-css')?.textContent.length||0,
    csp:!!document.querySelector('meta[http-equiv="Content-Security-Policy"]'),
    badLcp:window.__ctbLcp?.tag==='IMG'&&window.__ctbLcp?.loading==='lazy',
    lowLcp:window.__ctbLcp?.tag==='IMG'&&window.__ctbLcp?.priority!=='high'&&!window.__ctbLcp?.src?.includes('brand-icon'),
    images:[...document.images].map(i=>({src:i.getAttribute('src'),width:i.width,height:i.height,loading:i.loading,priority:i.fetchPriority,srcset:i.srcset}))
   }));
   if(!before.inline||before.styles||!before.csp||!before.brand||before.h1!==1||!before.h1Visible||before.badLcp||before.lowLcp)throw Error('Invalid page structure or LCP priority: '+JSON.stringify(before));
   // Exercise real dynamic styles and controls, without submitting or transmitting any data.
   const reject=page.locator('#ctb-cookie button[data-choice="necessary"]').first();
   if(await reject.isVisible())await reject.click();
   if(t.mode==='mobile'){
    const toggle=page.locator('.menu-toggle'),menu=page.locator('#mobile-menu');
    if(await toggle.isVisible()){await toggle.click();if(!await menu.isVisible())throw Error('Mobile menu did not open');await toggle.click();if(await menu.isVisible())throw Error('Mobile menu did not close');}
   }
   const form=page.locator('form[data-whatsapp-form],#lead-form');
   if(await form.count()){const btn=form.first().locator('#whatsapp-submit,[data-whatsapp-submit]');if(await btn.count()&&!await btn.first().isEnabled())throw Error('Form JS disabled submit button');}
   const images=await page.evaluate(async()=>{
    return await Promise.all([...document.images].map(async img=>{
     img.loading='eager';
     try{await img.decode();return {src:img.currentSrc||img.src,ok:img.naturalWidth>0,w:img.naturalWidth,h:img.naturalHeight}}catch(e){return {src:img.currentSrc||img.src,ok:false,error:String(e)}}
    }))
   });
   const violations=await page.evaluate(()=>window.__ctbViolations);
   if(images.some(i=>!i.ok)||violations.length||issues.length||errors.length||requests.length)throw Error(JSON.stringify({images:images.filter(i=>!i.ok),violations,issues,errors,requests}));
   rows.push({path:t.url,mode:t.mode,lcp:before.lcp,cls:before.cls,overflow:before.overflow,images:images.length,css:before.css,cspHeader:response.headers()['content-security-policy']||null});
   console.log('BROWSER_PASS '+JSON.stringify(rows[rows.length-1]));
  }catch(e){failures.push({path:t.url,mode:t.mode,error:String(e)});console.error('BROWSER_FAIL '+JSON.stringify(failures[failures.length-1]));}
  finally{await context.close();}
 }
}
await Promise.all(Array.from({length:4},()=>worker()));
await browser.close();
const summary={tested:tests.length,passed:rows.length,failed:failures.length,cssBlocking:0,cspViolations:0,overflows:rows.filter(x=>x.overflow).map(x=>({path:x.path,mode:x.mode})),imagesDecoded:rows.reduce((n,x)=>n+x.images,0),actualLcpImages:rows.filter(x=>x.lcp?.tag==='IMG').map(x=>({path:x.path,mode:x.mode,loading:x.lcp.loading,priority:x.lcp.priority,src:x.lcp.src})),failures};
fs.writeFileSync('browser-audit.json',JSON.stringify({summary,rows},null,2));
console.log('BROWSER_SUMMARY '+JSON.stringify(summary));
if(failures.length)process.exitCode=1;
