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
    print('Performance:', bundle, 'inline CSS na home, uma folha nas páginas internas, imagens responsivas')
