import fs from 'node:fs';
import path from 'node:path';
const root=process.cwd(), out=path.join(root,'dist'), base='https://comprartccbrasil.com.br';
fs.rmSync(out,{recursive:true,force:true});fs.mkdirSync(out,{recursive:true});
const sitemap=fs.readFileSync('sitemap.xml','utf8');
const urls=[...sitemap.matchAll(/<loc>([^<]+)<\/loc>/g)].map(x=>new URL(x[1]));
if(!urls.length||urls.some(u=>u.origin!==base))throw new Error('Sitemap inválido');
const pages=[...new Set(urls.map(u=>u.pathname.replace(/^\//,'')+'index.html').concat('obrigado/index.html'))];
const allowed=new Set(['.css','.js','.mjs','.svg','.png','.jpg','.jpeg','.webp','.avif','.gif','.ico','.woff','.woff2','.pdf','.txt','.json','.mp4']);
function copy(p){const to=path.join(out,p);fs.mkdirSync(path.dirname(to),{recursive:true});fs.copyFileSync(p,to);}
function assets(dir){for(const e of fs.readdirSync(dir,{withFileTypes:true})){const p=path.join(dir,e.name);if(e.isDirectory())assets(p);else if(e.isFile()&&allowed.has(path.extname(p).toLowerCase()))copy(p);}}
assets('assets');copy('robots.txt');copy('sitemap.xml');
const warnings=[];
for(const p of pages){let html=fs.readFileSync(p,'utf8');if(!/<title>[^<]+<\/title>/i.test(html))throw new Error('Sem title: '+p);
for(const m of html.matchAll(/<script\b[^>]*type="application\/ld\+json"[^>]*>([\s\S]*?)<\/script>/gi)){try{JSON.parse(m[1]);}catch(e){throw new Error('JSON-LD inválido em '+p+': '+e.message);}}
const expected=base+'/'+p.replace(/index\.html$/,'');
if(p!=='obrigado/index.html'&&!html.includes('rel="canonical" href="'+expected+'"'))warnings.push('Canonical divergente: '+p);
const current=base+'/'+p;
html=html.replace(/\bhref="([^"]+)"/gi,(whole,href)=>{if(!href||href.startsWith('#')||/^(?:https?:|mailto:|tel:|javascript:|data:|\/\/)/i.test(href))return whole;try{const u=new URL(href,current);if(u.origin===base&&u.pathname.endsWith('/index.html'))return 'href="'+u.pathname.replace(/index\.html$/,'')+u.search+u.hash+'"';}catch{}return whole;});
const dest=path.join(out,p);fs.mkdirSync(path.dirname(dest),{recursive:true});fs.writeFileSync(dest,html);
}
const notFound='<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="noindex"><title>Página não encontrada | Comprar TCC Brasil</title><link rel="stylesheet" href="/assets/site.css"></head><body><main class="container section"><h1>Página não encontrada</h1><p>O endereço informado não está disponível.</p><a class="button primary" href="/">Voltar ao início</a></main></body></html>';
fs.writeFileSync(path.join(out,'404.html'),notFound);
for(const p of pages){const html=fs.readFileSync(path.join(out,p),'utf8');for(const m of html.matchAll(/\b(?:href|src)="([^"]+)"/gi)){const href=m[1];if(!href||href.startsWith('#')||/^(?:https?:|mailto:|tel:|javascript:|data:|\/\/)/i.test(href))continue;let u;try{u=new URL(href,base+'/'+p);}catch{continue;}let target=path.join(out,decodeURIComponent(u.pathname));if(fs.existsSync(target)&&fs.statSync(target).isDirectory())target=path.join(target,'index.html');if(!fs.existsSync(target))warnings.push(p+' -> '+href);}}
console.log('Páginas HTML publicadas: '+pages.length+'; URLs no sitemap: '+urls.length+'; avisos: '+warnings.length);
for(const w of [...new Set(warnings)])console.warn(w);
if(warnings.length)console.warn('Revise avisos de links e canonical antes da divulgação.');
