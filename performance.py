from pathlib import Path
from bs4 import BeautifulSoup
import hashlib
import re

CSS = '''
.rep-site main :is(p,li,small,figcaption,dd) a:not(.btn):not(.rep-whatsapp),.rep-site .lead-commercial small a,.rep-site .rep-note a{color:#733d36;text-decoration:underline;text-underline-offset:3px;text-decoration-thickness:1px}
.rep-site main :is(p,li,small,figcaption,dd) a:not(.btn):not(.rep-whatsapp):hover{color:#44243a;text-decoration-thickness:2px}
.rep-site .hero-figure,.rep-site .extension-figure,.rep-site .article figure{background:transparent}
.rep-site .rep-note,.rep-site .lead-commercial small{color:#51474b}
'''

VARIANTS = {
    'logo-brand.webp': ('logo-brand', (160, 320), '(max-width: 700px) 155px, 190px', 160, 53),
    'rep-orientacao.webp': ('rep-orientacao', (120, 240), '(max-width: 700px) 115px, 190px', 120, 80),
    'rep-extensao.webp': ('rep-extensao', (300, 580), '(max-width: 700px) 280px, 400px', 300, 169),
}


def apply(out):
    out = Path(out)
    assets = out / 'assets'
    css = (assets / 'site.css').read_text() + '\n' + (assets / 'design.css').read_text() + '\n' + CSS
    bundle = 'rep-' + hashlib.sha256(css.encode()).hexdigest()[:12] + '.css'
    (assets / bundle).write_text(css, encoding='utf-8')
    for svg in assets.glob('*.svg'):
        raw = svg.read_text()
        if '<title>' in raw and 'viewBox="0 0 640 360"' in raw:
            raw = re.sub(r'<rect width="640" height="360" fill="[^"]+"\s*/>', '', raw, count=1)
            svg.write_text(raw, encoding='utf-8')
    for f in sorted(out.rglob('*.html')):
        s = BeautifulSoup(f.read_text(), 'html.parser')
        home = f == out / 'index.html'
        styles = s.select('link[rel="stylesheet"][href="/assets/site.css"],link[rel="stylesheet"][href="/assets/design.css"]')
        if styles:
            if home:
                tag = s.new_tag('style')
                tag.string = css
            else:
                tag = s.new_tag('link', rel='stylesheet', href='/assets/' + bundle)
            styles[0].insert_before(tag)
            for old in styles:
                old.decompose()
        for img in s.select('img[src]'):
            name = img['src'].rsplit('/', 1)[-1]
            if name in VARIANTS:
                stem, widths, sizes, width, height = VARIANTS[name]
                img['src'] = f'/assets/{stem}-{width}.webp'
                img['srcset'] = ', '.join(f'/assets/{stem}-{w}.webp {w}w' for w in widths)
                img['sizes'] = sizes
                # Keep original aspect ratio exactly, independent of rounded variant dimensions.
                if name == 'logo-brand.webp':
                    img['width'], img['height'] = '540', '180'
                    img['loading'] = 'eager'
                else:
                    img['loading'] = 'lazy'
                img['decoding'] = 'async'
            elif name in {'hero-pedagogia.webp', 'hero-orientacao.webp', 'hero-precos.webp'} and img.find_parent('main'):
                replacement = f.parent.name + '.svg'
                if (assets / replacement).is_file():
                    img['src'] = '/assets/' + replacement
                    img['width'], img['height'] = '640', '360'
                    for script in s.select('script[type="application/ld+json"]'):
                        script.string = script.string.replace('/assets/' + name, '/assets/' + replacement)
        f.write_text(str(s), encoding='utf-8')
    verify_seo(out)
    print('Performance:', bundle, 'inline CSS na home, uma folha nas páginas internas, imagens responsivas')


