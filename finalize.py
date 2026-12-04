"""Apply brand and verified business metadata to generated pages."""
from bs4 import BeautifulSoup
from html import escape
from pathlib import Path
import hashlib, json, re, textwrap, xml.etree.ElementTree as ET
EMAIL='contato@relatorioestagio.com.br'
PHONE='+55 41 98501-5756'
WA='https://wa.me/5541985015756'
ADDRESS='Praia de Botafogo, 300, C56, sala 28, Botafogo, Rio de Janeiro – RJ, CEP 22250-905, Brasil'
TEAM=[('Tatiane Regiane da Silva','Advogada','Área jurídica','Leitura de orientações institucionais, organização de dúvidas sobre documentos e responsabilidades das partes no estágio, dentro do escopo contratado.'),('Aloísio Fernandes dos Santos','Contador','Contabilidade','Orientação na organização de registros, análise de rotinas contábeis e apresentação das atividades efetivamente desenvolvidas no campo.'),('Pedro Rodrigues Sampaio','Pedagogo','Pedagogia','Apoio à organização das observações, planejamento didático, regência e reflexão sobre a prática docente.'),('Talita Ferreira de Souza','Tecnologista','Tecnologia','Orientação na documentação de processos, atividades técnicas e critérios de organização de relatos de experiência profissional.'),('Júlio Schneider Campão','Engenheiro','Engenharia','Apoio à estruturação de relatos técnicos, descrição de processos, delimitação de atividades e análise de evidências autorizadas.')]
# This is a set of small custom vector diagrams, not photos or fake evidence.
PALETTES=[('#f8eddf','#7d3c42','#b9502d','#61754b'),('#f6e5d4','#4c273e','#c86b3c','#68774e'),('#eee9d9','#4e3146','#b84b31','#7b823e'),('#f2e3cf','#542438','#b65b34','#526b4e')]
def art(slug,title,category):
 seed=int(hashlib.sha256(slug.encode()).hexdigest()[:12],16); bg,ink,accent,green=PALETTES[seed%len(PALETTES)]; idx=seed%5
 label=title.split(':')[0]; lines=textwrap.wrap(label, width=32)[:3]; labelsvg=''.join(f'<text x="36" y="{54+i*26}" font-size="22" font-family="Arial,sans-serif" font-weight="700" fill="{ink}">{escape(line)}</text>' for i,line in enumerate(lines))
 # motif varies by content family and slug
 if category=='Por curso':
  subject=slug
  if any(k in subject for k in ['pedag','escolar','aula','regencia','infantil','fundamental','eja','alfabet','ensino','letras','historia','geografia','matematica','biologia','inclusao','coordenacao','politico']):
   motif=f'<rect x="345" y="105" width="250" height="151" rx="6" fill="{green}"/><path d="M372 140h158m-158 25h112m-112 25h145" stroke="{bg}" stroke-width="6" stroke-linecap="round"/><path d="M365 269h207" stroke="{ink}" stroke-width="10"/><circle cx="404" cy="232" r="17" fill="{accent}"/><circle cx="500" cy="232" r="17" fill="#e4bb69"/>'
  elif any(k in subject for k in ['enferm','farmacia','fisioterapia','nutricao','biomed','psicologia','social','fisica']):
   motif=f'<rect x="355" y="92" width="210" height="200" rx="20" fill="#fff9ed"/><rect x="433" y="108" width="60" height="65" rx="8" fill="{accent}"/><path d="M463 120v40m-20-20h40" stroke="white" stroke-width="9"/><path d="M378 206h163m-163 24h120m-120 24h145" stroke="{green}" stroke-width="8" stroke-linecap="round"/>'
  elif any(k in subject for k in ['tecnologia','software','ads','engenharia']):
   motif=f'<rect x="333" y="100" width="267" height="173" rx="12" fill="{ink}"/><rect x="349" y="118" width="235" height="132" rx="4" fill="#fff9ed"/><path d="m410 154-27 24 27 25m99-49 27 24-27 25m-37-62-22 77" stroke="{accent}" stroke-width="8" fill="none" stroke-linecap="round"/><path d="M405 289h124" stroke="{green}" stroke-width="12" stroke-linecap="round"/>'
  else:
   motif=f'<rect x="344" y="94" width="242" height="198" rx="10" fill="#fff9ed"/><path d="M376 252v-42h37v42m17 0v-80h37v80m17 0v-116h37v116" fill="{green}"/><path d="M375 153l45-24 42 14 76-32" stroke="{accent}" stroke-width="8" fill="none" stroke-linecap="round"/>'
 elif category=='Documentação':
  motif=f'<rect x="350" y="92" width="207" height="218" rx="10" fill="#fff9ed" stroke="{ink}" stroke-width="3"/><path d="M376 134h149m-149 32h149m-149 32h110m-110 32h132" stroke="{ink}" stroke-width="7" opacity=".6" stroke-linecap="round"/><circle cx="542" cy="267" r="34" fill="{green}"/><path d="m528 267 10 10 19-21" stroke="white" stroke-width="7" fill="none" stroke-linecap="round"/>'
 elif category=='Atendimento':
  motif=f'<rect x="347" y="93" width="248" height="108" rx="24" fill="{ink}"/><path d="m395 190-15 30 52-25" fill="{ink}"/><circle cx="410" cy="145" r="8" fill="#fff9ed"/><circle cx="471" cy="145" r="8" fill="#fff9ed"/><circle cx="532" cy="145" r="8" fill="#fff9ed"/><rect x="387" y="231" width="201" height="53" rx="12" fill="{green}"/><path d="m413 257 10 10 23-24" stroke="white" stroke-width="7" fill="none"/>'
 else:
  motif=f'<g transform="rotate({[-7,3,-3,7,0][idx]} 455 197)"><rect x="346" y="87" width="220" height="216" rx="6" fill="#fff9ed"/><rect x="368" y="108" width="108" height="17" rx="4" fill="{accent}"/><path d="M369 150h173m-173 27h148m-148 27h173m-173 27h120" stroke="{ink}" stroke-width="7" opacity=".6" stroke-linecap="round"/></g><circle cx="554" cy="270" r="31" fill="{green}"/><path d="m540 270 9 10 17-20" stroke="white" stroke-width="7" fill="none" stroke-linecap="round"/>'
 # unique topic labels, positioning and palette; use readable Portuguese labels
 x=40+seed%75; y=214+seed%20
 return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 360" width="640" height="360" role="img"><title>{escape(title)}</title><rect width="640" height="360" fill="{bg}"/><path d="M0 310 Q{x+120} {y} 640 312V360H0Z" fill="{green}" opacity=".15"/><circle cx="600" cy="20" r="120" fill="{accent}" opacity=".13"/>{labelsvg}<path d="M38 147h{130+seed%75}" stroke="{accent}" stroke-width="5" stroke-linecap="round"/><text x="38" y="327" font-family="Arial,sans-serif" font-size="13" font-weight="700" fill="{ink}" letter-spacing="1">GUIA DE ESTÁGIO</text>{motif}</svg>'

