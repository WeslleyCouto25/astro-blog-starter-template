from pathlib import Path
from html import escape as e
import json, shutil
ROOT=Path(__file__).parent; OUT=ROOT/'public'; shutil.rmtree(OUT,ignore_errors=True); OUT.mkdir(exist_ok=True)
BASE='https://relatorioestagiopronto.com.br'; NAME='Relatório Estágio Pronto'; WHATS='5541985015076'; PRICE_BASE='R$ 600'; PRICE_FULL='R$ 700'

PAGES=[
('assessoria','Assessoria de relatório de estágio supervisionado','Atendimento','Organize seu relatório com orientação individual, revisão e planejamento da escrita.','Traga o manual da instituição, as anotações das atividades e as exigências do professor. A orientação parte da experiência que você efetivamente realizou.','Na primeira conversa, identificamos o curso, a etapa do relatório e as dúvidas. O plano de acompanhamento pode envolver estrutura, coerência, referências e revisão formal. A autoria e a entrega continuam sob responsabilidade do estudante.','Solicite uma avaliação inicial com o prazo, o tipo de estágio e a etapa da escrita.'),
('comprar-relatorio-de-estagio','Comprar assessoria para relatório de estágio: como funciona?','Atendimento','Quem pesquisa por comprar relatório de estágio pode encontrar um serviço de orientação para desenvolver o próprio texto.','O nome do portal comunica prontidão no atendimento. Não comercializamos relatórios para entrega como produção própria, horas, assinaturas ou estágios fictícios.','A contratação de assessoria de escrita, quando admitida pelas normas da sua instituição, pode abranger organização das ideias, leitura crítica e revisão. Antes de contratar, esclareça escopo, valor, prazo e limites de cada etapa.','Descreva suas necessidades no formulário; nenhum pagamento é solicitado nesta página.'),
('relatorio-de-estagio-supervisionado-pronto','Relatório de estágio supervisionado pronto: modelo e roteiro','Relatórios','Use um roteiro de referência para estruturar seu relatório a partir das atividades reais.','Um modelo serve como referência de organização. O conteúdo depende do curso, do campo de estágio e dos registros do próprio estudante.','Separe identificação, objetivos, caracterização do campo, atividades, análise crítica, conclusão e referências. Compare as seções com o manual da instituição; não copie experiências de outras pessoas.','Baixe o roteiro editável e complete os campos com seus registros.'),
('como-fazer-relatorio-de-estagio','Como fazer um relatório de estágio supervisionado','Relatórios','Um passo a passo para transformar anotações de estágio em um relatório coerente.','Comece por reunir plano de atividades, diário de campo e critérios de avaliação. Organize os registros por tema e não apenas por data.','Descreva as atividades com precisão e relacione cada uma aos objetivos de aprendizagem. Revise a distinção entre observação, interpretação e conclusão. Preserve informações confidenciais.','Use o checklist de revisão antes de entregar.'),
('estrutura-do-relatorio','Estrutura do relatório de estágio: o que incluir','Relatórios','Conheça as partes do relatório e confira o que o seu curso solicita.','A estrutura varia conforme o manual acadêmico. A capa e os elementos pré-textuais seguem as orientações locais.','Na introdução, apresente campo e objetivos. No desenvolvimento, registre atividades e analise a prática. Na conclusão, retome objetivos e aprendizados. Liste somente referências consultadas.','Compare a estrutura com o regulamento e marque itens concluídos no checklist.'),
('introducao-relatorio-de-estagio','Como escrever a introdução do relatório de estágio','Relatórios','Apresente o contexto, o objetivo e o escopo do relatório sem inventar informações.','Anote o período real, o curso e o campo de estágio. Verifique quais dados da organização podem ser divulgados.','Escreva um parágrafo para contextualizar o estágio, outro para apresentar os objetivos e um terceiro para situar as seções do documento, quando adequado. Não antecipe resultados sem dados.','Revise a introdução depois de concluir o desenvolvimento.'),
('conclusao-relatorio-de-estagio','Conclusão do relatório de estágio: roteiro de reflexão','Relatórios','Retome os objetivos e descreva aprendizados, dificuldades e limites observados.','A conclusão responde ao que foi realizado e aprendido. Não deve adicionar atividades inexistentes nem generalizações sem base.','Identifique competências praticadas, relacione experiências aos objetivos e registre pontos a desenvolver. Evite repetir a introdução integralmente.','Use as perguntas: o que aprendi, quais dificuldades encontrei, o que faria de modo diferente?'),
('formatacao-abnt','Formatação e referências no relatório de estágio','Relatórios','Revise apresentação, citações e referências segundo as regras da sua instituição.','O manual institucional pode adotar normas específicas ou adaptações da ABNT. Consulte a edição exigida pelo curso.','Verifique títulos, paginação, margens, tabelas, figuras e identificação de fontes. Toda referência deve corresponder a material realmente consultado.','Faça uma conferência final das citações e das referências.'),
('quanto-custa-assessoria','Quanto custa uma assessoria de relatório de estágio?','Atendimento','Entenda quais fatores influenciam o orçamento de orientação e revisão.','O valor depende do escopo: orientação, leitura crítica ou revisão formal, extensão do texto e prazo. Assessoria a partir de R$ 600 e assessoria completa a partir de R$ 700, com proposta individual de escopo.','Solicite uma proposta transparente e verifique se a atividade de apoio é compatível com as normas acadêmicas. Serviços de agente de integração previstos na Lei do Estágio não podem ser cobrados do estudante.','Envie o pedido pelo formulário para avaliar o escopo, sem anexar dados sensíveis.'),
('pedagogia','Relatório de estágio supervisionado em Pedagogia','Por curso','Organize observação, regência, planejamento e reflexão pedagógica.','Registre contexto da turma sem identificar crianças. Separe observação, participação e regência conforme o plano de estágio.','Relacione as estratégias observadas às referências estudadas. Analise objetivos, atividades, avaliação e desafios sem atribuir características pessoais a alunos.','Confira os critérios de avaliação do curso e o checklist de Pedagogia.'),
('educacao-infantil','Relatório de estágio na Educação Infantil','Por curso','Documente rotinas, brincadeiras e interações com cuidado ético.','Observe a organização do espaço, as propostas pedagógicas e a rotina. Não publique nomes, fotos ou dados de crianças.','Relacione observações ao planejamento e às orientações pedagógicas vigentes. Diferencie observação direta de sua interpretação.','Organize o diário de campo por momentos da rotina.'),
('ensino-fundamental','Relatório de estágio no Ensino Fundamental','Por curso','Registre práticas de ensino, recursos e avaliação da aprendizagem.','Identifique etapa e área de conhecimento sem expor estudantes. Reúna o plano de atividades e suas anotações.','Descreva estratégias didáticas e critérios de avaliação observados. Analise a adequação das atividades ao objetivo de aprendizagem e registre limitações.','Revise se cada afirmação está apoiada em registros reais.'),
('administracao','Relatório de estágio em Administração','Por curso','Analise processos, rotinas organizacionais e aprendizagem profissional.','Identifique o setor e as atividades autorizadas. Preserve informações comerciais e dados de clientes.','Organize processos observados, métodos de trabalho e relações com as disciplinas. Descreva resultados apenas quando verificáveis e autorizados.','Liste processos e competências efetivamente desenvolvidos.'),
('enfermagem','Relatório de estágio supervisionado em Enfermagem','Por curso','Organize registros de aprendizagem clínica com sigilo e supervisão.','Siga os protocolos da instituição e as orientações do supervisor. Não inclua dados que identifiquem pacientes.','Descreva atividades autorizadas e competências em desenvolvimento, distinguindo observação de execução supervisionada. Use referências clínicas pertinentes e verificadas.','Confirme com o supervisor quais informações podem integrar o relatório.'),
('servico-social','Relatório de estágio em Serviço Social','Por curso','Documente o campo institucional e a reflexão sobre a prática profissional.','Descreva o contexto de atuação sem expor usuários ou famílias. Observe as regras de sigilo.','Relacione as atividades reais às políticas públicas e aos fundamentos do curso. Diferencie análise institucional de avaliação individual.','Revise os registros com seu supervisor de campo e acadêmico.'),
('direito','Relatório de estágio em Direito','Por curso','Estruture atividades jurídicas e reflexão profissional sem expor processos sigilosos.','Identifique o ambiente de prática, as tarefas autorizadas e as competências do plano de estágio.','Relacione as atividades a temas jurídicos estudados, preservando sigilo profissional e dados de partes. Verifique o regulamento do núcleo de prática.','Não anexe peças ou dados de terceiros sem autorização.'),
('tecnologia','Relatório de estágio em Tecnologia da Informação','Por curso','Documente desenvolvimento, suporte, dados e outros projetos reais.','Liste tecnologias utilizadas e tarefas atribuídas, sem divulgar segredos comerciais, credenciais ou código restrito.','Explique o problema, as atividades realizadas, testes e resultados autorizados. Diferencie trabalho individual de entregas da equipe.','Revise as evidências técnicas e retire informações confidenciais.'),
('lei-do-estagio','Lei do Estágio: direitos, deveres e documentação','Documentação','Conheça a Lei nº 11.788/2008 e os elementos de um estágio regular.','O estágio é atividade educativa supervisionada. Verifique matrícula, termo de compromisso, compatibilidade das atividades e supervisão.','O termo deve ser firmado pelas partes previstas na lei. Agentes de integração não podem cobrar dos estudantes pelos serviços de integração previstos no artigo 5º. A instituição deve acompanhar a atividade.','Consulte a lei oficial e o regulamento de seu curso antes de iniciar.'),
('termo-de-compromisso','Termo de compromisso de estágio: documentos e cuidados','Documentação','Confira o fluxo de formalização entre estudante, concedente e instituição de ensino.','O termo de compromisso precisa refletir o estágio real, com identificação das partes, atividades, período, jornada e supervisão conforme as regras aplicáveis.','A minuta não substitui a conferência das partes nem a assinatura. A plataforma não emite comprovantes de estágio automaticamente. A instituição de ensino deve validar as condições.','Consulte a lista de documentos antes de formalizar o estágio.'),
('carga-horaria','Calculadora de carga horária de estágio','Ferramentas','Estime horas planejadas e compare com suas horas registradas.','Informe apenas dados reais. A calculadora é uma ferramenta de planejamento, não um comprovante de frequência.','Verifique limites de jornada e exceções da Lei nº 11.788/2008, além das regras da instituição. Feriados, faltas e pausas podem alterar o total.','Use a ferramenta abaixo e confirme seus registros com o supervisor.'),
('checklist','Checklist do relatório de estágio','Ferramentas','Confira os principais itens do seu relatório antes de entregar.','Adapte o checklist ao manual acadêmico. O preenchimento é apenas uma ferramenta de organização pessoal.','Verifique a coerência entre atividades, objetivos, análise e conclusão. Confira referências, anexos autorizados e informações pessoais de terceiros.','Marque os itens e acompanhe seu progresso.'),
('empresas','Empresas e instituições: gestão de estágios','Institucional','Conheça a proposta de integração e acompanhamento de experiências reais.','O fluxo previsto conecta estudante, concedente e instituição de ensino, respeitando as responsabilidades de cada parte.','Cadastros e solicitações podem apoiar a organização inicial. Emissão formal, verificação documental e assinatura eletrônica dependem de configuração e validação institucional.','Registre o interesse da empresa pelo formulário.'),
('sobre','Sobre o Relatório Estágio Pronto','Institucional','Prontidão para orientar estudantes durante o desenvolvimento do próprio relatório.','O portal foi concebido para reunir informação, ferramentas e orientação acadêmica. Pronto significa disponibilidade para atender, não entrega de atividades fictícias.','Não prometemos aprovação, horas de estágio, certificações ou assinaturas de terceiros. A identidade jurídica, os canais oficiais e a equipe serão divulgados após confirmação do responsável.','Explore os conteúdos e os serviços de orientação.'),
('privacidade','Política de privacidade — versão preliminar','Institucional','Informações sobre tratamento de dados no portal em desenvolvimento.','A versão inicial coleta dados de contato e informações de contexto fornecidas voluntariamente. Não solicite documentos de identidade, prontuários ou dados de terceiros.','Em produção, o controlador, contato de privacidade, bases legais, períodos de retenção e fornecedores devem ser publicados e revisados. A versão de demonstração não utiliza rastreadores comerciais.','Não envie dados pessoais reais enquanto o portal estiver em ambiente de teste.'),
('termos','Termos de uso — versão preliminar','Institucional','Condições gerais de uso das ferramentas e do conteúdo educacional.','O conteúdo tem finalidade informativa e de organização. As regras do curso e da instituição prevalecem sobre orientações genéricas.','Não é autorizado utilizar o portal para criar registros falsos, simular assinaturas ou entregar trabalho de terceiros como próprio. Os serviços comerciais dependem de proposta e aceite específicos.','As condições definitivas serão revisadas antes de lançamento comercial.'),
]
from content_v2 import EXPANSIONS, NEW
PAGES.extend(NEW)
from content_v3 import NEW3, RELATED, article
PAGES.extend(NEW3)
DATA={p[0]:p for p in PAGES}
nav=[('Assessoria','assessoria'),('Relatórios','como-fazer-relatorio-de-estagio'),('Pedagogia','pedagogia'),('Modelos','relatorio-de-estagio-supervisionado-pronto'),('Ferramentas','checklist'),('Todos os guias','mapa-do-site'),('Lei do Estágio','lei-do-estagio'),('Empresas','empresas')]
def link(slug): return '/'+slug+'/'
def navhtml():return ''.join(f'<a href="{link(s)}">{e(n)}</a>' for n,s in nav)
def layout(title,desc,slug,body,kind='WebPage',noindex=False):
 url=BASE+('/' if not slug else link(slug)); schema={'@context':'https://schema.org','@graph':[{'@type':'WebSite','@id':BASE+'/#website','name':NAME,'url':BASE},{'@type':kind,'name':title,'description':desc,'url':url,'isPartOf':{'@id':BASE+'/#website'}}]}
 share=(BASE+('/assets/hero-orientacao.webp' if not slug else img_src(slug)))
 if kind=='Article':schema['@graph'][1].update({'headline':title,'mainEntityOfPage':url,'inLanguage':'pt-BR','publisher':{'@type':'Organization','name':NAME,'url':BASE},'image':share})
 if slug and not noindex:schema['@graph'].append({'@type':'BreadcrumbList','itemListElement':[{'@type':'ListItem','position':1,'name':'Início','item':BASE+'/'},{'@type':'ListItem','position':2,'name':title,'item':url}]})
 return f'''<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{e(title)} | {NAME}</title><meta name="description" content="{e(desc)}"><meta name="robots" content="{'noindex,follow' if noindex else 'index,follow'}"><link rel="canonical" href="{url}"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{url}"><meta property="og:type" content="{'article' if kind=='Article' else 'website'}"><meta property="og:site_name" content="{NAME}"><meta property="og:locale" content="pt_BR"><meta property="og:image" content="{share}"><meta name="twitter:card" content="summary_large_image"><meta name="theme-color" content="#075c72"><link rel="icon" href="/assets/favicon.png" type="image/png"><link rel="apple-touch-icon" href="/assets/apple-touch-icon.png"><link rel="stylesheet" href="/assets/site.css"><script type="application/ld+json">{json.dumps(schema,ensure_ascii=False).replace('</','<\/')}</script><script defer src="/assets/site.js"></script></head><body><a class="skip" href="#main">Pular para conteúdo</a><div class="utility"><div class="wrap"><a href="/sobre/">Sobre o portal</a><a href="/lei-do-estagio/">Direitos e deveres</a><a href="/empresas/">Para empresas</a><a href="/quanto-custa-assessoria/">Preços 2026/2027</a><a class="right" href="/conta/">Entrar / cadastrar</a></div></div><header class="mast"><div class="wrap mastrow"><button id="menubtn" aria-label="Abrir menu" aria-expanded="false" aria-controls="menu" class="plain" type="button"><span aria-hidden="true">☰</span> <span class="desk">Menu</span></button><a href="/" class="brand"><img class="brandlogo" src="/assets/logo-brand.webp" width="260" height="87" alt="Relatório Estágio Pronto"></a><div class="mastactions"><a class="wppmini" href="https://wa.me/{WHATS}" target="_blank" rel="noopener">WhatsApp</a><button class="plain" id="searchbtn" aria-label="Buscar no portal" aria-expanded="false" aria-controls="searchbar" type="button"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="10" cy="10" r="6"/><path d="m15 15 6 6"/></svg><span class="desk">Buscar</span></button></div></div></header><div id="menu" hidden class="menupanel"><nav class="wrap" aria-label="Menu completo">{navhtml()}<a href="/contato/">Solicitar orientação</a><a href="/quanto-custa-assessoria/">Preços</a><a href="/conta/">Minha conta</a></nav></div><div id="searchbar" hidden class="searchpanel"><div class="wrap"><label for="search">Buscar no portal</label><input id="search" type="search" placeholder="Ex.: relatório de Pedagogia"><div id="searchresults" aria-live="polite"></div></div></div><nav class="subnav" aria-label="Editorias"><div class="wrap">{navhtml()}</div></nav><main id="main" class="wrap">{body}</main><footer><div class="wrap footergrid"><div><a class="footerbrand" href="/">relatório estágio pronto.</a><p>Prontidão para orientar. Autoria do estudante, estágio real e transparência.</p><p class="small">Atualizado para buscas e atendimento em 2026 e 2027.</p></div><div><h3>Conteúdos</h3><a href="/como-fazer-relatorio-de-estagio/">Como fazer relatório</a><a href="/pedagogia/">Pedagogia</a><a href="/checklist/">Checklist</a></div><div><h3>Atendimento</h3><a href="/assessoria/">Assessoria</a><a href="/contato/">Solicitar orientação</a><a href="/quanto-custa-assessoria/">Preços</a></div><div><h3>Institucional</h3><a href="/sobre/">Sobre</a><a href="/privacidade/">Privacidade</a><a href="/termos/">Termos</a><a href="/lei-do-estagio/">Lei do Estágio</a><a href="/mapa-do-site/">Mapa do site</a></div></div><div class="wrap footnote">© Relatório Estágio Pronto · Portal independente · Conteúdo de orientação, revisão e organização acadêmica.</div></footer></body></html>'''
def write(slug,html):
 d=OUT/slug;d.mkdir(parents=True,exist_ok=True);(d/'index.html').write_text(html.replace('{form}',form).replace("'+PRICE_BASE+'",PRICE_BASE).replace("'+PRICE_FULL+'",PRICE_FULL).replace("'+WHATS+'",WHATS),encoding='utf8')
def img_src(slug):
 special={'como-fazer-relatorio-de-estagio':'hero-orientacao.webp','quanto-custa-assessoria':'hero-precos.webp','pedagogia':'hero-pedagogia.webp'}
 return '/assets/'+special.get(slug,slug+'.svg')
def photo(slug,hero=False):
 src=img_src(slug);w,h=('1672','941') if src.endswith('.webp') else ('640','360')
 return f'<img src="{src}" width="{w}" height="{h}" alt="" {'fetchpriority=high' if hero else 'loading=lazy'}>'
def tile(p):return f'<article class="feeditem"> <a class="thumb" href="{link(p[0])}">{photo(p[0])}</a><div><span class="kicker">{e(p[2])}</span><h2><a href="{link(p[0])}">{e(p[1])}</a></h2><p>{e(p[3])}</p><span class="small">Guia de orientação</span></div></article>'
def related(p):
 slugs=RELATED.get(p[0]); candidates=[DATA[s] for s in slugs if s in DATA] if slugs else [x for x in PAGES if x[2]==p[2] and x[0]!=p[0]][:4]
 return ''.join(f'<li><a href="{link(q[0])}">{e(q[1])}</a></li>' for q in candidates)
form='''<form id="leadform" class="form" action="/contato/" method="post" data-whatsapp="5541985015076"><div class="pricehint"><strong>Atendimento direto</strong><span>Assessoria a partir de R$ 600 · Assessoria completa a partir de R$ 700</span></div><div class="fields"><label>Nome<input name="name" autocomplete="name" required maxlength="100"></label><label>Curso ou área<input name="course" maxlength="100" required placeholder="Ex.: Pedagogia"></label><label>Prazo desejado<input type="date" name="deadline"></label><label>Tipo de apoio<select name="service" required><option>Orientação da escrita</option><option>Revisão de texto próprio</option><option>Organização e planejamento</option><option>Assessoria completa</option></select></label></div><label>Conte sua necessidade<textarea name="message" maxlength="1200" required rows="4" placeholder="Explique a etapa do estágio, o que já foi feito e qual é a sua principal dúvida."></textarea></label><label class="check"><input type="checkbox" name="consent" value="yes" required> Li a <a href="/privacidade/">política de privacidade</a> e autorizo o contato para responder ao pedido.</label><button class="btn" type="submit">Enviar para o WhatsApp</button><p class="status" role="status"></p><small>O formulário monta sua mensagem e abre o WhatsApp no número 41 98501-5076.</small></form>'''
cta='<aside class="servicebox"><span class="kicker">ATENDIMENTO</span><h2>Precisa de orientação?</h2><p>Conte sua dúvida e organize as próximas etapas do seu relatório.</p><div class="pricechips"><span>Assessoria a partir de '+PRICE_BASE+'</span><span>Completa a partir de '+PRICE_FULL+'</span></div><a class="btn" href="/contato/">Solicitar orientação</a><a class="textlink wpptext" href="https://wa.me/'+WHATS+'" target="_blank" rel="noopener">Atendimento rápido no WhatsApp</a><p class="small">Apoio à escrita do próprio estudante.</p></aside>'
check='<div class="toolbox"><h2>Meu checklist</h2><progress id="progress" max="7" value="0"></progress><p id="progresslabel" aria-live="polite">0 de 7 itens</p>'+''.join(f'<label class="check"><input type="checkbox" class="task">{x}</label>' for x in ['Manual acadêmico consultado','Objetivos e contexto identificados','Atividades reais registradas','Análise e reflexão próprias','Referências conferidas','Dados de terceiros protegidos','Formatação e revisão final'])+'</div>'
calc='''<form class="toolbox" id="calculator"><h2>Estimativa de horas</h2><label>Dias efetivamente trabalhados<input type="number" min="0" max="366" required name="days" value="20"></label><label>Horas por dia<input type="number" min="0" max="24" step="0.25" required name="hours" value="6"></label><label>Meta de horas<input type="number" min="0" max="5000" required name="target" value="150"></label><button class="btn">Calcular</button><p role="status" id="calcresult"></p></form>'''
for p in PAGES:
 slug,title,cat,desc,a,b,c=p
 extra= check if slug=='checklist' else calc if slug=='carga-horaria' else '<p><a class="btn" href="/assets/roteiro-relatorio.txt" download>Baixar roteiro editável (.txt)</a></p>' if slug=='relatorio-de-estagio-supervisionado-pronto' else '<div class="pricingcards inlinepricing"><article><strong>Assessoria</strong><span>A partir de '+PRICE_BASE+'</span><p>Leitura inicial, organização do material e orientação do texto.</p></article><article><strong>Assessoria completa</strong><span>A partir de '+PRICE_FULL+'</span><p>Acompanhamento mais amplo, com etapas adicionais de revisão e organização.</p></article></div><p><a class="btn" href="https://wa.me/'+WHATS+'" target="_blank" rel="noopener">Solicitar atendimento pelo WhatsApp</a></p>' if slug in ['quanto-custa-assessoria','assessoria','comprar-relatorio-de-estagio'] else ''
 if slug=='diario-de-campo-estagio':extra+='<div class="toolbox"><h2>Planejador diário de campo</h2><p>Prepare um roteiro pessoal de observação. Não inclua nomes, dados de pacientes, crianças ou outras informações sensíveis. Os campos não são enviados ao servidor.</p><form id="dailyplan"><label>Data prevista<input type="date" name="date"></label><label>Objetivo do encontro<textarea name="objective" rows="2" required></textarea></label><label>Atividade autorizada<textarea name="activity" rows="3" required></textarea></label><label>Critério de observação<textarea name="criteria" rows="2" placeholder="O que observar e quais limites respeitar?"></textarea></label><label>Pergunta para o supervisor<textarea name="question" rows="2"></textarea></label><button class="btn" type="submit">Gerar roteiro pessoal (.txt)</button></form><p id="dailyplanstatus" role="status"></p></div>'
 if slug=='relatorio-de-estagio-modelo-word':extra+='<p><a class="btn" href="/assets/roteiro-relatorio.rtf" download>Baixar roteiro para Word (.rtf)</a></p><p><a href="/assets/roteiro-relatorio.txt" download>Versão de texto simples</a></p>'
 if slug in ['lei-do-estagio','termo-de-compromisso','quanto-custa-assessoria','empresas','estagio-obrigatorio']:extra+='<p><a href="https://www.planalto.gov.br/ccivil_03/_ato2007-2010/2008/lei/l11788.htm">Consultar Lei nº 11.788/2008 no Planalto</a>.</p>'
 h,x,y,q,z=EXPANSIONS.get(slug,('', '', '', '', ''))
 extended=f'<section class="expanded"><h2>{e(h)}</h2><p>{e(x)}</p><p>{e(y)}</p><h2>Pergunta frequente</h2><details open><summary>{e(q)}</summary><p>{e(z)}</p></details></section>'
 if cat=='Atendimento':extended+='<p><a class="btn" href="/contato/">Solicitar avaliação de orientação</a></p>'
 body=f'<div class="crumb"><a href="/">Início</a> / {e(cat)}</div><div class="articlelayout"><article class="article"><span class="kicker">{e(cat)}</span><h1>{e(title)}</h1><p class="standfirst">{e(desc)}</p><div class="byline">Guia do portal • Conteúdo de orientação</div><figure>{photo(slug)}<figcaption>Ilustração editorial do portal</figcaption></figure>{article(slug,a,b,c,extended)}{extra}<div class="related"><h2>Leia também</h2><ul>{related(p)}</ul></div></article><aside>{cta}<div class="sidebox"><h3>Ferramentas gratuitas</h3><a href="/checklist/">Checklist de revisão →</a><a href="/carga-horaria/">Calculadora de horas →</a></div></aside></div>'
 write(slug,layout(title,desc,slug,body,'Article' if cat not in ['Atendimento','Institucional'] else 'WebPage'))
