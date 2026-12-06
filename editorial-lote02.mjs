import fs from 'node:fs';
import path from 'node:path';
import areas from './editorial-lote02-areas.mjs';
import services from './editorial-lote02-servicos.mjs';
import guides from './editorial-lote02-guias.mjs';
import {editorialBatch03} from './editorial-lote03.mjs';
import {editorialBatch04} from './editorial-lote04.mjs';
import {editorialBatch05} from './editorial-lote05.mjs';

export const editorialBatch02={...areas,...services,...guides};
if(Object.keys(editorialBatch02).length!==25)throw Error('Lote 02 não possui 25 páginas');
const base='https://comprartccbrasil.com.br';
const esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const decode=s=>String(s).replace(/&amp;/g,'&').replace(/&quot;/g,'"').replace(/&#39;|&apos;/g,"'").replace(/&lt;/g,'<').replace(/&gt;/g,'>').replace(/&nbsp;/g,' ');
const strip=s=>decode(String(s).replace(/<[^>]+>/g,' ')).replace(/\s+/g,' ').trim();
const norm=s=>strip(s).normalize('NFKC').toLowerCase().replace(/[^\p{L}\p{N}]+/gu,' ').trim();
const tokens=s=>norm(s).split(/\s+/).filter(Boolean);
const words=s=>strip(s).split(/\s+/).filter(Boolean).length;
const inline=copy=>{let out='',pos=0;for(const m of copy.matchAll(/\[([^\]]+)\]\((https?:\/\/[^)\s]+|\/[^)\s]+)\)/g)){out+=esc(copy.slice(pos,m.index))+'<a href="'+esc(m[2])+'">'+esc(m[1])+'</a>';pos=m.index+m[0].length;}return out+esc(copy.slice(pos));};
const pageUrl=p=>base+'/'+p.replace(/index\.html$/,'');
const serviceLinks=Object.entries(services).filter(([p])=>p!=='servicos/index.html').map(([p,d])=>['/'+p.replace(/index\.html$/,''),d.title.split(':')[0]]);
const guideLinks=Object.entries(guides).filter(([p])=>p.startsWith('conteudos/')).map(([p,d])=>['/'+p.replace(/index\.html$/,''),d.title.split(':')[0]]);
function navLinks(p){
 if(p==='servicos/index.html')return serviceLinks;
 if(p.startsWith('areas/'))return [['/professores/'+p.split('/')[1]+'/','Profissionais desta área'],['/areas/','Outras áreas de conhecimento'],['/servicos/metodologia-cientifica/','Metodologia científica'],['/servicos/revisao-academica/','Revisão acadêmica']];
 if(p.startsWith('conteudos/'))return guideLinks.filter(([url])=>url!=='/'+p.replace(/index\.html$/,'')).concat([['/servicos/','Serviços de assessoria']]);
 return [['/servicos/','Modalidades de assessoria'],['/areas/','Áreas de conhecimento'],['/valores/','Critérios de orçamento'],['/integridade-academica/','Integridade acadêmica']].filter(([url])=>url!=='/'+p.replace(/index\.html$/,''));
}
export function renderEditorial02(h,p){
 const d=editorialBatch02[p];if(!d)return h;
 const old=h.match(/<main\b[^>]*>[\s\S]*?<\/main>/i)?.[0];if(!old)throw Error('Main ausente: '+p);
 if(/<form\b/i.test(old))throw Error('Página editorial possui formulário, revisão manual: '+p);
 const fig=old.match(/<figure\b[^>]*>[\s\S]*?<\/figure>/i)?.[0]||'';
 const paragraphs=d.sections.map(([title,...ps])=>'<h2>'+esc(title)+'</h2>'+ps.map(t=>'<p>'+inline(t)+'</p>').join('')).join('');
 const root=p.split('/')[0];const hub=root==='areas'?['/areas/','Áreas de conhecimento']:root==='servicos'&&p!=='servicos/index.html'?['/servicos/','Serviços']:root==='conteudos'?['/conteudos/','Guias'] :null;
 const crumbs='<p class="v9-crumb"><a href="/">Início</a>'+(hub?' / <a href="'+hub[0]+'">'+hub[1]+'</a>':'')+'</p>';
 const side='<aside class="aside-card"><h2>Explore o atendimento</h2><ul>'+navLinks(p).map(([u,t])=>'<li><a href="'+esc(u)+'">'+esc(t)+'</a></li>').join('')+'</ul><a class="button primary" href="/orcamento/">'+esc(d.cta)+'</a></aside>';
 const main='<main id="conteudo"><section class="v9-area-head"><div class="container">'+crumbs+'<h1>'+esc(d.title)+'</h1><p class="lead">'+esc(d.description)+'</p><a class="button primary" href="/orcamento/">'+esc(d.cta)+'</a></div></section><section class="section"><div class="container content-with-aside"><article class="article-content v9-article" data-editorial-batch="02">'+(fig?'<div class="editorial-illustration">'+fig+'</div>':'')+'<div data-editorial-body="true">'+paragraphs+'</div><a class="button primary" href="/orcamento/">Solicitar orçamento individual</a></article>'+side+'</div></section></main>';
 return h.replace(old,()=>main);
}
function shingles(text){const ts=tokens(text),s=new Set();for(let i=0;i+5<=ts.length;i++)s.add(ts.slice(i,i+5).join(' '));return s}
function compare(a,b){let common=0;const [small,big]=a.size<=b.size?[a,b]:[b,a];for(const x of small)if(big.has(x))common++;return {common,jaccard:common/(a.size+b.size-common||1),containment:common/(Math.min(a.size,b.size)||1)}}
const pct=n=>Math.round(n*10000)/100;
function ownText(h){return h.match(/<div data-editorial-body="true">([\s\S]*?)<\/div>/i)?.[1]||''}
function editorialParts(h){return [...h.matchAll(/<(h2|p)\b[^>]*>([\s\S]*?)<\/\1>/gi)].map(m=>({tag:m[1].toLowerCase(),text:strip(m[2]),html:m[2]}))}
export function auditEditorial(out,pages,batch01){
 const data={...batch01,...editorialBatch02,...editorialBatch03,...editorialBatch04,...editorialBatch05},keys=Object.keys(data),known=new Set(keys);
 if(keys.length!==104)throw Error('Total editorial diferente de 104');
 const full=new Map(),target=new Map(),seenPara=new Map(),seenHead=new Map(),seenTitle=new Map(),seenDesc=new Map(),duplicates=[],duplicateHeadings=[],duplicateMetadata=[],fail=[];
 for(const p of pages){
  const h=fs.readFileSync(path.join(out,p),'utf8');
  const main=h.match(/<main\b[^>]*>([\s\S]*?)<\/main>/i)?.[1]||'';
  const own=ownText(main);
  const parts=editorialParts(own||main);
  const ps=parts.filter(x=>x.tag==='p'&&tokens(x.text).length>=20);
  const txt=parts.filter(x=>x.tag==='p').map(x=>x.text).join(' ');
  const sh=shingles(txt);
  full.set(p,{parts,ps,sh});
  if(!known.has(p))continue;
  if(!own){fail.push({page:p,error:'Corpo editorial ausente'});continue}
  const d=data[p],body=parts.map(x=>x.text).join(' '),wc=words(body);
  const title=strip(h.match(/<title>([\s\S]*?)<\/title>/i)?.[1]||'');
  const desc=decode(h.match(/<meta\b[^>]*name="description"[^>]*content="([^"]*)"/i)?.[1]||'');
  const expectedParas=d.sections.reduce((n,s)=>n+s.length-1,0);
  const ext=parts.flatMap(x=>[...x.html.matchAll(/<a href="(https?:\/\/[^"]+)"/g)].map(m=>decode(m[1])));
  const internal=parts.flatMap(x=>[...x.html.matchAll(/<a href="(\/[^"]+)"/g)].map(m=>decode(m[1])));
  const missing=['comprar tcc','comprar tcc sem ia','comprar monografia','comprar artigo científico'].filter(x=>!norm(body).includes(x));
  const expectedTitle=d.title,expectedDesc=d.description;
  if(wc<(d.min??800)||wc>(d.max??1300)||parts.filter(x=>x.tag==='p').length!==expectedParas||ext.length<1||(d.commercial!==false&&missing.length)||title!==expectedTitle||desc!==expectedDesc)fail.push({page:p,words:wc,paragraphs:parts.filter(x=>x.tag==='p').length,expectedParas,ext:ext.length,missing,title,desc});
  for(const x of parts){
   const n=norm(x.text);
   const map=x.tag==='p'?seenPara:seenHead;
   if(map.has(n)){(x.tag==='p'?duplicates:duplicateHeadings).push({a:map.get(n),b:p,text:x.text});}
   else map.set(n,p);
  }
  for(const [value,map,type] of [[title,seenTitle,'title'],[desc,seenDesc,'description']]){
   const n=norm(value);if(map.has(n))duplicateMetadata.push({type,a:map.get(n),b:p,value});else map.set(n,p);
  }
  target.set(p,{page:p,url:pageUrl(p),batch:batch01[p]?1:editorialBatch02[p]?2:editorialBatch03[p]?3:editorialBatch04[p]?4:5,title,description:desc,topic:d.topic||title.split(': ').slice(1).join(': ')||title,words:wc,paragraphs:parts.filter(x=>x.tag==='p').length,headings:parts.filter(x=>x.tag==='h2').length,externalLinks:[...new Set(ext)],internalLinks:[...new Set(internal)],keywords:missing.length===0,keywordsRequired:d.commercial!==false,exception:d.exception||null,fullMainWords:words(main),sh});
 }
 for(const p of keys)if(!target.has(p))fail.push({page:p,error:'Página não publicada'});
 const rows=[...target.values()],allOther=pages.filter(p=>!known.has(p)),pairs=[],crossPairs=[],crossParagraphMatches=[];
 for(let i=0;i<rows.length;i++){
  const a=rows[i];let maxInside=null,maxOther=null,matchCount=0;
  for(let j=0;j<rows.length;j++){if(i===j)continue;const b=rows[j],r=compare(a.sh,b.sh);if(i<j)pairs.push({a:a.page,b:b.page,...r});if(!maxInside||r.jaccard>maxInside.jaccard)maxInside={page:b.page,...r};}
  const ownParas=new Set(full.get(a.page).ps.map(x=>norm(x.text)));
  for(const p of allOther){const b=full.get(p);if(!b)continue;const r=compare(a.sh,b.sh);crossPairs.push({a:a.page,b:p,...r});if(!maxOther||r.jaccard>maxOther.jaccard)maxOther={page:p,...r};
   for(const q of b.ps){if(ownParas.has(norm(q.text))){crossParagraphMatches.push({a:a.page,b:p,text:q.text});matchCount++;}}
  }
  a.closestReviewed=maxInside?{page:maxInside.page,jaccardPercent:pct(maxInside.jaccard),containmentPercent:pct(maxInside.containment),sharedFiveWordSequences:maxInside.common}:null;
  a.closestOther=maxOther?{page:maxOther.page,jaccardPercent:pct(maxOther.jaccard),containmentPercent:pct(maxOther.containment),sharedFiveWordSequences:maxOther.common}:null;
  a.duplicateParagraphsWithOther=matchCount;
 }
 pairs.sort((a,b)=>b.jaccard-a.jaccard);crossPairs.sort((a,b)=>b.jaccard-a.jaccard);
 const flaggedReviewed=pairs.filter(x=>x.jaccard>=0.10||x.containment>=0.25&&x.common>=40);
 const flaggedOther=crossPairs.filter(x=>x.jaccard>=0.10||x.containment>=0.25&&x.common>=40);
 const pack=x=>x?{a:x.a,b:x.b,jaccardPercent:pct(x.jaccard),containmentPercent:pct(x.containment),sharedFiveWordSequences:x.common}:null;
 const summary={reviewed:rows.length,newPages:Object.keys(editorialBatch05).length,sitePagesCompared:pages.length,otherPages:allOther.length,reviewedPairs:pairs.length,crossPairs:crossPairs.length,totalWords:rows.reduce((n,r)=>n+r.words,0),minWords:Math.min(...rows.map(r=>r.words)),maxWords:Math.max(...rows.map(r=>r.words)),paragraphs:rows.reduce((n,r)=>n+r.paragraphs,0),exactDuplicateParagraphs:duplicates.length,exactDuplicateHeadings:duplicateHeadings.length,duplicateMetadata:duplicateMetadata.length,crossParagraphMatches:crossParagraphMatches.length,maxReviewed:pack(pairs[0]),maxOther:pack(crossPairs[0]),flaggedReviewed:flaggedReviewed.length,flaggedOther:flaggedOther.length,allKeywords:rows.every(r=>!r.keywordsRequired||r.keywords),pages800to1300:rows.filter(r=>r.words>=800&&r.words<=1300).length,keywordPages:rows.filter(r=>r.keywords).length,keywordRequiredPages:rows.filter(r=>r.keywordsRequired).length,exceptions:rows.filter(r=>r.exception).map(r=>({page:r.page,reason:r.exception,editorialWords:r.words,fullMainWords:r.fullMainWords})),failures:fail.length,method:'Jaccard de sequências de 5 palavras normalizadas. Contenção = interseção / conjunto menor. Texto de parágrafos do corpo editorial das 104 páginas; nas demais páginas, parágrafos do conteúdo principal; exclui navegação, rodapé, chamadas funcionais fora do corpo e títulos das comparações de sequências. Igualdade literal de parágrafos após normalização; para páginas não revisadas, cotejo de parágrafos de pelo menos 20 palavras. Limiares editoriais internos: Jaccard >= 10% ou contenção >= 25% com 40 sequências compartilhadas; não são limiares do Google nem prova de ausência de semelhança semântica.'};
 const rowData=rows.map(({sh,...r})=>r);
 const report={summary,pages:rowData,duplicates,duplicateHeadings,duplicateMetadata,crossParagraphMatches,flaggedReviewed:flaggedReviewed.map(pack),flaggedOther:flaggedOther.map(pack),failures:fail,reviewedPairs:pairs.map(pack),crossPairs:crossPairs.map(pack)};
 const dir=path.join(out,'painel-seo');fs.mkdirSync(dir,{recursive:true});
 fs.writeFileSync(path.join(dir,'auditoria-editorial.json'),JSON.stringify(report,null,2));
 const trs=rowData.map(r=>'<tr><td><a href="'+esc(r.url)+'">'+esc(r.title)+'</a><small>'+esc(r.topic)+(r.exception?' — '+esc(r.exception):'')+'</small></td><td>'+r.batch+'</td><td>'+r.words+'</td><td>'+r.paragraphs+'</td><td>'+r.externalLinks.length+'</td><td>'+r.closestReviewed.jaccardPercent.toFixed(2)+'%</td><td>'+(r.closestOther?.jaccardPercent??0).toFixed(2)+'%</td><td>'+r.duplicateParagraphsWithOther+'</td></tr>').join('');
 const html='<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow"><title>Auditoria editorial | Comprar TCC Brasil</title><style>body{font:15px/1.55 Arial,sans-serif;color:#17304b;max-width:1100px;margin:32px auto;padding:0 16px}table{border-collapse:collapse;width:100%}td,th{padding:10px;border-bottom:1px solid #dce4ee;text-align:left;vertical-align:top}th{background:#edf3fb}small{display:block;color:#53657b}a{color:#155dc0}.wrap{overflow:auto}pre{white-space:pre-wrap}</style></head><body><p><a href="/painel-seo/">Painel SEO</a> · <a href="/painel-seo/auditoria-editorial.json">Relatório JSON completo</a></p><h1>Auditoria editorial: 104 páginas</h1><p>'+summary.reviewed+' páginas revisadas; '+summary.reviewedPairs+' comparações internas e '+summary.crossPairs+' com outras páginas. '+summary.totalWords+' palavras; '+summary.exactDuplicateParagraphs+' parágrafos repetidos no conjunto revisado; '+summary.crossParagraphMatches+' coincidências literais longas com páginas restantes.</p><p>Maior similaridade interna: '+(summary.maxReviewed?.jaccardPercent??0)+'%; maior similaridade com as demais: '+(summary.maxOther?.jaccardPercent??0)+'%. '+esc(summary.method)+'</p><div class="wrap"><table><thead><tr><th>Página e tema</th><th>Lote</th><th>Palavras</th><th>Parágrafos</th><th>Links externos</th><th>Máx. nas 104</th><th>Máx. demais</th><th>Duplicações longas externas</th></tr></thead><tbody>'+trs+'</tbody></table></div><h2>Observações</h2><p>98 páginas de conteúdo têm meta de 800 a 1.300 palavras editoriais. Seis páginas legais ou funcionais têm texto proporcional à sua finalidade; a coluna de palavras conta apenas o complemento editorial, não o documento legal ou formulário completo. As exceções constam no JSON e na descrição de cada página.</p><p>O relatório verifica conteúdo textual publicado, não indexação, semelhança semântica ou disponibilidade HTTP externa dos artigos. Links para fontes científicas e institucionais são incluídos no corpo do texto. O JSON apresenta todos os pares e possíveis coincidências.</p></body></html>';
 fs.writeFileSync(path.join(dir,'auditoria-editorial.html'),html);
 console.log('EDITORIAL_AUDIT_SUMMARY '+JSON.stringify(summary));
 for(const r of rowData)console.log('EDITORIAL_AUDIT_PAGE '+JSON.stringify({p:r.page,w:r.words,pn:r.paragraphs,links:r.externalLinks.length,reviewed:r.closestReviewed,other:r.closestOther,duplicateOther:r.duplicateParagraphsWithOther}));
 if(fail.length||duplicates.length||duplicateHeadings.length||duplicateMetadata.length||flaggedReviewed.length)throw Error('Auditoria editorial interna falhou: '+JSON.stringify({fail,duplicates,duplicateHeadings,duplicateMetadata,flaggedReviewed:flaggedReviewed.map(pack)}));
 return summary;
}
