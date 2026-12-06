import principal from './editorial-lote05-principais.mjs';
import institutions from './editorial-lote05-institucionais.mjs';
import functional from './editorial-lote05-funcionais.mjs';
export const editorialBatch05={...principal,...institutions,...functional};
if(Object.keys(editorialBatch05).length!==14)throw Error('Lote final não possui 14 páginas');
const esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const inline=copy=>{let out='',pos=0;for(const m of copy.matchAll(/\[([^\]]+)\]\((https?:\/\/[^)\s]+|\/[^)\s]+)\)/g)){out+=esc(copy.slice(pos,m.index))+'<a href="'+esc(m[2])+'">'+esc(m[1])+'</a>';pos=m.index+m[0].length;}return out+esc(copy.slice(pos));};
const breaks={
'index.html':[[0,'Em vez de contratar'],[2,'Uma referência bibliográfica'],[5,'A assessoria complementar']],
'conteudos/index.html':[[2,'Na leitura, compare'],[4,'As trilhas são adaptáveis']],
'perguntas-frequentes/index.html':[[1,'Um documento formatado'],[5,'O [Código'],[6,'Informe o periódico']],
'professores/index.html':[[0,'A identificação individual'],[2,'O currículo não é'],[5,'Se uma sugestão altera'],[6,'Se o serviço envolve']],
'avaliacoes/index.html':[[0,'Nesta página'],[1,'A contratação deve'],[5,'Consulte a']],
'sobre/index.html':[[1,'A publicação'],[4,'A presença anunciada']],
'unidades/index.html':[[0,'Se a sua dúvida'],[2,'Confirme a localidade'],[5,'Caso o projeto']],
'universidades/index.html':[[0,'O apoio acadêmico'],[1,'O [Cadastro'],[3,'Se a investigação'],[6,'Para monografia']],
'orcamento/index.html':[[1,'Se procura comprar']],
'seja-especialista/index.html':[[1,'Um perfil público']]
};
for(const [p,items] of Object.entries(breaks)){
 const d=editorialBatch05[p];
 for(const [idx,anchor] of items){const s=d.sections[idx],k=s[1].indexOf(anchor);if(k<1)throw Error('Divisão não localizada '+p+' '+anchor);s.splice(1,1,s[1].slice(0,k).trim(),s[1].slice(k).trim());}
}
export function renderEditorial05(h,p){
 const d=editorialBatch05[p];if(!d)return h;
 const main=/<main\b[^>]*>[\s\S]*?<\/main>/i;
 if(!main.test(h))throw Error('Lote final: main ausente '+p);
 const content=d.sections.map(([title,...ps])=>'<h2>'+esc(title)+'</h2>'+ps.map(copy=>'<p>'+inline(copy)+'</p>').join('')).join('');
 const legal=/^(privacidade|cookies|termos)\//.test(p);
 const section='<section class="section"><div class="container narrow"><article class="article-content v9-article" data-editorial-batch="05"><div data-editorial-body="true">'+content+'</div></article></div></section>';
 if(p==='avaliacoes/index.html'){
  // Remove unverified nominal testimonials from public output; originals remain in Git.
  h=h.replace(main,'<main id="conteudo"><section class="page-top"><div class="container narrow"><h1>'+esc(d.title)+'</h1><p class="lead">'+esc(d.description)+'</p></div></section>'+section+'</main>');
 }else{
  // Preserve existing directories, legal texts, controls, forms and event handlers.
  h=h.replace(main,m=>m.replace('</main>',section+'</main>'));
  if(p!=='index.html'&&!legal)h=h.replace(/<h1\b[^>]*>[\s\S]*?<\/h1>/i,'<h1>'+esc(d.title)+'</h1>').replace(/<p class="lead">[\s\S]*?<\/p>/i,'<p class="lead">'+esc(d.description)+'</p>');
 }
 return h;
}