hero=f'''<div class="introline"><span>EDUCAÇÃO & CARREIRA · GUIA 2026/2027</span><a href="https://wa.me/{WHATS}" target="_blank" rel="noopener">Fale com a orientação →</a></div><section class="hero" aria-label="Destaques"><article class="leadstory"><span class="kicker">RELATÓRIO DE ESTÁGIO</span><h1><a href="/assessoria/">Seu estágio é real.<br>Seu relatório também merece atenção.</a></h1><p>Orientação, revisão e acompanhamento para você desenvolver o próprio relatório de estágio supervisionado, com atendimento claro, preços visíveis e foco em 2026 e 2027.</p><div class="herochips"><span>Assessoria a partir de '+PRICE_BASE+'</span><span>Assessoria completa a partir de '+PRICE_FULL+'</span></div><a class="textlink" href="/contato/">Solicitar assessoria →</a><div class="leadbottom"><a href="/comprar-relatorio-de-estagio/">Como funciona a contratação de orientação</a><a href="/relatorio-de-estagio-supervisionado-pronto/">Veja o roteiro de um relatório completo</a></div></article><div class="heroright"><a class="feature featureone" href="/como-fazer-relatorio-de-estagio/">{photo('como-fazer-relatorio-de-estagio',True)}<div><span>GUIA PRÁTICO</span><h2>Do diário de campo ao relatório final: veja por onde começar</h2></div></a><a class="feature featuretwo" href="/pedagogia/">{photo('pedagogia')}<div><span>ESTÁGIO EM PEDAGOGIA</span><h2>Observação, regência e reflexão: organize sua experiência</h2></div></a></div></section><div class="quickline"><strong>Encontre no portal</strong><a href="/checklist/">Checklist</a><a href="/carga-horaria/">Calculadora de horas</a><a href="/formatacao-abnt/">Formatação</a><a href="/quanto-custa-assessoria/">Preços</a><a href="https://wa.me/{WHATS}" target="_blank" rel="noopener">WhatsApp</a></div>'''
feed=''.join(tile(DATA[s]) for s in ['relatorio-de-estagio-supervisionado-pronto','comprar-relatorio-de-estagio','estrutura-do-relatorio','quanto-custa-assessoria','introducao-relatorio-de-estagio','conclusao-relatorio-de-estagio','formatacao-abnt','revisao-relatorio-de-estagio','orientacao-relatorio-urgente','diario-de-campo-estagio','relatorio-de-estagio-atividades-desenvolvidas','relatorio-de-estagio-modelo-word','estagio-obrigatorio','lei-do-estagio','termo-de-compromisso'])
courses=''.join(f'<a href="{link(p[0])}">{photo(p[0])}<strong>{e(p[1])}</strong><span>Guia por curso</span></a>' for p in PAGES if p[2]=='Por curso' and p[0] in ['pedagogia','educacao-infantil','ensino-fundamental','administracao','enfermagem','servico-social','direito','tecnologia','estagio-psicologia','estagio-ads','estagio-contabilidade','estagio-engenharia-civil'])
body=hero+f'<div class="sectionhead"><h2>Guias e orientações</h2><span>Informação para cada etapa do estágio</span></div><div class="columns"><section class="feed">{feed}</section><aside>{cta}<div class="sidebox"><h3>Atalhos para o estudante</h3><ol>{"".join(f"<li><a href=\"{link(DATA[s][0])}\">{e(DATA[s][1])}</a></li>" for s in ["como-fazer-relatorio-de-estagio","pedagogia","checklist","quanto-custa-assessoria","carga-horaria"])}</ol></div><div class="sidebox"><h3>Estágio regular</h3><p>Conheça as obrigações das partes e os documentos necessários.</p><a href="/lei-do-estagio/">Leia a Lei do Estágio →</a></div><div class="sidebox"><h3>Para empresas</h3><p>Organize experiências reais de estágio.</p><a href="/empresas/">Conheça a proposta →</a></div></aside></div><div class="sectionhead"><h2>Estágio por curso</h2><span>Encontre orientações específicas</span></div><section class="coursegrid">{courses}</section><p class="allguides"><a class="btn" href="/mapa-do-site/">Ver todos os guias por curso e etapa</a></p><div class="sectionhead"><h2>Solicite orientação</h2></div><div class="columns contacthome"><div><h3>O que significa “pronto”?</h3><p>Prontidão para orientar. Você realiza o estágio e desenvolve seu texto; o acompanhamento ajuda a organizar ideias, revisar o conteúdo e esclarecer dúvidas.</p><p>Se chegou aqui buscando comprar um relatório de estágio, saiba que o serviço oferecido é orientação para sua própria produção, sem venda de atividades, documentos fictícios ou autoria de terceiros.</p><div class="pricingcards"><article><strong>Assessoria</strong><span>A partir de '+PRICE_BASE+'</span><p>Indicado para organização, roteiro e revisão pontual.</p></article><article><strong>Assessoria completa</strong><span>A partir de '+PRICE_FULL+'</span><p>Indicado para acompanhamento mais amplo, com mais etapas e revisão aprofundada.</p></article></div><a class="textlink" href="/sobre/">Conheça nossa proposta →</a></div>{form}</div>'
body+= '<section class="seo-intro"><h2>Relatório de estágio supervisionado: orientação em todas as etapas</h2><p>O portal reúne guias para estudantes que precisam estruturar a introdução, organizar atividades desenvolvidas, escrever a análise e conferir a conclusão do próprio relatório. Comece pelo manual do curso e pelo diário de campo. Se você já tem um rascunho, a revisão pode ajudar a localizar dúvidas de conteúdo, referências e apresentação.</p><p>Ao pesquisar por relatório de estágio pronto, utilize modelos de referência como roteiros, e não como relatos de uma experiência de terceiros. A assessoria acompanha a organização e a revisão da escrita, de acordo com as regras da instituição de ensino. A estratégia editorial do portal foi atualizada para 2026 e 2027, com páginas por curso, por documento e por necessidade do aluno.</p><p>Na prática, o estudante costuma enfrentar quatro dúvidas centrais: como organizar o material do estágio, como escrever sem generalismo, como alinhar o texto ao manual institucional e quando pedir revisão. Por isso, a página inicial do portal deixou de ser apenas uma vitrine de links e passou a funcionar como uma página de campo, com atalhos por etapa, página de preços, formulário direto para WhatsApp e materiais de apoio para cada fase do processo.</p><div class="guide-links"><a href="/relatorio-de-estagio-modelo-word/">Modelo editável para Word</a><a href="/revisao-relatorio-de-estagio/">Revisão de relatório</a><a href="/orientacao-relatorio-urgente/">Orientação para prazo próximo</a><a href="/mapa-do-site/">Ver todos os conteúdos do portal</a></div></section><section class="yearhighlights"><div class="sectionhead"><h2>Destaques 2026 e 2027</h2><span>Conteúdos para as buscas mais atuais</span></div><div class="guide-links"><a href="/pedagogia/">Relatório de estágio em Pedagogia 2026/2027</a><a href="/diario-de-campo-estagio/">Diário de campo: plano diário e critérios</a><a href="/quanto-custa-assessoria/">Preços da assessoria</a><a href="/comprar-relatorio-de-estagio/">Como funciona a orientação</a></div><div class="pricingcards"><article><strong>O que enviar no primeiro contato</strong><p>Curso, prazo, etapa do relatório, material já produzido e principal dificuldade.</p></article><article><strong>Como avaliar a necessidade</strong><p>Se a dúvida está na estrutura, use roteiro e checklist. Se está na qualidade do texto, procure revisão e orientação.</p></article></div><p>O plano editorial do site foi pensado para cobrir buscas informacionais, comerciais e comparativas. Isso significa tratar desde páginas amplas, como "como fazer relatório de estágio", até recortes mais específicos, como curso, documento, etapa da escrita, formatação, horas e custos. Em vez de repetir o mesmo texto com pequenas trocas de palavras, cada página procura ter um objetivo próprio, conexões internas claras e um bloco final de leitura complementar com fontes oficiais, vídeos e ligação com a EiPassei, quando pertinente.</p><p>Também foi incorporado um plano diário de campo à estratégia das páginas. Esse plano ajuda o estudante a observar a prática com critério, registrar dúvidas e separar descrição de análise. O resultado esperado é simples: menos improviso na reta final e mais consistência entre o estágio efetivamente realizado, o texto entregue e as exigências do curso.</p></section>'
write('',layout('Orientação e assessoria de relatório de estágio supervisionado','Orientação especializada para relatório de estágio supervisionado, revisão acadêmica e formatação ABNT. Atendimento individual e pagamento facilitado.','',body).replace('<title>Orientação e assessoria de relatório de estágio supervisionado | '+NAME+'</title>','<title>Comprar Relatório de Estágio | Pagamento Facilitado</title>',1))
write('contato',layout('Solicitar orientação','Envie uma solicitação de orientação ou revisão de relatório de estágio.','contato',f'<div class="article narrow"><span class="kicker">ATENDIMENTO</span><h1>Conte como podemos orientar você</h1><p class="standfirst">Informe sua área e a etapa do relatório. O formulário monta a mensagem e abre o WhatsApp para envio direto.</p><div class="contactstrip"><span>Assessoria a partir de '+PRICE_BASE+'</span><span>Assessoria completa a partir de '+PRICE_FULL+'</span><a href="https://wa.me/'+WHATS+'" target="_blank" rel="noopener">WhatsApp: 41 98501-5076</a></div><section class="editorial-text"><h2>Como usar esta página</h2><p>Esta página foi desenhada para reduzir a fricção entre a dúvida do estudante e o início do atendimento. Em vez de exigir cadastro longo, ela pede apenas as informações que realmente ajudam a entender o cenário: curso ou área, prazo e tipo de apoio. Com isso, o aluno já envia uma mensagem inicial mais organizada, e a conversa começa com clareza sobre o que falta produzir, revisar ou reorganizar.</p><p>Se você ainda não sabe qual serviço precisa, descreva a etapa do estágio e a sua dificuldade principal. Há casos em que o aluno imagina precisar de um trabalho amplo, mas na verdade precisa apenas de roteiro, organização das seções e revisão final. Em outros, a situação é oposta: o texto existe, porém está desalinhado com o manual ou com a devolutiva do professor. O primeiro contato serve justamente para diferenciar esses cenários.</p><h2>Informações que aceleram a orientação</h2><p>Na mensagem inicial, vale incluir o curso, o tipo de relatório, a data de entrega, o estágio realizado, se já existe um rascunho e qual é a principal dúvida. Isso permite avaliar escopo, prioridade e nível de urgência. Se houver retorno prévio do professor, descreva em poucas linhas o que foi pedido. Essa prática melhora a triagem e evita conversas longas sem foco.</p><p>Os preços de referência aparecem em mais de um ponto do site para facilitar a decisão: assessoria a partir de '+PRICE_BASE+' e assessoria completa a partir de '+PRICE_FULL+'. O valor final depende do material disponível, da etapa do texto e do prazo. A página de preços detalha melhor a lógica do atendimento, e o restante do portal ajuda a comparar se você precisa de revisão, orientação da escrita ou acompanhamento mais amplo.</p><h2>Antes de enviar</h2><p>Antes de abrir o WhatsApp, revise se sua mensagem está objetiva e se não contém dados de terceiros, informações sensíveis ou anexos desnecessários. O canal é voltado a orientação acadêmica e organização do texto do próprio estudante. Ele não substitui supervisão institucional nem autoriza práticas incompatíveis com o regulamento do curso.</p></section>{form}</div>'))
write('conta',layout('Área do estudante e empresa','Cadastro e acesso à área de acompanhamento.','conta','''<div class="article narrow"><h1>Minha conta</h1><p>Área inicial de cadastro e acompanhamento de solicitações. Use dados de teste nesta versão.</p><div id="accountstatus" role="status"></div><div id="authforms" class="authgrid"><form class="form" id="loginform" action="/api/login" method="post"><h2>Entrar</h2><label>E-mail<input name="email" type="email" required autocomplete="email"></label><label>Senha<input type="password" name="password" required autocomplete="current-password"></label><button class="btn">Entrar</button><p class="status" role="status"></p></form><form class="form" id="registerform" action="/api/register" method="post"><h2>Criar conta</h2><label>Nome<input name="name" required maxlength="100" autocomplete="name"></label><label>E-mail<input name="email" type="email" required autocomplete="email"></label><label>Perfil<select name="profile"><option>Estudante</option><option>Empresa</option></select></label><label>Senha (mínimo 12 caracteres)<input type="password" name="password" minlength="12" maxlength="128" required autocomplete="new-password"></label><label class="check"><input type="checkbox" name="consent" value="yes" required> Li a política de privacidade preliminar.</label><button class="btn">Cadastrar</button><p class="status" role="status"></p></form></div><section id="dashboard" hidden><h2>Minhas solicitações</h2><div id="requests"></div><p><a href="/contato/">Nova solicitação</a></p><p>Contratos e assinaturas: módulo ainda não habilitado. Nenhum documento é emitido ou validado neste ambiente.</p><button id="logout" class="btn">Sair</button></section></div>''',noindex=True))

sections=''.join(f'<section class="mapgroup"><h2>{e(cat)}</h2><ul>'+''.join(f'<li><a href="{link(p[0])}">{e(p[1])}</a><p>{e(p[3])}</p></li>' for p in PAGES if p[2]==cat)+'</ul></section>' for cat in dict.fromkeys(p[2] for p in PAGES))
write('mapa-do-site',layout('Mapa do site: todos os guias e serviços','Explore todas as páginas de orientação, modelos, ferramentas e informações de estágio do portal.','mapa-do-site',f'<div class="article"><div class="crumb"><a href="/">Início</a> / Mapa do site</div><h1>Mapa do site</h1><p class="standfirst">Encontre todos os guias, serviços e ferramentas em um só lugar.</p><p><a href="/">Início</a> · <a href="/contato/">Solicitar orientação</a> · <a href="/conta/">Minha conta</a> · <a href="/sitemap.xml">Sitemap XML para mecanismos de busca</a></p><div class="mapgrid">{sections}</div></div>'))

assets=OUT/'assets';assets.mkdir(exist_ok=True)
for f in (ROOT/'static').glob('*'):shutil.copy(f,assets/f.name)
(assets/'search.json').write_text(json.dumps([{'title':p[1],'url':link(p[0]),'category':p[2],'description':p[3]} for p in PAGES]+[{'title':'Solicitar orientação','url':'/contato/','category':'Atendimento','description':'Formulário'},{'title':'Mapa do site','url':'/mapa-do-site/','category':'Institucional','description':'Todos os guias e serviços'}],ensure_ascii=False))
(assets/'roteiro-relatorio.txt').write_text('ROTEIRO DE REFERÊNCIA — PREENCHA COM SEUS DADOS REAIS\n\n1. Identificação (conforme manual)\n2. Introdução: contexto e objetivos\n3. Caracterização do campo de estágio\n4. Atividades efetivamente realizadas\n5. Análise crítica e reflexão\n6. Conclusão: aprendizados e limites\n7. Referências consultadas\n8. Anexos autorizados\n\nNão é documento comprobatório. Adapte ao regulamento institucional.\n',encoding='utf8')

pal=[('#124f67','#c5e2dc','#e5b768'),('#365b87','#d6e2f0','#eabf82'),('#326e67','#cbe2d1','#db9e7d'),('#624b72','#e8ddec','#f1c783')]
for i,p in enumerate(PAGES):
 c,d,a=pal[i%4]; label={'Relatórios':'RELATÓRIO','Por curso':'FORMAÇÃO','Ferramentas':'ORGANIZAÇÃO','Atendimento':'ORIENTAÇÃO','Documentação':'DOCUMENTOS','Institucional':'PORTAL'}[p[2]]
 if p[2]=='Por curso': shape=f'<rect x="72" y="68" width="215" height="205" rx="9" fill="{d}"/><path d="M85 228 178 118 265 228" fill="{a}"/><circle cx="178" cy="131" r="44" fill="{c}"/><rect x="325" y="95" width="230" height="160" rx="6" fill="#fff"/><path d="M350 130h175m-175 36h135m-135 36h160" stroke="{c}" stroke-width="10" stroke-linecap="round"/>'
 else: shape=f'<g transform="rotate(-9 260 180)"><rect x="112" y="50" width="258" height="265" rx="9" fill="#fff"/><rect x="139" y="85" width="92" height="18" rx="4" fill="{a}"/><path d="M142 130h195m-195 34h195m-195 34h155m-155 34h175" stroke="{c}" stroke-opacity=".55" stroke-width="8" stroke-linecap="round"/></g><g transform="rotate(12 470 180)"><rect x="402" y="76" width="142" height="221" rx="9" fill="{c}"/><rect x="422" y="98" width="102" height="166" rx="5" fill="{d}"/><circle cx="473" cy="280" r="5" fill="#fff"/><path d="m445 176 17 17 39-45" stroke="{c}" stroke-width="10" fill="none" stroke-linecap="round"/></g>'
 (assets/(p[0]+'.svg')).write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="640" height="360" viewBox="0 0 640 360"><rect width="640" height="360" fill="{d}"/><circle cx="600" cy="30" r="180" fill="{a}" opacity=".45"/><path d="M0 280Q250 180 640 300V360H0Z" fill="{c}" opacity=".2"/>{shape}<text x="25" y="335" font-family="Arial,sans-serif" font-size="15" font-weight="bold" fill="{c}" letter-spacing="2">{label}</text></svg>')
(OUT/'robots.txt').write_text(f'User-agent: *\nDisallow: /api/\nSitemap: {BASE}/sitemap.xml\n')
urls=[BASE+'/']+[BASE+link(p[0]) for p in PAGES]+[BASE+'/contato/',BASE+'/mapa-do-site/'];(OUT/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+'\n'.join(f'<url><loc>{u}</loc></url>' for u in urls)+'</urlset>')
(OUT/'404.html').write_text(layout('Página não encontrada','Volte ao início.','404','<div class="article narrow"><h1>Página não encontrada</h1><a href="/">Voltar ao portal</a></div>',noindex=True))
(assets/'roteiro-relatorio.rtf').write_text(r'{\rtf1\ansi\ansicpg1252\deff0 {\fonttbl {\f0 Arial;}}\f0\fs24 ROTEIRO DE REFERENCIA - RELATORIO DE ESTAGIO\par\par 1. Identificacao conforme o manual\par 2. Introducao: contexto e objetivos\par 3. Caracterizacao do campo\par 4. Atividades efetivamente realizadas\par 5. Analise critica e reflexao\par 6. Conclusao\par 7. Referencias consultadas\par 8. Anexos autorizados\par\par Preencha com seus registros reais. Nao e comprovante de estagio.}',encoding='ascii')
from finalize import finalize
finalize(OUT,PAGES,BASE)
print(f'{len(urls)+2} public pages, account and 404 generated')

from commercial import apply
apply(OUT)

from compliance import apply as apply_compliance
apply_compliance(OUT)

from revision import apply as revise
revise(OUT)

from atendimento import apply as update_atendimento
update_atendimento(OUT)

from expansao import apply as expand_pages
expand_pages(OUT)

from design import apply as apply_design
apply_design(OUT)

from performance import apply as optimize_performance
optimize_performance(OUT)

