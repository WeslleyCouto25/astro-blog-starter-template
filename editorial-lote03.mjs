import ca from './editorial-lote03-capitais-a.mjs';
import cb from './editorial-lote03-capitais-b.mjs';
import cc from './editorial-lote03-capitais-c.mjs';
import ea from './editorial-lote03-estados-a.mjs';
import eb from './editorial-lote03-estados-b.mjs';
import ec from './editorial-lote03-estados-c.mjs';
export const editorialBatch03={...ca,...cb,...cc,...ea,...eb,...ec};
if(Object.keys(editorialBatch03).length!==25)throw Error('Lote 03 não possui 25 páginas');
const esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const inline=copy=>{let out='',pos=0;for(const m of copy.matchAll(/\[([^\]]+)\]\((https?:\/\/[^)\s]+|\/[^)\s]+)\)/g)){out+=esc(copy.slice(pos,m.index))+'<a href="'+esc(m[2])+'">'+esc(m[1])+'</a>';pos=m.index+m[0].length;}return out+esc(copy.slice(pos));};
// Paragraph breaks chosen at specific changes of argument; no generated boilerplate.
const breaks={
'atendimento/natal/index.html':[[1,'Uma aplicação em Ponta Negra'],[2,'Uma comparação de duas imagens']],
'atendimento/porto-alegre/index.html':[[1,'Outra perspectiva está'],[3,'Uma comparação precisa'],[5,'Para uma revisão qualitativa']],
'atendimento/recife/index.html':[[2,'Uma diferença de resolução']],
'atendimento/rio-branco/index.html':[[0,'Defina se pretende'],[3,'Se a análise relaciona']],
'atendimento/rio-de-janeiro/index.html':[[2,'Uma análise de distância'],[5,'Ao testar a implementação'],[7,'A [orientação para TCC]']],
'atendimento/salvador/index.html':[[2,'Uma tabela pode']],
'atendimento/sao-luis/index.html':[[1,'Para conhecer o vocabulário'],[2,'Não atribua automaticamente']],
'atendimento/sao-paulo/index.html':[[1,'Uma monografia pode formular'],[2,'Se a pesquisa envolver preços'],[7,'A [metodologia científica]']],
'atendimento/vitoria/index.html':[[1,'Um estudo histórico']],
'estados/acre/index.html':[[2,'Registre filtros'],[4,'Se a sequência foi']],
'estados/alagoas/index.html':[[1,'As publicações oferecem'],[2,'Compare grandezas equivalentes'],[5,'Uma simulação didática']],
'estados/amazonas/index.html':[[1,'Uma revisão pode comparar']],
'estados/ceara/index.html':[[2,'Consulte a'],[3,'Quando o curso prevê']],
'estados/distrito-federal/index.html':[[1,'O [Portal de Dados Abertos'],[3,'Um arquivo que abre'],[4,'Uma obrigação de divulgação']],
'estados/goias/index.html':[[3,'Um estudo computacional']],
'estados/maranhao/index.html':[[1,'Uma lei municipal'],[2,'Uma revisão pode discutir']],
'estados/mato-grosso/index.html':[[1,'Compare os universos'],[2,'Se a pesquisa reúne'],[5,'Uma tabela pode descrever']],
'estados/minas-gerais/index.html':[[1,'Não apresente a posição'],[4,'Uma regra que prevê']]
};
for(const [p,items] of Object.entries(breaks)){
 const d=editorialBatch03[p];
 for(const [idx,anchor] of items){const s=d.sections[idx];const k=s[1].indexOf(anchor);if(k<1)throw Error('Divisão não localizada '+p+' '+anchor);s.splice(1,1,s[1].slice(0,k).trim(),s[1].slice(k).trim());}
}
export function renderEditorial03(h,p){
 const d=editorialBatch03[p];if(!d)return h;
 const content=d.sections.map(([title,...ps])=>'<h2>'+esc(title)+'</h2>'+ps.map(copy=>'<p>'+inline(copy)+'</p>').join('')).join('');
 const article=/<article\b[^>]*class="article-content"[^>]*>[\s\S]*?<\/article>/i;
 if(!article.test(h))throw Error('Lote editorial 03: artigo não encontrado em '+p);
 h=h.replace(article,'<article class="article-content" data-editorial-batch="03"><div data-editorial-body="true">'+content+'</div><a class="button primary" href="/orcamento/">Solicitar orientação em '+esc(d.city)+'</a></article>');
 h=h.replace(/<section class="section"><div class="container"><h2>Fontes públicas para pesquisar sua região<\/h2>[\s\S]*?<\/div><\/section>/i,'');
 h=h.replace(/<h1\b[^>]*>[\s\S]*?<\/h1>/i,'<h1>'+esc(d.title)+'</h1>');
 h=h.replace(/<p class="lead">[\s\S]*?<\/p>/i,'<p class="lead">'+esc(d.description)+'</p>');
 return h;
}
