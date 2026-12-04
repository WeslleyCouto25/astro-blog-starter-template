from pathlib import Path
from html import escape as e
import re
ROOT=Path(__file__).parent
rows=[line.split('|') for line in (ROOT/'topics_v3.txt').read_text().splitlines() if line.strip()]
assert all(len(r)==9 for r in rows)
NEW3=[tuple(r[:7]) for r in rows]
SOURCES={
'lei': [('Lei nº 11.788/2008 — texto oficial','https://www.planalto.gov.br/ccivil_03/_ato2007-2010/2008/lei/l11788.htm','Confira o enquadramento legal, o acompanhamento e as responsabilidades das partes.')],
'ped': [('MEC — diretrizes de formação inicial docente','https://mecnormas.mec.gov.br/pesquisa/detalhar/5042','Consulte a formação docente e confirme o regime curricular aplicável ao seu ingresso.'),('BNCC — portal oficial','https://basenacionalcomum.mec.gov.br/','Use os documentos curriculares para localizar aprendizagens pertinentes à atividade observada.')],
'mec': [('MEC — diretrizes curriculares de graduação','https://portal.mec.gov.br/index.php?Itemid=866&id=12991&option=com_content&view=article','Localize a diretriz da área e compare com o projeto pedagógico do seu curso.')],
'priv': [('ANPD — guia de proteção de dados pessoais','https://www.gov.br/anpd/pt-br/centrais-de-conteudo/materiais-educativos-e-publicacoes/guia_orientativo_como_proteger_seus_dados_pessoais','Orientações gerais de proteção de dados; consulte também as regras específicas do campo.')],
}
SOURCES['observacao']=SOURCES['ped']
TAGS={r[0]:r[7] for r in rows}; RELATED={r[0]:r[8].split(',') for r in rows}
VIDEOS={'pedagogia':('Relatório final do estágio supervisionado obrigatório — Unifatecie','https://www.youtube.com/watch?v=9GM7-e-QFgA','Compare a orientação apresentada com o manual da sua faculdade; o vídeo trata de relatos de observação e regência.'),'diario-de-campo-estagio':('Orientações de Estágio — Diário de Campo','https://www.youtube.com/watch?v=EkLDKXKUAdo','Use o vídeo como material complementar e adapte o formato às regras do seu curso.'),'como-fazer-relatorio-de-estagio':('Como fazer um relatório de estágio: passo a passo','https://www.youtube.com/watch?v=7NfbXkQ9SR0','Observe a relação entre a experiência prática e a formação teórica; confira as exigências locais.'),'ensino-fundamental':('Relatório de estágio no Ensino Fundamental: passo a passo','https://www.youtube.com/watch?v=oNiDrevIaL8','Material complementar de estrutura; os relatos precisam ser de sua própria experiência.'),'comprar-relatorio-de-estagio':('Como elaborar um relatório de estágio','https://www.youtube.com/watch?v=7NfbXkQ9SR0','Vídeo introdutório de organização da escrita; adapte o passo a passo às exigências do seu curso.')}
PARTNER=('EiPassei — Relatório de estágio supervisionado em 2027: estrutura, documentos e orientações','https://www.eipassei.com.br/post/relatorio-de-estagio-supervisionado-2027-estrutura-documentos','Leitura complementar de um site relacionado; compare o conteúdo com seu manual acadêmico.')
PARTNER_PAGES={'pedagogia','diario-de-campo-estagio','comprar-relatorio-de-estagio','assessoria','relatorio-de-estagio-supervisionado-pronto','como-fazer-relatorio-de-estagio','estrutura-do-relatorio','relatorio-final-estagio','plano-atividades-estagio','termo-de-compromisso','lei-do-estagio','quanto-custa-assessoria'}
for k in ['pedagogia','educacao-infantil','ensino-fundamental']:TAGS[k]='ped'
for k in ['administracao','enfermagem','servico-social','direito','tecnologia']:TAGS[k]='mec'
for k in ['privacidade']:TAGS[k]='priv'
WHATS='https://wa.me/5541985015756'

def refs(slug):
 data=SOURCES.get(TAGS.get(slug,'lei'),[]).copy()
 if slug=='enfermagem':data.append(('MEC — diretrizes de Enfermagem','https://mecnormas.mec.gov.br/pesquisa/detalhar/11262','Confira o texto normativo e as regras curriculares aplicáveis ao seu curso.'))
 if slug in VIDEOS:data.append(VIDEOS[slug])
 if slug in PARTNER_PAGES:data.append(PARTNER)
 return '<section class="reading"><h2>Fontes e leituras complementares</h2><ul>'+''.join(f'<li><a href="{e(url)}" target="_blank" rel="noopener{' nofollow' if url==PARTNER[1] else ''}">{e(name)}</a><p>{e(note)}</p></li>' for name,url,note in data)+'</ul></section>'

