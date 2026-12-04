from pathlib import Path
from bs4 import BeautifulSoup

FAQ = [
 ('O que significa trabalho pronto ou relatório de estágio pronto na REP?', [
 'Pronto é a nossa disposição para atender: prontidão para orientar, prestar assistência e acompanhar o estudante durante a realização do estágio e a produção de seu relatório. Você pode procurar a REP antes de iniciar as atividades, durante a experiência de campo ou quando já estiver escrevendo o trabalho. O atendimento começa pela compreensão das exigências da sua instituição, do curso e da etapa em que você se encontra.',
 'Na prática, ajudamos a organizar o plano de atividades, preparar perguntas para o orientador, estruturar registros e desenvolver a escrita a partir das experiências reais. O estudante realiza as atividades, mantém contato com os responsáveis acadêmicos e elabora seu próprio texto com orientação. A assessoria não fornece estágio fictício, horas, assinaturas ou trabalhos de autoria de terceiros.']),
 ('Quanto custa a assessoria para relatório de estágio em 2026 e 2027?', [
 'A assessoria tem preço inicial de R$ 600. A assessoria completa custa a partir de R$ 700, conforme proposta individual. O valor inicial da modalidade completa contempla um plano de acompanhamento desde a preparação do estágio até a organização e revisão do relatório final, respeitando as regras da instituição e as responsabilidades do estudante.',
 'Antes da contratação, avaliamos o curso, o manual acadêmico, o estágio atual da escrita, a extensão do material, os documentos disponíveis e o prazo. A proposta informa quais etapas estão incluídas, os encontros ou revisões previstos, as condições de pagamento e o valor total. Não há cobrança automática pelo formulário ou pelo simulador.']),
 ('O que está incluído na assessoria completa?', [
 'O acompanhamento pode começar antes do primeiro dia de estágio: leitura das orientações acadêmicas, organização do cronograma e preparação do plano de atividades para discussão com os responsáveis. Durante a experiência, trabalhamos com o aluno a organização do diário de campo, os critérios de observação e a seleção de informações que podem integrar o relatório.',
 'Na fase de escrita, orientamos a estrutura da introdução, dos objetivos, da caracterização do campo, das atividades desenvolvidas, da análise crítica e da conclusão. A revisão final abrange coerência, linguagem, referências e apresentação conforme o manual do curso. Os encontros e rodadas de revisão são definidos na proposta de atendimento.']),
 ('Já escrevi meu relatório. Posso solicitar somente a revisão?', [
 'Sim. Você pode apresentar um texto completo, capítulos isolados ou um rascunho acompanhado das observações do professor. Na avaliação inicial, identificamos se a dificuldade está na estrutura, na clareza da redação, no aprofundamento da análise, nas referências, na formatação ou na resposta à devolutiva acadêmica.',
 'A revisão é feita sobre o material de sua autoria. O acompanhamento diferencia correções linguísticas de questões que precisam de novas informações sobre o estágio real. Quando houver lacunas, orientamos quais registros recuperar e quais dúvidas levar ao professor. O prazo, as etapas e o preço são combinados antes de começar.']),
 ('Ainda não comecei o estágio. Posso pedir ajuda?', [
 'Sim. O primeiro atendimento pode orientar a leitura do regulamento, a organização do calendário, a preparação de perguntas sobre o campo de estágio e o planejamento das atividades que serão discutidas com o professor e o supervisor. Também podemos orientar como registrar a experiência desde o primeiro dia, evitando depender apenas da memória no momento da escrita.',
 'A aprovação do campo, o termo de compromisso, a supervisão e a validação da carga horária cabem às partes legalmente responsáveis. A REP oferece assessoria acadêmica; não cobra pela intermediação de vagas nem substitui as atribuições da instituição de ensino.']),
 ('A assessoria pode conversar com meu professor orientador?', [
 'Podemos ajudar você a preparar perguntas, compreender comentários recebidos e organizar um plano de revisão. Se houver necessidade de contato direto com o professor, isso depende da sua autorização, da concordância do profissional e das regras da instituição. O contato não substitui a orientação acadêmica oficial.']),
 ('Vocês atendem projetos de extensão e diferentes cursos?', [
 'Sim. O atendimento considera as necessidades de cada formação. Em Pedagogia, por exemplo, podemos orientar registros de observação e regência; em Administração, a análise de processos; em Tecnologia, a documentação de atividades e testes. Para projetos de extensão, o foco pode ser a definição da demanda comunitária, o planejamento da ação real, os registros e a reflexão sobre seus resultados. O escopo depende do curso e do material apresentado.']),
 ('Como solicitar atendimento e quanto tempo demora?', [
 'Preencha o formulário com o curso, a etapa atual e a data de entrega. Você também pode conversar diretamente pelo WhatsApp, sem cadastro. A equipe avalia a disponibilidade e apresenta a proposta antes de qualquer contratação. Prazos próximos são avaliados individualmente, sem promessa automática de entrega ou aprovação acadêmica.']),
]
PRICE = 'Assessoria completa 2026 e 2027: a partir de R$ 700, conforme proposta, com acompanhamento do início do estágio à revisão do relatório final.'
PLAN = 'Acompanhamento desde o planejamento do estágio, organização dos registros e orientação da escrita até a revisão do relatório final. Escopo e etapas definidos na proposta.'
SIZES = {'hero-orientacao.webp':(640,360),'hero-pedagogia.webp':(640,360),'hero-precos.webp':(640,360),'logo-brand.webp':(540,180),'icon-brand.webp':(192,192)}
CSS = '''
.commercial-hero img{width:100%;max-width:350px;height:auto;object-fit:contain;margin-top:18px;border-radius:0!important}
.article figure{max-width:540px;margin:20px auto 28px}.article figure img{max-height:304px;object-fit:contain;border-radius:0!important}
.extension-promo{grid-template-columns:minmax(180px,340px) 1fr}.extension-promo img{max-width:340px;height:auto;object-fit:contain}
.commercial-faq{max-width:920px;margin-inline:auto}.commercial-faq details{padding:19px 0}.commercial-faq summary{font-size:18px;line-height:1.4;color:var(--dark)}.commercial-faq p{font-size:16px;line-height:1.7;max-width:76ch;margin:12px 0}.commercial-faq summary::marker{color:var(--accent)}
.pronto-note{max-width:68ch;font-size:15px;line-height:1.65;margin:14px 0 20px}.plan .plan-period{font-size:13px;font-weight:700;color:var(--accent)}
@media(max-width:680px){.commercial-hero img{max-width:260px;max-height:none;margin-inline:auto}.article figure{max-width:360px}.extension-promo{grid-template-columns:1fr}.extension-promo img{max-width:250px;margin-inline:auto}.commercial-faq summary{font-size:17px}.commercial-faq p{font-size:15px}}
'''

