import a from './editorial-lote04-estados-a.mjs';
import b from './editorial-lote04-estados-b.mjs';
import c from './editorial-lote04-estados-c.mjs';
import pa from './editorial-lote04-professores-a.mjs';
import pb from './editorial-lote04-professores-b.mjs';
import hubs from './editorial-lote04-indices.mjs';
export const editorialBatch04={...a,...b,...c,...pa,...pb,...hubs};
if(Object.keys(editorialBatch04).length!==25)throw Error('Lote 04 não possui 25 páginas');
const esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const inline=copy=>{let out='',pos=0;for(const m of copy.matchAll(/\[([^\]]+)\]\((https?:\/\/[^)\s]+|\/[^)\s]+)\)/g)){out+=esc(copy.slice(pos,m.index))+'<a href="'+esc(m[2])+'">'+esc(m[1])+'</a>';pos=m.index+m[0].length;}return out+esc(copy.slice(pos));};
const breaks={
'estados/para/index.html':[[1,'Leia os dois trabalhos'],[2,'O valor monetário']],
'estados/paraiba/index.html':[[2,'Consulte os [dados abertos'],[5,'Diferencie uma exigência']],
'estados/parana/index.html':[[2,'Não compare indicadores']],
'estados/pernambuco/index.html':[[1,'Compare os objetivos'],[3,'Se comparar municípios'],[5,'Se o trabalho pretende']],
'estados/piaui/index.html':[[2,'Uma fotografia de uma pintura']],
'estados/rio-de-janeiro/index.html':[[1,'Uma referência sobre'],[3,'Uma observação pontual']],
'estados/rio-grande-do-norte/index.html':[[1,'Compare os recortes'],[2,'Caso a faculdade'],[5,'Para discutir eficiência']],
'estados/rio-grande-do-sul/index.html':[[1,'Leia os tratamentos'],[3,'Quando comparar dados']],
'estados/rondonia/index.html':[[2,'Se a fonte registra']],
'estados/roraima/index.html':[[2,'Prepare os mapas'],[5,'Se o trabalho exige']],
'estados/santa-catarina/index.html':[[2,'Para estudar impactos'],[3,'A pesquisa acadêmica']],
'estados/sao-paulo/index.html':[[2,'Se o objetivo'],[5,'A análise de atas'],[6,'Para informações de qualidade']],
'estados/sergipe/index.html':[[1,'Compare os recortes']],
'estados/tocantins/index.html':[[1,'Outra pesquisa,'],[2,'Consulte o [Sistema'],[5,'Para testar o código']],
'professores/administracao/index.html':[[0,'Antes de contratar'],[3,'O artigo [Estudos de caso'],[5,'Não solicite arquivos']],
'professores/direito/index.html':[[1,'Se o estudante pretende'],[5,'Se o orientador sugerir']],
'professores/enfermagem/index.html':[[1,'Pergunte como'],[6,'Quando a orientação inclui']],
'professores/engenharia/index.html':[[0,'A experiência em projeto'],[5,'Uma alteração no resultado']],
'professores/pedagogia/index.html':[[2,'Se o aluno apenas']],
'professores/psicologia/index.html':[[1,'Ao escolher um orientador'],[3,'Se o trabalho utiliza dados'],[5,'Antes de contratar']],
'professores/servico-social/index.html':[[1,'Essas publicações ajudam'],[3,'O [Conselho Federal']],
'professores/tecnologia-da-informacao/index.html':[[2,'Registre os parâmetros'],[3,'Não compartilhe credenciais'],[6,'Mantenha o repositório']],
'areas/index.html':[[0,'Se o método ainda'],[2,'A análise de normas'],[4,'O [guia de Engenharia]'],[7,'Na [página de serviços]']],
'atendimento/index.html':[[0,'O site informa'],[2,'Cada modalidade exige'],[5,'Caso haja reunião presencial']],
'estados/index.html':[[0,'Esta página reúne'],[6,'O artigo [Do método']]
};
for(const [p,items] of Object.entries(breaks)){
 const d=editorialBatch04[p];
 for(const [idx,anchor] of items){const s=d.sections[idx];const k=s[1].indexOf(anchor);if(k<1)throw Error('Divisão não localizada '+p+' '+anchor);s.splice(1,1,s[1].slice(0,k).trim(),s[1].slice(k).trim());}
}
export function renderEditorial04(h,p){
 const d=editorialBatch04[p];if(!d)return h;
 const content=d.sections.map(([title,...ps])=>'<h2>'+esc(title)+'</h2>'+ps.map(copy=>'<p>'+inline(copy)+'</p>').join('')).join('');
 const editorial='<article class="article-content v9-article" data-editorial-batch="04"><div data-editorial-body="true">'+content+'</div><a class="button primary" href="/orcamento/">Solicitar orientação acadêmica</a></article>';
 if(p.startsWith('estados/')&&p!=='estados/index.html'){
  const article=/<article\b[^>]*class="article-content"[^>]*>[\s\S]*?<\/article>/i;
  if(!article.test(h))throw Error('Lote 04: artigo ausente '+p);
  h=h.replace(article,()=>editorial);
  h=h.replace(/<section class="section"><div class="container"><h2>Fontes públicas para pesquisar sua região<\/h2>[\s\S]*?<\/div><\/section>/i,'');
 }else{
  const main=/<main\b[^>]*>[\s\S]*?<\/main>/i;
  if(!main.test(h))throw Error('Lote 04: main ausente '+p);
  // Keep existing directory cards, filters, and navigation. Insert editorial article after them.
  h=h.replace(main,m=>m.replace('</main>','<section class="section"><div class="container narrow">'+editorial+'</div></section></main>'));
 }
 h=h.replace(/<h1\b[^>]*>[\s\S]*?<\/h1>/i,'<h1>'+esc(d.title)+'</h1>');
 h=h.replace(/<p class="lead">[\s\S]*?<\/p>/i,'<p class="lead">'+esc(d.description)+'</p>');
 return h;
}