# SEO semantico: enriquecimento final de HTML, sem CSS, JS ou dependencias novas.
def semantic_seo_release(root, origin, brand, org_fragment, faq_source=None, ratings=False):
    import json as j, re as r
    from pathlib import Path
    from html import unescape, escape
    from urllib.parse import urlsplit, urljoin
    root=Path(root); origin=origin.rstrip('/'); home=origin+'/'; orgid=home+org_fragment; webid=home+'#website'
    scripts=r.compile(r'<script\b(?=[^>]*\btype\s*=\s*["\']application/ld\+json["\'])[^>]*>([\s\S]*?)</script\s*>',r.I)
    details=r.compile(r'<details\b[^>]*>[\s\S]*?</details\s*>',r.I)
    def attrs(tag):
        return {k.lower():unescape(v) for k,_,v in r.findall(r'([\w:-]+)\s*=\s*(["\'])(.*?)\2',tag,r.S)}
    def plain(s):
        return ' '.join(unescape(r.sub(r'<[^>]+>',' ',s)).split())
    def meta(h,key):
        for tag in r.findall(r'<meta\b[^>]*>',h,r.I):
            d=attrs(tag)
            if d.get('name',d.get('property','')).lower()==key.lower():return d.get('content','')
        return ''
    def canonical(h):
        for tag in r.findall(r'<link\b[^>]*>',h,r.I):
            d=attrs(tag)
            if 'canonical' in d.get('rel','').lower().split():return d.get('href','')
        return ''
    def heading(h):
        m=r.search(r'<h1\b[^>]*>([\s\S]*?)</h1>',h,r.I)
        return plain(m.group(1)) if m else meta(h,'og:title')
    def typ(n):
        t=n.get('@type',[]) if isinstance(n,dict) else []
        return [t] if isinstance(t,str) else t if isinstance(t,list) else []
    def nodes(o):
        if isinstance(o,list):
            for v in o:yield from nodes(v)
        elif isinstance(o,dict):
            if '@type' in o:yield o
            if '@graph' in o:yield from nodes(o['@graph'])
    def alltypes(o):
        if isinstance(o,dict):
            yield from typ(o)
            for v in o.values():yield from alltypes(v)
        elif isinstance(o,list):
            for v in o:yield from alltypes(v)
    def encode(o):
        return j.dumps(o,ensure_ascii=False,separators=(',',':')).replace('<','\\u003c')
    def qas(h):
        result=[]
        for m in details.finditer(h):
            sm=r.search(r'<summary\b[^>]*>([\s\S]*?)</summary\s*>',m.group(),r.I)
            if not sm:continue
            q=plain(r.sub(r'<span\b[^>]*>\s*\+\s*</span>','',sm.group(1),flags=r.I)).rstrip('+').strip()
            a=plain(m.group()[sm.end():])
            if q.endswith('?') and a:result.append((q,a))
        return list(dict.fromkeys(result))
    def insert(h,section):
        h2,n=r.subn(r'</main\s*>',lambda m:section+m.group(),h,count=1,flags=r.I)
        if not n:h2,n=r.subn(r'<footer\b',lambda m:section+m.group(),h,count=1,flags=r.I)
        return h2
    def navlinks(h):
        result={}
        for nav in r.findall(r'<nav\b[^>]*>[\s\S]*?</nav\s*>',h,r.I):
            for m in r.finditer(r'<a\b([^>]*)>([\s\S]*?)</a\s*>',nav,r.I):
                href=attrs(m.group(1)).get('href',''); label=plain(m.group(2))
                if not href or href.startswith(('#','mailto:','tel:','javascript:')) or not label:continue
                url=urljoin(home,href)
                if urlsplit(url).netloc!=urlsplit(home).netloc or urlsplit(url).query or urlsplit(url).fragment:continue
                key=urlsplit(url).path.rstrip('/') or '/'
                if key!='/':result.setdefault(key,label)
        return result
    def pagekey(url):return urlsplit(url).path.rstrip('/') or '/'
    pages={}; invalid=[]; indexable=0
    for f in sorted(root.rglob('*.html')):
        h=f.read_text(encoding='utf-8'); u=canonical(h)
        if not u or urlsplit(u).netloc!=urlsplit(home).netloc or 'noindex' in meta(h,'robots').lower() or 'noindex' in meta(h,'googlebot').lower():continue
        indexable+=1
        try:docs=[j.loads(m.group(1)) for m in scripts.finditer(h)]
        except ValueError:invalid.append(str(f.relative_to(root)));continue
        pages[pagekey(u)]=(f,h,u,docs)
    if '/' not in pages:
        print('SEMANTIC_SEO skipped: no indexable canonical homepage');return
    hf,hh,hu,hd=pages['/']
    org=next((n for doc in hd for n in nodes(doc) if 'Organization' in typ(n) and n.get('name')==brand),None)
    if org and org.get('@id'):orgid=org['@id']
    website=next((n for doc in hd for n in nodes(doc) if 'WebSite' in typ(n)),None)
    if website and website.get('@id'):webid=website['@id']
    if faq_source and not qas(hh):
        faqfile=root/faq_source
        if faqfile.is_file():
            copy=details.findall(faqfile.read_text(encoding='utf-8'))[:6]
            if copy:
                hh=insert(hh,'<section class="ep-shell" aria-label="Perguntas frequentes"><h2>Perguntas frequentes</h2><div class="faqs">'+''.join(copy)+'</div></section>')
                pages['/']=(hf,hh,hu,hd)
    services={}
    for k,(f,h,u,docs) in pages.items():
        n=next((n for doc in docs for n in nodes(doc) if 'Service' in typ(n)),None)
        if n and k!='/':services[k]=(u,n)
    counts={'pages':0,'articles':0,'author_missing':0,'faq':0,'breadcrumbs':0,'nav':0,'catalog':0,'ratings':0,'existing_invalid':invalid}
    for k,(f,h,u,docs) in pages.items():
        title=heading(h); desc=meta(h,'description'); image=meta(h,'og:image'); existing=[n for doc in docs for n in nodes(doc)]; additions=[]
        types={t for doc in docs for t in alltypes(doc)}
        if not title:continue
        for n in existing:
            ts=typ(n)
            if 'Organization' in ts and n.get('name')==brand:
                n.setdefault('@id',orgid)
            if 'WebSite' in ts:
                n.setdefault('@id',webid);n.setdefault('publisher',{'@id':orgid});n.setdefault('inLanguage','pt-BR')
            if set(ts)&{'Article','BlogPosting','NewsArticle'}:
                n.setdefault('@id',u+'#article');n.setdefault('headline',title);n.setdefault('description',desc) if desc else None
                n.setdefault('mainEntityOfPage',{'@type':'WebPage','@id':u});n.setdefault('publisher',{'@id':orgid});n.setdefault('inLanguage','pt-BR')
                if image:n.setdefault('image',image)
                counts['articles']+=1
                if not n.get('author'):counts['author_missing']+=1
            if 'Service' in ts:
                n.setdefault('@id',u+'#service');n.setdefault('url',u);n.setdefault('provider',{'@id':orgid})
        if k=='/':
            if org is None:additions.append({'@type':'Organization','@id':orgid,'name':brand,'url':home})
            if website is None:additions.append({'@type':'WebSite','@id':webid,'name':brand,'url':home,'publisher':{'@id':orgid},'inLanguage':'pt-BR'})
        webtypes={'WebPage','AboutPage','ContactPage','CollectionPage','ProfilePage','FAQPage','SearchResultsPage','ItemPage'}
        if not any(set(typ(n))&webtypes for n in existing):
            p={'@type':'WebPage','@id':u+'#webpage','url':u,'name':title,'isPartOf':{'@id':webid},'inLanguage':'pt-BR'}
            if desc:p['description']=desc
            additions.append(p)
        if k.startswith('/post/') and not any(set(typ(n))&{'Article','BlogPosting','NewsArticle'} for n in existing) and meta(h,'og:type')=='article':
            n={'@type':'BlogPosting','@id':u+'#article','headline':title,'mainEntityOfPage':{'@type':'WebPage','@id':u},'publisher':{'@id':orgid},'inLanguage':'pt-BR'}
            if desc:n['description']=desc
            if image:n['image']=image
            for prop,key in [('datePublished','article:published_time'),('dateModified','article:modified_time')]:
                val=meta(h,key)
                if val and r.match(r'^\d{4}-\d{2}-\d{2}',val):n[prop]=val
            additions.append(n);counts['articles']+=1;counts['author_missing']+=1
        if k!='/' and 'BreadcrumbList' not in types:
            items=[{'@type':'ListItem','position':1,'name':'Início','item':home}]
            if k.startswith('/post/') and '/blog' in pages:items.append({'@type':'ListItem','position':2,'name':'Blog','item':pages['/blog'][2]})
            items.append({'@type':'ListItem','position':len(items)+1,'name':title,'item':u})
            additions.append({'@type':'BreadcrumbList','@id':u+'#breadcrumb','itemListElement':items});counts['breadcrumbs']+=1
        qa=qas(h)
        if qa and 'FAQPage' not in types:
            additions.append({'@type':'FAQPage','@id':u+'#faq','mainEntity':[{'@type':'Question','name':q,'acceptedAnswer':{'@type':'Answer','text':a}} for q,a in qa]});counts['faq']+=1
        if k=='/':
            links=navlinks(h)
            if 'SiteNavigationElement' not in types:
                for target,label in list(links.items())[:30]:
                    if target in pages:
                        additions.append({'@type':'SiteNavigationElement','name':label,'url':pages[target][2]});counts['nav']+=1
        if k in ('/','/servicos','/servicos-cientificos') and 'OfferCatalog' not in types:
            hrefs={pagekey(urljoin(u,attrs(m).get('href',''))) for m in r.findall(r'<a\b[^>]*>',h,r.I) if attrs(m).get('href')}
            offers=[{'@type':'Offer','itemOffered':{'@type':'Service','name':n['name'],'url':su,'provider':{'@id':orgid}}} for sk,(su,n) in services.items() if sk in hrefs and n.get('name')]
            if offers:additions.append({'@type':'OfferCatalog','@id':u+'#catalogo','name':'Serviços de '+brand,'itemListElement':offers});counts['catalog']+=1
        if ratings and (k=='/' or k in ('/assessoria','/comprar-relatorio-de-estagio','/quanto-custa-assessoria','/revisao-relatorio-de-estagio')):
            section='<section class="commercial-section" aria-label="Avaliações do atendimento"><h2>Avaliações dos clientes</h2><p><strong>4,09 de 5</strong> — 224 avaliações do atendimento da Relatório Estágio Pronto, informadas pela empresa.</p><p>5 estrelas: 86; 4 estrelas: 74; 3 estrelas: 63; 2 estrelas: 1; 1 estrela: 0.</p></section>'
            if 'aria-label="Avaliações do atendimento"' not in h:
                h=insert(h,section);counts['ratings']+=1
        it=iter(docs)
        def rewrite(m):
            doc=next(it)
            if doc==j.loads(m.group(1)):return m.group()
            return m.group().replace(m.group(1),encode(doc),1)
        h=scripts.sub(rewrite,h)
        if additions:
            data={'@context':'https://schema.org','@graph':additions}
            tag='<script type="application/ld+json">'+encode(data)+'</script>'
            h=r.sub(r'</head\s*>',lambda m:tag+m.group(),h,count=1,flags=r.I)
        for m in scripts.finditer(h):j.loads(m.group(1))
        assert canonical(h)==u
        if h!=f.read_text(encoding='utf-8'):f.write_text(h,encoding='utf-8')
        counts['pages']+=1
    print('SEMANTIC_SEO '+j.dumps(counts,ensure_ascii=False))

semantic_seo_release(OUT, BASE, NAME, '#organization', ratings=False)


# ANALYTICS_RELEASE: GA4 com consentimento básico, sem integração de Ads.
def analytics_release(root):
    import json as _json, re as _re
    from pathlib import Path as _Path
    cfg=_json.loads("{\"id\":\"G-JJ3HJWF7P0\",\"key\":\"rep_analytics_consent_v1\",\"newkey\":\"rep_analytics_consent_v1\",\"asset\":null,\"legal\":[\"cookies/index.html\",\"privacidade/index.html\"],\"replace\":[[\"Esta versão estática não carrega tags de publicidade, pixels de conversão, serviços de análise de audiência ou vídeos incorporados de terceiros.\",\"Esta versão não carrega publicidade nem pixels de conversão. O Google Analytics é carregado somente com autorização de estatísticas.\"],[\"Não há carregamento automático de seus scripts pelo portal.\",\"O portal não carrega automaticamente scripts de WhatsApp ou YouTube; a medição de audiência depende de autorização.\"]],\"note\":\"O Google Analytics 4 mede visitas, páginas, origem do tráfego, localização aproximada, dispositivos e interações de navegação quando você autoriza a categoria de estatísticas. A medição não é necessária para acessar o site. Não ativamos personalização de anúncios ou remarketing no código. Você pode recusar ou revogar a escolha nas preferências de cookies. Os cookies de medição incluem _ga e _ga_*. A escolha é armazenada localmente; a duração dos cookies e a retenção dos dados dependem também das configurações do Google Analytics. O tratamento pode envolver transferência internacional ao Google. Consulte https://policies.google.com/privacy?hl=pt-BR e https://support.google.com/analytics/answer/6004245?hl=pt-BR.\",\"panel\":\"<section id=\\\"rep-analytics-choice\\\" hidden role=\\\"region\\\" aria-label=\\\"Preferências de privacidade\\\" style=\\\"position:fixed;z-index:10000;bottom:12px;left:12px;max-width:min(420px,calc(100vw - 24px));padding:16px;background:#fff;color:#222;border:1px solid #aaa;box-shadow:0 3px 15px #0002;font:14px/1.5 system-ui,sans-serif\\\"><strong>Preferências de privacidade</strong><p>Com sua autorização, usamos Google Analytics para medir acessos e melhorar o portal. Sem publicidade ou remarketing. <a href=\\\"/cookies/\\\">Política de cookies</a>.</p><button type=\\\"button\\\" data-rep-analytics-no style=\\\"padding:8px 12px;margin-right:6px\\\">Recusar estatísticas</button><button type=\\\"button\\\" data-rep-analytics-yes style=\\\"padding:8px 12px\\\">Aceitar estatísticas</button></section>\",\"js\":\"(()=>{\\\"use strict\\\";const id=\\\"G-JJ3HJWF7P0\\\",key=\\\"rep_analytics_consent_v1\\\",field=\\\"statistics\\\",disable=\\\"ga-disable-\\\"+id;let started=false,allowed=false,queued=false;\\nwindow[disable]=true;\\nconst read=()=>{try{const v=JSON.parse(localStorage.getItem(key)||\\\"null\\\"),t=Number.isFinite(v?.at)?v.at:Date.parse(v?.savedAt||\\\"\\\");return v?.[field]===true&&Number.isFinite(t)&&Date.now()>=t&&Date.now()-t<180*864e5}catch{return false}};\\nconst deny={ad_storage:\\\"denied\\\",ad_user_data:\\\"denied\\\",ad_personalization:\\\"denied\\\",analytics_storage:\\\"denied\\\"};\\nconst grant={...deny,analytics_storage:\\\"granted\\\"};\\nconst loc=()=>location.origin+location.pathname;\\nconst ref=()=>{try{const u=new URL(document.referrer);return u.origin===location.origin?u.origin+u.pathname:u.origin+\\\"/\\\"}catch{return \\\"\\\"}};\\nfunction purge(){for(const c of document.cookie.split(\\\";\\\")){const n=c.split(\\\"=\\\")[0].trim();if(!/^_ga(?:_|$)/.test(n))continue;for(const d of [\\\"\\\",location.hostname,location.hostname.replace(/^www\\\\./,\\\"\\\")])document.cookie=n+\\\"=; Max-Age=0; Path=/; SameSite=Lax\\\"+(d?\\\"; Domain=\\\"+d:\\\"\\\")}}\\nfunction start(){if(started||!read())return;started=true;window[disable]=false;window.dataLayer=window.dataLayer||[];window.gtag=window.gtag||function(){window.dataLayer.push(arguments)};gtag(\\\"consent\\\",\\\"default\\\",deny);gtag(\\\"consent\\\",\\\"update\\\",grant);gtag(\\\"js\\\",new Date());gtag(\\\"set\\\",\\\"ads_data_redaction\\\",true);gtag(\\\"set\\\",\\\"url_passthrough\\\",false);gtag(\\\"config\\\",id,{allow_google_signals:false,allow_ad_personalization_signals:false,send_page_view:false,page_location:loc(),page_referrer:ref()});gtag(\\\"event\\\",\\\"page_view\\\",{send_to:id,page_location:loc(),page_referrer:ref()});const s=document.createElement(\\\"script\\\");s.async=true;s.src=\\\"https://www.googletagmanager.com/gtag/js?id=\\\"+encodeURIComponent(id);document.head.appendChild(s)}\\nfunction sync(){const ok=read();if(ok===allowed&&(!ok||started||queued))return;allowed=ok;window[disable]=!ok;if(!ok){if(started&&typeof window.gtag===\\\"function\\\")gtag(\\\"consent\\\",\\\"update\\\",deny);purge();return}if(started){gtag(\\\"consent\\\",\\\"update\\\",grant);return}if(!queued){queued=true;const go=()=>{queued=false;if(read())start()};if(document.readyState===\\\"complete\\\")setTimeout(go,0);else window.addEventListener(\\\"load\\\",go,{once:true})}}\\nfunction event(name){if(allowed&&started&&read()&&typeof window.gtag===\\\"function\\\")gtag(\\\"event\\\",name,{send_to:id,page_location:loc()})}\\ndocument.addEventListener(\\\"click\\\",e=>{const b=e.target.closest?.(\\\"a[href]\\\");if(b){try{const u=new URL(b.href);if([\\\"wa.me\\\",\\\"api.whatsapp.com\\\",\\\"web.whatsapp.com\\\",\\\"www.whatsapp.com\\\"].includes(u.hostname)||u.protocol===\\\"whatsapp:\\\")event(\\\"whatsapp_click\\\")}catch{}}queueMicrotask(sync)});\\ndocument.addEventListener(\\\"submit\\\",e=>{if(e.target instanceof HTMLFormElement&&e.target.matches(\\\"#leadform,.lead-form,.home-lead-form,[data-whatsapp]\\\"))event(\\\"quote_form_submit\\\")},true);\\ndocument.addEventListener(\\\"ctb:consent\\\",sync);window.addEventListener(\\\"storage\\\",e=>{if(e.key===key||e.key===null)sync()});window.addEventListener(\\\"pageshow\\\",sync);\\nconst panel=document.getElementById(\\\"rep-analytics-choice\\\");if(panel){function choose(v){try{localStorage.setItem(key,JSON.stringify({at:Date.now(),statistics:v}))}catch{}panel.hidden=true;sync()}panel.querySelector(\\\"[data-rep-analytics-yes]\\\").addEventListener(\\\"click\\\",()=>choose(true));panel.querySelector(\\\"[data-rep-analytics-no]\\\").addEventListener(\\\"click\\\",()=>choose(false));document.querySelectorAll(\\\"[data-rep-analytics-settings]\\\").forEach(b=>b.addEventListener(\\\"click\\\",()=>{panel.hidden=false;panel.querySelector(\\\"[data-rep-analytics-no]\\\").focus()}));let saved=false;try{const v=JSON.parse(localStorage.getItem(key)||\\\"null\\\");saved=Number.isFinite(v?.at)&&Date.now()>=v.at&&Date.now()-v.at<180*864e5}catch{}panel.hidden=saved;}\\nsync()})();\"}")
    root=_Path(root)
    if cfg['asset']:
        asset=root/cfg['asset']
        assert asset.is_file(), str(asset)
        old=asset.read_text(encoding='utf-8')
        assert cfg['key'] in old, 'Controlador de consentimento não localizado'
        updated=old.replace(cfg['key'],cfg['newkey'])
        if 'cctm-cookie-consent' in cfg['key']:
            updated=updated.replace('return JSON.parse(localStorage.getItem(cookieKey) || "null");','const v=JSON.parse(localStorage.getItem(cookieKey)||"null"); const t=Date.parse(v?.savedAt||""); return Number.isFinite(t)&&Date.now()>=t&&Date.now()-t<180*864e5?v:null;')
        asset.write_text(updated,encoding='utf-8')
    dest=root/'assets'/'analytics-consent-v1.js'
    dest.parent.mkdir(parents=True,exist_ok=True)
    dest.write_text(cfg['js'],encoding='utf-8')
    count=0; conflicts=[]
    for p in sorted(root.rglob('*.html')):
        h=p.read_text(encoding='utf-8')
        if not _re.search(r'</body\s*>',h,_re.I) or _re.search(r'<meta\b[^>]*name=["\']robots["\'][^>]*content=["\'][^"\']*noindex',h,_re.I):continue
        if not _re.search(r'<link\b[^>]*rel=["\']canonical["\']',h,_re.I):continue
        if _re.search(r'<script\b[^>]*src=["\'][^"\']*(?:googletagmanager\.com/(?:gtag/js|gtm\.js)|google-analytics\.com/analytics\.js)',h,_re.I):
            conflicts.append(str(p.relative_to(root)));continue
        h=h.replace(cfg['key'],cfg['newkey'])
        for a,b in cfg['replace']:h=h.replace(a,b)
        if cfg['asset']:
            h=h.replace('/'+cfg['asset']+'"','/'+cfg['asset']+'?v=ga4-1"').replace("/"+cfg['asset']+"'",'/'+cfg['asset']+"?v=ga4-1'")
        else:
            button='<button type="button" data-rep-analytics-settings style="font:inherit;color:inherit;background:none;border:0;padding:0;text-decoration:underline;cursor:pointer">Preferências de cookies</button>'
            h=_re.sub(r'</footer\s*>',lambda m:button+m.group(),h,count=1,flags=_re.I)
        if p.relative_to(root).as_posix() in cfg['legal']:
            note='<section><h2>Medição de audiência e consentimento</h2><p>'+cfg['note']+'</p></section>'
            h=_re.sub(r'</main\s*>',lambda m:note+m.group(),h,count=1,flags=_re.I)
        tag=cfg['panel']+'<script defer src="/assets/analytics-consent-v1.js"></script>'
        h=_re.sub(r'</body\s*>',lambda m:tag+m.group(),h,count=1,flags=_re.I)
        p.write_text(h,encoding='utf-8');count+=1
    print('ANALYTICS_RELEASE '+_json.dumps({'pages':count,'measurement_id':cfg['id'],'existing_tag_conflicts':conflicts,'consent':'basic','ads':False},ensure_ascii=False))