def fragment(markup):
    return BeautifulSoup(markup,'html.parser')

def faq_section(s, indexes=None):
    section=s.new_tag('section',attrs={'class':'commercial-section commercial-faq'})
    h=s.new_tag('h2');h.string='Perguntas frequentes';section.append(h)
    for i in (range(len(FAQ)) if indexes is None else indexes):
        question,answers=FAQ[i];detail=s.new_tag('details');summary=s.new_tag('summary');summary.string=question;detail.append(summary)
        if i==0:detail['open']=''
        for answer in answers:
            p=s.new_tag('p');p.string=answer;detail.append(p)
        section.append(detail)
    section.append(fragment('<p><a href="https://wa.me/5541985015756" target="_blank" rel="noopener noreferrer">Ainda tem dúvidas? Converse diretamente com um atendente pelo WhatsApp.</a></p>'))
    return section

def apply(out):
    out=Path(out)
    for path in sorted(out.rglob('*.html')):
        s=fragment(path.read_text());slug='' if path==out/'index.html' else path.parent.name
        if slug=='':
            faq=s.select_one('.commercial-faq');faq.replace_with(faq_section(s))
            s.select_one('.hero-prices').insert_after(fragment('<p class="pronto-note"><strong>Pronto significa prontidão para atender.</strong> Assistência para planejar e realizar seu estágio real, organizar as experiências e produzir seu próprio relatório, com orientação até a revisão final.</p>'))
        elif slug in {'assessoria','quanto-custa-assessoria','comprar-relatorio-de-estagio','como-funciona','revisao-relatorio-de-estagio'}:
            target=s.select_one('main .article') or s.main
            subset={'assessoria':[0,2,4,5],'quanto-custa-assessoria':[1,2,3,7],'comprar-relatorio-de-estagio':[0,1,4],'como-funciona':[2,4,5],'revisao-relatorio-de-estagio':[3,5,7]}[slug]
            target.append(faq_section(s,subset))
        for plan in s.select('.plan.featured'):
            p=plan.select('p');
            if len(p)>1:p[1].string=PLAN
            if not plan.select_one('.plan-period'):plan.append(fragment('<p class="plan-period">Valores de referência 2026 / 2027</p>'))
        if slug in {'','contato','quanto-custa-assessoria','assessoria'}:
            for form in s.select('#leadform'):
                intro=form.select_one('.lead-subtitle')
                if intro:intro.string='Conte sua etapa. A assessoria completa acompanha do início do estágio à revisão final, conforme proposta.'
        for img in s.select('img[src]'):
            name=img['src'].rsplit('/',1)[-1]
            if name in SIZES:img['width'],img['height']=map(str,SIZES[name])
        path.write_text(str(s),encoding='utf8')
    css=out/'assets/site.css';css.write_text(css.read_text()+CSS)
