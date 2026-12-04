from pathlib import Path
from bs4 import BeautifulSoup, Comment
import json, re, xml.etree.ElementTree as ET
from html import escape

BASE = 'https://relatorioestagiopronto.com.br'
WA = 'https://wa.me/5541985015756'
ORG = BASE + '/#organization'
EXT = 'projetos-de-extensao'
TITLE = 'Projetos de extensão universitária: assessoria e planejamento'
DESC = 'Planeje sua atividade de extensão em 2026 e 2027. Exemplos por curso, fontes da UFPR, UFRJ e USP e orientação para o relatório próprio.'
PRIORITY = {
 '': ('Assessoria de relatório de estágio supervisionado | REP', 'Assessoria para seu relatório de estágio, com orientação e revisão do seu texto. Planos a partir de R$ 600. Converse com a equipe pelo WhatsApp.'),
 'assessoria': ('Assessoria de relatório de estágio: orientação individual', 'Organize o estágio realizado, o diário de campo e seu próprio relatório com orientação acadêmica. Compare os planos e solicite orçamento.'),
 'comprar-relatorio-de-estagio': ('Comprar relatório de estágio? Conheça a assessoria acadêmica', 'Procurando comprar relatório de estágio? Conheça a orientação para desenvolver seu próprio texto, com escopo, preços e atendimento individual.'),
 'relatorio-de-estagio-supervisionado-pronto': ('Relatório de estágio supervisionado pronto: roteiro e modelo', 'Confira um roteiro de referência para seu relatório de estágio supervisionado, com estrutura, análise das atividades reais e orientações de escrita.'),
 'quanto-custa-assessoria': ('Preço da assessoria de relatório de estágio | R$ 600 e R$ 700', 'Compare assessoria a partir de R$ 600 e assessoria completa a partir de R$ 700. Simule o valor inicial e confirme o orçamento com a equipe.'),
 'pedagogia': ('Relatório de estágio em Pedagogia: observação e regência', 'Organize observação, regência, diário de campo e análise pedagógica no seu relatório de estágio. Veja exemplos e orientação por etapa.'),
 'como-fazer-relatorio-de-estagio': ('Como fazer relatório de estágio supervisionado: guia prático', 'Aprenda a estruturar seu relatório de estágio com objetivos, atividades, análise crítica, conclusão e referências. Confira os passos de revisão.'),
 'diario-de-campo-estagio': ('Diário de campo de estágio: roteiro, critérios e exemplos', 'Planeje os registros de estágio com objetivos, critérios de observação e reflexão. Use o planejador gratuito e organize suas atividades reais.'),
 'revisao-relatorio-de-estagio': ('Revisão de relatório de estágio: texto, ABNT e devolutiva', 'Receba orientação para revisar seu próprio relatório de estágio, conferir a formatação e trabalhar os comentários do professor.'),
 EXT: (TITLE, DESC),
}
FORM = '''<form id="leadform" class="form lead-commercial" method="get" action="https://wa.me/5541985015756"><h2>Conte o que você precisa</h2><p class="lead-subtitle">Uma proposta para o seu curso e seu prazo.</p><label>Qual é o seu curso?<input name="course" placeholder="Ex.: Pedagogia, Enfermagem, ADS" required maxlength="100" disabled></label><fieldset class="choose-service"><legend>Escolha o atendimento</legend><label><input type="radio" name="service" value="Assessoria" checked disabled><span><strong>Assessoria</strong><small>A partir de R$ 600</small></span></label><label><input type="radio" name="service" value="Assessoria completa" disabled><span><strong>Assessoria completa</strong><small>A partir de R$ 700</small></span></label><label><input type="radio" name="service" value="Projetos de extensão" disabled><span><strong>Projeto de extensão</strong><small>Orçamento individual</small></span></label></fieldset><div class="fields"><label>Etapa atual<select name="stage" disabled><option>Vou começar</option><option>Tenho anotações</option><option>Já escrevi parte do texto</option><option>Recebi devolutiva do professor</option></select></label><label>Prazo de entrega<input type="date" name="deadline" disabled></label></div><label>Seu nome<input name="name" autocomplete="given-name" maxlength="100" required disabled></label><label>O que falta no seu trabalho? <span class="optional">(opcional)</span><textarea name="message" rows="2" maxlength="1000" placeholder="Conte sua dúvida, sem dados pessoais de terceiros." disabled></textarea></label><div class="lead-summary"><span>Referência inicial</span><output id="leadestimate" aria-live="polite">R$ 600,00</output></div><button class="btn" type="submit" disabled>Solicitar proposta pelo WhatsApp</button><small>Você revisa a mensagem antes de enviar. <a href="/privacidade/">Privacidade</a>.</small><p class="status" role="status"></p><a class="direct-contact" href="https://wa.me/5541985015756" target="_blank" rel="noopener noreferrer">Prefiro conversar direto com um atendente →</a></form>'''
CSS = '''
:root{--control-radius:3px}.btn,.plan,.quote,.form,.lead-commercial,.steps article,.commercial-hero img,.coursegrid a,.commercial-faq details,.servicebox,.sidebox,.toolbox,.profile,.mapgroup,.pricingcards article,.guide-links a,.pricechips span,.herochips span,.pricehint,.contactstrip span,.contactstrip a,input,select,textarea{border-radius:var(--control-radius)!important}.commercial-section,.commercial-hero{border-radius:0!important}.lead-commercial{padding:24px}.lead-commercial h2{margin-bottom:4px}.lead-subtitle{font-size:14px;color:#635c55;margin-bottom:18px}.choose-service{padding:0;border:0;margin:0 0 15px;min-width:0}.choose-service legend{font-size:14px;font-weight:bold;margin-bottom:7px}.choose-service label{display:flex;gap:10px;align-items:center;border:1px solid #ded7cc;padding:10px;margin:0 0 6px;border-radius:3px;cursor:pointer}.choose-service label:has(input:checked){border-color:#873e2c;background:#faf1e8}.choose-service input[type=radio]{appearance:auto;width:18px;min-height:0;margin:0;accent-color:#873e2c}.choose-service small{margin:2px 0 0;font-weight:normal}.optional{font-weight:normal;color:#6a635b}.lead-summary{display:flex;justify-content:space-between;align-items:center;border-top:1px solid var(--line);padding:12px 0;gap:10px}.lead-summary output{font-weight:bold;color:var(--accent);font-size:20px}.direct-contact{display:block;text-align:center;font-weight:700;border-top:1px solid var(--line);padding-top:12px;margin-top:12px;font-size:14px}.trust-intro{border-left:3px solid var(--accent);padding:0 0 0 13px;margin:16px 0;color:#49423c;font-size:15px}.trust-intro strong{display:block;color:#44243a}.extension-promo{display:grid;grid-template-columns:1fr 1fr;align-items:center;gap:25px}.extension-promo img{width:100%;height:auto}.extension-promo p{max-width:55ch}.extension-nav{white-space:nowrap}.commercial-nav{gap:18px}.commercial-nav nav{gap:14px}.commercial-nav .brand img{max-width:205px}@media(min-width:681px) and (max-width:1050px){.commercial-nav{flex-wrap:wrap;gap:10px}.commercial-nav nav{flex-wrap:wrap;gap:10px}}@media(max-width:680px){.lead-commercial{padding:16px}.extension-promo{grid-template-columns:1fr}.choose-service label{padding:9px}.lead-summary output{font-size:18px}}'''
JS = '''const lead=document.getElementById('leadform');if(lead){lead.querySelectorAll('input,select,textarea,button').forEach(el=>el.disabled=false);const updateLead=()=>{const service=lead.elements.service.value;document.getElementById('leadestimate').textContent=service==='Projetos de extensão'?'A combinar':(service==='Assessoria completa'?700:600).toLocaleString('pt-BR',{style:'currency',currency:'BRL'});};lead.addEventListener('change',updateLead);if(location.hash==='#completa')lead.elements.service.value='Assessoria completa';if(new URLSearchParams(location.search).get('servico')==='extensao')lead.elements.service.value='Projetos de extensão';updateLead();lead.addEventListener('submit',ev=>{ev.preventDefault();const d=new FormData(lead);const m=['Olá! Gostaria de uma proposta de orientação.','Nome: '+d.get('name'),'Curso: '+d.get('course'),'Serviço: '+d.get('service'),'Etapa: '+d.get('stage'),'Prazo: '+(d.get('deadline')||'A combinar'),'Dúvida: '+(d.get('message')||'A combinar')].join('\\n');const url='https://wa.me/5541985015756?text='+encodeURIComponent(m);window.open(url,'_blank','noopener');lead.querySelector('.status').textContent='Confira a mensagem no WhatsApp antes de enviar.';});}
'''

