import fs from 'node:fs';
import path from 'node:path';
import {createRequire} from 'node:module';
import {execFileSync} from 'node:child_process';
import {createHash} from 'node:crypto';

const root=process.cwd();
const deps=path.join(root,'.ctb-build-tools');
fs.mkdirSync(deps,{recursive:true});
const req=createRequire(path.join(deps,'package.json'));
const versions={sharp:'0.33.5',purgecss:'6.0.0',lightningcss:'1.29.1'};
try{for(const name of Object.keys(versions))req.resolve(name)}catch{
 execFileSync('npm',['install','--prefix',deps,'--no-audit','--no-fund','--no-package-lock','--no-save',...Object.entries(versions).map(([k,v])=>k+'@'+v)],{stdio:'inherit'});
}
const sharp=req('sharp'),{PurgeCSS}=req('purgecss'),{transform}=req('lightningcss');
const policy="default-src 'self'; script-src 'self'; script-src-attr 'none'; style-src 'self' 'unsafe-inline'; img-src 'self' data:; font-src 'self'; connect-src 'self'; object-src 'none'; base-uri 'self'; form-action 'self' https://wa.me https://api.whatsapp.com; frame-src 'none'; upgrade-insecure-requests";
const cssMin=css=>transform({filename:'page.css',code:Buffer.from(css),minify:true,errorRecovery:false}).code.toString();
const mediaRoot='/assets/comprartccbrasil/';
const variants=new Map();
const attr=(tag,key)=>tag.match(new RegExp('\\s'+key+'="([^"]*)"','i'))?.[1];
const setAttr=(tag,key,value)=>{
 const pattern=new RegExp('\\s'+key+'\\s*=\\s*(?:"[^"]*"|\\x27[^\\x27]*\\x27|[^\\s>]+)','gi');
 return tag.replace(pattern,'').replace(/\s*\/?>$/,' '+key+'="'+value+'">');
};
const dropAttr=(tag,key)=>tag.replace(new RegExp('\\s'+key+'\\s*=\\s*(?:"[^"]*"|\\x27[^\\x27]*\\x27|[^\\s>]+)','gi'),'');
const localFile=(out,url)=>path.join(out,url.replace(/^\/+/,''));
const sha=x=>createHash('sha256').update(x).digest('hex').slice(0,16);
const safeStyle=css=>css.replace(/<\/style/gi,'<\\/style');

export async function preparePerformance(out){
 const dir=localFile(out,mediaRoot);
 const files=fs.readdirSync(dir).filter(n=>/\.webp$/i.test(n)&&!/^logo|^.*-w\d+\.webp$/.test(n));
 for(const name of files){
  const original=path.join(dir,name),meta=await sharp(original).metadata();
  if(!meta.width||!meta.height)throw Error('Imagem sem dimensões '+name);
  const widths=[360,480,665].filter(w=>w<meta.width);
  const images=[];
  const originalBytes=fs.statSync(original).size;
  for(const width of widths){
   const file=name.replace(/\.webp$/,'-w'+width+'.webp');
   const target=path.join(dir,file);
   const budget=Math.floor(originalBytes*Math.min(.9,Math.pow(width/meta.width,1.35)));
   let bytes;
   for(const quality of [76,72,68,64,60,56]){
    bytes=await sharp(original).resize({width,withoutEnlargement:true}).webp({quality,effort:6}).toBuffer();
    if(bytes.length<=budget)break;
   }
   if(bytes.length>=originalBytes)throw Error('Variante sem economia '+file);
   fs.writeFileSync(target,bytes);
   const actual=await sharp(target).metadata();
   if(actual.width!==width)throw Error('Largura incorreta '+file);
   images.push({url:mediaRoot+file,width,height:actual.height,bytes:bytes.length});
  }
  images.push({url:mediaRoot+name,width:meta.width,height:meta.height,bytes:originalBytes});
  variants.set(mediaRoot+name,{width:meta.width,height:meta.height,images});
 }
 // Keep canonical favicon bytes and URL stable. Smaller visual variants are separate.
 const icon=path.join(dir,'favicon.png');
 for(const width of [32,64]){
  const name='brand-icon-'+width+'.png';
  await sharp(icon).resize(width,width).png({compressionLevel:9,palette:true,quality:95}).toFile(path.join(dir,name));
 }
 // Responsive footer logo, without changing the registered organization logo.
 const logo=path.join(dir,'logo-240.webp');
 const lm=await sharp(logo).metadata();
 const logos=[];
 for(const width of [160,210].filter(w=>w<lm.width)){
  const file='footer-logo-w'+width+'.webp';
  await sharp(logo).resize({width}).webp({quality:82,effort:5}).toFile(path.join(dir,file));
  const meta=await sharp(path.join(dir,file)).metadata();
  logos.push({url:mediaRoot+file,width,height:meta.height,bytes:fs.statSync(path.join(dir,file)).size});
 }
 logos.push({url:mediaRoot+'logo-240.webp',width:lm.width,height:lm.height,bytes:fs.statSync(logo).size});
 variants.set(mediaRoot+'logo-240.webp',{width:lm.width,height:lm.height,images:logos});
 const sharedCss=fs.readFileSync(path.join(out,'assets/site.css'),'utf8');
 const js=fs.readdirSync(path.join(out,'assets')).filter(n=>n.endsWith('.js')).map(n=>fs.readFileSync(path.join(out,'assets',n),'utf8')).join('\n');
 return {sharedCss,js,rows:[],started:new Date().toISOString()};
}