# Editorial release: institution-specific guides and visible, connected semantic data.
def institutional_seo(root):
    from bs4 import BeautifulSoup as Soup
    from html import escape
    from urllib.parse import urljoin, urlsplit
    import json, re, struct, unicodedata, xml.etree.ElementTree as ET
    root=Path(root)
    origin=BASE
    orgid=origin+'/#organization'
    webid=origin+'/#website'
    ns='http://www.sitemaps.org/schemas/sitemap/0.9'
    ET.register_namespace('',ns)
    sitemap=root/'sitemap.xml'
    tree=ET.parse(sitemap)
    sm=tree.getroot()
    urls={x.text for x in sm.findall(f'{{{ns}}}url/{{{ns}}}loc')}
    searchfile=root/'assets/search.json'
    search=json.loads(searchfile.read_text())
    template=(root/'projetos-de-extensao/index.html').read_text(encoding='utf-8')
    def soup(path):
        return Soup(path.read_text(encoding='utf-8'),'html.parser')
    def write(path,s):
        path.parent.mkdir(parents=True,exist_ok=True)
        path.write_text(str(s),encoding='utf-8')
    def add(s,html,target=None):
        (target if target is not None else s.main).append(Soup(html,'html.parser'))
    def graph(s):
        return json.loads(s.select_one('script[type="application/ld+json"]').string)['@graph']
    def setgraph(s,g):
        s.select_one('script[type="application/ld+json"]').string=json.dumps({'@context':'https://schema.org','@graph':g},ensure_ascii=False).replace('</','<\\/')
    def meta(s,key,value,attr='name'):
        t=s.head.find('meta',attrs={attr:key})
        if not t:
            t=s.new_tag('meta',attrs={attr:key});s.head.append(t)
        t['content']=value
    def node(s,types):
        return next((x for x in graph(s) if x.get('@type') in types),None)
    def register(slug,title,desc,html,kind='Article',extra=None):
        url=origin+'/'+slug+'/'
        s=Soup(template,'html.parser')
        old=graph(s)
        org=next(x for x in old if x.get('@type')=='Organization')
        website=next(x for x in old if x.get('@type')=='WebSite')
        s.main.clear()
        add(s,'<article class="article narrow"><div class="crumb"><a href="/">Início</a> / '+('<a href="/professores/">Equipe</a>' if kind=='ProfilePage' else '<a href="/projetos-de-extensao/">Extensão universitária</a>')+'</div><h1>'+escape(title)+'</h1><p class="standfirst">'+escape(desc)+'</p>'+html+'</article>')
        s.title.string=title+' | Relatório Estágio Pronto'
        s.select_one('link[rel=canonical]')['href']=url
        meta(s,'robots','index,follow,max-image-preview:large')
        meta(s,'description',desc)
        share=origin+'/assets/projetos-de-extensao.svg' if kind!='ProfilePage' else origin+'/assets/professores.svg'
        for k,v in {'og:title':title,'og:description':desc,'og:url':url,'og:type':'article' if kind=='Article' else 'website','og:image':share,'og:image:alt':title}.items():meta(s,k,v,'property')
        for k,v in {'twitter:title':title,'twitter:description':desc,'twitter:image':share,'twitter:image:alt':title}.items():meta(s,k,v)
        for t in s.select('script[type="application/ld+json"]')[1:]:t.decompose()
        page={'@type':kind if kind in ('ProfilePage','CollectionPage') else 'WebPage','@id':url+'#page','name':title,'description':desc,'url':url,'isPartOf':{'@id':webid},'inLanguage':'pt-BR','breadcrumb':{'@id':url+'#breadcrumb'},'publisher':{'@id':orgid}}
        parent='/professores/' if kind=='ProfilePage' else '/projetos-de-extensao/'
        g=[org,website,page,{'@type':'BreadcrumbList','@id':url+'#breadcrumb','itemListElement':[{'@type':'ListItem','position':1,'name':'Início','item':origin+'/'},{'@type':'ListItem','position':2,'name':'Equipe' if kind=='ProfilePage' else 'Extensão universitária','item':origin+parent},{'@type':'ListItem','position':3,'name':title,'item':url}]}]
        if kind=='Article':
            add(s,'<p class="byline">Autoria editorial: <a href="/sobre/">Relatório Estágio Pronto</a> · Revisão editorial em 9 de dezembro de 2026.</p>',s.select_one('article'))
            g.append({'@type':'Article','@id':url+'#article','headline':title,'description':desc,'author':{'@id':orgid},'publisher':{'@id':orgid},'mainEntityOfPage':{'@id':page['@id']},'datePublished':'2026-12-09','dateModified':'2026-12-09','inLanguage':'pt-BR'})
            page['mainEntity']={'@id':url+'#article'}
        if extra:
            g.extend(extra)
            if kind in ('ProfilePage','CollectionPage'):page['mainEntity']={'@id':extra[0]['@id']}
        setgraph(s,g)
        write(root/slug/'index.html',s)
        if url not in urls:
            ET.SubElement(ET.SubElement(sm,f'{{{ns}}}url'),f'{{{ns}}}loc').text=url;urls.add(url)
        search.append({'title':title,'description':desc,'category':'Equipe' if kind=='ProfilePage' else 'Extensão','url':'/'+slug+'/'})
    sources=[
    ('uniasselvi','UNIASSELVI','https://portal.uniasselvi.com.br/portal-da-extensao',
    'Como funciona a extensão na UNIASSELVI? O portal institucional descreve a integração das atividades ao currículo; a ouvidoria orienta estudantes ingressantes a partir de 2023 a consultar as opções habilitadas no Ambiente Virtual de Aprendizagem (AVA). A escolha deve respeitar o curso e as condições da atividade, não apenas a carga horária desejada.',
    'No AVA, procure o menu Extensão e a opção de inclusão de nova atividade. Compare o título, público, submodalidade, período e orientações do projeto com seu calendário. A lista pública de projetos não significa que todos estejam disponíveis para sua matrícula.',
    'Se o projeto escolhido for uma oficina educativa, converse com a organização comunitária sobre a necessidade real. Prepare materiais acessíveis e registre a data, local, objetivos e o que efetivamente ocorreu. Confira o cronograma, o formulário específico e o modo de envio indicado no AVA.',
    'A quantidade de fotos, assinatura, questionário, ficha ou declaração depende do roteiro escolhido. O material do programa de bolsas publicado pela instituição não deve ser aplicado indistintamente a toda atividade curricular. Não reproduza evidências de outro projeto.',
    [('Ouvidoria: orientações para projeto de extensão','https://portal.uniasselvi.com.br/institucional/ouvidoria'),('Catálogo institucional de projetos','https://conteudos.uniasselvi.com.br/extensao/lista-projetos/index.html'),('Portal institucional de estágio','https://portal.uniasselvi.com.br/graduacao/alunos/estagio')]),
    ('anhanguera','Anhanguera','https://www.anhanguera.com/graduacao/curso/pedagogia/',
    'Na Anhanguera, a matriz pública de Pedagogia apresenta componentes denominados Projeto de Extensão I e II, além de estágios supervisionados. Essa matriz é uma referência: o próprio portal avisa que a estrutura pode variar conforme a oferta.',
    'Identifique o componente exato de sua matrícula, a versão da matriz e o manual fornecido no ambiente acadêmico. Verifique se a atividade pede planejamento, execução, relatório final ou etapas separadas. Não trate Projeto de Extensão I e II como atividades necessariamente idênticas.',
    'Em Pedagogia, uma ação de leitura com uma biblioteca comunitária pode partir de um diagnóstico de acesso a livros e desenvolver uma oficina de mediação. Em Engenharia Civil, uma ação educativa sobre manutenção preventiva pode ser adequada se houver autorização e limites técnicos. São exemplos de planejamento, não projetos oficiais.',
    'Registre os indicadores efetivamente medidos, como participantes e materiais utilizados. Se o ambiente disponibilizar um modelo próprio, mantenha os campos e critérios da disciplina; não use um modelo genérico para substituir a rubrica.',
    [('Matriz de Engenharia Civil','https://www.anhanguera.com/graduacao/curso/engenharia-civil/'),('Matriz de Serviço Social','https://www.anhanguera.com/graduacao/curso/servico-social/')]),
    ('unopar','Unopar','https://www.unopar.com.br/curso/analise-e-desenvolvimento-de-sistemas-tecnologo/',
    'A matriz pública de Análise e Desenvolvimento de Sistemas da Unopar apresenta Projeto de Extensão I e II. A presença desses componentes não permite inferir que os mesmos formulários, prazos ou temas sejam válidos para todos os cursos.',
    'Confira a disciplina no ambiente acadêmico e leia o material disponibilizado ao seu semestre. Identifique os objetivos de aprendizagem, critérios de avaliação e público externo. Em caso de dúvida sobre aprovação do local, consulte o responsável acadêmico antes da ação.',
    'Um estudante de ADS pode propor uma oficina de segurança de contas digitais para uma associação, desde que o público demonstre interesse e a atividade seja aceita. Use demonstrações sem coletar senhas, dados bancários ou documentos pessoais. Um questionário anônimo de compreensão pode ajudar a avaliar o encontro.',
    'O relatório deve separar o planejado do realizado. Descreva o que foi adaptado durante a execução e as limitações da avaliação. Não afirme impacto duradouro com base apenas na presença em uma oficina.',
    [('Matriz de Gestão da Qualidade','https://www.unopar.com.br/curso/gestao-da-qualidade-tecnologo/'),('Portal institucional','https://www.unopar.com.br/institucional/nossa-historia/')]),
    ('uninter','Uninter','https://www.uninter.com/extensao/',
    'A Uninter apresenta a extensão como parte de sua atuação acadêmica em conjunto com ensino e pesquisa. Suas publicações sobre atividades extensionistas enfatizam a aproximação entre estudantes e demandas locais. O procedimento depende da escola, curso e atividade.',
    'Consulte o ambiente acadêmico e as orientações da coordenação. Identifique o programa aplicável e verifique se a atividade deve ser registrada ou aprovada antes da execução. Cursos de extensão e atividades curriculares não são automaticamente equivalentes.',
    'Em gestão, uma proposta de oficina de organização financeira para microempreendedores pode trabalhar separação de receitas e despesas. A ação deve ser planejada em diálogo com o público; evite aconselhamento financeiro individual ou promessas de ganhos.',
    'Avalie a compreensão por exercícios simples ou devolutiva voluntária. Distinga o número de pessoas atendidas da aprendizagem observada. Documente a atividade e consulte os critérios de homologação do seu curso.',
    [('Notícia institucional sobre atividades extensionistas','https://www.uninter.com/noticias/atividades-extensionistas-a-atuacao-da-universidade-para-a-sociedade')]),
    ('unicesumar','UniCesumar','https://www.unicesumar.edu.br/editais-extensao/',
    'A UniCesumar disponibiliza editais e documentos relativos à extensão. A existência de cursos de extensão, eventos ou projetos não significa que todos possam ser aproveitados para integralizar a carga curricular de uma graduação.',
    'Consulte as regras do seu curso, modalidade e semestre. Diferencie atividades complementares, extensão curricularizada e cursos de formação continuada. Se a documentação exigir termo, inscrição ou autorização, obtenha esses itens antes de realizar a atividade.',
    'Um projeto de educação ambiental pode começar com uma conversa com moradores sobre descarte de resíduos, seguida de material informativo e oficina em local autorizado. Registre quais dúvidas foram levantadas e quais informações foram trabalhadas.',
    'Confira se a ficha de acompanhamento e o relato final são exigidos no seu ambiente acadêmico. Preserve a privacidade dos participantes; use dados agregados e fotografias autorizadas quando o roteiro exigir.',
    [('Documentos e normas','https://www.unicesumar.edu.br/downloads/'),('Central acadêmica EAD','https://www.unicesumar.edu.br/atendimento/ead-duvidas-frequentes/')]),
    ('estacio','Estácio','https://estacio.br/extensao/extensao-unesa',
    'O Programa Institucional de Extensão da Universidade Estácio de Sá (UNESA) descreve atividades de integração entre instituição e sociedade, com participação de docentes e estudantes. A página se refere à UNESA; outras unidades e ofertas do grupo podem ter procedimentos próprios.',
    'Confirme qual instituição está identificada na sua matrícula e qual disciplina ou programa organiza a extensão. Verifique a orientação do professor, o cronograma, o local e os requisitos da entrega. A participação em um evento não equivale automaticamente ao cumprimento de um projeto curricular.',
    'Uma ação de cidadania digital pode apresentar serviços públicos on-line e cuidados com mensagens fraudulentas. O estudante pode preparar uma explicação acessível, conduzir uma demonstração e pedir retorno anônimo dos participantes, sem acessar suas contas.',
    'Descreva o problema comunitário, o papel desempenhado e os resultados observáveis. Se houver um roteiro de relato de experiência ou relatório de ação, siga esse documento. Não transforme uma hipótese de benefício em resultado comprovado.',
    []),
    ('unip','UNIP','https://www1.unip.br/cursos/extensao_comunitaria.aspx',
    'O plano de extensão da Universidade Paulista (UNIP) menciona a Resolução CNE/CES nº 7/2018 e a relação com o projeto pedagógico institucional. O regimento prevê avaliação das atividades segundo critérios próprios; consulte a versão aplicável à sua turma.',
    'Separe a carga de extensão curricular da carga de estágio e de atividades complementares. Verifique o programa reconhecido, a documentação e o modo de registro no ambiente institucional. Em caso de divergência entre manuais, confirme a versão com a coordenação.',
    'Em Administração, uma ação com uma associação local pode trabalhar rotinas de controle de estoque e organização de registros. Combine uma intervenção viável e produza materiais úteis ao parceiro, sem expor dados comerciais confidenciais.',
    'A devolutiva deve mostrar as atividades efetivas, as aprendizagens e os limites do trabalho. Não presuma que um certificado externo, sozinho, satisfaça a avaliação ou a integralização de horas.',
    [('Regimento Geral da UNIP','https://www.unip.br/universidade/regimento.aspx')]),
    ('cruzeiro-do-sul','Cruzeiro do Sul','https://www.cruzeirodosul.edu.br/extensao/extensao/',
    'A Universidade Cruzeiro do Sul possui uma área institucional de extensão e uma central de dúvidas que trata de projetos e atividades acadêmicas. Identifique a instituição específica de sua matrícula, inclusive quando a oferta integra o mesmo grupo educacional.',
    'Consulte a matriz e a orientação do componente de extensão. Antes da ação, confirme se o projeto exige proposta prévia, parceria comunitária, participação em atividade cadastrada ou relatório próprio. Verifique os prazos diretamente na plataforma.',
    'Uma oficina de inclusão digital em uma biblioteca pode ensinar navegação segura, acessibilidade e uso de ferramentas públicas. Combine o conteúdo com o responsável pelo local e escolha uma atividade compatível com a formação e os recursos disponíveis.',
    'Use o relatório para registrar a necessidade inicial, as etapas realizadas, a devolutiva dos participantes e as mudanças de planejamento. Se a plataforma exigir um comprovante específico, utilize apenas documentação autêntica e autorizada.',
    [('Central institucional de dúvidas','https://www.cruzeirodosul.edu.br/duvidas-cruzeiro-do-sul/')])]
    hub='projetos-de-extensao-por-universidade'
    guide_links=[]
    for slug,name,source,intro,flow,example,evidence,more in sources:
        path='projeto-de-extensao-'+slug
        title='Projeto de extensão '+name+': orientações e relatório'
        desc='Entenda o projeto de extensão na '+name+', consulte fontes oficiais e organize planejamento, execução real e relatório conforme seu curso.'
        refs=[('Portal oficial da '+name,source)]+more
        refhtml=''.join('<li><a href="'+escape(u,quote=True)+'">'+escape(t)+'</a></li>' for t,u in refs)
        steps=[('Consultar a atividade da matrícula',flow),('Planejar a intervenção comunitária',example),('Documentar e revisar a entrega',evidence)]
        body='<h2>Como funciona o projeto de extensão na '+escape(name)+'?</h2><p>'+escape(intro)+'</p><h2>Passo a passo para organizar a atividade</h2><ol>'+''.join('<li><h3>'+escape(t)+'</h3><p>'+escape(d)+'</p></li>' for t,d in steps)+'</ol><h2>O que conferir antes de enviar o relatório?</h2><ul><li>Identificação da atividade e versão do roteiro da sua matrícula.</li><li>Objetivos, público, datas e descrição fiel das atividades.</li><li>Resultados efetivamente observados e limitações.</li><li>Anexos, autorizações e registros exigidos pelo roteiro, sem dados pessoais desnecessários.</li></ul><h2>Qual é a carga horária?</h2><p>A regra geral da Resolução CNE/CES nº 7/2018 prevê pelo menos 10% da carga horária curricular da graduação em extensão. A distribuição por atividade depende da matriz de cada curso. Consulte o <a href="https://www.gov.br/inep/pt-br/acesso-a-informacao/perguntas-frequentes/censo-da-educacao-superior/modulo-curso/39-nossa-ies-procedeu-com">esclarecimento oficial do Inep</a>.</p><h2>Fontes oficiais e limites deste guia</h2><ul>'+refhtml+'</ul><p>Guia independente, sem vínculo institucional. A plataforma e o manual da sua matrícula prevalecem para formulários, prazos e avaliação.</p><p><a href="/'+hub+'/">Compare as instituições</a> · <a href="/projetos-de-extensao/">Guia geral de extensão</a> · <a href="/contato/">Solicitar orientação para o próprio projeto</a></p>'
        u=origin+'/'+path+'/'
        how={'@type':'HowTo','@id':u+'#howto','name':'Passo a passo para organizar a atividade','step':[{'@type':'HowToStep','position':i+1,'name':t,'text':d} for i,(t,d) in enumerate(steps)]}
        register(path,title,desc,body,extra=[how])
        guide_links.append((name,path,intro))
    listing='<ul>'+''.join('<li><a href="/'+p+'/">'+escape(n)+'</a><p>'+escape(d)+'</p></li>' for n,p,d in guide_links)+'</ul>'
    hubtitle='Projetos de extensão por universidade: guia das instituições'
    hubdesc='Compare orientações de oito instituições privadas, consulte fontes oficiais e descubra quais documentos verificar antes da extensão curricular.'
    u=origin+'/'+hub+'/'
    items={'@type':'ItemList','@id':u+'#instituicoes','name':'Guias de extensão por instituição','itemListElement':[{'@type':'ListItem','position':i+1,'name':n,'url':origin+'/'+p+'/'} for i,(n,p,d) in enumerate(guide_links)]}
    register(hub,hubtitle,hubdesc,'<h2>Qual é a diferença entre as instituições?</h2><p>A extensão curricular tem uma base normativa nacional, mas o ambiente acadêmico, a distribuição das horas e a documentação variam. Compare as fontes e identifique o manual correspondente à sua matrícula.</p>'+listing+'<h2>Como escolher um tema?</h2><p>Parta de uma demanda concreta da comunidade e da área de formação. Um projeto não deve se limitar à produção de texto: planeje a interação, execute a ação autorizada, avalie os resultados e registre o que aconteceu. O roteiro institucional define a entrega.</p><p><a href="/projetos-de-extensao/">Guia de planejamento</a> · <a href="/como-fazer-relatorio-de-estagio/">Diferenças em relação ao estágio</a></p>',kind='CollectionPage',extra=[items])
    # Existing staff identities, with no assumption of individual authorship.
    teamfile=root/'professores/index.html'
    team=soup(teamfile)
    people=[]
    for card in team.select('.profile'):
        h=card.select_one('h2')
        if not h:continue
        name=h.get_text(' ',strip=True)
        role=card.select_one('.profile-role')
        if not role:continue
        job=role.get_text(' ',strip=True)
        slug='professores/'+re.sub(r'[^a-z0-9]+','-',unicodedata.normalize('NFKD',name).encode('ascii','ignore').decode().lower()).strip('-')
        url=origin+'/'+slug+'/'
        desc='Perfil de '+name+', área de atuação e orientação acadêmica apresentada pela equipe do Relatório Estágio Pronto.'
        paras=''.join('<p>'+escape(p.get_text(' ',strip=True))+'</p>' for p in card.select('p') if p is not role and '15 anos' not in p.get_text())
        person={'@type':'Person','@id':url+'#person','name':name,'jobTitle':job,'url':url}
        register(slug,name+' — equipe de orientação',desc,'<h2>Área profissional</h2><p>'+escape(job)+'</p>'+paras+'<h2>Escopo do atendimento</h2><p>O perfil descreve a área de apoio informada pela equipe. Não substitui a orientação institucional nem implica autoria dos artigos do portal. O escopo do acompanhamento é definido em proposta.</p><p><a href="/professores/">Conheça a equipe</a> · <a href="/contato/">Consultar atendimento</a></p>',kind='ProfilePage',extra=[person])
        add(team,'<p><a href="/'+slug+'/">Ver perfil de '+escape(name)+'</a></p>',card)
        people.append(person)
    g=graph(team)
    if people:
        g.extend(people)
        teamurl=origin+'/professores/'
        g.append({'@type':'ItemList','@id':teamurl+'#equipe','name':'Equipe de orientação','itemListElement':[{'@type':'ListItem','position':i+1,'item':{'@id':p['@id']}} for i,p in enumerate(people)]})
        setgraph(team,g);write(teamfile,team)
    # Add nonduplicated navigation and useful content on existing priority pages.
    priority={
    '':'Encontre o guia da sua instituição antes de planejar o estágio ou a extensão. Os critérios de entrega, documentação e carga horária dependem do curso.',
    'projetos-de-extensao':'As instituições adotam diferentes procedimentos para cadastrar e avaliar atividades extensionistas. Use o guia comparativo para identificar o portal e a documentação do seu curso.',
    'pedagogia':'Antes da observação ou regência, confira a matriz e o manual de estágio da sua instituição. A extensão curricular e o estágio supervisionado têm objetivos e registros distintos.',
    'como-fazer-relatorio-de-estagio':'O manual da sua graduação define a estrutura final do relatório. Compare as orientações institucionais e mantenha os registros de campo separados dos documentos de extensão.',
    'revisao-relatorio-de-estagio':'A revisão deve comparar o seu texto com o roteiro da disciplina e a devolutiva recebida. Não basta aplicar um modelo de outra faculdade.',
    'assessoria':'A orientação começa pela leitura do manual acadêmico da sua matrícula, com atenção a diferenças de estrutura, prazos e documentos.',
    'comprar-relatorio-de-estagio':'Antes de contratar orientação, identifique a instituição, o curso, a etapa e o roteiro de avaliação. O estudante permanece responsável pela execução e autoria.',
    'quanto-custa-assessoria':'A avaliação do orçamento considera a etapa do trabalho, o tipo de orientação e o roteiro institucional. Projetos de extensão têm orçamento individual.',
    'mapa-do-site':'Consulte o índice de guias de extensão por instituição.'}
    for slug,answer in priority.items():
        f=root/slug/'index.html'
        if not f.exists():continue
        s=soup(f)
        html='<section class="commercial-section"><h2>Orientações por universidade e faculdade</h2><p>'+escape(answer)+'</p><p><a href="/'+hub+'/">Guias de extensão por instituição: UNIASSELVI, Anhanguera, Unopar, Uninter, UniCesumar, Estácio, UNIP e Cruzeiro do Sul</a></p>'
        if slug in ('projetos-de-extensao','mapa-do-site'):html+=listing
        html+='</section>'
        add(s,html)
        if slug=='projetos-de-extensao':
            terms=[('Extensão curricularizada','Atividade de interação com a comunidade integrada à formação e à carga horária da graduação.'),('Diagnóstico comunitário','Levantamento inicial de necessidades realizado em diálogo com o público ou parceiro.'),('Indicador de processo','Medida do que foi executado, como número de encontros ou participantes.'),('Indicador de resultado','Medida de mudança observada em relação a um objetivo, com método e limitações explicitados.'),('Relato de experiência','Registro reflexivo da ação efetivamente desenvolvida, com contexto, procedimentos, resultados e aprendizagem.')]
            add(s,'<section class="commercial-section"><h2>Glossário de extensão universitária</h2><dl>'+''.join('<dt><strong>'+escape(t)+'</strong></dt><dd>'+escape(d)+'</dd>' for t,d in terms)+'</dl><h2>Como elaborar um projeto de extensão?</h2><p>Identifique uma demanda comunitária, consulte as regras do curso, defina objetivos e indicadores, planeje a ação, execute com autorização e registre os resultados reais.</p></section>')
            g=graph(s);g.append({'@type':'DefinedTermSet','@id':origin+'/projetos-de-extensao/#glossario','name':'Glossário de extensão universitária','hasDefinedTerm':[{'@type':'DefinedTerm','name':t,'description':d} for t,d in terms]});setgraph(s,g)
        if slug=='como-fazer-relatorio-de-estagio':
            steps=[('Consultar o manual','Identifique a estrutura, o prazo e os critérios de avaliação do seu curso.'),('Organizar os registros','Separe as datas, atividades reais e anotações autorizadas do campo.'),('Redigir a análise','Relacione os objetivos, as atividades desenvolvidas e o referencial teórico pertinente.'),('Revisar e entregar','Confira as referências, os anexos exigidos e a devolutiva do professor.')]
            add(s,'<section class="commercial-section"><h2>Passo a passo para fazer o relatório de estágio</h2><ol>'+''.join('<li><strong>'+escape(t)+'</strong>: '+escape(d)+'</li>' for t,d in steps)+'</ol></section>')
            g=graph(s);g.append({'@type':'HowTo','@id':origin+'/como-fazer-relatorio-de-estagio/#howto','name':'Passo a passo para fazer o relatório de estágio','step':[{'@type':'HowToStep','position':i+1,'name':t,'text':d} for i,(t,d) in enumerate(steps)]});setgraph(s,g)
        write(f,s)
    # Stable icon endpoint and conventional ICO alias using the existing PNG, no invented image.
    icon=(root/'assets/favicon.png').read_bytes()
    w,h=struct.unpack('>II',icon[16:24])
    assert icon[:8]==b'\x89PNG\r\n\x1a\n' and w==h and w>=48 and w<=256
    (root/'favicon.ico').write_bytes(struct.pack('<HHHBBBBHHII',0,1,1,w%256,h%256,0,0,1,32,len(icon),22)+icon)
    services={'':'Assessoria acadêmica de estágio','assessoria':'Orientação individual de relatório de estágio','comprar-relatorio-de-estagio':'Contratação de orientação para relatório de estágio','quanto-custa-assessoria':'Planos de orientação de estágio','revisao-relatorio-de-estagio':'Revisão de relatório de estágio de autoria do estudante','contato':'Consulta de atendimento acadêmico','como-funciona':'Acompanhamento acadêmico por etapas','projetos-de-extensao':'Orientação para projetos de extensão'}
    count={'pages':0,'images':0,'catalogs':0,'profiles':len(people),'guides':len(guide_links)+1,'ratings_removed':0}
    for f in sorted(root.rglob('*.html')):
        s=soup(f)
        canon=s.select_one('link[rel=canonical]')
        if not canon or not s.main:continue
        url=canon['href']
        slug=urlsplit(url).path.strip('/')
        for t in s.select('link[rel="icon"]'):t.decompose()
        tag=s.new_tag('link',rel='icon',href='/assets/favicon.png',type='image/png',sizes=str(w)+'x'+str(h));s.head.append(tag)
        for section in s.select('[aria-label="Avaliações do atendimento"]'):
            section.decompose();count['ratings_removed']+=1
        scripts=s.select('script[type="application/ld+json"]')
        if scripts:
            g=graph(s)
            # Consolidate the graphs so references can be checked in one document.
            for tag in scripts[1:]:
                other=json.loads(tag.string)
                if isinstance(other,dict) and '@graph' in other:g.extend(other['@graph']);tag.decompose()
            page=next((x for x in g if x.get('@id')==url+'#page'),None)
            org=next((x for x in g if x.get('@id')==orgid and x.get('@type')=='Organization'),None)
            if org:org['url']=origin+'/'
            article=next((x for x in g if x.get('@type') in ('Article','BlogPosting')),None)
            if article and org:
                article['author']={'@type':'Organization','@id':orgid,'name':org.get('name','Relatório Estágio Pronto'),'url':origin+'/sobre/'}
                if not s.select_one('.byline'):
                    add(s,'<p class="byline">Autoria editorial: <a href="/sobre/">Relatório Estágio Pronto</a></p>')
            # Only actual visible content images, not stock portrait claims.
            image=s.main.select_one('figure img[src]') or s.main.select_one('img[src]')
            if image and image.get('alt'):
                src=urljoin(url,image['src'])
                if src.startswith(origin+'/') and (root/urlsplit(src).path.lstrip('/')).is_file():
                    im={'@type':'ImageObject','@id':url+'#primaryimage','contentUrl':src,'url':src,'caption':image['alt']}
                    for dim in ('width','height'):
                        if str(image.get(dim,'')).isdigit():im[dim]=int(image[dim])
                    g.append(im);count['images']+=1
                    if page:page['primaryImageOfPage']={'@id':im['@id']}
                    if article:article['image']={'@id':im['@id']}
            service=next((x for x in g if x.get('@type')=='Service'),None)
            if service and slug in services:
                service['name']=services[slug];service['serviceType']=services[slug];service['url']=url
                if page:service['mainEntityOfPage']={'@id':page['@id']}
                visible=s.main.get_text(' ',strip=True)
                if slug!='projetos-de-extensao' and 'R$ 600' in visible and 'R$ 700' in visible:
                    cat={'@type':'OfferCatalog','@id':url+'#planos','name':'Planos de assessoria','itemListElement':[{'@type':'Offer','name':n,'url':origin+'/quanto-custa-assessoria/','priceSpecification':{'@type':'PriceSpecification','minPrice':v,'priceCurrency':'BRL'},'itemOffered':{'@type':'Service','name':n,'provider':{'@id':orgid}}} for n,v in [('Assessoria',600),('Assessoria completa',700)]]}
                    service['hasOfferCatalog']=cat;count['catalogs']+=1
            setgraph(s,g)
        write(f,s)
        count['pages']+=1
    tree.write(sitemap,encoding='utf-8',xml_declaration=True)
    searchfile.write_text(json.dumps(search,ensure_ascii=False),encoding='utf-8')
    assert len(urls)==80+len(guide_links)+1+len(people)
    assert len(people)==5
    print('INSTITUTIONAL_SEO '+json.dumps(count,ensure_ascii=False)+' sitemap='+str(len(urls)))