def fragment(markup):
    return BeautifulSoup(markup, 'html.parser')

def meta(s, attr, key, value):
    t = s.head.find('meta', attrs={attr:key})
    if t is None:
        t=s.new_tag('meta', attrs={attr:key});s.head.append(t)
    t['content']=value

def apply(out):
    out=Path(out); assets=out/'assets'
    image='projetos-de-extensao.svg'
    (assets/image).write_text('''<svg xmlns="http://www.w3.org/2000/svg" width="640" height="360" viewBox="0 0 640 360" role="img"><title>Projetos de extensão: universidade e comunidade</title><rect width="640" height="360" fill="#f8efe0"/><path d="M0 290h640v70H0z" fill="#d8d8b4"/><rect x="36" y="35" width="245" height="290" fill="#fffaf0" stroke="#633747" stroke-width="3"/><path d="M62 86h185M62 116h145M62 146h175" stroke="#633747" stroke-width="7"/><rect x="64" y="188" width="29" height="29" fill="#63774b"/><path d="m69 201 7 7 13-15" stroke="white" fill="none" stroke-width="4"/><path d="M108 200h136M108 234h100" stroke="#b65038" stroke-width="6"/><path d="M281 180h75m-18-18 18 18-18 18" stroke="#b65038" stroke-width="8" fill="none"/><path d="m365 105 99-53 99 53z" fill="#633747"/><path d="M382 119h164v102H382z" fill="#c26a4b"/><path d="M401 140h30v70h-30zm47 0h30v70h-30zm47 0h30v70h-30z" fill="#fffaf0"/><circle cx="390" cy="252" r="18" fill="#633747"/><circle cx="461" cy="246" r="18" fill="#63774b"/><circle cx="532" cy="252" r="18" fill="#b65038"/><path d="M365 314v-18a25 25 0 0150 0v18m20 0v-24a26 26 0 0152 0v24m20 0v-18a25 25 0 0150 0v18" stroke="#633747" stroke-width="6" fill="none"/></svg>''',encoding='utf8')
    home=fragment((out/'index.html').read_text()); ext=fragment(str(home)); ext.main.clear()
    content=(Path(__file__).parent/'extension.html').read_text()
    ext.main.append(fragment(f'<div class="crumb"><a href="/">Início</a> / Extensão universitária</div><div class="articlelayout"><article class="article"><span class="kicker">EXTENSÃO · 2026 / 2027</span><h1>{TITLE}</h1><p class="standfirst">Da demanda da comunidade ao relatório final, com exemplos por graduação e referências institucionais.</p><div class="byline">Guia editorial · Relatório Estágio Pronto</div><figure><img src="/assets/{image}" width="640" height="360" alt="Ilustração de universidade, comunidade e planejamento de projetos" loading="lazy"></figure><nav class="article-toc" aria-label="Neste guia"><a href="#regras">Regras</a> · <a href="#areas">Áreas</a> · <a href="#instituicoes">Instituições</a> · <a href="#roteiro">Roteiro</a> · <a href="#apoio">Assessoria</a></nav><section class="editorial-text">{content}</section></article><aside><div class="servicebox"><h2>Planeje a sua extensão</h2><p>Envie o manual e a etapa atual. Orçamento específico para o seu projeto.</p><a class="btn" href="/contato/">Pedir orientação</a><p><a href="{WA}" rel="noopener noreferrer" target="_blank">Conversar com a equipe</a></p></div></aside></div>'))
    d=out/EXT;d.mkdir(exist_ok=True);(d/'index.html').write_text(str(ext))
    for f in sorted(out.rglob('*.html')):
        s=fragment(f.read_text());slug='' if f==out/'index.html' else '404' if f.name=='404.html' else f.parent.name
        url=BASE+('/' if not slug else '/404.html' if slug=='404' else '/'+slug+'/')
        for c in s.find_all(string=lambda v:isinstance(v,Comment)):c.extract()
        for nav in s.select('#commercial-menu, footer .footergrid > div:nth-child(2)'):
            nav.append(fragment('<a class="extension-nav" href="/projetos-de-extensao/">Projetos de extensão</a>'))
        if slug=='':
            s.select_one('.commercial-hero .intro').insert_after(fragment('<p class="trust-intro"><strong>Uma assessoria nova, com compromisso de confiança.</strong> A REP chega com atendimento individual, preços de referência transparentes, equipe de diferentes áreas e respeito à autoria do estudante. Conheça <a href="/sobre/">a empresa</a> e <a href="/professores/">nossos profissionais</a>.</p>'))
            s.select_one('.commercial-faq').insert_before(fragment(f'<section class="commercial-section extension-promo"><img src="/assets/{image}" alt="Planejamento de extensão entre universidade e comunidade" width="640" height="360" loading="lazy"><div><span class="kicker">NOVO GUIA · 2026 / 2027</span><h2>Projetos de extensão universitária</h2><p>Escolha um tema viável, planeje a ação com a comunidade e organize seu relatório. Exemplos em Pedagogia, Saúde, Direito, Administração, Tecnologia e Engenharia.</p><a class="btn" href="/projetos-de-extensao/">Conhecer projetos de extensão</a></div></section>'))
        if slug=='mapa-do-site':s.main.append(fragment(f'<section class="mapgroup"><h2>Extensão universitária</h2><a href="/{EXT}/">{TITLE}</a></section>'))
        if slug in ['assessoria','como-funciona','pedagogia','administracao','enfermagem','tecnologia','direito']:
            s.main.append(fragment(f'<section class="commercial-section"><h2>Também precisa de orientação para extensão?</h2><p>Consulte exemplos de ações comunitárias, normas e roteiro de planejamento no <a href="/{EXT}/">guia de projetos de extensão</a>.</p></section>'))
        form=s.select_one('#leadform')
        if form:form.replace_with(fragment(FORM))
        if slug=='privacidade':
            for node in s.main.find_all(string=True):
                if 'nome, curso, serviço, prazo e descrição da necessidade' in node:node.replace_with(str(node).replace('nome, curso, serviço, prazo e descrição da necessidade','nome, curso, serviço, etapa atual, prazo e descrição da necessidade'))
        if slug=='contato':s.main.append(fragment(f'<p class="narrow"><a href="{WA}" target="_blank" rel="noopener noreferrer">Conversar diretamente pelo WhatsApp: (41) 98501-5756</a></p>'))
        h=s.h1.get_text(' ',strip=True); olddesc=s.select_one('meta[name=description]')['content']
        title,desc=PRIORITY.get(slug,(s.title.get_text(strip=True),olddesc))
        if slug in PRIORITY and slug!='':title+=' | REP'
        s.title.string=title;s.select_one('link[rel=canonical]')['href']=url
        meta(s,'name','description',desc);meta(s,'name','robots','noindex,follow' if slug=='404' else 'index,follow,max-image-preview:large')
        share=s.select_one('meta[property="og:image"]')['content'];
        if slug==EXT:share=BASE+'/assets/'+image
        figure=s.select_one('main figure img[src]')
        content_image=BASE+figure['src'] if figure and figure['src'].startswith('/') else share
        if share.endswith('.svg'):share=BASE+'/assets/hero-orientacao.webp'
        old=json.loads(s.select_one('script[type="application/ld+json"]').string);org=next(x for x in old['@graph'] if x['@type']=='Organization')
        org['logo']={'@type':'ImageObject','url':BASE+'/assets/icon-brand.webp'};org['contactPoint']={'@type':'ContactPoint','contactType':'customer support','telephone':'+5541985015756','email':'contato@relatorioestagiopronto.com.br','availableLanguage':'Portuguese'}
        website={'@type':'WebSite','@id':BASE+'/#website','name':'Relatório Estágio Pronto','url':BASE+'/','publisher':{'@id':ORG},'inLanguage':'pt-BR'}
        is_article=(slug==EXT or any(x.get('@type')=='Article' for x in old['@graph'])) and slug!='404'
        page={'@type':{'contato':'ContactPage','sobre':'AboutPage','professores':'AboutPage','mapa-do-site':'CollectionPage'}.get(slug,'WebPage'),'@id':url+'#page','url':url,'name':h,'description':desc,'isPartOf':{'@id':website['@id']},'inLanguage':'pt-BR','publisher':{'@id':ORG},'primaryImageOfPage':{'@type':'ImageObject','url':share}}
        graph=[org,website,page]
        if slug and slug!='404':
            graph.append({'@type':'BreadcrumbList','@id':url+'#breadcrumb','itemListElement':[{'@type':'ListItem','position':1,'name':'Início','item':BASE+'/'},{'@type':'ListItem','position':2,'name':h,'item':url}]});page['breadcrumb']={'@id':url+'#breadcrumb'}
        if is_article:
            article={'@type':'Article','@id':url+'#article','headline':h,'description':desc,'image':[content_image],'author':{'@id':ORG},'publisher':{'@id':ORG},'mainEntityOfPage':{'@id':page['@id']},'inLanguage':'pt-BR'};graph.append(article);page['mainEntity']={'@id':article['@id']}
        if slug in ['', 'assessoria','comprar-relatorio-de-estagio','quanto-custa-assessoria','revisao-relatorio-de-estagio','contato','como-funciona',EXT]:
            service={'@type':'Service','@id':url+'#service','name':'Orientação para projetos de extensão' if slug==EXT else 'Assessoria de relatório de estágio','serviceType':'Orientação acadêmica','provider':{'@id':ORG},'url':url,'description':desc,'areaServed':{'@type':'Country','name':'Brasil'}}
            visible=s.main.get_text(' ',strip=True)
            if slug!=EXT and 'R$ 600' in visible and 'R$ 700' in visible:service['hasOfferCatalog']={'@type':'OfferCatalog','name':'Planos de assessoria','itemListElement':[{'@type':'Offer','name':n,'url':BASE+'/quanto-custa-assessoria/','priceSpecification':{'@type':'PriceSpecification','minPrice':v,'priceCurrency':'BRL'}} for n,v in [('Assessoria',600),('Assessoria completa',700)]]}
            graph.append(service)
        s.select_one('script[type="application/ld+json"]').string=json.dumps({'@context':'https://schema.org','@graph':graph},ensure_ascii=False).replace('</','<\\/')
        for key,value in {'og:title':title,'og:description':desc,'og:url':url,'og:type':'article' if is_article else 'website','og:image':share,'og:image:alt':h,'og:locale':'pt_BR','og:site_name':'Relatório Estágio Pronto'}.items():meta(s,'property',key,value)
        for key,value in {'twitter:card':'summary_large_image','twitter:title':title,'twitter:description':desc,'twitter:image':share,'twitter:image:alt':h}.items():meta(s,'name',key,value)
        for img in s.select('img[src]'):
            if not img.get('alt'):img['alt']='' 
            img['decoding']='async'
        f.write_text(str(s),encoding='utf8')
    css=assets/'site.css';css.write_text(css.read_text()+CSS)
    js=assets/'site.js';t=js.read_text();start=t.index("const lead=document.getElementById('leadform')");end=t.index("const quote=",start);js.write_text(t[:start]+JS+t[end:])
    sitemap=out/'sitemap.xml';tree=ET.parse(sitemap);ns='http://www.sitemaps.org/schemas/sitemap/0.9';ET.register_namespace('',ns);root=tree.getroot();urls={x.text for x in root.findall(f'{{{ns}}}url/{{{ns}}}loc')};u=BASE+'/'+EXT+'/'
    if u not in urls:ET.SubElement(ET.SubElement(root,f'{{{ns}}}url'),f'{{{ns}}}loc').text=u
    tree.write(sitemap,encoding='utf-8',xml_declaration=True)
    search=assets/'search.json';items=json.loads(search.read_text());items.append({'title':TITLE,'description':DESC,'category':'Extensão','url':'/'+EXT+'/'});search.write_text(json.dumps(items,ensure_ascii=False))