export async function optimizePage(h,p,out,ctx){
 const main=h.match(/<main\b[^>]*>[\s\S]*?<\/main>/i)?.[0]||'';
 const first=p==='index.html'?null:[...main.matchAll(/<img\b[^>]*>/gi)].map(x=>attr(x[0],'src')).find(src=>src&&variants.has(src)&&!src.includes('logo-'));
 let high=0,illustrations=0,lazy=0;
 h=h.replace(/<img\b[^>]*>/gi,tag=>{
  const src=attr(tag,'src');
  if(!src)return tag;
  const data=variants.get(src);
  if(src===mediaRoot+'favicon.png'&&/ctb-brand-icon/.test(tag)){
   tag=setAttr(tag,'src',mediaRoot+'brand-icon-32.png');
   tag=setAttr(tag,'srcset',mediaRoot+'brand-icon-32.png 1x, '+mediaRoot+'brand-icon-64.png 2x');
   tag=setAttr(tag,'loading','eager');tag=dropAttr(tag,'fetchpriority');
   return tag;
  }
  if(!data)return tag;
  const isLogo=src.includes('logo-240');
  if(!isLogo)illustrations++;
  tag=setAttr(tag,'width',data.width);
  tag=setAttr(tag,'height',data.height);
  tag=setAttr(tag,'srcset',data.images.map(x=>x.url+' '+x.width+'w').join(', '));
  tag=setAttr(tag,'sizes',isLogo?'(max-width: 760px) 160px, 210px':'(max-width: 760px) calc(100vw - 32px), (max-width: 1000px) calc(100vw - 48px), 665px');
  const eager=!!first&&src===first&&high===0;
  if(eager){tag=setAttr(tag,'loading','eager');tag=setAttr(tag,'fetchpriority','high');high++;}
  else{tag=setAttr(tag,'loading','lazy');tag=setAttr(tag,'fetchpriority','low');lazy++;}
  return setAttr(tag,'decoding','async');
 });
 // All scripts are local and external; preserve JSON-LD and script execution order.
 h=h.replace(/<script\b([^>]*)>([\s\S]*?)<\/script>/gi,(all,attrs,code)=>{
  if(/\btype=["']application\/ld\+json["']/i.test(attrs)||/\bsrc=/i.test(attrs)||!code.trim())return all;
  const name='inline-'+sha(code)+'.js';
  fs.writeFileSync(path.join(out,'assets',name),code);
  return '<script'+attrs+' src="/assets/'+name+'"></script>';
 });
 // The complete page-specific stylesheet is delivered in HTML; no CSS fetch or onload handler.
 const markup=h.replace(/<style\b[^>]*>[\s\S]*?<\/style>/gi,'').replace(/<script\b[^>]*>[\s\S]*?<\/script>/gi,'');
 const purified=await new PurgeCSS().purge({
  content:[{raw:markup,extension:'html'},{raw:ctx.js,extension:'js'}],
  css:[{raw:ctx.sharedCss}],
  safelist:{standard:[/^ctb-/,/^v8-wa/,/^v6-cookie/,/^mobile-menu/,/^menu-toggle/,/^home-/,/^lead-form/,/^form-/,/^skip-link/,/^brand/,/^cookie/,/^nav-/,/^is-/,/^active$/, /^open$/, /^hidden$/, /^show$/, /^disabled$/],deep:[/^ctb-cookie/,/^v8-wa/,/^mobile-menu/,/^home-lead-form/,/^lead-form/],greedy:[/\[hidden\]/,/\[aria-expanded/,/\[data-/]},
  keyframes:false,fontFace:false,variables:false
 });
 if(purified.length!==1)throw Error('CSS específico não produzido '+p);
 const css=cssMin(purified[0].css);
 let links=0;
 h=h.replace(/<link\b(?=[^>]*\brel=["']stylesheet["'])(?=[^>]*\bhref=["'][^"']*site\.css(?:\?[^"']*)?["'])[^>]*>/gi,()=>{links++;return '<style id="ctb-page-css">'+safeStyle(css)+'</style>';});
 if(links!==1)throw Error('CSS esperado uma vez em '+p+', encontrado '+links);
 h=h.replace(/<meta\b[^>]*http-equiv=["']Content-Security-Policy["'][^>]*>/gi,'');
 h=h.replace(/<head\b[^>]*>/i,m=>m+'<meta http-equiv="Content-Security-Policy" content="'+policy+'">');
 // Enforce absence of inline event handlers on actual HTML tags, not content or JS.
 for(const m of h.matchAll(/<[a-z][\w:-]*(?:[^>"']|"[^"]*"|'[^']*')*>/gi)){
  if(/\s+on[a-z]+\s*=/i.test(m[0]))throw Error('Evento inline incompatível com CSP em '+p+': '+m[0].slice(0,150));
 }
 if(/<link\b[^>]*rel=["']stylesheet["']/i.test(h))throw Error('CSS bloqueante restante '+p);
 ctx.rows.push({page:p,cssOriginalBytes:Buffer.byteLength(ctx.sharedCss),cssInlineBytes:Buffer.byteLength(css),firstImage:first,highPriority:high,illustrations,lazy,blockingStylesheets:0,csp:true});
 return h;
}

export function performanceReport(out,ctx,pages){
 if(ctx.rows.length!==pages.length)throw Error('Cobertura incompleta');
 const errors=ctx.rows.filter(r=>r.blockingStylesheets||!r.csp||r.firstImage&&r.highPriority!==1);
 if(errors.length)throw Error('Falha de performance '+JSON.stringify(errors));
 const summary={pages:ctx.rows.length,imagesWithHighPriority:ctx.rows.filter(r=>r.highPriority===1).length,pagesWithInlineCSS:ctx.rows.length,blockingStylesheets:0,cssOriginalBytes:Buffer.byteLength(ctx.sharedCss),cssMinBytes:Math.min(...ctx.rows.map(r=>r.cssInlineBytes)),cssMaxBytes:Math.max(...ctx.rows.map(r=>r.cssInlineBytes)),cssAverageBytes:Math.round(ctx.rows.reduce((n,r)=>n+r.cssInlineBytes,0)/ctx.rows.length),responsiveVariants:[...variants.values()].flatMap(x=>x.images).length,variantDetails:[...variants.entries()].map(([src,v])=>({src,...v})),errors,generatedAt:new Date().toISOString(),scope:'Auditoria do HTML compilado, política CSP via meta e candidatos LCP. LCP real e ausência de violações dependem de teste em navegador.'};
 const report={summary,pages:ctx.rows};
 fs.mkdirSync(path.join(out,'painel-seo'),{recursive:true});
 fs.writeFileSync(path.join(out,'painel-seo','performance.json'),JSON.stringify(report,null,2));
 console.log('PERFORMANCE_GLOBAL '+JSON.stringify(summary));
 return summary;
}