institutional_seo(OUT)

# Distinct editorial questions and applied methodology; no changes to commercial workflow.
def extension_depth(root):
    from bs4 import BeautifulSoup as Soup
    from html import escape
    import json
    from finalize import art
    root=Path(root)
    qa={
    'projeto-de-extensao-uniasselvi':[
    ('Como incluir uma atividade de extensão no AVA da UNIASSELVI?','A orientação pública da ouvidoria aponta o menu Extensão e a opção Incluir nova atividade. Consulte os projetos habilitados para seu curso, leia as etapas e confirme o período de execução antes de aderir. A disponibilidade é individual e pode variar entre matrículas.'),
    ('Quantas fotos são necessárias no projeto de extensão da UNIASSELVI?','Não há um número universal que se aplique a todos os projetos. Confira as exigências do roteiro específico, a autorização de imagem e os registros de cada etapa. Se o documento não informar quantidade mínima, consulte a tutoria; não invente fotografias ou assinaturas.'),
    ('O questionário socioeconômico vale para qualquer projeto?','Não necessariamente. Se o roteiro da atividade solicitar questionário, utilize o formulário indicado e explique sua finalidade aos participantes. Um instrumento de outro projeto não substitui o previsto para a atividade. Se o endereço do formulário estiver indisponível, comunique o problema à instituição.'),
    ('Como conferir se as horas foram contabilizadas?','Compare a atividade cadastrada com o cronograma, o envio dos anexos e o status de validação no ambiente acadêmico. A entrega do relatório não equivale automaticamente à homologação das horas.')],
    'projeto-de-extensao-anhanguera':[
    ('Qual a diferença entre Projeto de Extensão I e II?','São componentes identificados separadamente na matriz pública de alguns cursos. A distinção de objetivos, carga horária e avaliação depende da matriz vigente e do roteiro de cada componente.'),
    ('Como organizar o relatório final da extensão na Anhanguera?','Confira se a disciplina fornece um documento próprio. Registre a comunidade participante, a intervenção, o vínculo com as competências do curso e os resultados observados. Se houver campo de reflexão, descreva o que aprendeu com a experiência.'),
    ('Um projeto de extensão substitui o estágio de Pedagogia?','Não automaticamente. A matriz pública de Pedagogia identifica estágios e projetos extensionistas separadamente. Cada componente tem objetivos e avaliação próprios.')],
    'projeto-de-extensao-unopar':[
    ('Posso fazer o projeto de extensão de ADS em uma associação?','É uma possibilidade se o tema, local e público forem adequados ao roteiro e aceitos pela instituição. Obtenha anuência do responsável e delimite uma ação compatível com as competências de tecnologia.'),
    ('O que diferenciar no planejamento e no relato final?','O planejamento apresenta a necessidade, os objetivos e as atividades previstas. O relato final descreve o que aconteceu, quais ajustes foram feitos e como a aprendizagem foi avaliada. Não converta metas em resultados sem registros.')],
    'projeto-de-extensao-uninter':[
    ('Atividade extensionista e curso de extensão são a mesma coisa?','Não necessariamente. A atividade curricular depende do reconhecimento pelo curso e da relação com as competências acadêmicas e a comunidade. A oferta de curso de extensão não assegura seu aproveitamento na matriz.'),
    ('Como organizar uma ação de extensão em gestão?','Converse com o público, defina um problema local, planeje uma intervenção educativa e obtenha a orientação acadêmica aplicável. Registre a participação e a aprendizagem observada.')],
    'projeto-de-extensao-unicesumar':[
    ('Como saber se uma atividade de extensão será aceita pela UniCesumar?','Verifique a matriz, as regras do curso e a documentação exigida no ambiente acadêmico. As atividades complementares, os cursos de extensão e a extensão curricularizada podem obedecer a critérios diferentes.'),
    ('Quais documentos devo preparar?','A lista exata depende da modalidade e do roteiro: confira inscrição, autorização, registro de execução e relatório quando solicitados. Consulte os documentos institucionais antes de iniciar.')],
    'projeto-de-extensao-estacio':[
    ('Como localizar o programa de extensão da Estácio?','Consulte a página da instituição vinculada à matrícula e a orientação do componente curricular. A UNESA mantém seu programa institucional; outras instituições do grupo podem usar procedimentos próprios.'),
    ('Como avaliar uma ação comunitária?','Defina indicadores antes da execução, como alcance e compreensão de um conteúdo. Use registros autorizados, devolutivas ou exercícios adequados, diferenciando participação de mudança efetivamente observada.')],
    'projeto-de-extensao-unip':[
    ('O que significa avaliação suficiente na extensão da UNIP?','O regimento consultado utiliza conceitos de avaliação para atividades de extensão. Confira a regulamentação aplicável à sua turma para saber quais critérios definem o resultado e como a carga horária é validada.'),
    ('Horas complementares podem substituir extensão curricular?','Não presuma equivalência. A matriz e as regras da instituição definem como cada categoria é registrada e quais atividades são reconhecidas.')],
    'projeto-de-extensao-cruzeiro-do-sul':[
    ('Onde consultar como enviar o projeto de extensão?','A central de dúvidas da Universidade Cruzeiro do Sul oferece orientações institucionais. Consulte também o roteiro da disciplina e a plataforma da instituição específica de sua matrícula.'),
    ('Como corrigir o relatório antes da entrega?','Compare o texto com os critérios do componente. Confira objetivos, público, etapas, evidências, limites e reflexão individual. Se faltar informação de campo, recupere os registros reais em vez de criar dados.')],
    'assessoria':[
    ('Como a orientação considera a faculdade do estudante?','A análise inicial compara a versão do manual, a matriz, a disciplina e a devolutiva disponível. O roteiro de Pedagogia pode exigir reflexão sobre regência; um curso tecnológico pode solicitar descrição de processos e resultados. A proposta delimita o apoio ao texto próprio.'),
    ('Qual material levar para a primeira orientação?','Leve o manual vigente, o prazo de entrega, seu rascunho ou diário de campo e os comentários recebidos. Retire dados pessoais de terceiros. O atendimento pode esclarecer lacunas e organizar etapas sem substituir a execução do estágio.')],
    'comprar-relatorio-de-estagio':[
    ('É possível contratar ajuda sem comprar um trabalho de terceiros?','Sim. A orientação acadêmica pode ajudar a interpretar critérios, organizar registros reais, planejar a redação e revisar o texto de autoria do estudante. A contratação deve especificar o escopo, prazo, preço e condições de revisão.'),
    ('O atendimento pode organizar um projeto de extensão?','O acompanhamento pode orientar o planejamento, a metodologia e a revisão do relato próprio. A realização da ação comunitária, os registros e as autorizações continuam sob responsabilidade do estudante e dos participantes.')],
    'quanto-custa-assessoria':[
    ('Por que o preço de um projeto de extensão é individual?','O orçamento depende do apoio solicitado: esclarecimento do roteiro, planejamento de uma ação, leitura crítica ou revisão do relato. O valor de assessoria de estágio não é automaticamente o preço de um projeto de extensão.'),
    ('O orçamento muda conforme a faculdade?','O nome da instituição, isoladamente, não determina o preço. São analisados o escopo, o prazo, o material disponível e os critérios do curso. O preço total deve ser informado antes do aceite.')],
    'revisao-relatorio-de-estagio':[
    ('Como conferir se o relatório atende ao manual da faculdade?','Monte uma lista de requisitos com a seção correspondente do seu texto. Verifique a estrutura solicitada, as atividades reais, a consistência das referências e os anexos autorizados. Compare cada comentário do professor com uma alteração realizada.'),
    ('Qual é a diferença entre revisão formal e revisão de conteúdo?','A revisão formal verifica apresentação, linguagem e referências. A revisão de conteúdo trabalha coerência entre objetivos, descrição, análise e conclusão, sem inserir experiências ou resultados não realizados.')],
    'pedagogia':[
    ('Como diferenciar observação, participação e regência no relatório?','Na observação, o estudante registra e analisa a prática acompanhada. Na participação, descreve o apoio autorizado à rotina da turma. Na regência, documenta o planejamento, a intervenção conduzida e a reflexão sobre a aprendizagem, segundo o manual de estágio.'),
    ('Projeto de extensão em Pedagogia é igual ao estágio?','Não. A extensão curricular envolve interação com a comunidade, enquanto o estágio tem atividades supervisionadas e critérios próprios de formação prática. Consulte a matriz e os roteiros de cada componente.')],
    'como-fazer-relatorio-de-estagio':[
    ('Qual é a ordem das partes do relatório de estágio?','A estrutura costuma incluir identificação, introdução, caracterização do campo, atividades, análise, conclusão, referências e anexos quando exigidos. A sequência definitiva deve seguir o manual do curso.'),
    ('O que escrever quando não tenho todos os dados do campo?','Identifique a informação faltante e consulte os registros autorizados ou o supervisor. Não invente atividades, datas, horas ou resultados. Se um dado não puder ser recuperado, explique a limitação de forma compatível com o roteiro.')]}
    def update(f,questions):
        s=Soup(f.read_text(encoding='utf-8'),'html.parser')
        scripts=s.select('script[type="application/ld+json"]')
        data=json.loads(scripts[0].string)
        g=data['@graph']
        url=s.select_one('link[rel=canonical]')['href']
        slug=f.parent.name
        # Avoid duplicate questions when previous editorial sections already contain them.
        seen={x.get_text(' ',strip=True).casefold() for x in s.select('h2,h3,summary')}
        qs=[(q,a) for q,a in questions if q.casefold() not in seen]
        section='<section class="commercial-section"><h2>Dúvidas específicas sobre o tema</h2>'+''.join('<h3>'+escape(q)+'</h3><p>'+escape(a)+'</p>' for q,a in qs)+'</section>'
        if qs:
            s.main.append(Soup(section,'html.parser'))
            faq=next((x for x in g if x.get('@type')=='FAQPage'),None)
            new=[{'@type':'Question','name':q,'acceptedAnswer':{'@type':'Answer','text':a}} for q,a in qs]
            if faq:
                existing={x.get('name','').casefold() for x in faq.get('mainEntity',[])}
                faq.setdefault('mainEntity',[]).extend(x for x in new if x['name'].casefold() not in existing)
            else:g.append({'@type':'FAQPage','@id':url+'#faq','mainEntity':new})
        if slug.startswith('projeto-de-extensao-'):
            filename=slug+'.svg'
            title=s.h1.get_text(' ',strip=True)
            (root/'assets'/filename).write_text(art(slug,title,'Documentação'),encoding='utf-8')
            alt='Ilustração editorial de planejamento e documentação: '+title
            s.h1.insert_after(Soup('<figure><img src="/assets/'+filename+'" width="640" height="360" loading="lazy" decoding="async" alt="'+escape(alt,quote=True)+'"></figure>','html.parser'))
            img={'@type':'ImageObject','@id':url+'#primaryimage','contentUrl':BASE+'/assets/'+filename,'url':BASE+'/assets/'+filename,'width':640,'height':360,'caption':alt}
            g.append(img)
            for n in g:
                if n.get('@type')=='Article':n['image']={'@id':img['@id']}
                if n.get('@id')==url+'#page':n['primaryImageOfPage']={'@id':img['@id']}
        scripts[0].string=json.dumps(data,ensure_ascii=False).replace('</','<\\/')
        f.write_text(str(s),encoding='utf-8')
        return len(qs)
    total=0
    for slug,questions in qa.items():
        total+=update(root/slug/'index.html',questions)
    f=root/'projetos-de-extensao/index.html'
    s=Soup(f.read_text(encoding='utf-8'),'html.parser')
    s.main.append(Soup('''<section class="commercial-section"><h2>Metodologia para planejar e avaliar um projeto de extensão</h2><p>O planejamento deve relacionar uma demanda comunitária a um objetivo verificável. Antes de escolher a atividade, converse com o responsável pelo local e confirme se o público considera a intervenção necessária. Registre o diagnóstico com linguagem clara, sem expor pessoas ou dados sensíveis.</p><h3>Matriz de planejamento da intervenção</h3><table><thead><tr><th scope="col">Etapa</th><th scope="col">O que definir</th><th scope="col">Como verificar</th></tr></thead><tbody><tr><td>Diagnóstico</td><td>Problema, público e contexto</td><td>Conversa autorizada ou registros existentes</td></tr><tr><td>Objetivo</td><td>Aprendizagem ou mudança esperada</td><td>Indicador e critério de avaliação</td></tr><tr><td>Execução</td><td>Cronograma, materiais e responsáveis</td><td>Registro datado das atividades reais</td></tr><tr><td>Avaliação</td><td>Alcance, compreensão e limitações</td><td>Instrumento adequado e dados agregados</td></tr><tr><td>Devolutiva</td><td>Resultados e materiais para a comunidade</td><td>Registro da entrega e reflexão do estudante</td></tr></tbody></table><h3>Exemplo de objetivo e indicador</h3><p>Em uma oficina de inclusão digital, um objetivo possível é ensinar participantes a reconhecer mensagens suspeitas. Um indicador pode ser a proporção de respostas corretas em um exercício voluntário e anônimo antes e depois da oficina. A comparação só deve ser apresentada quando os dados tiverem sido efetivamente coletados; a presença dos participantes não prova aprendizagem. Caso a avaliação não tenha sido realizada, descreva essa limitação.</p><h3>Como elaborar o relato final de extensão?</h3><p>Organize o texto em contexto, objetivos, procedimentos, descrição da intervenção, resultados e reflexão sobre a formação. Indique as diferenças entre o planejamento e a execução. Os registros de campo, imagens e questionários devem corresponder ao que ocorreu e respeitar as autorizações. As exigências de entrega e avaliação são as do roteiro institucional da atividade.</p><p><a href="/projetos-de-extensao-por-universidade/">Consulte os guias por instituição</a> para identificar a fonte oficial e o procedimento do seu curso.</p></section>''','html.parser'))
    f.write_text(str(s),encoding='utf-8')
    print('EXTENSION_DEPTH questions='+str(total)+' unique_guide_images=8')

extension_depth(OUT)