def finalize(out,pages,base):
 assets=out/'assets'; lookup={p[0]:(p[1],p[2]) for p in pages}; lookup.update({'professores':('Equipe de orientação acadêmica','Institucional'),'relatorios-de-atendimento':('Relatórios de atendimento','Atendimento')})
 for slug,(title,cat) in lookup.items(): (assets/(slug+'.svg')).write_text(art(slug,title,cat),encoding='utf8')
 special={'como-fazer-relatorio-de-estagio':'hero-orientacao.webp','pedagogia':'hero-pedagogia.webp','quanto-custa-assessoria':'hero-precos.webp'}
 # New routes based on the existing layout, not an iframe or separate site.
 home=BeautifulSoup((out/'index.html').read_text(),'html.parser')
 def newpage(slug,title,desc,body):
  s=BeautifulSoup(str(home),'html.parser');s.title.string=title+' | Relatório Estágio Pronto';s.select_one('meta[name=description]')['content']=desc;s.main.clear();s.main.append(BeautifulSoup(body,'html.parser'));s.select_one('link[rel=canonical]')['href']=base+'/'+slug+'/';s.select_one('meta[property="og:title"]')['content']=title;s.select_one('meta[property="og:description"]')['content']=desc;s.select_one('meta[property="og:url"]')['content']=base+'/'+slug+'/';d=out/slug;d.mkdir(exist_ok=True);(d/'index.html').write_text(str(s),encoding='utf8')
 profiles=''.join(f'<article class="profile"><span class="profile-initial" aria-hidden="true">{escape(n[0]+n.split()[-1][0])}</span><div><h2>{escape(n)}</h2><p class="profile-role">{escape(role)} · {escape(area)}</p><p>Mais de 15 anos de atuação profissional, conforme informação da equipe.</p><p><strong>Área de apoio proposta:</strong> {escape(desc)}</p></div></article>' for n,role,area,desc in TEAM)
 newpage('professores','Professores e equipe de orientação acadêmica','Conheça as cinco áreas profissionais da equipe de orientação de relatórios de estágio.','<article class="article narrow"><div class="crumb"><a href="/">Início</a> / Equipe</div><h1>Professores e equipe de orientação</h1><p class="standfirst">Cinco áreas profissionais para acompanhar as necessidades acadêmicas do estudante.</p><figure><img src="/assets/professores.svg" width="640" height="360" alt="Ilustração editorial da equipe de orientação"></figure>'+profiles+'<h2>Como acontece o acompanhamento</h2><p>O atendimento é definido pela área do curso, pelos registros de estágio e pela demanda do estudante. A equipe pode orientar a organização da escrita, a leitura crítica e a revisão, respeitando o manual da instituição. O professor orientador oficial e o supervisor de campo continuam responsáveis pelas atribuições institucionais. Eventual contato com eles depende da autorização do estudante e da concordância do profissional.</p><p><a class="btn" href="/contato/">Solicitar orientação</a></p></article>')
 newpage('relatorios-de-atendimento','Relatórios de atendimento e acompanhamento','Organize uma solicitação de orientação acadêmica e gere um resumo pessoal de atendimento para encaminhamento.','<article class="article narrow"><div class="crumb"><a href="/">Início</a> / Atendimento</div><h1>Relatórios de atendimento</h1><p class="standfirst">Organize a solicitação, registre as dúvidas e acompanhe os próximos passos.</p><figure><img src="/assets/relatorios-de-atendimento.svg" width="640" height="360" alt="Ilustração sobre atendimento e acompanhamento acadêmico"></figure><p>Use o formulário para preparar um resumo pessoal. Ele não é comprovante de atendimento realizado, contrato, protocolo oficial nem validação de estágio. A equipe confirma a disponibilidade, o escopo e o prazo pelo canal de contato.</p><form id="attendanceplan" class="form"><div class="fields"><label>Curso<input name="course" required maxlength="100"></label><label>Etapa<select name="stage"><option>Planejamento</option><option>Relatório em elaboração</option><option>Revisão</option><option>Devolutiva do professor</option></select></label></div><label>Dúvida principal<textarea name="issue" required maxlength="1000" rows="3"></textarea></label><button class="btn" type="submit">Gerar resumo pessoal</button><p id="attendancestatus" role="status"></p></form><p>Assessoria a partir de R$ 600; assessoria completa a partir de R$ 700. <a href="/quanto-custa-assessoria/">Confira preços e escopo.</a></p><p><a class="btn" href="/contato/">Encaminhar solicitação</a></p><p><a href="/conta/">Consultar área de acompanhamento (ambiente de demonstração)</a></p></article>')
 # update XML and search, visible navigation and metadata
 ns='http://www.sitemaps.org/schemas/sitemap/0.9'; ET.register_namespace('',ns); tree=ET.parse(out/'sitemap.xml'); root=tree.getroot()
 for slug in ['professores','relatorios-de-atendimento']:
  u=ET.SubElement(root,'{'+ns+'}url');ET.SubElement(u,'{'+ns+'}loc').text=base+'/'+slug+'/'
 tree.write(out/'sitemap.xml',encoding='utf-8',xml_declaration=True)
 search=json.loads((assets/'search.json').read_text());search.extend({'title':lookup[x][0],'url':'/'+x+'/','category':lookup[x][1],'description':lookup[x][0]} for x in ['professores','relatorios-de-atendimento']);(assets/'search.json').write_text(json.dumps(search,ensure_ascii=False))
 organization={'@type':'Organization','@id':base+'/#organization','name':'Relatório Estágio Pronto','url':base+'/','logo':{'@type':'ImageObject','url':base+'/assets/icon-brand.webp','width':256,'height':256},'email':EMAIL,'telephone':'+5541985015756','address':{'@type':'PostalAddress','streetAddress':'Praia de Botafogo, 300, C56, sala 28','addressLocality':'Rio de Janeiro','addressRegion':'RJ','postalCode':'22250-905','addressCountry':'BR'},'contactPoint':{'@type':'ContactPoint','contactType':'atendimento ao estudante','telephone':'+5541985015756','email':EMAIL,'availableLanguage':'pt-BR'}}
 def fragment(s,html):return BeautifulSoup(html,'html.parser')
 for f in out.rglob('*.html'):
  s=BeautifulSoup(f.read_text(),'html.parser'); slug='' if f==out/'index.html' else '404' if f.name=='404.html' else f.parent.name
  brand=s.select_one('.brand');brand.clear();brand.append(fragment(s,'<img class="brandlogo" src="/assets/logo-brand.webp" width="720" height="240" alt="Relatório Estágio Pronto — orientação acadêmica">'))
  for a in s.select('link[rel=icon], link[rel=apple-touch-icon]'):a.decompose()
  s.head.append(fragment(s,'<link rel="icon" href="/assets/favicon.png" type="image/png" sizes="64x64"><link rel="apple-touch-icon" href="/assets/apple-touch-icon.png" sizes="180x180"><meta name="referrer" content="strict-origin-when-cross-origin">'))
  s.select_one('meta[name=theme-color]')['content']='#542438';s.select_one('meta[name="twitter:card"]')['content']='summary_large_image'
  canonical=s.select_one('link[rel=canonical]')['href'];img=('/assets/'+special.get(slug,slug+'.svg')) if slug in lookup else '/assets/hero-orientacao.webp';s.select_one('meta[property="og:image"]')['content']=base+img
  for pic in s.select('img[src]'):
   src=pic['src']; stem=Path(src).stem
   if stem in lookup and src.endswith('.svg'):
    pic['alt']=lookup[stem][0]+' — ilustração editorial';
   elif 'hero-' in stem:pic['alt']={'hero-orientacao':'Organização e planejamento de um relatório de estágio','hero-precos':'Orientação acadêmica e opções de atendimento','hero-pedagogia':'Observação de práticas pedagógicas em sala de aula'}.get(stem,'Ilustração editorial')
   if src.endswith('.webp') and 'hero-' in stem:pic['width']='960';pic['height']='540';pic['decoding']='async'
  # Make contact data available in the footer, without inventing registration numbers or opening hours.
  footer=s.select_one('.footergrid');footer.append(fragment(s,f'<div class="footercontact"><h3>Contato</h3><a href="mailto:{EMAIL}">{EMAIL}</a><a href="{WA}" target="_blank" rel="noopener">WhatsApp: {PHONE}</a><address>{ADDRESS}</address></div>'))
  for target in ['.subnav .wrap','#menu nav']:
   nav=s.select_one(target);nav.append(fragment(s,'<a href="/quanto-custa-assessoria/">Preços</a><a href="/professores/">Professores</a><a href="/relatorios-de-atendimento/">Atendimento</a>'))
  footer.select_one('div:nth-of-type(3)').append(fragment(s,'<a href="/quanto-custa-assessoria/">Preços</a><a href="/professores/">Professores</a><a href="/relatorios-de-atendimento/">Relatórios de atendimento</a>'))
  if slug=='mapa-do-site':s.main.append(fragment(s,'<section class="mapgroup"><h2>Equipe e atendimento</h2><a href="/professores/">Professores e equipe</a><br><a href="/relatorios-de-atendimento/">Relatórios de atendimento</a></section>'))
  if slug in ['contato','sobre']:s.main.append(fragment(s,f'<section class="narrow businessdetails"><h2>Contato e endereço</h2><p>E-mail: <a href="mailto:{EMAIL}">{EMAIL}</a><br>WhatsApp: <a href="{WA}">{PHONE}</a></p><address>{ADDRESS}</address><p>Consulte a equipe sobre a modalidade e a disponibilidade do atendimento.</p></section>'))
  if slug=='privacidade':s.main.append(fragment(s,f'<section class="narrow"><h2>Contato de privacidade e WhatsApp</h2><p>O formulário público prepara uma mensagem no dispositivo e abre o WhatsApp. O envio só ocorre quando o usuário confirma no aplicativo. Evite dados sensíveis e de terceiros. Para dúvidas sobre dados pessoais, escreva a <a href="mailto:{EMAIL}">{EMAIL}</a>. A política definitiva deve identificar o controlador e os prazos de retenção antes do lançamento comercial.</p></section>'))
  if slug=='':
   form=s.select_one('#leadform'); section=s.new_tag('section',attrs={'class':'quick-contact','id':'orcamento'});section.append(fragment(s,'<div><span class="kicker">ATENDIMENTO 2026 / 2027</span><h2>Conte o que você precisa</h2><p>Orientação a partir de R$ 600 e assessoria completa a partir de R$ 700. Converse diretamente pelo WhatsApp.</p><a href="/professores/">Conheça a equipe</a> · <a href="/quanto-custa-assessoria/">Veja os preços</a></div>'));section.append(form.extract());s.select_one('.hero').insert_after(section)
   # Preserve layout without duplicated form in lower contact section.
  for form in s.select('#leadform'):
   form.append(fragment(s,f'<noscript><p>Para atendimento direto, <a href="{WA}">abra o WhatsApp</a>.</p></noscript>'))
  # Metadata matches visible page content. No ratings, fabricated reviews, dates, claims or credentials.
  old=s.select_one('script[type="application/ld+json"]'); previous=json.loads(old.string); page=previous['@graph'][1];page.update({'@id':canonical+'#page','name':s.select_one('h1').get_text(' ',strip=True),'url':canonical,'inLanguage':'pt-BR','description':s.select_one('meta[name=description]')['content'],'isPartOf':{'@id':base+'/#website'}})
  if slug in ['professores','relatorios-de-atendimento']:page={'@type':'WebPage','@id':canonical+'#page','url':canonical,'name':lookup[slug][0],'description':s.select_one('meta[name=description]')['content'],'inLanguage':'pt-BR','isPartOf':{'@id':base+'/#website'}}
  if page.get('@type')=='Article':page.update({'publisher':{'@id':base+'/#organization'},'author':{'@id':base+'/#organization'},'image':base+img})
  graph=[organization,{'@type':'WebSite','@id':base+'/#website','name':'Relatório Estágio Pronto','url':base+'/','publisher':{'@id':base+'/#organization'},'inLanguage':'pt-BR'},page]
  if slug and slug not in ['404','conta']:graph.append({'@type':'BreadcrumbList','itemListElement':[{'@type':'ListItem','position':1,'name':'Início','item':base+'/'},{'@type':'ListItem','position':2,'name':page['name'],'item':canonical}]})
  if slug=='quanto-custa-assessoria':
   graph.append({'@type':'Service','name':'Orientação de relatório de estágio','provider':{'@id':base+'/#organization'},'url':canonical,'areaServed':{'@type':'Country','name':'Brasil'},'hasOfferCatalog':{'@type':'OfferCatalog','name':'Assessoria acadêmica','itemListElement':[{'@type':'Offer','name':'Assessoria','priceSpecification':{'@type':'PriceSpecification','minPrice':600,'priceCurrency':'BRL'}},{'@type':'Offer','name':'Assessoria completa','priceSpecification':{'@type':'PriceSpecification','minPrice':700,'priceCurrency':'BRL'}}]}})
  old.string=json.dumps({'@context':'https://schema.org','@graph':graph},ensure_ascii=False).replace('</','<\\/')
  f.write_text(str(s),encoding='utf8')
