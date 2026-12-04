from pathlib import Path
from bs4 import BeautifulSoup
import json,base64,mimetypes
ROOT=Path(__file__).parent; PUB=ROOT/'public'; pages={}; assets={}
def datauri(path):
 if path not in assets:
  f=PUB/path.lstrip('/'); typ=mimetypes.guess_type(str(f))[0] or 'application/octet-stream';assets[path]='data:'+typ+';base64,'+base64.b64encode(f.read_bytes()).decode()
for f in sorted(PUB.rglob('index.html')):
 s=BeautifulSoup(f.read_text(),'html.parser'); path='/' if f==PUB/'index.html' else '/'+str(f.parent.relative_to(PUB))+'/'
 for a in s.body.find_all('a',href=True):
  href=a['href'];
  if href.startswith('/assets/') or href=='/sitemap.xml':datauri(href);a['data-preview-href']=href;a['href']='#';a['download']=href.rsplit('/',1)[-1]
  elif href.startswith('/'):a['href']='#'+href
 for img in s.body.find_all('img',src=True):
  if img['src'].startswith('/'):datauri(img['src']);img['data-preview-src']=img['src'];del img['src']
 pages[path]={'title':s.title.get_text(),'body':s.body.decode_contents()}
full=(ROOT/'static/site.js').read_text(); js=full.split('async function api(')[0].replace("await (await fetch('/assets/search.json')).json()","window.previewSearch").replace('a.href=x.url','a.href="#"+x.url'); start=full.index('const leadForm=');end=full.index("for(const id of ['loginform'",start);lead=full[start:end].replace("window.location.href=url","status.textContent='Prévia: mensagem preparada para o número '+phone+'. Nenhum dado foi enviado.';const a=document.createElement('a');a.href=url;a.target='_blank';a.rel='noopener';a.textContent='Abrir conversa no WhatsApp';status.append(document.createTextNode(' '),a)");js+=lead+full[full.index('function attendance()'):];js+="\nfor(const id of ['loginform','registerform']){const f=document.getElementById(id);f?.addEventListener('submit',ev=>{ev.preventDefault();f.querySelector('.status').textContent='Prévia visual: servidor não conectado.';});}"
css=(ROOT/'static/site.css').read_text()+'\n.previewnotice{background:#faf4eb;color:#542438;font:12px Arial,sans-serif;text-align:center;padding:7px 12px;border-bottom:1px solid #e6ddd4}'
def j(x):return json.dumps(x,ensure_ascii=False).replace('</','<\\/')
script='const pages='+j(pages)+';const assets='+j(assets)+';window.previewSearch='+ (PUB/'assets/search.json').read_text().replace('</','<\\/') +';function init(){'+js+'''\n}function render(){const path=location.hash.slice(1);if(path&&!path.startsWith('/'))return;const page=pages[path||'/']||pages['/'];document.title=page.title;const root=document.getElementById('previewroot');root.innerHTML=page.body;root.querySelectorAll('[data-preview-src]').forEach(e=>e.src=assets[e.dataset.previewSrc]);root.querySelectorAll('[data-preview-href]').forEach(e=>e.href=assets[e.dataset.previewHref]);init();window.scrollTo(0,0)}window.addEventListener('hashchange',render);render();'''
html=f'<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow"><title>Relatório Estágio Pronto — Prévia V5</title><style>{css}</style></head><body><div class="previewnotice">Prévia V5 · 77 páginas públicas · envio ao WhatsApp exige confirmação · conta em demonstração</div><div id="previewroot"></div><script>{script}</script></body></html>'
(ROOT.parent/'visualizar-relatorio-estagio-v5.html').write_text(html)
print(len(pages),'preview routes',len(assets),'unique assets')