# Final semantic validation, image discovery and institution-specific editorial depth.
def final_search_release(root):
    from bs4 import BeautifulSoup as Soup
    from pathlib import Path
    from urllib.parse import urljoin, urlsplit, urldefrag
    from urllib.robotparser import RobotFileParser
    import json, re, struct, zlib, collections, xml.etree.ElementTree as ET
    root=Path(root)
    origin=BASE
    ns='http://www.sitemaps.org/schemas/sitemap/0.9'
    ins='http://www.google.com/schemas/sitemap-image/1.1'
    ET.register_namespace('',ns)
    ET.register_namespace('image',ins)
    urls=[x.text for x in ET.parse(root/'sitemap.xml').findall(f'{{{ns}}}url/{{{ns}}}loc')]
    def local(u):
        p=urlsplit(u).path
        f=root/p.lstrip('/')
        return f/'index.html' if p.endswith('/') else f
    def normalize(s):
        return ' '.join(str(s).split())
    def load(f):
        return Soup(f.read_text(encoding='utf-8'),'html.parser')
    def save(f,s):
        f.write_text(str(s),encoding='utf-8')
    def graphs(s):
        return [json.loads(t.string or t.get_text()) for t in s.select('script[type="application/ld+json"]')]
    def graph(s):
        return graphs(s)[0]['@graph']
    def setgraph(s,g):
        s.select_one('script[type="application/ld+json"]').string=json.dumps({'@context':'https://schema.org','@graph':g},ensure_ascii=False).replace('</','<\\/')
    def meta(s,key,value,attr='name'):
        t=s.head.find('meta',attrs={attr:key})
        if t is None:
            t=s.new_tag('meta',attrs={attr:key});s.head.append(t)
        t['content']=value
    # Additional independently authored guidance based on the current institutional portal.
    additions={
        'projeto-de-extensao-uniasselvi':'''<section class="commercial-section"><h2>Como acompanhar a extensão obrigatória no AVA da UNIASSELVI?</h2><p>Segundo o portal institucional, estudantes que ingressaram a partir de 2023 devem cumprir a extensão presencial durante a graduação, inclusive na modalidade a distância. No AVA, a área de extensão permite acompanhar a carga exigida e o progresso registrado. Confira também a situação do componente na área do seu curso.</p><h3>Antes de iniciar a atividade</h3><p>Verifique se você está inscrito no projeto correto, se o prazo permite executar a atividade e se o público externo tem relação com o objetivo. O portal informa que a declaração de vínculo institucional pode ser emitida na atividade após a adesão. Use esse documento quando precisar se apresentar à organização parceira.</p><h3>Como calcular as horas que ainda faltam?</h3><p>Subtraia as horas homologadas do total curricular exigido no AVA. Em um exemplo exclusivamente ilustrativo, uma graduação de 3.200 horas com exigência de 320 horas de extensão e 180 horas já validadas terá 140 horas pendentes. A carga efetiva é a registrada pela instituição; atividades em análise não devem ser contabilizadas como aprovadas.</p><h3>Programas, projetos, oficinas, eventos e serviços</h3><p>As modalidades têm finalidades diferentes. Um programa reúne ações relacionadas; um projeto tem objetivos e duração delimitados; oficinas priorizam aprendizagem; eventos promovem intercâmbio; serviços atendem demandas específicas. Em todas elas, confira o papel do estudante e a interação com a comunidade. A participação passiva em uma palestra não deve ser automaticamente tratada como extensão curricular.</p><h3>Checklist de conferência antes do envio</h3><ol><li>Compare os arquivos com o roteiro da atividade cadastrada.</li><li>Confirme o vínculo entre o objetivo, a ação executada e o público.</li><li>Verifique as autorizações e retire identificadores pessoais desnecessários.</li><li>Envie os registros no campo exigido e acompanhe a avaliação.</li></ol><p>Fonte: <a href="https://portal.uniasselvi.com.br/portal-da-extensao">Portal da Extensão da UNIASSELVI</a>. A orientação do AVA prevalece sobre este guia independente.</p></section>''',
        'projetos-de-extensao':'''<section class="commercial-section"><h2>Qual é a diferença entre estágio, extensão e atividades complementares?</h2><p>O estágio é uma experiência formativa supervisionada em ambiente de trabalho; a extensão curricular aproxima a formação de demandas externas por meio de interação com a comunidade; atividades complementares seguem os critérios de aproveitamento previstos no curso. A eventual equivalência depende de previsão acadêmica aplicável, não da semelhança entre os nomes dos componentes.</p><table><thead><tr><th scope="col">Componente</th><th scope="col">Finalidade</th><th scope="col">Registro a conferir</th></tr></thead><tbody><tr><td>Estágio</td><td>Aprendizagem profissional supervisionada</td><td>Termo, plano de atividades e avaliação previstos no manual</td></tr><tr><td>Extensão</td><td>Interação com a comunidade e formação acadêmica</td><td>Projeto, execução, avaliação e registros exigidos pela instituição</td></tr><tr><td>Atividades complementares</td><td>Ampliação de experiências formativas</td><td>Critérios de aproveitamento e comprovantes aceitos</td></tr></tbody></table><p>Consulte a <a href="https://www.planalto.gov.br/ccivil_03/_ato2007-2010/2008/lei/l11788.htm">Lei do Estágio</a> e o <a href="https://www.gov.br/inep/pt-br/acesso-a-informacao/perguntas-frequentes/censo-da-educacao-superior/modulo-curso/39-nossa-ies-procedeu-com">esclarecimento do Inep sobre a extensão curricular</a>.</p><h3>Exemplo de estrutura para um projeto de extensão</h3><p>Na etapa de identificação, registre o curso, a disciplina e a organização parceira. No diagnóstico, descreva a necessidade a partir de uma conversa autorizada. Nos objetivos, delimite o resultado que a intervenção procura alcançar. Na metodologia, explique o procedimento, o público, os materiais e a avaliação. Nos resultados, informe apenas os registros obtidos. Na reflexão, relacione a experiência aos conhecimentos da graduação e apresente os limites da atividade.</p></section>''',
        'pedagogia':'''<section class="commercial-section"><h2>Como relacionar o relatório de Pedagogia ao planejamento didático?</h2><p>O relato de observação pode organizar episódios reais por objetivos, estratégias de ensino, participação dos alunos e condições do ambiente. Para analisar uma regência, compare o plano aprovado, as atividades conduzidas e os resultados observáveis. Não conclua que uma estratégia melhorou a aprendizagem sem registros adequados.</p><h3>Exemplo de análise pedagógica</h3><p>Em uma aula de leitura compartilhada, o estudante pode registrar os tipos de perguntas da professora, a participação da turma e as intervenções de mediação. Na análise, discuta a adequação das estratégias ao objetivo didático e identifique limitações da observação. Preserve a identidade das crianças e siga as orientações da escola e da instituição.</p><p>Para verificar exigências de extensão no curso, consulte o <a href="/projetos-de-extensao-por-universidade/">guia por instituição</a>; o roteiro de estágio deve ser conferido separadamente.</p></section>''',
        'quanto-custa-assessoria':'''<section class="commercial-section"><h2>Como comparar propostas de orientação acadêmica?</h2><p>Compare entregas, número de etapas, prazo, forma de comunicação e condições de revisão, em vez de comparar apenas o preço inicial. Uma orientação pontual pode trabalhar a estrutura do texto e dúvidas específicas; o acompanhamento por etapas pode incluir planejamento e leitura crítica conforme a proposta. Não se trata de comprar autoria, documentos ou horas de estágio.</p><p>Projetos de extensão possuem necessidades distintas: leitura do roteiro, desenho da intervenção, organização dos registros reais e revisão da reflexão. O orçamento deve identificar quais etapas serão apoiadas e informar o preço total antes do aceite. Consulte também o <a href="/termos/">termo de contratação</a>.</p></section>'''
    }
    for slug,html in additions.items():
        f=root/slug/'index.html'
        s=load(f);s.main.append(Soup(html,'html.parser'));save(f,s)
    # Explicit, stable favicon URL and verified icon binary; do not invent a crawler allow override.
    png=(root/'assets/favicon.png').read_bytes()
    assert png[:8]==b'\x89PNG\r\n\x1a\n'
    width,height=struct.unpack('>II',png[16:24])
    assert width==height and width>=48
    offset=8;chunks=[]
    while offset+12<=len(png):
        n=struct.unpack('>I',png[offset:offset+4])[0]
        end=offset+12+n
        assert end<=len(png)
        t=png[offset+4:offset+8]
        assert zlib.crc32(png[offset+4:offset+8+n])&0xffffffff==struct.unpack('>I',png[offset+8+n:end])[0]
        chunks.append(t);offset=end
        if t==b'IEND':break
    assert b'IHDR' in chunks and b'IDAT' in chunks and b'IEND' in chunks and offset==len(png)
    ico=(root/'favicon.ico').read_bytes()
    assert ico[:6]==b'\0\0\1\0\1\0' and ico[22:]==png
    robots=root/'robots.txt'
    old=robots.read_text(encoding='utf-8')
    if origin+'/sitemap-imagens.xml' not in old:
        robots.write_text(old.rstrip()+'\nSitemap: '+origin+'/sitemap-imagens.xml\n',encoding='utf-8')
    rp=RobotFileParser();rp.parse(robots.read_text().splitlines())
    assert all(rp.can_fetch(agent,origin+path) for agent,path in [('Googlebot','/'),('Googlebot-Image','/assets/favicon.png'),('Googlebot-Image','/favicon.ico')])
    image_root=ET.Element(f'{{{ns}}}urlset')
    counters=collections.Counter()
    warnings=[]
    errors=[]
    allids=set()
    refs=[]
    for url in urls:
        f=local(url);s=load(f)
        assert len(s.select('link[rel=canonical]'))==1 and s.select_one('link[rel=canonical]')['href']==url,url
        icons=s.select('link[rel="icon"]')
        assert len(icons)==1 and icons[0]['href']=='/assets/favicon.png',url
        # Expand the page's primary image to a real visible asset and update matching social metadata for the new guides.
        g=graph(s)
        primary=next((n for n in g if n.get('@id')==url+'#primaryimage'),None)
        if primary and '/projeto-de-extensao-' in url:
            src=primary.get('contentUrl',primary.get('url'))
            if src and local(src).is_file():
                meta(s,'og:image',src,'property');meta(s,'twitter:image',src)
                meta(s,'og:image:alt',primary.get('caption',s.h1.get_text(' ',strip=True)),'property')
                meta(s,'twitter:image:alt',primary.get('caption',s.h1.get_text(' ',strip=True)))
        for n in g:
            if n.get('@type')=='Article' and not n.get('image'):
                if primary:n['image']={'@id':primary['@id']}
                else:warnings.append([url,'Article sem imagem editorial visível'])
        # Visible content only; omit decorative/navigation icons from image sitemap.
        images=set()
        for img in s.main.select('img[src]'):
            src=urljoin(url,img['src'])
            if not src.startswith(origin+'/') or not img.get('alt','').strip():continue
            if not local(src).is_file():errors.append([url,'imagem ausente',src]);continue
            if re.search(r'/(?:favicon|apple-touch-icon|professor-\d+|logo-brand|icon-brand)\.',src):continue
            images.add(src)
        if images:
            entry=ET.SubElement(image_root,f'{{{ns}}}url')
            ET.SubElement(entry,f'{{{ns}}}loc').text=url
            for src in sorted(images):
                ET.SubElement(ET.SubElement(entry,f'{{{ins}}}image'),f'{{{ins}}}loc').text=src
            counters['image_pages']+=1;counters['image_links']+=len(images)
        setgraph(s,g);save(f,s)
        # Parse every JSON-LD script in the final HTML, not just the first.
        docs=graphs(s);counters['jsonld_scripts']+=len(docs)
        visible=normalize(s.main.get_text(' ',strip=True))
        def walk(v):
            if isinstance(v,dict):
                typ=v.get('@type')
                if typ:
                    for t in typ if isinstance(typ,list) else [typ]:counters[t]+=1
                if v.get('@id'):
                    if len(v)>1:allids.add(v['@id'])
                    else:refs.append((url,v['@id']))
                if typ=='Question':
                    answer=v.get('acceptedAnswer',{}).get('text','')
                    if normalize(v.get('name','')) not in visible or (answer and normalize(answer) not in visible):
                        warnings.append([url,'FAQ verificar correspondência textual',v.get('name','')])
                if typ in ('Article','BlogPosting','NewsArticle'):
                    if not all(v.get(k) for k in ('headline','author','publisher','mainEntityOfPage')):
                        errors.append([url,'Article incompleto'])
                    if not v.get('datePublished'):counters['article_date_not_documented']+=1
                if typ=='ProfilePage' and not v.get('mainEntity'):errors.append([url,'ProfilePage sem mainEntity'])
                if typ=='HowTo' and not v.get('step'):errors.append([url,'HowTo sem etapas'])
                if typ=='ImageObject':
                    src=v.get('contentUrl') or v.get('url')
                    if isinstance(src,str) and src.startswith(origin+'/') and not local(src).is_file():errors.append([url,'ImageObject ausente',src])
                for val in v.values():walk(val)
            elif isinstance(v,list):
                for item in v:walk(item)
        for doc in docs:walk(doc)
        counters['indexable_pages']+=1
    for url,ref in refs:
        if ref.startswith(origin+'/') and ref not in allids:
            if '#' in ref:warnings.append([url,'referência JSON-LD sem nó declarado',ref])
            elif not local(ref).is_file():errors.append([url,'referência local ausente',ref])
    ET.ElementTree(image_root).write(root/'sitemap-imagens.xml',encoding='utf-8',xml_declaration=True)
    report={'counts':dict(counters),'favicon':{'size':[width,height],'png_crc':'ok','ico_payload':'ok','robots_googlebot':'allowed in generated file'},'warnings':warnings,'errors':errors}
    (root.parent/'seo-final-audit.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
    print('FINAL_SEARCH_AUDIT '+json.dumps({'counts':dict(counters),'favicon':report['favicon'],'warnings_count':len(warnings),'warnings_sample':warnings[:12],'errors':errors},ensure_ascii=False))
    assert not errors,errors


# Course-specific extension guides, based on authentic field activity and official sources.
def course_extension_release(root):
    from bs4 import BeautifulSoup as Soup
    from html import escape
    from finalize import art
    import json, xml.etree.ElementTree as ET
    root=Path(root)
    origin=BASE
    ns='http://www.sitemaps.org/schemas/sitemap/0.9'
    ET.register_namespace('',ns)
    sitemap=root/'sitemap.xml';tree=ET.parse(sitemap);sr=tree.getroot()
    searchfile=root/'assets/search.json';search=json.loads(searchfile.read_text())
    template=(root/'projeto-de-extensao-uniasselvi/index.html').read_text()
    date='2026-12-09'
    courses=[
    ('pedagogia','Pedagogia','pedagogia',
    'Oficinas de leitura, mediação pedagógica e inclusão educacional',
    'Um projeto de extensão em Pedagogia pode organizar uma intervenção educativa com uma escola, biblioteca, associação ou outro parceiro. A atividade parte de uma necessidade discutida com a comunidade e relaciona objetivos de aprendizagem, estratégias didáticas, materiais e avaliação.',
    'Uma biblioteca comunitária relata dificuldade de envolver crianças em atividades de leitura. Antes de propor uma oficina, converse com a equipe sobre faixa etária, acessibilidade, livros disponíveis e autorização dos responsáveis. O diagnóstico não deve rotular crianças nem divulgar informações escolares individuais.',
    [('Mapear a demanda','Identifique com o parceiro as necessidades de leitura e as condições de participação, sem aplicar diagnóstico clínico ou teste de proficiência não autorizado.'),('Planejar a mediação','Escolha textos adequados ao público e organize leitura compartilhada, perguntas de compreensão e uma atividade de expressão. Combine duração, materiais e acompanhamento com a equipe local.'),('Executar a oficina','Realize a atividade autorizada, adapte a linguagem conforme a participação e registre os ajustes. A presença de crianças exige cuidados especiais com imagem e privacidade.'),('Avaliar a experiência','Use registros agregados de participação e respostas voluntárias a perguntas de compreensão. Não generalize a aprendizagem escolar com base em um único encontro.')],
    [('Leitura compartilhada','Biblioteca ou escola parceira','Participação nas atividades de interpretação'),('Inclusão educacional','Associação ou centro comunitário','Adequação e uso dos materiais acessíveis'),('Educação ambiental','Comunidade escolar','Compreensão dos conceitos discutidos')],
    'Exemplo hipotético: uma oficina pode trabalhar a identificação de personagens e a sequência narrativa por meio de perguntas abertas. O relatório descreve as respostas observadas, as adaptações e os limites, sem atribuir notas às crianças.',
    'Use o plano de atividades, o registro de materiais e a reflexão sobre a mediação. O relatório de extensão não substitui o relatório de regência do estágio.',
    [('O projeto de extensão substitui a regência?','Não automaticamente. A matriz curricular distingue as atividades; consulte o roteiro de extensão e o manual de estágio.'),('Preciso fotografar as crianças?','Somente quando o roteiro exigir e houver autorização adequada. Prefira registros de materiais ou do ambiente sem identificação, quando aceitos pela instituição.'),('Como avaliar uma oficina de leitura?','Defina previamente uma atividade de compreensão e descreva os resultados observados de modo agregado. Não confunda satisfação com aprendizagem.')],
    [('Programa Cantinho da Leitura — FNDE','https://www.gov.br/fnde/pt-br/acesso-a-informacao/acoes-e-programas/programas/pdde/programa-cantinho-da-leitura/'),('Lei nº 15.247/2025 — Compromisso Nacional Criança Alfabetizada','https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2025/lei/l15247.htm')]),
    ('administracao','Administração','administracao',
    'Educação financeira, processos organizacionais e desenvolvimento local',
    'A extensão em Administração pode apoiar a aprendizagem de práticas de gestão em organizações comunitárias, associações e pequenos empreendimentos. A ação deve responder a uma demanda compartilhada, sem substituir serviços profissionais contratados nem prometer ganhos financeiros.',
    'Uma associação deseja melhorar o controle de materiais usados em oficinas. Discuta com a equipe como são registrados recebimentos, saídas e perdas. Utilize exemplos fictícios na formação e só examine informações reais com autorização.',
    [('Identificar o problema','Mapeie o fluxo atual e as dificuldades relatadas pelos responsáveis, distinguindo falta de registro de falta de recursos.'),('Construir uma proposta','Prepare uma planilha simples ou roteiro de controle, com campos de entrada, saída, saldo e responsável. Defina um objetivo que possa ser observado.'),('Aplicar a oficina','Demonstre o procedimento com dados fictícios e permita que a equipe pratique os registros. Ajuste o material à familiaridade dos participantes com ferramentas digitais.'),('Avaliar e devolver','Compare exercícios realizados, registre dúvidas recorrentes e entregue o material acordado. Não afirme redução de custos se ela não foi medida.')],
    [('Orçamento familiar','Grupo comunitário','Capacidade de classificar receitas e despesas em exemplo fictício'),('Controle de estoque','Associação local','Preenchimento correto de registros de entrada e saída'),('Organização de processos','Entidade sem fins lucrativos','Identificação de etapas e responsabilidades')],
    'Exemplo hipotético: os participantes registram a entrada de 30 itens e a saída de 12 em uma planilha didática. O saldo esperado é 18. O exercício verifica compreensão operacional, não o desempenho econômico real da entidade.',
    'Descreva o processo escolhido, o material entregue, os exercícios e as limitações. Não divulgue receitas, despesas ou informações comerciais sem autorização.',
    [('Posso realizar extensão em uma empresa?','Verifique se a ação tem interação com a comunidade e atende aos critérios curriculares. A simples execução de tarefas internas de uma empresa não garante o reconhecimento como extensão.'),('Como medir o resultado de uma oficina financeira?','Use exercícios de classificação e planejamento com valores fictícios, compare respostas se houve coleta adequada e registre dúvidas. Não prometa redução do endividamento.'),('É necessário usar dados financeiros reais?','Não. Dados fictícios são suficientes para exercícios educativos, desde que estejam identificados como exemplos.')],
    [('Biblioteca de cidadania financeira — Banco Central','https://www.bcb.gov.br/cidadaniafinanceira/cidadania_biblioteca'),('Educação financeira — Banco Central','https://www.bcb.gov.br/meubc/faqs/s/educacao-financeira-sub')]),
    ('enfermagem','Enfermagem','enfermagem',
    'Educação em saúde, prevenção e promoção do cuidado',
    'Um projeto de extensão em Enfermagem pode desenvolver ações educativas de promoção da saúde com a comunidade, sob orientação acadêmica e profissional pertinente. O estudante deve respeitar os limites de sua formação, as autorizações e os protocolos aplicáveis.',
    'Uma organização comunitária solicita uma atividade educativa sobre higiene das mãos. Converse com os responsáveis sobre público, acesso a água e materiais, dúvidas comuns e adequação da linguagem. A proposta educativa não deve ser convertida em consulta, diagnóstico ou prescrição.',
    [('Definir o público e a necessidade','Identifique as dúvidas relatadas e consulte o docente ou profissional supervisor. Delimite a atividade e exclua procedimentos clínicos não autorizados.'),('Selecionar materiais confiáveis','Utilize orientações oficiais adequadas ao contexto comunitário. Prepare cartazes ou demonstrações acessíveis e revise o material com a supervisão.'),('Realizar a atividade','Conduza uma conversa educativa e demonstração autorizada. Não colete informações clínicas, prontuários ou imagens identificáveis de pacientes.'),('Avaliar o entendimento','Utilize perguntas voluntárias sobre os conceitos discutidos e registros agregados. Descreva as limitações e não atribua redução de infecções a uma oficina sem evidência.')],
    [('Higiene das mãos','Centro comunitário','Reconhecimento das situações discutidas'),('Acesso a informações do SUS','Associação de moradores','Compreensão dos canais de orientação apresentados'),('Promoção da saúde','Grupo comunitário','Participação e compreensão dos materiais educativos')],
    'Exemplo hipotético: uma oficina trabalha situações do cotidiano em que a higiene das mãos é importante e promove demonstração orientada. A avaliação pode registrar a compreensão das situações apresentadas, sem coletar dados de saúde individuais.',
    'Relate os objetivos educativos, materiais oficiais utilizados, procedimentos autorizados e aprendizagem. A atividade não equivale a atendimento clínico nem às horas de prática supervisionada do estágio.',
    [('Posso fazer procedimentos de enfermagem na extensão?','Apenas quando autorizados pela instituição, compatíveis com a formação e realizados sob a supervisão e condições profissionais exigidas. Uma oficina educativa não autoriza procedimentos clínicos.'),('Posso usar fotografias de pacientes?','Evite a identificação de pacientes. Qualquer registro deve respeitar o sigilo, as autorizações e as regras institucionais.'),('Como medir o efeito de uma ação educativa?','Avalie a compreensão do conteúdo com instrumentos adequados e dados agregados. Não atribua efeitos clínicos que não foram medidos.')],
    [('Metodologias de educação em saúde — Ministério da Saúde','https://www.gov.br/saude/pt-br/composicao/saps/pse/cursos/cursos'),('Higiene das mãos — Anvisa','https://www.gov.br/anvisa/pt-br/assuntos/servicosdesaude/prevencao-e-controle-de-infeccao-e-resistencia-microbiana/higienizacao-das-maos-1/dia-mundial-da-higiene-das-maos/dia-mundial-da-higiene-das-maos-2026')]),
    ('direito','Direito','direito',
    'Cidadania, educação para o consumo e acesso a direitos',
    'A extensão em Direito pode promover educação jurídica e cidadania com materiais acessíveis, em diálogo com organizações comunitárias. O estudante deve diferenciar informação jurídica geral de orientação individualizada, representação e atividades privativas da advocacia.',
    'Uma associação relata dúvidas sobre compras pela internet. Identifique os temas mais frequentes sem solicitar CPF, senhas, extratos ou documentos de casos individuais. Planeje uma atividade de informação geral com orientação acadêmica.',
    [('Delimitar o tema','Escolha uma questão coletiva de cidadania e confirme a pertinência com o parceiro e o professor. Não prometa resolução de litígios.'),('Pesquisar fontes primárias','Consulte a legislação vigente e os materiais de órgãos públicos. Registre as fontes e revise o conteúdo para evitar generalizações incorretas.'),('Organizar a atividade','Apresente situações hipotéticas, canais oficiais de informação e limites da orientação. Encaminhe casos concretos aos serviços competentes.'),('Avaliar a compreensão','Proponha exercícios voluntários de identificação dos canais adequados e registre dúvidas gerais. Não exponha relatos pessoais ou informações processuais.')],
    [('Educação para o consumo','Associação comunitária','Identificação de canais de informação e defesa do consumidor'),('Cidadania digital','Centro comunitário','Reconhecimento de cuidados com dados pessoais'),('Acesso à justiça','Organização social','Compreensão da diferença entre informação e atendimento individual')],
    'Exemplo hipotético: uma atividade apresenta uma situação fictícia de compra on-line e discute como guardar comprovantes e localizar canais oficiais. O resultado avaliado é a compreensão desses passos, não a solução de um caso jurídico real.',
    'O relatório deve apresentar fontes, público, objetivos, metodologia e limites. Não inclua documentos de processos ou dados identificáveis de pessoas atendidas.',
    [('Estudante de Direito pode prestar consultoria jurídica?','A atividade extensionista não autoriza o exercício independente de atribuições privativas. A orientação sobre casos concretos deve observar a regulamentação e supervisão pertinentes.'),('Como escolher um tema jurídico?','Identifique dúvidas coletivas, verifique a competência acadêmica e consulte fontes normativas atualizadas. Prefira um problema que possa ser trabalhado de forma educativa.'),('Como citar as leis usadas?','Identifique número, data, dispositivo relevante e fonte oficial. Confira a redação vigente e separe interpretação de texto normativo.')],
    [('Educação para o consumo — Ministério da Justiça','https://www.gov.br/mj/pt-br/assuntos/seus-direitos/consumidor/boletins-para-o-consumo'),('Estatuto da Advocacia — Lei nº 8.906/1994','https://www.planalto.gov.br/ccivil_03/leis/l8906.htm')]),
    ('engenharia-civil','Engenharia Civil','estagio-engenharia-civil',
    'Prevenção de riscos, sustentabilidade e educação para o ambiente construído',
    'A extensão em Engenharia Civil pode abordar questões coletivas de sustentabilidade, acessibilidade, manutenção preventiva e educação para redução de riscos. As atividades devem respeitar a competência técnica, a orientação docente e os limites de atuação do estudante.',
    'Moradores de uma comunidade desejam compreender informações de prevenção de desastres. Combine uma atividade educativa com o responsável local, consulte os materiais da Defesa Civil e evite visitas a áreas de risco ou avaliações estruturais independentes.',
    [('Levantar a necessidade','Converse em local seguro com os responsáveis e identifique quais informações oficiais precisam ser compreendidas. Não realize inspeções em edificações instáveis.'),('Preparar material educativo','Selecione informações oficiais sobre prevenção e canais de atendimento. Revise o conteúdo com o responsável técnico ou acadêmico.'),('Realizar a ação','Organize uma oficina em ambiente autorizado e seguro. Explique os limites da atividade: não é vistoria, laudo, projeto estrutural ou certificação de segurança.'),('Avaliar e encaminhar','Registre a compreensão dos canais e medidas discutidas. Questões concretas de risco devem ser encaminhadas aos órgãos competentes e profissionais habilitados.')],
    [('Prevenção de desastres','Associação de moradores','Identificação dos canais oficiais de alerta'),('Uso consciente da água','Centro comunitário','Compreensão dos hábitos discutidos'),('Acessibilidade','Organização comunitária','Identificação de barreiras em atividade educativa, sem emitir laudo')],
    'Exemplo hipotético: participantes recebem cenários fictícios de alerta e discutem a quem recorrer segundo os materiais oficiais. A atividade avalia compreensão de informações, não classifica edificações nem mapeia risco técnico.',
    'Documente as fontes, a atividade educativa, os materiais e a devolutiva. Separe registros de aprendizagem de qualquer diagnóstico profissional.',
    [('Posso emitir um laudo em um projeto de extensão?','O projeto curricular não confere habilitação profissional. Laudos e avaliações técnicas devem observar atribuições legais, responsabilidade técnica e supervisão aplicáveis.'),('Como trabalhar prevenção de deslizamentos?','Use orientações oficiais da Defesa Civil em ambiente seguro. Não incentive participantes a entrar em locais de risco para coletar registros.'),('Como avaliar um projeto educativo de engenharia?','Use indicadores de compreensão e participação, descreva as limitações e não afirme redução de risco sem avaliação técnica apropriada.')],
    [('Saiba como agir — Defesa Civil Nacional','https://www.gov.br/mdr/pt-br/assuntos/protecao-e-defesa-civil/saiba-como-agir'),('Cartilha de ações comunitárias — Portal Capacidades','https://capacidades.gov.br/capaciteca/cartilha-para-acoes-comunitarias-de-reducao-de-risco-de-desastres-deslizamento-inundacao-enxurrada-alagamento-erosao')]),
    ('tecnologia','Tecnologia e ADS','tecnologia',
    'Inclusão digital, segurança da informação e uso consciente de tecnologia',
    'A extensão em Tecnologia da Informação e Análise e Desenvolvimento de Sistemas (ADS) pode apoiar a inclusão digital, o uso seguro de ferramentas e a resolução de necessidades comunitárias. A intervenção deve respeitar a privacidade, a acessibilidade e o consentimento dos participantes.',
    'Um grupo comunitário solicita ajuda para reconhecer mensagens fraudulentas. Identifique os dispositivos e dificuldades relatadas, sem solicitar senhas ou acessar contas pessoais. Prepare uma oficina com cenários simulados claramente identificados.',
    [('Definir as competências','Escolha um objetivo, como reconhecer sinais de fraude ou compreender autenticação adicional. Combine formato e acessibilidade com o público.'),('Preparar exercícios','Use exemplos fictícios de mensagens e interfaces, sem links maliciosos, credenciais reais ou ferramentas de ataque. Consulte materiais do CERT.br disponibilizados por órgãos públicos.'),('Executar a oficina','Demonstre práticas seguras em ambiente de teste e oriente os participantes a usar canais oficiais. Não instale programas nem modifique contas sem autorização.'),('Avaliar a aprendizagem','Utilize exercícios de identificação de situações suspeitas e registros agregados. Se não houver pré-teste, não calcule ganho de aprendizagem como se houvesse.')],
    [('Segurança digital','Grupo de idosos ou comunidade','Identificação de mensagens suspeitas em exemplos fictícios'),('Inclusão digital','Biblioteca comunitária','Execução de tarefas em ambiente de demonstração'),('Acessibilidade digital','Associação local','Uso de recursos de ampliação e leitura disponíveis')],
    'Exemplo hipotético: um exercício apresenta quatro mensagens fictícias, duas contendo sinais de fraude. A equipe discute os indícios e formas de verificar a origem por canais oficiais. A avaliação registra respostas agregadas, sem armazenar dados pessoais.',
    'O relatório identifica necessidades, recursos, procedimentos, indicadores e limitações. Separe protótipos de sistemas realmente implantados; não atribua à comunidade resultados que não foram observados.',
    [('Preciso desenvolver um software no projeto de extensão de ADS?','Depende do roteiro. Oficinas, materiais educativos e protótipos podem ser pertinentes quando respondem a uma demanda comunitária e são aceitos pela instituição.'),('Posso coletar senhas para ajudar participantes?','Não. Use contas de teste e demonstrações. Cada participante deve manter o controle das próprias credenciais.'),('Como medir resultados em uma oficina digital?','Defina tarefas verificáveis e registre resultados agregados. Distinga participação, compreensão e mudança de comportamento.')],
    [('Fascículos CERT.br — Governo Digital','https://www.gov.br/governodigital/pt-br/privacidade-e-seguranca/fasciculos-cert.br'),('Cartilhas de segurança — Polícia Federal','https://www.gov.br/pf/pt-br/assuntos/combate-a-crimes-ciberneticos/cartilhas-de-seguranca-da-informacao/cartilhas-de-seguranca')])]
    def get(s):
        return json.loads(s.select_one('script[type="application/ld+json"]').string)['@graph']
    def put(s,g):
        s.select_one('script[type="application/ld+json"]').string=json.dumps({'@context':'https://schema.org','@graph':g},ensure_ascii=False).replace('</','<\\/')
    def add(s,html):
        s.main.append(Soup(html,'html.parser'))
    def update_existing(slug,html):
        f=root/slug/'index.html';s=Soup(f.read_text(),'html.parser');add(s,html)
        g=get(s)
        for n in g:
            if n.get('@type')=='Article':
                n['dateModified']=date
                s.main.append(Soup('<p class="byline">Conteúdo complementado em <time datetime="'+date+'">9 de dezembro de 2026</time>.</p>','html.parser'))
                break
        put(s,g);f.write_text(str(s),encoding='utf-8')
    def meta(s,k,v,attr='name'):
        t=s.head.find('meta',attrs={attr:k})
        if not t:t=s.new_tag('meta',attrs={attr:k});s.head.append(t)
        t['content']=v
    links=[]
    for slug,name,existing,theme,intro,diagnosis,steps,examples,case,report,questions,sources in courses:
        p='projeto-de-extensao-'+slug;u=origin+'/'+p+'/'
        title='Projeto de extensão em '+name+': temas, metodologia e relatório'
        desc='Planeje um projeto de extensão em '+name+' com exemplos, diagnóstico comunitário, indicadores, fontes oficiais e roteiro de relatório.'
        image=p+'.svg';(root/'assets'/image).write_text(art(p,title,'Por curso'),encoding='utf-8')
        imgurl=origin+'/assets/'+image
        s=Soup(template,'html.parser');old=get(s)
        org=next(n for n in old if n.get('@type')=='Organization' and n.get('@id')==origin+'/#organization')
        web=next(n for n in old if n.get('@type')=='WebSite')
        s.title.string=title+' | Relatório Estágio Pronto';s.select_one('link[rel=canonical]')['href']=u
        meta(s,'description',desc);meta(s,'robots','index,follow,max-image-preview:large')
        for k,v in {'og:title':title,'og:description':desc,'og:url':u,'og:image':imgurl,'og:image:alt':theme,'og:type':'article'}.items():meta(s,k,v,'property')
        for k,v in {'twitter:title':title,'twitter:description':desc,'twitter:image':imgurl,'twitter:image:alt':theme}.items():meta(s,k,v)
        s.main.clear()
        html='<article class="article narrow"><div class="crumb"><a href="/">Início</a> / <a href="/projetos-de-extensao/">Extensão</a> / '+escape(name)+'</div><h1>'+escape(title)+'</h1><p class="standfirst">'+escape(desc)+'</p><p class="byline">Autoria editorial: <a href="/sobre/">Relatório Estágio Pronto</a> · Publicado em <time datetime="'+date+'">9 de dezembro de 2026</time>.</p><figure><img src="/assets/'+image+'" width="640" height="360" decoding="async" loading="lazy" alt="'+escape(theme,quote=True)+'"></figure><h2>O que é um projeto de extensão em '+escape(name)+'?</h2><p>'+escape(intro)+'</p><h2>Temas para projetos de extensão em '+escape(name)+'</h2><table><thead><tr><th scope="col">Tema</th><th scope="col">Público ou parceiro</th><th scope="col">Indicador possível</th></tr></thead><tbody>'+''.join('<tr>'+''.join('<td>'+escape(x)+'</td>' for x in row)+'</tr>' for row in examples)+'</tbody></table><h2>Diagnóstico comunitário e escolha do problema</h2><p>'+escape(diagnosis)+'</p><h2>Como fazer o projeto de extensão: quatro etapas</h2><ol>'+''.join('<li><h3>'+escape(t)+'</h3><p>'+escape(d)+'</p></li>' for t,d in steps)+'</ol><h2>Exemplo de aplicação e avaliação</h2><p>'+escape(case)+'</p><h2>O que escrever no relatório final?</h2><p>'+escape(report)+'</p><p>O relatório pode incluir identificação, contexto, objetivos, metodologia, cronograma executado, resultados, discussão, referências e anexos autorizados, conforme o roteiro. Se houve divergência entre o plano e a execução, explique o motivo. Não preencha lacunas com atividades ou resultados inventados.</p><h2>Perguntas frequentes</h2>'+''.join('<h3>'+escape(q)+'</h3><p>'+escape(a)+'</p>' for q,a in questions)+'<h2>Fontes oficiais para aprofundamento</h2><ul>'+''.join('<li><a href="'+escape(link,quote=True)+'">'+escape(t)+'</a></li>' for t,link in sources)+'</ul><p>Guia independente de planejamento. Consulte os critérios da instituição e a supervisão acadêmica antes de executar a atividade.</p><p><a href="/projetos-de-extensao-por-universidade/">Guias por universidade</a> · <a href="/'+existing+'/">Relatório de estágio do curso</a> · <a href="/contato/">Consultar orientação acadêmica</a></p></article>'
        add(s,html)
        page={'@type':'WebPage','@id':u+'#page','name':title,'url':u,'description':desc,'inLanguage':'pt-BR','isPartOf':{'@id':web['@id']},'publisher':{'@id':org['@id']},'mainEntity':{'@id':u+'#article'},'breadcrumb':{'@id':u+'#breadcrumb'},'primaryImageOfPage':{'@id':u+'#primaryimage'}}
        g=[org,web,page,{'@type':'Article','@id':u+'#article','headline':title,'description':desc,'author':{'@id':org['@id']},'publisher':{'@id':org['@id']},'mainEntityOfPage':{'@id':page['@id']},'datePublished':date,'dateModified':date,'image':{'@id':u+'#primaryimage'},'inLanguage':'pt-BR'},{'@type':'ImageObject','@id':u+'#primaryimage','contentUrl':imgurl,'url':imgurl,'caption':theme,'width':640,'height':360},{'@type':'BreadcrumbList','@id':u+'#breadcrumb','itemListElement':[{'@type':'ListItem','position':1,'name':'Início','item':origin+'/'},{'@type':'ListItem','position':2,'name':'Extensão','item':origin+'/projetos-de-extensao/'},{'@type':'ListItem','position':3,'name':name,'item':u}]},{'@type':'HowTo','@id':u+'#howto','name':'Como fazer o projeto de extensão: quatro etapas','step':[{'@type':'HowToStep','position':i+1,'name':t,'text':d} for i,(t,d) in enumerate(steps)]},{'@type':'FAQPage','@id':u+'#faq','mainEntity':[{'@type':'Question','name':q,'acceptedAnswer':{'@type':'Answer','text':a}} for q,a in questions]}]
        put(s,g)
        f=root/p/'index.html';f.parent.mkdir(parents=True,exist_ok=True);f.write_text(str(s),encoding='utf-8')
        ET.SubElement(ET.SubElement(sr,f'{{{ns}}}url'),f'{{{ns}}}loc').text=u
        search.append({'title':title,'description':desc,'category':'Extensão por curso','url':'/'+p+'/'})
        links.append((name,p,theme))
        update_existing(existing,'<section class="commercial-section"><h2>Projeto de extensão em '+escape(name)+'</h2><p>O estágio e a extensão têm finalidades e critérios diferentes. Consulte o <a href="/'+p+'/">guia de extensão em '+escape(name)+'</a> para conhecer temas, metodologia, indicadores e fontes oficiais aplicáveis à atividade comunitária.</p></section>')
    listing='<section class="commercial-section"><h2>Projetos de extensão por curso de graduação</h2><ul>'+''.join('<li><a href="/'+p+'/">'+escape(n)+'</a> — '+escape(t)+'</li>' for n,p,t in links)+'</ul><p>Os exemplos servem ao planejamento de ações reais; a aprovação depende do roteiro acadêmico, do público e da supervisão.</p></section>'
    for slug in ('projetos-de-extensao','projetos-de-extensao-por-universidade','mapa-do-site',''):
        update_existing(slug,listing)
    f=root/'projetos-de-extensao/index.html';s=Soup(f.read_text(),'html.parser');g=get(s)
    g.append({'@type':'ItemList','@id':origin+'/projetos-de-extensao/#cursos','name':'Projetos de extensão por curso de graduação','itemListElement':[{'@type':'ListItem','position':i+1,'name':n,'url':origin+'/'+p+'/'} for i,(n,p,t) in enumerate(links)]})
    put(s,g);f.write_text(str(s),encoding='utf-8')
    tree.write(sitemap,encoding='utf-8',xml_declaration=True)
    searchfile.write_text(json.dumps(search,ensure_ascii=False),encoding='utf-8')
    print('COURSE_EXTENSION guides='+str(len(links))+' new_questions='+str(sum(len(c[-2]) for c in courses))+' linked_existing=10')

course_extension_release(OUT)


# Methodology collection: independent educational resources, not official institutional forms.
def extension_method_release(root):
    from bs4 import BeautifulSoup as Soup
    from html import escape
    from finalize import art
    import json, xml.etree.ElementTree as ET
    root=Path(root); origin=BASE; date='2026-12-09'
    ns='http://www.sitemaps.org/schemas/sitemap/0.9'
    ET.register_namespace('',ns)
    sitemap=root/'sitemap.xml';tree=ET.parse(sitemap);sr=tree.getroot()
    existing={x.text for x in sr.findall(f'{{{ns}}}url/{{{ns}}}loc')}
    searchfile=root/'assets/search.json';search=json.loads(searchfile.read_text())
    template=(root/'projeto-de-extensao-pedagogia/index.html').read_text(encoding='utf-8')
    uniube='https://uniube.edu.br/programas-de-pesquisa-extensao/extensao/proposta-atividades-e-formularios'
    unitins='https://unitins.edu.br/nPortal/extensao/page/show/documentos-e-formularios'
    unila='https://atos.unila.edu.br/atos/instrucao-normativa-n-ordm-2-2023-proex-13300'
    inep='https://www.gov.br/inep/pt-br/acesso-a-informacao/perguntas-frequentes/censo-da-educacao-superior/modulo-curso/39-nossa-ies-procedeu-com'
    lgpd='https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm'
    ods='https://brasil.un.org/pt-br/91863-agenda-2030-para-o-desenvolvimento-sustent%C3%A1vel'
    resources=[
    ('modelo-de-projeto-de-extensao','Modelo de projeto de extensão: estrutura e roteiro de planejamento',
    'Qual é a estrutura de um projeto de extensão universitária?',
    'Um projeto de extensão organiza uma intervenção de interesse comunitário em torno de um diagnóstico, justificativa, objetivos, metodologia, cronograma, recursos e critérios de avaliação. O roteiro abaixo serve como instrumento de planejamento; o formulário oficial da instituição deve prevalecer.',
    'Antes de preencher o modelo, identifique a disciplina, a modalidade, o território e a organização parceira. A finalidade extensionista precisa ser discutida com o público externo. Um título atraente não substitui um problema real. Registre a origem da demanda e combine o que é viável fazer dentro do período acadêmico.',
    ['Campo do projeto','O que preencher','Pergunta de controle'],
    [('Identificação','Curso, disciplina, título, período e responsável','A atividade está prevista no roteiro acadêmico?'),('Diagnóstico e justificativa','Contexto, demanda e público','A necessidade foi discutida com a comunidade?'),('Objetivos','Mudança ou aprendizagem pretendida','Existe um resultado observável?'),('Metodologia','Etapas, materiais, local e responsabilidades','O procedimento é viável e autorizado?'),('Avaliação','Indicadores, instrumentos e limites','Como verificar o que aconteceu?'),('Cronograma e recursos','Datas, tarefas, responsáveis e materiais','Há tempo para execução e revisão?')],
    [('Delimitar o problema','Descreva uma situação específica e a demanda relatada pelo parceiro, sem expor participantes.'),('Definir objetivos','Formule um objetivo geral e objetivos específicos verificáveis, coerentes com a demanda.'),('Planejar a intervenção','Relacione cada etapa a um responsável, material e período; verifique autorização e supervisão.'),('Preparar avaliação e devolutiva','Defina registros e indicadores que possam ser coletados legitimamente e combine como devolver os resultados ao parceiro.')],
    'Exemplo hipotético: uma biblioteca comunitária deseja apoiar adultos no uso de serviços digitais. O projeto pode prever uma oficina com exercícios em ambiente de demonstração, materiais impressos e avaliação voluntária. O resultado esperado não é uma comprovação de que o público já aprendeu; a avaliação ocorre após a ação.',
    [('Existe um modelo único de projeto de extensão?','Não. As instituições utilizam formulários próprios. O modelo independente auxilia no planejamento e deve ser adaptado ao roteiro da matrícula.'),('Preciso preencher os resultados antes de executar?','Na proposta, descreva resultados esperados. No relatório final, registre apenas resultados efetivamente observados.'),('Qual a diferença entre objetivo e metodologia?','O objetivo descreve o que se deseja alcançar; a metodologia descreve o procedimento adotado para alcançar e avaliar esse objetivo.')],
    [('Formulários e propostas de extensão — Uniube',uniube),('Documentos e formulários — Unitins',unitins),('Curricularização da extensão — Inep',inep)]),
    ('relatorio-final-projeto-de-extensao','Relatório final de projeto de extensão: estrutura e exemplos de análise',
    'Como escrever o relatório final de um projeto de extensão?',
    'O relatório final descreve a intervenção realmente realizada, as diferenças em relação ao planejamento, os resultados observáveis, a avaliação e a aprendizagem acadêmica. Os anexos e os campos obrigatórios variam segundo o curso e o sistema de registro institucional.',
    'Organize as fontes de evidência antes de redigir. Separe o planejamento original dos registros datados, dos instrumentos de avaliação e da devolutiva do parceiro. Se uma atividade não ocorreu ou foi alterada, explique o motivo. Ausência de evidência não pode ser substituída por números estimados apresentados como fatos.',
    ['Seção','Conteúdo recomendado','Verificação'],
    [('Introdução','Contexto e objetivo da intervenção','O problema corresponde ao diagnóstico?'),('Metodologia','Público, procedimento e instrumentos','O texto distingue plano de execução?'),('Resultados','Registros e indicadores reais','Os totais têm fonte e denominador?'),('Discussão','Interpretação e limitações','As conclusões são proporcionais aos dados?'),('Reflexão','Aprendizagem e vínculo com o curso','A experiência foi analisada pelo estudante?'),('Anexos','Registros pertinentes e autorizados','A documentação segue o roteiro?')],
    [('Reunir registros','Localize o projeto aprovado, registros de execução e documentos cuja utilização foi autorizada.'),('Descrever a execução','Apresente datas e atividades reais, explicitando mudanças no procedimento e as condições da ação.'),('Analisar os resultados','Compare resultados com os objetivos; informe como foram obtidos e quais limitações impedem conclusões mais amplas.'),('Revisar a entrega','Confira o formulário oficial, referências, anexos, privacidade e devolutiva antes de enviar.')],
    'Exemplo hipotético: em uma oficina planejada para 20 pessoas, 12 comparecem e 9 respondem a uma avaliação. A taxa de resposta entre presentes seria 75% (9/12), não 45% sem explicação do denominador. O relato deve separar presença e resposta. Esses números são exclusivamente ilustrativos.',
    [('Posso escrever em primeira pessoa?','Depende da orientação institucional. A reflexão individual pode admitir primeira pessoa; siga o gênero textual e o modelo solicitado.'),('Como relatar uma atividade que mudou de data?','Registre a data prevista e a data efetiva, explique a mudança e atualize a descrição de execução.'),('Uma fotografia comprova impacto?','Não isoladamente. Ela pode documentar um momento, quando autorizada, mas não mede aprendizagem ou mudança de comportamento.')],
    [('Roteiro e formulário final de extensão — Uniube',uniube),('Documentos de extensão — Unilab','https://proex.unilab.edu.br/documentos/'),('Norma de avaliação de relatórios — UNILA',unila)]),
    ('metodologia-projeto-de-extensao','Metodologia de projeto de extensão: diagnóstico, intervenção e avaliação',
    'O que escrever na metodologia de um projeto de extensão?',
    'A metodologia descreve como a intervenção será realizada: contexto, público, etapas, recursos, responsabilidades, instrumentos de registro e critérios de avaliação. Deve explicar a relação entre o problema comunitário e a atividade planejada, sem confundir uma ação educativa com uma pesquisa científica.',
    'A escolha metodológica depende da finalidade. Uma oficina de leitura exige estratégias de mediação e avaliação de compreensão; uma atividade de inclusão digital exige exercícios seguros e acessíveis. Entrevistas, formulários e observações só devem ser usados quando necessários, autorizados e compatíveis com o procedimento institucional.',
    ['Componente','Decisão metodológica','Exemplo de registro'],
    [('Diagnóstico','Como identificar e delimitar a demanda','Registro de conversa com o parceiro'),('Público','Critérios de participação e acessibilidade','Descrição agregada do grupo'),('Intervenção','Sequência, materiais e tempo','Plano de atividades'),('Avaliação','Indicador e instrumento apropriado','Exercício voluntário de compreensão'),('Ética','Autorizações e minimização de dados','Conferência institucional'),('Devolutiva','Como compartilhar materiais e resultados','Registro do retorno ao parceiro')],
    [('Compreender o contexto','Dialogue com o parceiro e identifique necessidades, restrições e conhecimentos prévios relevantes.'),('Escolher o procedimento','Selecione uma modalidade coerente com o objetivo, defina as etapas e revise a viabilidade com a supervisão.'),('Executar e registrar','Documente o que aconteceu, ajustes e dificuldades, seguindo as autorizações e o roteiro.'),('Avaliar e refletir','Interprete os registros em função dos objetivos e explicite limites de generalização e aprendizagem.')],
    'Exemplo hipotético: uma associação solicita orientação para organizar materiais. A equipe pode realizar demonstração de controle de estoque com dados fictícios, exercício de preenchimento e devolutiva de um roteiro. Uma comparação pré e pós-atividade só deve ser apresentada se os dois instrumentos tiverem sido realmente aplicados.',
    [('Metodologia é o mesmo que cronograma?','Não. A metodologia explica como a atividade será desenvolvida; o cronograma distribui tarefas e períodos.'),('Preciso aplicar questionário em todo projeto?','Não. A escolha depende do objetivo, do roteiro e da necessidade de coleta. Um registro de observação ou exercício pode ser suficiente.'),('Posso chamar a atividade de experimento?','Somente se o desenho e a finalidade justificarem essa classificação. Consulte a orientação institucional sobre pesquisa e ética quando aplicável.')],
    [('Curricularização da extensão — Inep',inep),('Propostas e formulários — Uniube',uniube),('Norma de avaliação — UNILA',unila)]),
    ('cronograma-projeto-de-extensao','Cronograma de projeto de extensão: etapas, prazos e acompanhamento',
    'Como elaborar o cronograma de um projeto de extensão?',
    'Um cronograma de extensão distribui as tarefas de diagnóstico, planejamento, autorização, execução, avaliação e relatório ao longo do período acadêmico. Cada etapa precisa ter prazo viável, responsável e uma condição verificável de conclusão.',
    'Planeje de trás para frente a partir da data de entrega prevista pela faculdade. Reserve tempo para autorização, contato com o parceiro, revisão de materiais, registro e eventuais ajustes. Não confunda duração de calendário com horas curriculares homologadas; as regras de contabilização pertencem à instituição.',
    ['Período ilustrativo','Atividade','Condição para avançar'],
    [('Semana 1','Diagnóstico e contato com parceiro','Demanda e local discutidos'),('Semana 2','Planejamento e autorizações','Roteiro e materiais conferidos'),('Semana 3','Execução da ação','Atividade real registrada'),('Semana 4','Avaliação e devolutiva','Resultados e limites descritos'),('Semana 5','Relatório e revisão','Entrega conforme formulário')],
    [('Identificar o prazo oficial','Confira o calendário, as datas de adesão e entrega e as condições de validação.'),('Dividir o trabalho','Organize tarefas e dependências; não programe a ação antes das autorizações necessárias.'),('Acompanhar a execução','Registre datas previstas e realizadas e ajuste o planejamento quando houver impedimentos.'),('Encerrar e conferir','Reserve prazo para revisão dos registros, relatório final, envio e acompanhamento da validação.')],
    'Exemplo hipotético: se o parceiro só puder receber a oficina na quarta semana, a execução pode ser deslocada, desde que o prazo institucional permita. O relatório deve registrar a alteração e a data real. Um quadro de controle com situação planejada, em andamento ou concluída ajuda a evitar confusão.',
    [('Quantas horas deve ter o projeto?','Confira a carga da atividade no ambiente acadêmico. A regra nacional de curricularização não determina uma duração universal de cada projeto.'),('Posso mudar o cronograma?','Depende das regras institucionais e das autorizações. Registre a alteração e solicite aprovação quando exigida.'),('Tempo de preparação conta como extensão?','A contabilização depende da modalidade e do regulamento da instituição; não some horas sem conferir os critérios.')],
    [('Documentos e cronogramas — Unitins',unitins),('Dúvidas frequentes de extensão — IF Baiano','https://ifbaiano.edu.br/portal/extensao/duvidas-frequentes/'),('Carga horária curricular — Inep',inep)]),
    ('questionario-socioeconomico-projeto-de-extensao','Questionário socioeconômico em projetos de extensão: como aplicar',
    'Para que serve o questionário socioeconômico na extensão universitária?',
    'O questionário socioeconômico pode apoiar o conhecimento das condições e necessidades do público quando previsto no roteiro da atividade. A coleta deve ter finalidade definida, linguagem compreensível e quantidade mínima de dados. O instrumento institucional não deve ser substituído por um formulário genérico sem autorização.',
    'Antes de perguntar, verifique quais informações são necessárias para o objetivo e quais procedimentos de proteção de dados se aplicam. A instituição deve orientar o tratamento e a base legal pertinente. Dados de saúde e outras informações sensíveis exigem atenção adicional; com crianças e adolescentes, o melhor interesse deve prevalecer. Evite solicitar CPF, endereço completo e renda exata quando não forem necessários.',
    ['Dimensão','Pergunta ilustrativa e opcional','Uso possível'],
    [('Acesso digital','Você tem acesso regular à internet?','Ajustar formato dos materiais'),('Disponibilidade','Qual período costuma ser mais conveniente?','Organizar horários'),('Acessibilidade','Que formato de material facilita sua participação?','Adaptar a atividade'),('Interesse','Qual tema gostaria de discutir?','Priorizar conteúdos'),('Avaliação','O material apresentado foi compreensível?','Revisar a comunicação')],
    [('Conferir o instrumento','Localize o questionário previsto no roteiro, leia sua finalidade e confirme com a tutoria eventuais dúvidas.'),('Preparar a aplicação','Explique a finalidade, a participação e os cuidados com os dados; siga as orientações institucionais.'),('Registrar respostas reais','Aplique o instrumento conforme aprovado, sem preencher respostas por participantes ou fabricar registros.'),('Analisar de forma responsável','Apresente contagens e proporções com denominadores, preserve informações individuais e informe respostas ausentes.')],
    'Exemplo hipotético: 10 pessoas recebem uma pergunta voluntária sobre acesso à internet; 8 respondem e 6 dizem ter acesso regular. A proporção entre respondentes é 75% (6/8). Duas respostas ausentes devem permanecer ausentes; não devem ser preenchidas pelo estudante.',
    [('O formulário institucional está indisponível. O que fazer?','Registre o erro, confira o endereço no ambiente acadêmico e comunique à tutoria. Não crie um substituto sem autorização.'),('É obrigatório coletar CPF?','Não existe exigência universal. Siga o roteiro e as orientações de proteção de dados; se o campo parecer desnecessário, consulte a instituição.'),('Posso completar respostas que faltaram?','Não. Registre a não resposta e explique como ela afeta a análise.')],
    [('Portal da Extensão — UNIASSELVI','https://portal.uniasselvi.com.br/portal-da-extensao'),('Lei Geral de Proteção de Dados',lgpd),('Enunciado da ANPD sobre dados de crianças e adolescentes','https://bibliotecadigital.mj.gov.br/bitstream/1/10215/2/Enunciado_ANPD_2023_1.html')]),
    ('indicadores-projeto-de-extensao','Indicadores de projeto de extensão: alcance, resultados e avaliação',
    'Quais indicadores utilizar para avaliar um projeto de extensão?',
    'Os indicadores de extensão devem refletir os objetivos da atividade e a qualidade dos registros disponíveis. Indicadores de processo descrevem o que foi realizado; indicadores de resultado descrevem mudanças observadas no público ou na aprendizagem. Alcance, satisfação e aprendizagem não são equivalentes.',
    'Defina a unidade de análise antes da execução: pessoas únicas, participações, encontros, materiais ou respostas. Registre a fonte dos dados, o período e a regra de cálculo. Um indicador quantitativo não substitui a reflexão qualitativa. Evite atribuir causalidade sem um desenho apropriado ou afirmar impacto social de longo prazo a partir de uma ação pontual.',
    ['Indicador','Cálculo ou registro','Limite interpretativo'],
    [('Alcance','Número de participantes únicos','Não mede aprendizagem'),('Taxa de resposta','Respostas válidas / pessoas convidadas a responder × 100','Depende da não resposta'),('Execução','Etapas realizadas / etapas previstas × 100','Não mede qualidade'),('Compreensão','Respostas corretas / respostas válidas × 100','Refere-se ao instrumento aplicado'),('Satisfação','Respostas favoráveis / respostas válidas × 100','Não comprova mudança de comportamento'),('Devolutiva','Descrição do material entregue e retorno do parceiro','Não demonstra impacto por si só')],
    [('Relacionar indicador ao objetivo','Escolha uma medida que tenha relação direta com o resultado pretendido.'),('Definir fonte e regra de cálculo','Determine como coletar o dado, quais respostas são válidas e qual denominador será utilizado.'),('Registrar a execução real','Mantenha registros autorizados e separe valores observados de metas previstas.'),('Interpretar com limites','Apresente resultados agregados e explique ausências, limitações e possíveis vieses.')],
    'Exemplo hipotético: em uma avaliação com os mesmos 10 participantes antes e depois de uma oficina, a média de acertos passa de 50% a 70%. A diferença é de 20 pontos percentuais. Sem comparação adequada e controle de outras influências, a mudança observada não prova efeito causal da oficina.',
    [('Indicador de impacto é igual a número de participantes?','Não. Número de participantes mede alcance. Impacto exige evidências de mudanças relevantes, com método e limites definidos.'),('Como calcular uma porcentagem?','Divida o número de ocorrências pelo denominador pertinente e multiplique por 100. Informe ambos.'),('Posso usar apenas avaliação qualitativa?','Depende dos objetivos e do roteiro. Registros qualitativos pertinentes podem complementar ou, quando admitido, compor a avaliação.')],
    [('Indicadores e critérios de avaliação — UNILA',unila),('Roteiro de relatório final — Uniube',uniube)]),
    ('documentos-projeto-de-extensao','Documentos de projeto de extensão: checklist de evidências e autorizações',
    'Quais documentos são necessários para um projeto de extensão?',
    'A documentação depende do roteiro acadêmico e pode incluir projeto, plano de atividades, autorização do parceiro, registros de execução, instrumentos de avaliação e relatório final. Não existe uma lista nacional única de fotografias, assinaturas ou anexos exigidos de todos os estudantes.',
    'Organize documentos em três grupos: preparação, execução e encerramento. Confirme o que é obrigatório na plataforma e mantenha a distinção entre modelos em branco e registros efetivamente preenchidos. Listas de presença, fotografias e declarações não devem ser criadas para representar uma ação que não aconteceu.',
    ['Documento possível','Finalidade','Conferência'],
    [('Plano de atividades','Registrar a proposta','Versão e critérios do curso'),('Autorização do parceiro','Formalizar a anuência quando exigida','Responsável e escopo reais'),('Registro de execução','Documentar atividades realizadas','Datas e descrição verificáveis'),('Lista de presença','Registrar participação quando prevista','Dados mínimos e registros autênticos'),('Fotografias autorizadas','Documentar atividades específicas','Privacidade e pertinência'),('Relatório final','Apresentar resultados e reflexão','Modelo oficial e anexos exigidos')],
    [('Consultar o roteiro','Identifique arquivos, campos e formas de envio exigidos na atividade escolhida.'),('Preparar autorizações','Combine o procedimento com o parceiro e obtenha as autorizações cabíveis antes de coletar registros.'),('Organizar os registros reais','Classifique arquivos por etapa, data e finalidade; não exponha dados pessoais desnecessários.'),('Conferir e enviar','Revise legibilidade, integridade, versão do formulário e situação do envio no ambiente acadêmico.')],
    'Exemplo hipotético: o roteiro exige uma declaração do parceiro, um relato de execução e imagens autorizadas. Se o estudante não obteve a autorização de imagem, deve consultar a tutoria sobre alternativas legítimas. Uma ilustração pode explicar uma proposta, mas não serve como fotografia comprobatória de atividade.',
    [('Quantas fotografias são obrigatórias?','O número, quando previsto, consta no roteiro da atividade. Consulte a tutoria se a exigência não estiver clara.'),('Posso usar uma declaração de outro projeto?','Não. O documento deve corresponder à atividade, ao local e aos responsáveis reais.'),('Preciso publicar os dados dos participantes?','Não. Compartilhe apenas o necessário, no canal autorizado e conforme as orientações de proteção de dados.')],
    [('Formulários institucionais — Uniube',uniube),('Documentos e registros — IF Baiano','https://ifbaiano.edu.br/portal/extensao/duvidas-frequentes/'),('Lei Geral de Proteção de Dados',lgpd)]),
    ('ods-projeto-de-extensao','ODS no projeto de extensão: como escolher objetivos e metas da Agenda 2030',
    'Como relacionar um projeto de extensão aos Objetivos de Desenvolvimento Sustentável?',
    'Os 17 Objetivos de Desenvolvimento Sustentável (ODS) integram a Agenda 2030 das Nações Unidas. Para relacionar uma atividade extensionista a um ODS, identifique uma necessidade comunitária, selecione um objetivo e uma meta pertinente e explique como a intervenção se relaciona com ela. A simples menção a um número de ODS não comprova impacto.',
    'Escolha a meta depois de definir a demanda e não apenas pelo título do projeto. Uma oficina de inclusão digital pode dialogar com formação e acesso a competências; uma atividade ambiental pode discutir consumo responsável. Consulte a redação oficial e delimite o alcance local da ação. Os indicadores globais da ONU não precisam ser reproduzidos como se fossem medidas de uma oficina.',
    ['ODS','Tema possível','Indicador local ilustrativo'],
    [('ODS 3 — Saúde e bem-estar','Educação sobre prevenção','Compreensão de orientações apresentadas'),('ODS 4 — Educação de qualidade','Oficina de leitura ou inclusão digital','Resultados de exercício educativo'),('ODS 10 — Redução das desigualdades','Acessibilidade de materiais','Recursos adaptados e utilizados'),('ODS 11 — Cidades e comunidades sustentáveis','Educação sobre prevenção de riscos','Identificação de canais oficiais'),('ODS 12 — Consumo e produção responsáveis','Oficina de separação de resíduos','Compreensão de práticas apresentadas'),('ODS 17 — Parcerias','Construção conjunta com entidade comunitária','Participação do parceiro no planejamento')],
    [('Identificar a demanda','Discuta a necessidade com o público e delimite uma ação compatível com o curso.'),('Consultar a Agenda 2030','Leia o objetivo e as metas oficiais e selecione aquelas efetivamente pertinentes ao projeto.'),('Explicar a relação','Descreva por que a atividade pode apoiar a meta em escala local e qual resultado poderá ser observado.'),('Avaliar a contribuição','Registre resultados reais, limites e possíveis próximos passos; não atribua à ação o cumprimento integral do ODS.')],
    'Exemplo hipotético: uma oficina de leitura comunitária pode ser relacionada ao ODS 4, desde que a conexão com a meta escolhida seja explicada. A avaliação de compreensão em um encontro pode fornecer evidência local de aprendizagem, mas não demonstra que a comunidade atingiu a meta nacional ou global.',
    [('Preciso escolher todos os ODS?','Não. Escolha objetivos e metas com relação demonstrável à ação, conforme o roteiro acadêmico.'),('Posso relacionar um projeto a dois ODS?','Sim, se a relação com cada um for explicada e pertinente. Evite associações apenas decorativas.'),('Uma oficina cumpre um ODS inteiro?','Não. Uma intervenção local pode apoiar uma meta, mas não comprova o cumprimento de um objetivo global.')],
    [('Agenda 2030 — Nações Unidas no Brasil',ods),('Marco de cooperação 2023–2027 — ONU Brasil','https://brasil.un.org/pt-br/274971-marco-de-coopera%C3%A7%C3%A3o-das-na%C3%A7%C3%B5es-unidas-para-o-desenvolvimento-sustent%C3%A1vel-2023-2027')])]
    def get(s):return json.loads(s.select_one('script[type="application/ld+json"]').string)['@graph']
    def put(s,g):s.select_one('script[type="application/ld+json"]').string=json.dumps({'@context':'https://schema.org','@graph':g},ensure_ascii=False).replace('</','<\\/')
    def meta(s,k,v,attr='name'):
        t=s.head.find('meta',attrs={attr:k})
        if not t:t=s.new_tag('meta',attrs={attr:k});s.head.append(t)
        t['content']=v
    def txt(t):return escape(t,quote=True)
    def link(p,t):return '<a href="/'+p+'/">'+txt(t)+'</a>'
    links=[(r[0],r[1]) for r in resources]
    for slug,title,q,lead,context,headers,rows,steps,example,qa,sources in resources:
        url=origin+'/'+slug+'/'
        assert url not in existing,url
        s=Soup(template,'html.parser');old=get(s)
        org=next(n for n in old if n.get('@type')=='Organization' and n.get('@id')==origin+'/#organization')
        web=next(n for n in old if n.get('@type')=='WebSite')
        desc=lead.split('. ')[0].rstrip('.')+'.'
        image=slug+'.svg';(root/'assets'/image).write_text(art(slug,title,'Por curso'),encoding='utf-8')
        imgurl=origin+'/assets/'+image
        s.title.string=title+' | Relatório Estágio Pronto';s.select_one('link[rel=canonical]')['href']=url
        meta(s,'description',desc);meta(s,'robots','index,follow,max-image-preview:large')
        for k,v in {'og:title':title,'og:description':desc,'og:url':url,'og:image':imgurl,'og:image:alt':title,'og:type':'article'}.items():meta(s,k,v,'property')
        for k,v in {'twitter:title':title,'twitter:description':desc,'twitter:image':imgurl,'twitter:image:alt':title}.items():meta(s,k,v)
        s.main.clear()
        related=[(p,t) for p,t in links if p!=slug]
        html='<article class="article narrow"><div class="crumb"><a href="/">Início</a> / <a href="/projetos-de-extensao/">Extensão</a> / Metodologia</div><h1>'+txt(title)+'</h1><p class="standfirst">'+txt(lead)+'</p><p class="byline">Autoria editorial: <a href="/sobre/">Relatório Estágio Pronto</a> · Publicado em <time datetime="'+date+'">9 de dezembro de 2026</time>.</p><figure><img src="/assets/'+image+'" width="640" height="360" decoding="async" loading="lazy" alt="'+txt(title)+'"></figure><h2>'+txt(q)+'</h2><p>'+txt(lead)+'</p><h2>Critérios de planejamento e aplicação</h2><p>'+txt(context)+'</p><h2>Quadro de referência</h2><table><thead><tr>'+''.join('<th scope="col">'+txt(h)+'</th>' for h in headers)+'</tr></thead><tbody>'+''.join('<tr>'+''.join('<td>'+txt(v)+'</td>' for v in row)+'</tr>' for row in rows)+'</tbody></table><h2>Passo a passo</h2><ol>'+''.join('<li><h3>'+txt(t)+'</h3><p>'+txt(d)+'</p></li>' for t,d in steps)+'</ol><h2>Exemplo ilustrativo</h2><p>'+txt(example)+'</p><h2>Perguntas frequentes</h2>'+''.join('<h3>'+txt(a)+'</h3><p>'+txt(b)+'</p>' for a,b in qa)+'<h2>Fontes institucionais e oficiais</h2><ul>'+''.join('<li><a href="'+txt(u)+'">'+txt(t)+'</a></li>' for t,u in sources)+'</ul><p>Material editorial independente. Não é formulário oficial, comprovante de execução ou garantia de aceitação acadêmica. Consulte o roteiro vigente da matrícula.</p><h2>Outros guias de extensão</h2><ul>'+''.join('<li>'+link(p,t)+'</li>' for p,t in related)+'</ul><p><a href="/projetos-de-extensao-por-universidade/">Guias por universidade</a> · <a href="/contato/">Consultar orientação acadêmica</a></p></article>'
        s.main.append(Soup(html,'html.parser'))
        page={'@type':'WebPage','@id':url+'#page','name':title,'url':url,'description':desc,'inLanguage':'pt-BR','isPartOf':{'@id':web['@id']},'publisher':{'@id':org['@id']},'mainEntity':{'@id':url+'#article'},'breadcrumb':{'@id':url+'#breadcrumb'},'primaryImageOfPage':{'@id':url+'#primaryimage'}}
        g=[org,web,page,{'@type':'Article','@id':url+'#article','headline':title,'description':desc,'author':{'@id':org['@id']},'publisher':{'@id':org['@id']},'mainEntityOfPage':{'@id':page['@id']},'datePublished':date,'dateModified':date,'image':{'@id':url+'#primaryimage'},'inLanguage':'pt-BR'},{'@type':'ImageObject','@id':url+'#primaryimage','contentUrl':imgurl,'url':imgurl,'caption':title,'width':640,'height':360},{'@type':'BreadcrumbList','@id':url+'#breadcrumb','itemListElement':[{'@type':'ListItem','position':1,'name':'Início','item':origin+'/'},{'@type':'ListItem','position':2,'name':'Extensão','item':origin+'/projetos-de-extensao/'},{'@type':'ListItem','position':3,'name':title,'item':url}]},{'@type':'HowTo','@id':url+'#howto','name':title,'step':[{'@type':'HowToStep','position':i+1,'name':t,'text':d} for i,(t,d) in enumerate(steps)]},{'@type':'FAQPage','@id':url+'#faq','mainEntity':[{'@type':'Question','name':a,'acceptedAnswer':{'@type':'Answer','text':b}} for a,b in qa]}]
        put(s,g);p=root/slug/'index.html';p.parent.mkdir(parents=True,exist_ok=True);p.write_text(str(s),encoding='utf-8')
        ET.SubElement(ET.SubElement(sr,f'{{{ns}}}url'),f'{{{ns}}}loc').text=url
        search.append({'title':title,'description':desc,'category':'Metodologia de extensão','url':'/'+slug+'/'})
    listing='<section class="commercial-section"><h2>Guias de metodologia e documentação da extensão</h2><ul>'+''.join('<li>'+link(p,t)+'</li>' for p,t in links)+'</ul><p>Utilize os guias para planejar atividades autênticas e conferir o roteiro institucional.</p></section>'
    targets=['','projetos-de-extensao','projetos-de-extensao-por-universidade','mapa-do-site']+[p.name for p in root.glob('projeto-de-extensao-*') if (p/'index.html').exists()]
    for slug in dict.fromkeys(targets):
        p=root/slug/'index.html';s=Soup(p.read_text(encoding='utf-8'),'html.parser');s.main.append(Soup(listing,'html.parser'))
        if slug=='projetos-de-extensao':
            g=get(s);g.append({'@type':'ItemList','@id':origin+'/projetos-de-extensao/#metodologia','name':'Guias de metodologia e documentação da extensão','itemListElement':[{'@type':'ListItem','position':i+1,'name':t,'item':origin+'/'+p0+'/'} for i,(p0,t) in enumerate(links)]});put(s,g)
        p.write_text(str(s),encoding='utf-8')
    tree.write(sitemap,encoding='utf-8',xml_declaration=True);searchfile.write_text(json.dumps(search,ensure_ascii=False),encoding='utf-8')
    print('EXTENSION_METHOD guides='+str(len(resources))+' new_questions='+str(sum(len(r[-2]) for r in resources))+' linked_existing='+str(len(set(targets))))

extension_method_release(OUT)

final_search_release(OUT)

analytics_release(OUT)