def markup(text):
 def inline(line):
  parts=[];last=0
  for m in re.finditer(r'\[([^\]]+)\]\(([^)]+)\)',line):
   parts.append(e(line[last:m.start()]));url=m[2];attrs=' target="_blank" rel="noopener"' if url.startswith('https://') else '';parts.append(f'<a href="{e(url)}"{attrs}>{e(m[1])}</a>');last=m.end()
  return ''.join(parts)+e(line[last:])
 out=[]; toc=[]
 for part in re.split(r'\n\s*\n',text.strip()):
  lines=part.splitlines()
  for line in lines:
   if line.startswith('## '):
    h=line[3:];id=f'parte-{len(toc)+1}';toc.append((id,h));out.append(f'<h2 id="{id}">{e(h)}</h2>')
   elif line.strip():out.append('<p>'+inline(line.strip())+'</p>')
 if len(toc)>2:out.insert(0,'<nav class="article-toc" aria-label="Neste guia"><strong>Neste guia</strong><ol>'+''.join(f'<li><a href="#{id}">{e(h)}</a></li>' for id,h in toc)+'</ol></nav>')
 return ''.join(out)

def support_block(slug):
 if slug in {'assessoria','comprar-relatorio-de-estagio','quanto-custa-assessoria','orientacao-relatorio-urgente','revisao-relatorio-de-estagio'}:
  title='Como a assessoria funciona na prática'
  p1='O atendimento parte do material do próprio aluno: manual institucional, prazo, registros do estágio, devolutivas do professor e versão atual do texto. A proposta não é substituir a experiência acadêmica, mas organizar a escrita, localizar lacunas, revisar coerência e indicar prioridades de revisão. Quando o aluno chega pesquisando por comprar relatório de estágio, a página esclarece que o portal trabalha com orientação séria, roteiro, leitura crítica e apoio de organização, e não com venda de horas, estágio fictício, assinatura ou relato de terceiros.'
  p2='Para 2026 e 2027, a referência comercial do portal é simples: assessoria a partir de R$ 600,00 e assessoria completa a partir de R$ 700,00, sempre de acordo com escopo, prazo e complexidade do material. Em casos urgentes, o primeiro passo continua sendo enviar um resumo claro da necessidade, porque o prazo por si só não resolve dúvidas de conteúdo, estrutura e documentação. O estudante pode iniciar o contato pela página de atendimento ou direto pelo WhatsApp para receber a orientação inicial.'
  p3=f'Antes de contratar, vale comparar o que você já possui e o que ainda falta produzir. Se a dúvida principal está na organização, um roteiro com prioridades costuma resolver mais do que reescrever tudo do zero. Se o problema está nas observações, o melhor caminho é retomar o diário de campo e conversar com o professor orientador ou supervisor. Em qualquer cenário, use o <a href="/checklist/">checklist</a>, confira a página de <a href="/quanto-custa-assessoria/">preços e escopo</a> e, se fizer sentido, <a href="{WHATS}" target="_blank" rel="noopener">fale pelo WhatsApp</a>. '
  return f'<h2>{title}</h2><p>{p1}</p><p>{p2}</p><p>{p3}</p>'
 return ''

