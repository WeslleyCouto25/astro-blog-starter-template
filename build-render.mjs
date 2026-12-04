import fs from 'node:fs';
import path from 'node:path';
const root=process.cwd(), out=path.join(root,'dist'), base='https://comprartccbrasil.com.br';
fs.rmSync(out,{recursive:true,force:true});fs.mkdirSync(out,{recursive:true});
const updatedDate='2026-12-04';
const sitemap=fs.readFileSync('sitemap.xml','utf8').replace('</urlset>','  <url><loc>'+base+'/cookies/</loc><lastmod>'+updatedDate+'</lastmod></url>\n</urlset>');
const urls=[...sitemap.matchAll(/<loc>([^<]+)<\/loc>/g)].map(x=>new URL(x[1]));
if(!urls.length||urls.some(u=>u.origin!==base))throw new Error('Sitemap inválido');
const pages=[...new Set(urls.map(u=>u.pathname.replace(/^\//,'')+'index.html').concat('obrigado/index.html'))];
const allowed=new Set(['.css','.js','.mjs','.svg','.png','.jpg','.jpeg','.webp','.avif','.gif','.ico','.woff','.woff2','.pdf','.txt','.json','.mp4']);
function copy(p){const to=path.join(out,p);fs.mkdirSync(path.dirname(to),{recursive:true});fs.copyFileSync(p,to);}
function assets(dir){for(const e of fs.readdirSync(dir,{withFileTypes:true})){const p=path.join(dir,e.name);if(e.isDirectory())assets(p);else if(e.isFile()&&allowed.has(path.extname(p).toLowerCase()))copy(p);}}
assets('assets');copy('robots.txt');fs.writeFileSync(path.join(out,'sitemap.xml'),sitemap);
const warnings=[];

const official={
 researchLaw:['https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2024/lei/l14874.htm','Lei nº 14.874/2024 — pesquisa com seres humanos'],
 researchDecree:['https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2025/decreto/d12651.htm','Decreto nº 12.651/2025 — regulamentação da pesquisa com seres humanos'],
 mec:['https://www.gov.br/mec/pt-br/politica-regulacao-supervisao-educacao-superior/cadastro-nacional-de-cursos-e-ies','Cadastro Nacional de Cursos e IES (MEC)'],
 ldb:['https://planalto.gov.br/ccivil_03/leis/l9394compilado.htm','Lei de Diretrizes e Bases da Educação Nacional (Lei nº 9.394/1996)'],
 abnt:['https://portal.biblioteca.ufabc.edu.br/servicos/normalizacao','Guia de normalização da Biblioteca da UFABC'],
 utfpr:['https://www.utfpr.edu.br/bibliotecas/trabalhos-academicos','Orientações para trabalhos acadêmicos da UTFPR'],
 capes:['https://www.gov.br/capes/pt-br/acesso-a-informacao/acoes-e-programas/carta-de-servicos-ao-usuario/obter-acesso-ao-portal-de-periodicos-da-capes','Portal de Periódicos da CAPES'],
 bdtd:['https://www.gov.br/pt-br/servicos/biblioteca-digital-brasileira-de-teses-e-dissertacoes','Biblioteca Digital Brasileira de Teses e Dissertações (IBICT)'],
 cnpq:['https://www.gov.br/cnpq/pt-br/composicao/comissao-de-integridade/diretrizes','Diretrizes de integridade do CNPq'],
 policy:['https://www.gov.br/cnpq/pt-br/composicao/comissao-de-integridade/documentos','Política de Integridade do CNPq, Portaria nº 2.664/2026'],
 ibge:['https://www.ibge.gov.br/cidades-e-estados','IBGE Cidades e Estados'],
 ethics:['https://www.gov.br/conselho-nacional-de-saude/pt-br/atos-normativos/resolucoes/2016/resolucao-no-510.pdf/view','Resolução CNS nº 510/2016'],
 lgpd:['https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709compilado.htm','Lei Geral de Proteção de Dados Pessoais (texto compilado)'],
 cdc:['https://www.planalto.gov.br/ccivil_03/leis/l8078compilado.htm','Código de Defesa do Consumidor (Lei nº 8.078/1990)']
};
const sourceLink=k=>'<a href="'+official[k][0]+'">'+official[k][1]+'</a>';
const blocks={
 'index.html':['Planeje seu TCC a partir das regras do curso',[
 'Antes de contratar qualquer apoio, confira o projeto pedagógico, o regulamento de TCC, o calendário de entrega e o manual de apresentação da sua instituição. A legislação educacional brasileira oferece o marco geral da educação superior, enquanto as exigências específicas variam entre cursos. O cadastro oficial do MEC auxilia na consulta da instituição e do curso.',
 'Organize uma pasta com as versões do texto, as fontes já lidas e as observações do orientador. Se você ainda não definiu o tema, comece por uma pergunta delimitada. Se já possui um texto, identifique as partes que precisam de revisão, como coerência argumentativa, referências ou metodologia. A assessoria pode ser contratada para essas tarefas delimitadas, preservando a autoria do estudante.'
 ],['ldb','mec','capes'], 'assessoria-academica.webp','Ilustração de estudante organizando sua pesquisa no computador'],
 'servicos/index.html':['Escolha o apoio de acordo com a etapa da pesquisa',[
 'Na etapa inicial, o estudante pode precisar delimitar o tema, definir objetivos e estruturar uma estratégia de busca. Na etapa intermediária, a necessidade pode ser revisar o método, organizar as evidências ou conferir citações. Na etapa final, a prioridade costuma ser a consistência das referências, a formatação e a preparação da apresentação.',
 'Compare os serviços disponíveis com as exigências do seu curso. Leve o manual acadêmico, o cronograma e as observações do orientador à consulta inicial. Evite contratar um escopo mais amplo do que aquele necessário para concluir a etapa em que se encontra.'
 ],['mec','abnt','capes'],'servicos-academicos.webp','Ilustração de revisão, orientação, citações e planejamento acadêmico'],
 'servicos/formatacao-abnt/index.html':['Normas ABNT: quais edições consultar e o que revisar',[
 'A NBR 14724:2024 trata da apresentação de trabalhos acadêmicos, a NBR 10520:2023 aborda citações e a NBR 6023:2025 trata da elaboração de referências. A NBR 15287:2025 é voltada à apresentação de projetos de pesquisa. Consulte também o manual vigente de sua instituição, pois a organização documental e os modelos exigidos podem variar conforme o curso.',
 'A conferência começa pela estrutura do arquivo: elementos pré-textuais, corpo do trabalho e elementos pós-textuais. Revise a hierarquia das seções, a correspondência entre sumário e títulos, a identificação de figuras e tabelas, a consistência das chamadas de citações e a lista de referências. Verifique se cada fonte citada foi realmente consultada e se os dados bibliográficos correspondem ao documento original.',
 'Uma revisão de formatação não substitui a revisão científica. Um texto com margens e referências corretas ainda pode apresentar problema de pesquisa impreciso ou conclusão incompatível com os resultados. A modalidade contratada deve especificar o que será conferido e o que ficará sob responsabilidade do estudante.'
 ],['abnt','utfpr'],'formatacao-abnt.webp','Ilustração de documento acadêmico, livros e referências bibliográficas'],
 'servicos/metodologia-cientifica/index.html':['Como construir um método que responda à pergunta',[
 'Escreva a pergunta de pesquisa antes de escolher a técnica de coleta. Uma revisão bibliográfica, uma análise documental e um estudo com participantes produzem evidências diferentes. Delimite o objeto, a unidade de análise, o período, os critérios de inclusão e exclusão e os procedimentos de interpretação. Registre as decisões para que o leitor compreenda como o material foi selecionado.',
 'Em uma revisão de literatura, guarde a expressão de busca, as bases consultadas, as datas da consulta e os motivos de exclusão. Em um estudo quantitativo, identifique as variáveis e suas unidades de medida antes de escolher as técnicas estatísticas. Em um estudo qualitativo, descreva como as categorias serão desenvolvidas e como as interpretações serão relacionadas aos registros.',
 'Projetos com participantes ou informações identificáveis devem ser discutidos com a instituição antes da coleta. As regras de ética e proteção de dados variam conforme a natureza da pesquisa. Consulte a Lei nº 14.874/2024 e seu Decreto regulamentador nº 12.651/2025, além das referências do Conselho Nacional de Saúde aplicáveis ao projeto e das orientações institucionais.'
 ],['capes','bdtd','ethics','researchLaw','researchDecree'],'metodologia-cientifica.webp','Ilustração de fluxograma de pesquisa, lupa e gráficos'],
 'servicos/preparacao-banca/index.html':['Prepare uma apresentação que você consiga defender',[
 'Organize a apresentação a partir do problema de pesquisa, dos objetivos, da justificativa, do método, dos resultados e das limitações. Em vez de transcrever capítulos inteiros, selecione as evidências necessárias para explicar como chegou às conclusões. Use figuras legíveis e confira a origem de cada dado apresentado.',
 'Faça ensaios cronometrados conforme o tempo definido pela instituição. Treine respostas para perguntas sobre a escolha da metodologia, os critérios de seleção das fontes, as limitações e a relação entre os objetivos e os resultados. Caso uma pergunta ultrapasse o alcance do estudo, explique o limite sem inventar informações.',
 'A preparação para banca é um exercício de comunicação e compreensão do próprio trabalho. O apoio não substitui a participação do estudante nem garante resultado de avaliação. Confira com o orientador as regras de apresentação, os recursos autorizados e o calendário oficial.'
 ],['utfpr','cnpq'],'preparacao-banca.webp','Ilustração de estudante ensaiando apresentação de pesquisa'],
 'servicos/orientacao-tcc/index.html':['Organize as sessões de orientação por etapas',[
 'Uma sessão de orientação é mais produtiva quando o estudante apresenta uma questão delimitada, os materiais existentes e as dúvidas específicas. Antes do encontro, prepare uma lista de decisões pendentes, como recorte do tema, seleção de artigos, critérios de análise ou revisão de determinada seção.',
 'Após a orientação, registre as sugestões, estabeleça uma ordem de revisão e confira as fontes indicadas antes de alterar o texto. As decisões científicas e a redação final permanecem com o estudante. A assessoria externa complementa a aprendizagem e não substitui a orientação formal prevista pela instituição.',
 'Na escolha de fontes, comece por acervos acadêmicos, bases científicas e documentos institucionais. A disponibilidade de acesso a textos completos varia conforme a base e o vínculo do estudante.'
 ],['capes','bdtd','mec'],'orientacao-academica.webp','Ilustração de orientação acadêmica individual e revisão de texto'],
 'servicos/assessoria-tcc-monografia/index.html':['Da primeira consulta à revisão final',[
 'Um plano de assessoria começa pela identificação da fase do trabalho. Para um projeto inicial, a prioridade é discutir a viabilidade da pergunta, os objetivos e a disponibilidade de fontes. Para um trabalho em desenvolvimento, a revisão pode tratar da coerência entre capítulos, da adequação do método e da organização das evidências.',
 'Na etapa de revisão final, reúna o arquivo editável, as observações do orientador e o manual do curso. A contratação deve delimitar o tipo de devolutiva, o prazo e o número de revisões acordadas. As observações técnicas servem para que o estudante compreenda e realize as correções necessárias, sem substituir sua autoria.',
 'Consulte a legislação educacional e as normas locais para compreender as obrigações do curso. Uma assessoria independente não representa o MEC nem concede aprovação acadêmica.'
 ],['ldb','mec','abnt'],'assessoria-academica.webp','Ilustração de organização de materiais de TCC e monografia'],
 'servicos/revisao-academica/index.html':['Revisão textual e revisão de conteúdo são tarefas diferentes',[
 'Na revisão textual, observe clareza, concordância, pontuação, terminologia e continuidade entre parágrafos. Na revisão argumentativa, confira se as afirmações são compatíveis com as fontes, se os conceitos mantêm o mesmo significado e se a conclusão responde aos objetivos.',
 'Um procedimento útil consiste em revisar primeiro a organização das seções, depois os argumentos e finalmente os aspectos linguísticos. Confira cada citação na fonte original e mantenha um histórico das mudanças. A versão final deve refletir as decisões do estudante e respeitar as regras do curso.'
 ],['abnt','cnpq'],'orientacao-academica.webp','Ilustração de revisão colaborativa de um documento'],
 'servicos/artigo-cientifico/index.html':['Da pergunta científica à submissão de um artigo',[
 'Antes de redigir ou revisar um manuscrito, consulte as instruções aos autores do periódico pretendido. Verifique o escopo temático, os tipos de artigo aceitos, a extensão, o idioma, o formato das referências e as políticas de ética e autoria. Essas condições podem diferir do manual utilizado na graduação.',
 'A revisão técnica deve verificar a relação entre objetivos, método, resultados e discussão. Identifique o que foi observado na pesquisa e o que vem de estudos anteriores. Não altere dados ou fabrique referências para adequar a conclusão às expectativas da revista. A decisão de submissão e a responsabilidade autoral cabem aos pesquisadores.'
 ],['capes','cnpq','abnt'],'metodologia-cientifica.webp','Ilustração de planejamento e análise de pesquisa científica'],
 'monografia/index.html':['Como estruturar uma monografia de autoria própria',[
 'Uma monografia desenvolve um objeto delimitado mediante uma abordagem científica coerente. Comece pela pergunta de pesquisa, pelos objetivos e pela justificativa. A revisão de literatura deve explicar os conceitos necessários à investigação, enquanto a metodologia descreve os procedimentos realmente empregados.',
 'Em uma pesquisa documental, registre a origem dos documentos, o recorte temporal e os critérios de interpretação. Em uma pesquisa empírica, discuta com o orientador a viabilidade da coleta e as exigências éticas antes de iniciar o trabalho. A estrutura final deve seguir o regulamento do curso e as normas acadêmicas aplicáveis.'
 ],['ldb','bdtd','abnt'],'assessoria-academica.webp','Ilustração de estudante trabalhando em sua monografia'],
 'integridade-academica/index.html':['Autoria, rastreabilidade e integridade científica',[
 'A integridade acadêmica depende da correspondência entre o trabalho apresentado, os dados obtidos e a participação real de cada autor. Guarde os registros de coleta, os textos consultados, os arquivos de análise e as versões do manuscrito. Identifique citações diretas e paráfrases e confira se todas as referências correspondem a materiais existentes.',
 'As diretrizes do CNPq para pesquisas apoiadas pelo Conselho incluem a declaração do uso de inteligência artificial generativa, com identificação da ferramenta e da finalidade. A Política de Integridade na Atividade Científica foi atualizada pela Portaria nº 2.664/2026. Essas diretrizes não são uma autorização universal de uso: confira as regras do curso, do orientador, da revista e do financiador.',
 'A política de atendimento desta assessoria preserva a autoria do estudante e exclui a fabricação de dados e a redação terceirizada para entrega acadêmica. Quando houver dúvida sobre o limite de uma atividade, esclareça o escopo antes de contratar.'
 ],['cnpq','policy'],'qualidade-academica.webp','Ilustração de conferência de documentos e integridade acadêmica'],
 'tcc-com-ia/index.html':['O que mudou nas orientações de integridade científica',[
 'Em março de 2026, o CNPq publicou sua política de integridade científica atualizada. As diretrizes para pesquisas apoiadas pelo Conselho incluem a declaração de ferramentas generativas utilizadas, inclusive nas fases de concepção, redação, análise e submissão. As normas do seu curso podem ser diferentes ou mais restritivas.',
 'Para revisar um rascunho, verifique individualmente os títulos, autores, datas e identificadores das publicações. Compare as afirmações com os documentos originais. Examine ainda se os procedimentos descritos foram efetivamente realizados e se a interpretação corresponde aos dados. Uma referência existente não garante que uma afirmação esteja correta.',
 'Evite enviar dados pessoais, registros de participantes ou documentos confidenciais a serviços externos sem avaliar a autorização e as regras aplicáveis.'
 ],['cnpq','policy','capes'],'qualidade-academica.webp','Ilustração de conferência de documentos e fontes de pesquisa'],
 'conteudos/tcc-sem-inteligencia-artificial/index.html':['Como documentar um processo de pesquisa autoral',[
 'Registre as buscas bibliográficas, as fichas de leitura e as versões do texto. Relacione cada argumento à fonte original e anote as dúvidas que serão discutidas com o orientador. Esse processo ajuda a manter a rastreabilidade das informações e a identificar pontos que precisam de revisão.',
 'As regras de IA variam conforme o curso e a pesquisa. Em 2026, a política do CNPq passou a tratar expressamente da declaração de ferramentas generativas em pesquisas apoiadas pelo órgão. Consulte a regra aplicável antes de empregar qualquer ferramenta e preserve os dados confidenciais.'
 ],['cnpq','policy','bdtd'],'orientacao-academica.webp','Ilustração de leitura e discussão de fontes acadêmicas'],
 'conteudos/relatorio-e-monografia-abnt/index.html':['Relatório, monografia e projeto: consulte a norma adequada',[
 'O gênero do documento determina parte de sua estrutura. A monografia costuma apresentar uma investigação organizada em seções acadêmicas. O relatório registra atividades, procedimentos, observações e resultados de acordo com sua finalidade. Um projeto descreve o que se pretende investigar e como a investigação será conduzida.',
 'Entre as referências técnicas atuais estão a NBR 14724:2024 para trabalhos acadêmicos, a NBR 10520:2023 para citações, a NBR 6023:2025 para referências e a NBR 15287:2025 para projetos. Confirme o manual específico da instituição antes de aplicar modelos genéricos.'
 ],['abnt','utfpr'],'formatacao-abnt.webp','Ilustração de documentação acadêmica e referências'],
 'conteudos/como-escolher-professor-tcc/index.html':['Critérios para escolher um apoio acadêmico',[
 'Compare a experiência do profissional com o objeto e a abordagem da sua pesquisa. Uma formação compatível com a área pode ser importante, mas também é necessário compreender quais tarefas serão realizadas, como ocorrerão as devolutivas e quais são os limites de atuação.',
 'Peça informações verificáveis sobre formação e experiência, sem presumir vínculo com uma universidade. Confirme o escopo e o preço por escrito. A orientação complementar deve respeitar as atribuições do professor formalmente designado pelo curso e preservar a responsabilidade do estudante.'
 ],['mec','cnpq'],'orientacao-academica.webp','Ilustração de diálogo entre estudante e orientador'],
 'conteudos/comprar-tcc-ou-contratar-assessoria/index.html':['A diferença entre contratar orientação e terceirizar autoria',[
 'A assessoria pode esclarecer dúvidas, comentar o texto elaborado pelo aluno, discutir metodologia e revisar a apresentação. A compra de um texto para apresentação como autoria própria é diferente: ela substitui a participação autoral que deve ser avaliada pela instituição.',
 'Antes de contratar, solicite uma descrição dos entregáveis, do preço e das responsabilidades de cada parte. Confira também o regulamento de integridade e o manual do curso. Não aceite promessas de aprovação, resultados inventados ou referências sem origem verificável.'
 ],['mec','cnpq','cdc'],'qualidade-academica.webp','Ilustração de revisão responsável de documentos acadêmicos'],
 'como-funciona/index.html':['O que preparar antes de solicitar uma proposta',[
 'Separe o regulamento do TCC, o prazo oficial, as observações recebidas do orientador e a versão atual do projeto. Identifique as dúvidas que impedem o avanço e escolha a modalidade de apoio correspondente. Não envie documentos de identificação ou dados de participantes na primeira mensagem.',
 'A proposta deve descrever o escopo, o prazo, as condições de pagamento e o tipo de devolutiva. Durante a orientação, registre as decisões e faça as correções de acordo com os objetivos do trabalho. A autoria e as decisões científicas permanecem com o estudante.'
 ],['mec','abnt','cdc'],'orientacao-academica.webp','Ilustração de acompanhamento individual de pesquisa'],
 'valores/index.html':['Como comparar orçamentos de assessoria',[
 'Compare propostas pelo mesmo escopo: extensão do material, tipo de revisão, prazo de entrega, formato da devolutiva e quantidade de encontros previstos. Uma orientação metodológica tem finalidade diferente da normalização de referências ou da preparação da banca.',
 'Solicite o valor total, as condições de pagamento, as hipóteses de alteração e as regras de cancelamento antes de contratar. Não use apenas o preço anunciado como critério; verifique se o serviço corresponde às suas necessidades. O Código de Defesa do Consumidor é uma referência para consultar direitos e deveres na contratação de serviços.'
 ],['cdc'],'servicos-academicos.webp','Ilustração de planejamento de modalidades de apoio acadêmico']
};
const mediaDir='assets/comprartccbrasil/';
const imageEntries=new Map();
const mediaSizes={'assessoria-academica.webp':[1199,675],'servicos-academicos.webp':[1199,675],'qualidade-academica.webp':[1199,675],'formatacao-abnt.webp':[758,502],'metodologia-cientifica.webp':[758,502],'preparacao-banca.webp':[758,502],'orientacao-academica.webp':[758,502]};
function enrich(html,p){
 const b=blocks[p];
 if(b && /<\/main>/i.test(html)){
  const [heading,paras,refs,filename,alt]=b;
  let image='';
  if(filename && fs.existsSync(path.join(out,mediaDir,filename))){
   const [w,h]=mediaSizes[filename];const src='/'+mediaDir+filename;
   image='<figure style="margin:1.25rem 0;max-width:760px"><img src="'+src+'" alt="'+alt+'" width="'+w+'" height="'+h+'" loading="lazy" decoding="async" style="width:100%;height:auto;border-radius:12px;display:block"><figcaption style="font-size:.85rem;margin-top:.4rem">Imagem ilustrativa.</figcaption></figure>';
   imageEntries.set(p,base+src);
   if(!/property="og:image"/i.test(html))html=html.replace('</head>','<meta property="og:image" content="'+base+src+'"></head>');
  }
  const section='<section class="section section-tint"><div class="container"><h2>'+heading+'</h2>'+image+paras.map(x=>'<p>'+x+'</p>').join('')+'<h3>Fontes institucionais para consulta</h3><ul>'+refs.map(k=>'<li>'+sourceLink(k)+'</li>').join('')+'</ul><p>As fontes são referências públicas independentes; não existe afirmação de parceria ou aprovação institucional.</p></div></section>';
  html=html.replace(/<\/main>/i,section+'</main>');
 }
 if(/^(atendimento|estados)\/[^/]+\/index\.html$/.test(p)){
  html=html.replace(/<\/main>/i,'<section class="section"><div class="container"><h2>Fontes públicas para pesquisar sua região</h2><p>Para consultar indicadores locais, use o '+sourceLink('ibge')+'. Compare o ano de referência, a unidade territorial e o conceito de cada indicador antes de empregar os dados. Consulte também o '+sourceLink('mec')+' para verificar informações oficiais sobre instituições e cursos.</p></div></section></main>');
 }
 if(fs.existsSync(path.join(out,mediaDir,'favicon.png'))){
  html=html.replace(/<link\b[^>]*rel="(?:shortcut )?icon"[^>]*>/gi,'');
  html=html.replace('</head>','<link rel="icon" type="image/png" sizes="96x96" href="/'+mediaDir+'favicon.png"></head>');
  html=html.replace(/<span class="brand-icon">BR<span class="brand-dot">\.<\/span><\/span>/g,'<img src="/'+mediaDir+'favicon.png" alt="" width="42" height="42" style="object-fit:contain">');
 }
 if(fs.existsSync(path.join(out,mediaDir,'logo.webp'))){
  html=html.replace(/<script\b[^>]*type="application\/ld\+json"[^>]*>([\s\S]*?)<\/script>/gi,(all,raw)=>{
   try{const obj=JSON.parse(raw);if(obj['@type']!=='Organization')return all;obj.logo={'@type':'ImageObject',url:base+'/'+mediaDir+'logo.webp',width:800,height:166};return '<script type="application/ld+json">'+JSON.stringify(obj)+'</script>';}catch{return all;}
  });
  html=html.replace(/(<a class="brand"[^>]*>)[\s\S]*?(<\/a>)/i,'$1<img src="/'+mediaDir+'logo.webp" alt="Comprar TCC Brasil" width="800" height="166" style="width:clamp(145px,24vw,235px);height:auto;display:block">$2');
 }
 return html;
}


const contactEmail='contato@comprartccbrasil.com.br', contactPhone='+5541985015076', phoneLabel='(41) 98501-5076';
const lgpdUrl='https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709compilado.htm';
const cdcUrl='https://www.planalto.gov.br/ccivil_03/leis/l8078compilado.htm';
const decreeUrl='https://www.planalto.gov.br/ccivil_03/_ato2011-2014/2013/decreto/d7962.htm';
const cookieGuide='https://www.gov.br/anpd/pt-br/centrais-de-conteudo/materiais-educativos-e-publicacoes/guia_orientativo_cookies_e_protecao_de_dados_pessoais';
const emailLink='<a href="mailto:'+contactEmail+'">'+contactEmail+'</a>';
const phoneLink='<a href="tel:'+contactPhone+'">'+phoneLabel+'</a>';
const whatsappLink='<a href="https://wa.me/5541985015076" rel="noopener noreferrer">WhatsApp: '+phoneLabel+'</a>';
const section=(h,body)=>'<h2>'+h+'</h2>'+body;
const privacyBody=[
 section('1. Identificação e canal de privacidade','<p>Comprar TCC Brasil é a marca utilizada na oferta de orientação, revisão e apoio acadêmico. A identificação jurídica do prestador, incluindo razão social e CNPJ, deve ser conferida antes da contratação. Para exercer direitos sobre seus dados ou esclarecer dúvidas, escreva para '+emailLink+' com o assunto Privacidade / LGPD, ou ligue para '+phoneLink+'.</p>'),
 section('2. Informações coletadas','<p>Os formulários podem solicitar nome, e-mail, telefone, área ou curso, modalidade de serviço, prazo e descrição da necessidade. Os campos obrigatórios variam conforme o formulário. Envie apenas dados pertinentes ao pedido; não inclua senhas, documentos de identidade, prontuários, dados sensíveis de terceiros ou arquivos acadêmicos confidenciais nesta etapa.</p><p>A visita ao site também pode gerar registros técnicos da infraestrutura de hospedagem, como endereço IP, horário, navegador, URL solicitada e informações necessárias à segurança e à prestação do serviço.</p>'),
 section('3. Finalidades e bases legais','<p>As informações encaminhadas pelo próprio interessado podem ser tratadas para responder a consultas, elaborar propostas e realizar procedimentos preliminares à contratação, a pedido do titular (art. 7º, V, da LGPD). Se houver contratação, os dados pertinentes podem ser tratados para execução do contrato e cumprimento de obrigações legais. Registros técnicos podem ser tratados para segurança, prevenção de abusos e exercício regular de direitos, conforme a base legal aplicável e a necessidade de cada operação.</p><p>O aceite do formulário confirma a ciência do encaminhamento ao WhatsApp; não autoriza automaticamente publicidade ou compartilhamento para fins incompatíveis. Eventual uso para marketing deverá ter fundamento legal próprio e mecanismo de oposição ou revogação quando cabível.</p>'),
 section('4. Funcionamento do formulário e fornecedores','<p>O formulário desta versão do site prepara a mensagem no navegador e abre o WhatsApp com os campos preenchidos. O site estático não grava os pedidos em banco de dados próprio. O visitante decide se envia a mensagem, mas o conteúdo já é encaminhado ao serviço externo ao abrir o link. O WhatsApp/Meta e a hospedagem Render possuem políticas próprias: <a href="https://www.whatsapp.com/legal/privacy-policy">Privacidade do WhatsApp</a> e <a href="https://render.com/privacy">Privacidade do Render</a>.</p><p>As informações enviadas podem ser acessadas por profissionais autorizados para avaliar ou executar o serviço, dentro da necessidade de cada etapa. Eventual transferência internacional deve observar as hipóteses e garantias previstas na LGPD e na regulamentação aplicável.</p>'),
 section('5. Conservação e segurança','<p>A conservação dos dados deve seguir a finalidade do tratamento, os prazos legais e a necessidade de exercício de direitos. Não há um prazo único para todas as categorias. A exclusão é analisada conforme a natureza da informação e as hipóteses legais de conservação. O tratamento deve observar acesso limitado, confidencialidade e medidas técnicas e administrativas adequadas ao risco. Nenhum ambiente tecnológico oferece garantia absoluta contra incidentes.</p>'),
 section('6. Direitos do titular','<p>Nos termos do art. 18 da LGPD, você pode solicitar confirmação do tratamento, acesso, correção, anonimização, bloqueio ou eliminação de dados desnecessários ou irregulares, portabilidade nos termos da regulamentação, informações sobre compartilhamento e revogação do consentimento quando esta for a base utilizada. Há também direito de oposição nos casos previstos em lei e de petição perante a autoridade competente.</p><p>Envie a solicitação para '+emailLink+'. Poderemos solicitar informações proporcionais para verificar a identidade, evitando a entrega de dados a pessoas não autorizadas. Os pedidos serão examinados conforme os procedimentos e prazos legais aplicáveis.</p>'),
 section('7. Cookies e tecnologias semelhantes','<p>O código próprio desta versão estática não configura cookies de publicidade ou analytics. Os fornecedores tecnológicos podem realizar tratamento técnico independente. Consulte a <a href="/cookies/">Política de Cookies</a> para saber como gerenciar suas preferências e como futuras integrações serão tratadas.</p>'),
 section('8. Referências legais e atualização','<p>Consulte a <a href="'+lgpdUrl+'">Lei nº 13.709/2018 (LGPD), em sua redação compilada</a> e as orientações da <a href="https://www.gov.br/anpd/">Agência Nacional de Proteção de Dados</a>. Última revisão editorial: 4 de dezembro de 2026. Esta política deverá ser revista quando houver mudança relevante nas finalidades, fornecedores ou tecnologias empregadas.</p>')
].join('');
const cookieBody=[
 section('O que são cookies','<p>Cookies são pequenos registros que um site ou serviço pode armazenar no navegador para reconhecer preferências, manter sessões ou realizar outras funções técnicas. Tecnologias semelhantes, como armazenamento local, também podem registrar informações no dispositivo. O uso de cada recurso deve ser informado de acordo com sua finalidade.</p>'),
 section('Recursos da versão atual','<p>O código próprio deste site estático não configura cookies de publicidade, remarketing, analytics ou personalização. O formulário usa JavaScript para preparar uma mensagem no WhatsApp e não depende de um cookie próprio para funcionar. Registros de infraestrutura, como logs de acesso, não são necessariamente cookies.</p><p>Ao visitar o site, a hospedagem pode executar operações técnicas de segurança e entrega do conteúdo. Ao clicar em links externos, como WhatsApp, o visitante passa a interagir com serviços que possuem regras próprias de privacidade. Consulte a <a href="/privacidade/">Política de Privacidade</a> para conhecer essas operações.</p>'),
 section('Categorias e preferências','<p>Cookies estritamente necessários, quando utilizados, atendem a funções técnicas essenciais. Cookies de medição, personalização ou publicidade possuem finalidades distintas. Caso sejam introduzidos recursos opcionais que dependam de consentimento, estes não deverão ser acionados antes de uma escolha válida; deverá existir opção acessível de recusa e revisão das preferências.</p><p>Você pode consultar, remover ou bloquear cookies nas configurações do navegador. Bloquear recursos essenciais de outros serviços pode afetar o funcionamento deles. Nesta versão não há cookies opcionais próprios configurados para ativar ou desativar por meio de um painel.</p>'),
 section('Referências e contato','<p>Consulte o <a href="'+cookieGuide+'">Guia Orientativo de Cookies e Proteção de Dados Pessoais da ANPD</a> e a <a href="'+lgpdUrl+'">LGPD</a>. Em caso de dúvida, escreva para '+emailLink+'. Última revisão editorial: 4 de dezembro de 2026.</p>')
].join('');
const legalPage=(label,heading,lead,body)=>'<main id="conteudo"><section class="page-top"><div class="container narrow"><span class="eyebrow">'+label+'</span><h1>'+heading+'</h1><p class="lead">'+lead+'</p></div></section><section class="section"><div class="container prose">'+body+'</div></section></main>';
const cookiesTitle='Política de Cookies | Comprar TCC Brasil', cookiesDescription='Conheça os recursos técnicos do site, o uso de cookies e as orientações de privacidade e controle do navegador.';
function cookiesTemplate(){
 let html=fs.readFileSync('privacidade/index.html','utf8');
 html=html.replace(/<title>[\s\S]*?<\/title>/i,'<title>'+cookiesTitle+'</title>').replace(/<meta name="description" content="[^"]*">/i,'<meta name="description" content="'+cookiesDescription+'">');
 html=html.replace(/<link rel="canonical" href="[^"]*">/i,'<link rel="canonical" href="'+base+'/cookies/">');
 html=html.replace(/<meta property="og:title" content="[^"]*">/i,'<meta property="og:title" content="'+cookiesTitle+'">').replace(/<meta property="og:description" content="[^"]*">/i,'<meta property="og:description" content="'+cookiesDescription+'">').replace(/<meta property="og:url" content="[^"]*">/i,'<meta property="og:url" content="'+base+'/cookies/">');
 html=html.replace(/<script\b[^>]*type="application\/ld\+json"[^>]*>[\s\S]*?<\/script>/gi,'');
 return html.replace(/<main\b[\s\S]*?<\/main>/i,legalPage('COOKIES E TRANSPARÊNCIA','Política de Cookies','Informações sobre tecnologias de navegação e suas preferências.',cookieBody));
}
const audit={pages:0,missingDescriptions:[],missingH1:[],duplicateTitles:[],invalidJsonLd:[],imageCount:0,maxImageBytes:0,missingMedia:[],titles:new Set(),missingCanonicals:[],missingFooters:[],missingFavicon:[],externalHosts:new Set()};
function organization(obj){
 obj.email=contactEmail;obj.telephone=contactPhone;
 obj.contactPoint={'@type':'ContactPoint',contactType:'customer service',telephone:contactPhone,email:contactEmail,areaServed:'BR',availableLanguage:'pt-BR'};
 return obj;
}
function technical(html,p){
 if(p==='index.html'&&!/<meta name="google-site-verification"/i.test(html))html=html.replace('</head>','<meta name="google-site-verification" content="XcWx80EDXlEutExNfnqFi8cnnx2iefdtWgDrPhUfjzY"></head>');
 if(p==='privacidade/index.html')html=html.replace(/<main\b[\s\S]*?<\/main>/i,legalPage('PRIVACIDADE E LGPD','Política de Privacidade e proteção de dados','Conheça o tratamento de dados pessoais no site, no formulário e nos canais de atendimento.',privacyBody));
 if(p==='termos/index.html')html=html.replace(/<\/main>/i,'<section class="section section-tint"><div class="container prose"><h2>Direitos do consumidor e cancelamento</h2><p>Nas contratações à distância, o direito de arrependimento previsto no art. 49 do Código de Defesa do Consumidor deve ser respeitado quando aplicável. Consulte o contrato para as condições de execução do serviço, sem restrição aos direitos previstos em lei. Envie solicitações para '+emailLink+'.</p><p>Referências: <a href="'+cdcUrl+'">Código de Defesa do Consumidor</a> e <a href="'+decreeUrl+'">Decreto nº 7.962/2013 (comércio eletrônico)</a>.</p><p>Consulte também a <a href="/privacidade/">Política de Privacidade</a> e a <a href="/cookies/">Política de Cookies</a>.</p></div></section></main>');
 if(p==='contato/index.html')html=html.replace('Os canais oficiais, e-mail corporativo e registro jurídico serão publicados após validação.','E-mail: '+emailLink+'. Telefone: '+phoneLink+'. '+whatsappLink+'.');
 html=html.replace(/<footer\b[\s\S]*?<\/footer>/i,footer=>{
  if(!footer.includes('href="/cookies/"'))footer=footer.replace(/(<a\b[^>]*href="[^"]*privacidade(?:\/index\.html|\/)"[^>]*>[\s\S]*?<\/a>)/i,'$1<a href="/cookies/">Política de Cookies</a>');
  if(!footer.includes('href="/cookies/"'))footer=footer.replace('</footer>','<div class="container"><a href="/cookies/">Política de Cookies</a></div></footer>');
  const contacts='<div class="footer-contact" style="margin-top:.75rem;overflow-wrap:anywhere"><p><strong>Canais de atendimento</strong></p><p>E-mail: '+emailLink+'<br>Telefone: '+phoneLink+'<br>'+whatsappLink+'</p></div>';
  if(/<h3>Atendimento<\/h3>/i.test(footer))footer=footer.replace(/<h3>Atendimento<\/h3>/i,'<h3>Atendimento</h3>'+contacts);
  else footer=footer.replace('</footer>','<div class="container">'+contacts+'</div></footer>');
  return footer;
 });
 const canonical=base+'/'+p.replace(/index\.html$/,'');
 html=html.replace(/<script\b[^>]*type="application\/ld\+json"[^>]*>([\s\S]*?)<\/script>/gi,(all,raw)=>{
  try{const obj=JSON.parse(raw);if(obj['@type']==='Organization')organization(obj);return '<script type="application/ld+json">'+JSON.stringify(obj)+'</script>';}catch{return all;}
 });
 if(p==='cookies/index.html'){
  const schema={'@context':'https://schema.org','@type':'WebPage','@id':canonical+'#webpage',url:canonical,name:cookiesTitle,description:cookiesDescription,inLanguage:'pt-BR',isPartOf:{'@id':base+'/#website'},publisher:{'@id':base+'/#organizacao'}};
  html=html.replace('</head>','<script type="application/ld+json">'+JSON.stringify(schema)+'</script></head>');
 }
 if(!/<link\b[^>]*rel="(?:shortcut )?icon"/i.test(html))html=html.replace('</head>','<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml"></head>');
 if(p==='index.html'&&fs.existsSync(path.join(out,mediaDir,'favicon.png'))){
  html=html.replace(/<script\b[^>]*type="application\/ld\+json"[^>]*>([\s\S]*?)<\/script>/gi,(all,raw)=>{try{const o=JSON.parse(raw);if(o['@type']!=='Organization')return all;if(fs.existsSync(path.join(out,mediaDir,'logo-quadrado.png')))o.logo={'@type':'ImageObject',url:base+'/'+mediaDir+'logo-quadrado.png',width:256,height:256};return '<script type="application/ld+json">'+JSON.stringify(o)+'</script>';}catch{return all;}});
 }
 // Noncritical illustrations are fetched close to the viewport. Header branding stays eager.
 html=html.replace(/<img\b[^>]*>/gi,img=>{
  if(!/src="\/assets\/comprartccbrasil\/[^"]+\.webp"/i.test(img)||/\/logo\.webp"/i.test(img))return img;
  if(!/\bloading=/i.test(img))img=img.replace(/>$/,' loading="lazy">');
  if(!/\bdecoding=/i.test(img))img=img.replace(/>$/,' decoding="async">');
  if(!/\bfetchpriority=/i.test(img))img=img.replace(/>$/,' fetchpriority="low">');
  return img;
 });
 audit.pages++;
 const title=html.match(/<title>([^<]+)<\/title>/i)?.[1]?.trim();
 if(title){if(audit.titles.has(title))audit.duplicateTitles.push(p);audit.titles.add(title);}
 if(!/<meta name="description" content="[^"]+"/i.test(html))audit.missingDescriptions.push(p);
 if((html.match(/<h1\b/gi)||[]).length!==1)audit.missingH1.push(p);
 if(!html.includes('rel="canonical" href="'+canonical+'"')&&p!=='obrigado/index.html')audit.missingCanonicals.push(p);
 if(!html.includes('mailto:'+contactEmail))audit.missingFooters.push(p);
 if(!/<link\b[^>]*rel="(?:shortcut )?icon"/i.test(html))audit.missingFavicon.push(p);
 for(const m of html.matchAll(/<script\b[^>]*type="application\/ld\+json"[^>]*>([\s\S]*?)<\/script>/gi)){try{JSON.parse(m[1]);}catch{audit.invalidJsonLd.push(p);}}
 for(const m of html.matchAll(/href="(https?:\/\/[^"]+)"/g)){try{audit.externalHosts.add(new URL(m[1]).hostname);}catch{}}
 return html;
}
for(const f of ['logo.webp','favicon.png',...Object.keys(mediaSizes)]){
 const file=path.join(out,mediaDir,f);
 if(!fs.existsSync(file)){audit.missingMedia.push(f);continue;}
 const bytes=fs.statSync(file).size;audit.imageCount++;audit.maxImageBytes=Math.max(audit.maxImageBytes,bytes);
 if(bytes>100000)warnings.push('Imagem acima de 100 kB: '+f+' ('+bytes+' bytes)');
}

for(const p of pages){let html=p==='cookies/index.html'?cookiesTemplate():fs.readFileSync(p,'utf8');if(!/<title>[^<]+<\/title>/i.test(html))throw new Error('Sem title: '+p);
for(const m of html.matchAll(/<script\b[^>]*type="application\/ld\+json"[^>]*>([\s\S]*?)<\/script>/gi)){try{JSON.parse(m[1]);}catch(e){throw new Error('JSON-LD inválido em '+p+': '+e.message);}}
const expected=base+'/'+p.replace(/index\.html$/,'');
if(p!=='obrigado/index.html'&&!html.includes('rel="canonical" href="'+expected+'"'))warnings.push('Canonical divergente: '+p);
const current=base+'/'+p;
html=html.replace(/\bhref="([^"]+)"/gi,(whole,href)=>{if(!href||href.startsWith('#')||/^(?:https?:|mailto:|tel:|javascript:|data:|\/\/)/i.test(href))return whole;try{const u=new URL(href,current);if(u.origin===base&&u.pathname.endsWith('/index.html'))return 'href="'+u.pathname.replace(/index\.html$/,'')+u.search+u.hash+'"';}catch{}return whole;});
html=technical(enrich(html,p),p);
const dest=path.join(out,p);fs.mkdirSync(path.dirname(dest),{recursive:true});fs.writeFileSync(dest,html);
}
{
 let updated=sitemap.replace('<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">','<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">');
 updated=updated.replace(/<url>([\s\S]*?)<\/url>/g,(all,body)=>{
  const loc=body.match(/<loc>([^<]+)<\/loc>/)?.[1];if(!loc)return all;
  const p=new URL(loc).pathname.replace(/^\//,'')+'index.html', image=imageEntries.get(p);
  const changed=body.replace(/<lastmod>[^<]*<\/lastmod>/,'<lastmod>'+updatedDate+'</lastmod>');return '<url>'+changed+(image?'<image:image><image:loc>'+image+'</image:loc></image:image>':'')+'</url>';
 });
 fs.writeFileSync(path.join(out,'sitemap.xml'),updated);
}
const notFound='<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="noindex"><title>Página não encontrada | Comprar TCC Brasil</title><link rel="stylesheet" href="/assets/site.css"></head><body><main class="container section"><h1>Página não encontrada</h1><p>O endereço informado não está disponível.</p><a class="button primary" href="/">Voltar ao início</a></main></body></html>';
fs.writeFileSync(path.join(out,'404.html'),notFound);
for(const p of pages){const html=fs.readFileSync(path.join(out,p),'utf8');for(const m of html.matchAll(/\b(?:href|src)="([^"]+)"/gi)){const href=m[1];if(!href||href.startsWith('#')||/^(?:https?:|mailto:|tel:|javascript:|data:|\/\/)/i.test(href))continue;let u;try{u=new URL(href,base+'/'+p);}catch{continue;}let target=path.join(out,decodeURIComponent(u.pathname));if(fs.existsSync(target)&&fs.statSync(target).isDirectory())target=path.join(target,'index.html');if(!fs.existsSync(target))warnings.push(p+' -> '+href);}}
console.log('Páginas HTML publicadas: '+pages.length+'; URLs no sitemap: '+urls.length+'; avisos: '+warnings.length);
for(const w of [...new Set(warnings)])console.warn(w);
if(warnings.length)console.warn('Revise avisos de links e canonical antes da divulgação.');
const summary={...audit,titles:audit.titles.size,externalHosts:[...audit.externalHosts].sort(),sitemapUrls:urls.length,warningCount:new Set(warnings).size};
console.log('SEO_AUDIT '+JSON.stringify(summary));
if(audit.invalidJsonLd.length)throw new Error('JSON-LD inválido após enriquecimento');
