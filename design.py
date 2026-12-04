from pathlib import Path
from bs4 import BeautifulSoup
import json

WA = 'https://wa.me/5541985015756'
ICON = '<svg aria-hidden="true" width="25" height="25" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.65" stroke-linecap="round" stroke-linejoin="round"><path d="M20.8 11.6a8.8 8.8 0 0 1-12.9 7.8L3 21l1.5-4.9A8.8 8.8 0 1 1 20.8 11.6Z"/><path d="M8.1 7.8c-.8.2-1 1.1-.6 2.3 1 2.7 3.3 4.9 5.9 5.6 1.2.3 2.1 0 2.3-.8l.2-.8-2.4-1.3-.9 1c-1.6-.7-2.8-1.9-3.4-3.4l1-.9-1.2-2.3Z"/></svg>'


def fragment(text):
    return BeautifulSoup(text, 'html.parser')


def apply(out):
    out = Path(out)
    assets = out / 'assets'
    for name in ('rep-orientacao.webp', 'rep-extensao.webp', 'design.css'):
        (assets / name).write_bytes((Path(__file__).parent / 'static' / name).read_bytes())
    for f in sorted(out.rglob('*.html')):
        s = fragment(f.read_text())
        home = f == out / 'index.html'
        s.body['class'] = list(s.body.get('class', [])) + ['rep-site', 'rep-home' if home else 'rep-inner']
        s.head.append(fragment('<link rel="stylesheet" href="/assets/design.css">'))
        s.body.append(fragment(f'<a class="rep-whatsapp" href="{WA}" target="_blank" rel="noopener noreferrer" aria-label="Conversar com a REP pelo WhatsApp">{ICON}<span>Fale com a equipe</span></a>'))
        for form in s.select('#leadform'):
            form.insert(0, fragment('<div class="form-eyebrow"><span>ATENDIMENTO INDIVIDUAL</span><span>01 / 03</span></div>'))
            form.select_one('button[type=submit]').string = 'Preparar mensagem no WhatsApp'
            direct = form.select_one('.direct-contact')
            if direct:
                direct.clear(); direct.append(fragment(ICON+'<span>Prefiro falar diretamente com a equipe</span>'))
            form.select_one('.form-eyebrow span:last-child').string = 'SEM CADASTRO'
        if home:
            hero = s.select_one('.commercial-hero'); hero['id'] = 'atendimento'
            left = hero.find('div', recursive=False); left['class'] = ['hero-copy']
            old = left.select_one('img')
            if old:
                old.replace_with(fragment('<figure class="hero-figure"><img src="/assets/rep-orientacao.webp" alt="Ilustração de uma estudante recebendo orientação sobre seu relatório" width="520" height="348" decoding="async" loading="lazy"><figcaption><strong>Orientação em cada etapa</strong><span>Planejamento, registros, escrita e revisão do texto próprio.</span></figcaption></figure>'))
            hero.insert_after(fragment('<nav class="rep-jump" aria-label="Seções da página"><span>NESTA PÁGINA</span><a href="#planos">Planos e valores</a><a href="#etapas">Como funciona</a><a href="#cursos">Áreas atendidas</a><a href="#extensao">Extensão</a><a href="#perguntas">Perguntas frequentes</a></nav>'))
            sections = s.main.find_all('section', recursive=False)
            for section in sections:
                title = section.find('h2')
                if not title: continue
                name = title.get_text(' ', strip=True)
                for start, key in [('Escolha o acompanhamento','planos'),('Três passos','etapas'),('Orientação por curso','cursos'),('Projetos de extensão','extensao'),('Perguntas frequentes','perguntas')]:
                    if name.startswith(start): section['id'] = key
            grid = s.select_one('.coursegrid')
            if grid:
                for i, a in enumerate(grid.select('a'),1):
                    img = a.select_one('img')
                    if img: img.replace_with(fragment(f'<span class="course-number" aria-hidden="true">{i:02d}</span>'))
                    a.append(fragment('<span class="course-arrow" aria-hidden="true">↗</span>'))
            promo = s.select_one('.extension-promo img')
            if promo:
                promo.replace_with(fragment('<figure class="extension-figure"><img src="/assets/rep-extensao.webp" alt="Ilustração de quatro campos de extensão: educação, saúde, tecnologia e apoio comunitário" width="580" height="326" loading="lazy" decoding="async"><figcaption>Exemplos ilustrativos de áreas de atuação extensionista.</figcaption></figure>'))
        elif f.parent.name == 'projetos-de-extensao':
            img = s.select_one('article.article figure img')
            if img:
                img['src'] = '/assets/rep-extensao.webp'; img['width'] = '580'; img['height'] = '326'; img['alt'] = 'Ilustração de educação, saúde, tecnologia e apoio comunitário em projetos de extensão'
                img.parent.append(fragment('<figcaption>Exemplos ilustrativos de ações extensionistas; não representam projetos executados pela REP.</figcaption>'))
                for script in s.select('script[type="application/ld+json"]'):
                    script.string = script.string.replace('/assets/projetos-de-extensao.svg','/assets/rep-extensao.webp')
                for m in s.select('meta[content]'):
                    if '/assets/projetos-de-extensao.svg' in m['content']: m['content'] = m['content'].replace('/assets/projetos-de-extensao.svg','/assets/rep-extensao.webp')
        for img in s.select('article.article figure img'):
            img['loading'] = 'lazy'; img['decoding'] = 'async'
        f.write_text(str(s), encoding='utf8')
