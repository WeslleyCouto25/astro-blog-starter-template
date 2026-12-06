import fs from 'node:fs';
import path from 'node:path';
const PNG=Buffer.from([137,80,78,71,13,10,26,10]);
const valid=(buf,ext)=>{
 if(ext==='.png')return buf.length>32&&buf.subarray(0,8).equals(PNG)&&buf.subarray(12,16).toString()==='IHDR'&&buf.readUInt32BE(16)>0&&buf.readUInt32BE(20)>0;
 if(ext==='.webp')return buf.length>20&&buf.toString('ascii',0,4)==='RIFF'&&buf.toString('ascii',8,12)==='WEBP'&&buf.readUInt32LE(4)+8===buf.length;
 if(ext==='.avif')return buf.length>24&&buf.toString('ascii',4,8)==='ftyp'&&/avif|avis/.test(buf.toString('ascii',8,Math.min(48,buf.length)));
 if(ext==='.jpg'||ext==='.jpeg')return buf.length>4&&buf[0]===255&&buf[1]===216&&buf[buf.length-2]===255&&buf[buf.length-1]===217;
 if(ext==='.svg')return /<svg\b/i.test(buf.toString('utf8'));
 if(ext==='.ico')return buf.length>22&&buf.readUInt16LE(0)===0&&buf.readUInt16LE(2)===1&&buf.readUInt16LE(4)>0;
 return true;
};
export function prepareIcon(out){
 const png=fs.readFileSync(path.join(out,'assets/comprartccbrasil/favicon.png'));
 if(!valid(png,'.png')||png.readUInt32BE(16)!==96||png.readUInt32BE(20)!==96)throw Error('Favicon PNG inválido ou fora de 96×96');
 // Keep the established canonical favicon URL; provide conventional browser aliases.
 fs.writeFileSync(path.join(out,'favicon.png'),png);
 const header=Buffer.alloc(22);header.writeUInt16LE(1,2);header.writeUInt16LE(1,4);header[6]=96;header[7]=96;header.writeUInt16LE(1,10);header.writeUInt16LE(32,12);header.writeUInt32LE(png.length,14);header.writeUInt32LE(22,18);
 fs.writeFileSync(path.join(out,'favicon.ico'),Buffer.concat([header,png]));
}
export function verifyPublicAssets(out,pages,base){
 const refs=new Map(),bad=[],imageExt=/\.(?:webp|avif|png|jpe?g|svg|ico)$/i;
 function add(raw,p){
  let u;try{u=new URL(raw.replace(/&amp;/g,'&'),base+'/'+p)}catch{return}
  if(u.origin!==base||!imageExt.test(u.pathname))return;
  const key=decodeURIComponent(u.pathname);if(!refs.has(key))refs.set(key,new Set());refs.get(key).add(p);
 }
 for(const p of pages){
  const h=fs.readFileSync(path.join(out,p),'utf8');
  for(const m of h.matchAll(/\b(?:src|href|content)=["']([^"']+)["']/gi))add(m[1],p);
  for(const m of h.matchAll(/\bsrcset=["']([^"']+)["']/gi))for(const v of m[1].split(','))add(v.trim().split(/\s+/)[0],p);
  for(const m of h.matchAll(/"(?:url|contentUrl|image|logo|thumbnailUrl)"\s*:\s*"([^"]+)"/gi))add(m[1],p);
 }
 const sitemap=fs.readFileSync(path.join(out,'sitemap.xml'),'utf8');
 for(const m of sitemap.matchAll(/<image:loc>([^<]+)<\/image:loc>/gi))add(m[1],'sitemap.xml');
 for(const u of ['/favicon.ico','/favicon.png','/assets/comprartccbrasil/favicon.png','/assets/comprartccbrasil/assessoria-academica.webp','/assets/comprartccbrasil/logo-240.webp','/assets/comprartccbrasil/logo-210.avif'])add(u,'compatibilidade');
 const assets=[];
 for(const [url,used] of refs){
  const file=path.resolve(out,'.'+url);
  if(!file.startsWith(path.resolve(out)+path.sep)||!fs.existsSync(file)||!fs.statSync(file).isFile()){bad.push({url,error:'missing',used:[...used]});continue}
  const b=fs.readFileSync(file),ext=path.extname(file).toLowerCase();
  if(!valid(b,ext)){bad.push({url,error:'invalid signature or container',used:[...used]});continue}
  assets.push({url,bytes:b.length,format:ext.slice(1),references:used.size});
 }
 if(bad.length)throw Error('Recursos de imagem inválidos: '+JSON.stringify(bad));
 const home=fs.readFileSync(path.join(out,'index.html'),'utf8');
 if(/<source\b[^>]*logo-210\.avif/i.test(home))throw Error('AVIF ainda usado como fonte obrigatória do logotipo');
 const report={pages:pages.length,assets:assets.sort((a,b)=>a.url.localeCompare(b.url)),failures:bad,canonicalFavicon:'/assets/comprartccbrasil/favicon.png',scope:'Existência, assinatura binária e integridade básica do contêiner no artefato publicado; não equivale a teste HTTP externo ou decodificação integral.'};
 fs.mkdirSync(path.join(out,'painel-seo'),{recursive:true});fs.writeFileSync(path.join(out,'painel-seo','recursos.json'),JSON.stringify(report,null,2));
 console.log('IMAGE_ASSET_AUDIT '+JSON.stringify(report));
 return report;
}
