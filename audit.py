from pathlib import Path
from bs4 import BeautifulSoup
import xml.etree.ElementTree as ET,json,re,collections,csv
root=Path(__file__).parent; pub=root/'public'; base='https://relatorioestagiopronto.com.br'; ns={'s':'http://www.sitemaps.org/schemas/sitemap/0.9'}; urls=[x.text for x in ET.parse(pub/'sitemap.xml').findall('s:url/s:loc',ns)]; files=list(pub.rglob('*.html')); errors=[]; rows=[]; titles=[]; descriptions=[]; graph={}
for f in sorted(files):
 s=BeautifulSoup(f.read_text(),'html.parser'); path='/' if f==pub/'index.html' else '/404.html' if f.name=='404.html' else '/'+str(f.parent.relative_to(pub))+'/'; title=s.title.get_text(); desc=s.select_one('meta[name=description]')['content']; canonical=s.select_one('link[rel=canonical]')['href']; robots=s.select_one('meta[name=robots]')['content']; indexable='noindex' not in robots; h1=len(s.select('h1')); links=[]; bad=[]
 for a in s.select('a[href],img[src],link[href],script[src]'):
  href=a.get('href') or a.get('src');
  if href.startswith('/'):
   local=pub/href.lstrip('/'); local=local/'index.html' if href.endswith('/') else local
   if not local.is_file():bad.append(href)
   if a.name=='a' and href.endswith('/'):links.append(href)
  elif href.startswith('#') and not s.find(id=href[1:]):bad.append(href)
 graph[path]=links
 schema=json.loads(s.select_one('script[type="application/ld+json"]').string); words=len(re.findall(r'\b[\wÀ-ÿ]+\b',s.main.get_text(' ',strip=True))); problems=[]
 if h1!=1:problems.append('H1')
 if not title or not desc:problems.append('metadados')
 if indexable!=(base+path in urls):problems.append('sitemap')
 if indexable and canonical!=base+path:problems.append('canonical')
 if bad:problems.append('links:'+','.join(bad))
 if not schema.get('@graph'):problems.append('schema')
 if indexable:titles.append(title);descriptions.append(desc)
 if problems:errors.append((path,problems))
 rows.append({'URL':path,'indexavel':indexable,'palavras_main':words,'H1':h1,'titulo':title,'descricao':desc,'canonical':canonical,'JSON_LD':'OK','links_internos':len(links),'resultado':'OK' if not problems else '; '.join(problems)})
visited=set();stack=['/']
while stack:
 u=stack.pop()
 if u in visited:continue
 visited.add(u);stack.extend(graph.get(u,[]))
orphans=set(u[len(base):] for u in urls)-visited
assert len(urls)==len(set(urls))
assert len(titles)==len(set(titles)) and len(descriptions)==len(set(descriptions))
assert not orphans,orphans
assert not errors,errors
with (root.parent/'auditoria-seo-relatorio-estagio-v10.csv').open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.DictWriter(f,fieldnames=rows[0].keys(),delimiter=';');w.writeheader();w.writerows(rows)
print('HTML:',len(files),'public URLs:',len(urls),'orphans:',len(orphans),'errors:',len(errors),'main words:',sum(x['palavras_main'] for x in rows if x['indexavel']),'min/max:',min(x['palavras_main'] for x in rows if x['indexavel']),max(x['palavras_main'] for x in rows if x['indexavel']))