def verify_seo(out):
    import json
    import struct
    import xml.etree.ElementTree as ET
    from urllib.parse import urlsplit

    base = 'https://relatorioestagiopronto.com.br'
    ns = {'s': 'http://www.sitemaps.org/schemas/sitemap/0.9'}
    urls = [n.text for n in ET.parse(out / 'sitemap.xml').findall('s:url/s:loc', ns)]
    assert len(urls) >= 80 and len(urls) == len(set(urls)), 'Sitemap incompleto ou duplicado'
    robots = (out / 'robots.txt').read_text()
    assert f'Sitemap: {base}/sitemap.xml' in robots
    assert not re.search(r'^\s*Disallow:\s*/\s*$', robots, re.M)
    icon = (out / 'assets/favicon.png').read_bytes()
    assert icon[:8] == b'\x89PNG\r\n\x1a\n'
    width, height = struct.unpack('>II', icon[16:24])
    assert width == height and width >= 48
    counts = {'Article': 0, 'Service': 0, 'BreadcrumbList': 0}
    titles, descriptions = set(), set()
    def local_file(url):
        path = urlsplit(url).path
        target = out / path.lstrip('/')
        return target / 'index.html' if path.endswith('/') else target
    for url in urls:
        assert url.startswith(base + '/'), url
        file = local_file(url)
        soup = BeautifulSoup(file.read_text(encoding='utf-8'), 'html.parser')
        assert len(soup.select('h1')) == 1, url
        canonical = soup.select('link[rel=canonical]')
        assert len(canonical) == 1 and canonical[0]['href'] == url, url
        directives = soup.select('meta[name=robots]')
        assert len(directives) == 1 and 'noindex' not in directives[0]['content'] and 'nofollow' not in directives[0]['content'], url
        title = soup.title.get_text(strip=True)
        desc = soup.select_one('meta[name=description]')['content'].strip()
        assert title and title not in titles and desc and desc not in descriptions, url
        titles.add(title)
        descriptions.add(desc)
        assert soup.select_one('link[rel=icon]')['href'] == '/assets/favicon.png', url
        assert soup.select_one('meta[property="og:url"]')['content'] == url, url
        assert soup.select_one('meta[property="og:image"]') and soup.select_one('meta[name="twitter:card"]'), url
        scripts = soup.select('script[type="application/ld+json"]')
        assert len(scripts) == 1, url
        data = json.loads(scripts[0].string)
        graph = data['@graph']
        ids = {item.get('@id') for item in graph}
        by_type = {item['@type']: item for item in graph}
        for required in ('Organization', 'WebSite'):
            assert required in by_type, (url, required)
        page = next(item for item in graph if item.get('@id') == url + '#page')
        assert page['url'] == url
        org = by_type['Organization']
        logo = org['logo']
        if isinstance(logo, dict) and logo.get('url') == base + '/assets/icon-brand.webp':
            logo.update({'width': 192, 'height': 192})
        for typ in counts:
            if typ in by_type:
                counts[typ] += 1
        if url != base + '/':
            assert 'BreadcrumbList' in by_type, url
        if 'Article' in by_type:
            article = by_type['Article']
            assert all(article.get(k) for k in ('headline', 'image', 'author', 'publisher', 'mainEntityOfPage')), url
        if 'Service' in by_type:
            service = by_type['Service']
            service['mainEntityOfPage'] = {'@id': page['@id']}
            if 'Article' not in by_type:
                page['mainEntity'] = {'@id': service['@id']}
            else:
                page['about'] = {'@id': service['@id']}
            if url != base + '/projetos-de-extensao/':
                offers = service['hasOfferCatalog']['itemListElement']
                assert {x['priceSpecification']['minPrice'] for x in offers} == {600, 700}, url
        def inspect(value):
            if isinstance(value, dict):
                if set(value) == {'@id'}:
                    assert value['@id'] in ids, (url, value)
                for item in value.values():
                    inspect(item)
            elif isinstance(value, list):
                for item in value:
                    inspect(item)
            elif isinstance(value, str) and value.startswith(base + '/'):
                assert local_file(value).is_file(), (url, value)
        inspect(data)
        for image in soup.select('img[src]'):
            assert image.has_attr('alt'), url
            for source in image.get('srcset', '').split(','):
                if source.strip():
                    assert local_file(source.strip().split()[0]).is_file(), (url, source)
        scripts[0].string = json.dumps(data, ensure_ascii=False).replace('</', '<\\/')
        file.write_text(str(soup), encoding='utf-8')
    assert counts['BreadcrumbList'] == len(urls) - 1
    print('SEO verificado:', len(urls), 'URLs, favicon', f'{width}x{height}', counts, 'canonical, metadados e referencias JSON-LD validos')