def supplement(slug,a,b,c):
 tag=TAGS.get(slug,'lei')
 years='2026 e 2027'
 if tag=='ped':
  field='No estágio em educação, o ganho aparece quando o estudante diferencia observação, participação, regência e reflexão. Isso ajuda a não transformar um episódio breve em julgamento geral sobre a turma, a escola ou o professor. Em vez de tentar comentar tudo o que viu, escolha um recorte verificável e mostre por que ele é relevante para sua formação docente.'
 elif tag=='mec':
  field='Nos cursos de graduação voltados ao campo profissional, o relatório fica mais forte quando cada atividade é ligada a uma função real do setor, a um procedimento observado e a uma competência do curso. Isso evita textos genéricos sobre aprendizado e aproxima o relato da rotina concreta do estágio, com limites, resultados e dúvidas que realmente apareceram na experiência.'
 elif tag=='priv':
  field='Sempre avalie a proteção de dados antes de escrever. Um relatório acadêmico pode descrever processos, rotinas e aprendizados, mas não autoriza automaticamente a divulgação de nomes, prontuários, documentos internos, fotografias ou dados singulares. Quanto mais sensível o campo, mais importante é trabalhar com descrições agregadas e informações estritamente necessárias.'
 else:
  field='A qualidade do relatório depende de coerência entre documentos, experiência realizada e análise escrita. Por isso, o primeiro passo não é escolher frases bonitas, e sim reunir plano de atividades, registros, devolutivas e regras do curso. Quando essa base está organizada, o estudante escreve com mais segurança e reduz contradições entre texto, horas, datas e anexos.'
 
 sec1=f'<h2>Plano diário de campo e critérios de observação</h2><p>{e(a)}</p><p>{field}</p><p>Um plano diário de campo ajuda a transformar o estágio em material de escrita. Em vez de depender da memória, registre data, objetivo do encontro, atividade acompanhada, pessoas por função, o que realmente aconteceu, dúvida que surgiu e qual documento pode confirmar a informação. Quando o curso pede observação, acrescente um critério: interação, sequência da aula, fluxo do setor, atendimento, segurança, instrumentos usados ou outro elemento compatível com a atividade. Esse cuidado melhora a qualidade do texto final e reduz o risco de preencher lacunas com inferências genéricas.</p>'
 
 sec2=f'<h2>Da experiência ao texto acadêmico</h2><p>{e(b)}</p><p>Para escrever bem, vale separar três camadas. A primeira é descritiva: o que ocorreu, em que contexto e com qual objetivo. A segunda é analítica: por que esse episódio é importante para a formação e o que ele mostra sobre o campo de estágio. A terceira é avaliativa: quais limites, dificuldades, escolhas metodológicas ou aprendizados surgiram. Quando essas camadas se misturam em uma única frase, o texto perde clareza. Ao reorganizar o rascunho, tente localizar onde você está apenas narrando fatos e onde já está interpretando o que eles significam.</p><p>Outra medida útil é comparar o rascunho com o manual do curso. Muitos alunos escrevem um bom relato, mas deixam de fora itens formais como objetivos, caracterização do campo, referência normativa, anexos ou identificação do período. A conferência estrutural, feita ainda no meio do processo, economiza tempo na reta final.</p>'
 
 sec3=f'<h2>Critérios de qualidade para revisar antes da entrega</h2><p>{e(c)}</p><p>Um relatório consistente costuma atender a pelo menos cinco critérios: fidelidade à experiência, clareza de organização, adequação ao manual institucional, proteção de dados e coerência entre texto e documentos. Se uma informação depender de memória vaga, sinalize a necessidade de conferir. Se um parágrafo estiver muito amplo, tente responder a três perguntas: qual atividade foi realizada, qual evidência sustenta a descrição e o que isso revela para a formação? Quando uma frase não responde a nenhuma dessas perguntas, ela tende a soar ornamental.</p><p>Na revisão final, leia o texto como se você fosse o professor que precisa entender rapidamente o estágio realizado. Verifique se datas, nomes de setores, objetivos e anexos estão alinhados. Por fim, marque as referências citadas no corpo do texto e confira se todas aparecem na lista final.</p>'
 
 sec4='<h2>Erros comuns que atrasam a finalização</h2><p>Entre os erros mais frequentes estão a redação apressada da introdução antes de entender o recorte do relatório, a repetição de modelos sem adaptação ao estágio real, a ausência de ligação entre atividade e objetivo, a falta de conferência de dados sensíveis e a crença de que um texto grande resolve problemas de conteúdo. O aluno pode escrever muito e ainda assim deixar sem resposta o que realmente importa para o avaliador. Outro erro recorrente é ignorar a devolutiva do professor e apenas corrigir detalhes de português, quando a observação recebida pedia aprofundamento conceitual ou reorganização do desenvolvimento.</p><p>Também merece atenção o uso de exemplos prontos encontrados na internet. Modelos são úteis como referência de seções e ordem de apresentação, mas não podem substituir a autoria do estudante. O caminho seguro é usar o exemplo para entender a estrutura e, depois, preencher cada parte com seus registros reais.</p>'
 
 sec5='<h2>Como este portal ajuda o estudante em 2026 e 2027</h2><p>O portal foi estruturado para responder tanto a buscas informacionais quanto a buscas comerciais. Por isso, páginas como <a href="/comprar-relatorio-de-estagio/">comprar relatório de estágio</a> explicam o que de fato é oferecido: orientação, revisão, organização e apoio ao desenvolvimento do texto próprio do estudante. Outras páginas aprofundam cursos, etapas e documentos. A ideia é que o aluno encontre em um único ambiente o mapa do processo de escrita, os cuidados éticos, um canal de atendimento e materiais de apoio.</p><p>Se a sua necessidade for imediata, a recomendação é combinar três frentes: use o <a href="/checklist/">checklist de revisão</a>, veja o <a href="/mapa-do-site/">mapa do site</a> para localizar guias específicos do curso e registre a dúvida central no formulário de atendimento. Quanto mais objetivo for o pedido inicial, mais fácil fica avaliar escopo, prazo e prioridades.</p>'
 
 sec6='<h2>Perguntas que vale levar ao professor orientador ou supervisor</h2><p>Em muitos casos, a diferença entre um relatório aceitável e um relatório muito bom está na qualidade das perguntas feitas durante o processo. Pergunte quais critérios de avaliação têm maior peso, se há preferência por organização cronológica ou temática, quais documentos precisam acompanhar o texto, se determinadas informações do campo podem ser divulgadas e como tratar mudanças no plano de atividades. Quando a devolutiva já existe, transforme cada comentário em pergunta operacional: o que precisa ser aprofundado, onde a relação teoria-prática ficou fraca e qual parte do texto merece revisão prioritária.</p><p>Uma assessoria séria não substitui esse diálogo institucional. Ela ajuda o estudante a preparar melhor as perguntas e a interpretar as exigências do curso com mais clareza.</p>'
 
 sec7='<h2>Roteiro de ação para os próximos dias</h2><p>Se você está começando, reúna manual, plano de atividades, diário de campo e material de apoio. Se já tem um rascunho, destaque trechos fortes e lacunas. No primeiro dia, organize documentos e identifique o recorte do estágio. No segundo, revise objetivos e estrutura. No terceiro, desenvolva a análise a partir das atividades mais significativas. Depois, faça uma rodada de revisão técnica: referências, anexos, ortografia, proteção de dados e coerência entre datas e carga horária. Esse roteiro simples costuma funcionar melhor do que tentar escrever tudo de uma vez.</p><p>Para uma orientação mais direta, você pode usar a página de <a href="/contato/">contato</a>, consultar a página de <a href="/quanto-custa-assessoria/">preços</a> e, se preferir atendimento rápido, abrir a conversa pelo <a href="'+WHATS+'" target="_blank" rel="noopener">WhatsApp</a>. A meta do portal em '+years+' é justamente deixar claro o caminho entre a dúvida inicial do aluno e a versão final do relatório.</p>'
 
 faq='<div class="expanded"><details><summary>Dá para usar modelo pronto?</summary><p>Modelo pode servir como referência de estrutura, títulos e sequência das seções. O conteúdo, contudo, precisa refletir o estágio real do próprio estudante e as exigências do curso.</p></details><details><summary>Quando vale pedir revisão?</summary><p>A revisão é mais eficiente quando o aluno já possui rascunho, devolutiva do professor ou dúvidas objetivas sobre coerência, referências, ABNT, organização e clareza do desenvolvimento.</p></details><details><summary>Como evitar generalismo?</summary><p>Use episódios observáveis, objetivos claros, documentos do curso e perguntas específicas. Em vez de afirmar que a experiência foi importante, explique em que situação, em qual atividade e por qual razão ela foi relevante.</p></details></div>'
 return ''.join([sec1,sec2,sec3,sec4,support_block(slug),sec5,sec6,sec7,faq])

def article(slug,a,b,c,extended):
 f=ROOT/'editorial'/f'{slug}.md'
 if f.exists():
  return '<section class="editorial-text">'+markup(f.read_text())+'</section>'+support_block(slug)+extended+refs(slug)
 if slug in TAGS and slug in {r[0] for r in rows}:
  return f'<section class="editorial-text"><h2>O recorte da experiência</h2><p>{e(a)}</p><h2>Da prática à análise: exemplo comentado</h2><p>{e(b)}</p><h2>Conferência antes de escrever</h2><p>{e(c)}</p></section>'+refs(slug)
 return f'<section class="editorial-text"><h2>O que considerar</h2><p>{e(a)}</p><h2>Como organizar</h2><p>{e(b)}</p><h2>Próximo passo</h2><p>{e(c)}</p></section>'+extended+support_block(slug)+refs(slug)
