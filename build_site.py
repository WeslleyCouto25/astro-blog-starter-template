from pathlib import Path
import html
import json
import re
import shutil

ROOT = Path(__file__).resolve().parent
DIST = ROOT / "dist"
BASE = "https://comprartccemonografia.com.br"
PHONE = "5541985015076"
PHONE_LABEL = "+55 (41) 98501-5076"
WHATSAPP = "https://wa.me/" + PHONE + "?text=Ol%C3%A1%2C%20quero%20solicitar%20um%20or%C3%A7amento%20de%20apoio%20acad%C3%AAmico."
CONTACT_HOURS = "Atendimento on-line pelo WhatsApp."
ORG_NAME = "Comprar TCC e Monografia"
LEGAL_NAME = "EDUC TECH LTDA"
CNPJ = "68.211.989/0001-16"
ADDRESS = "Praia de Botafogo, 316, 1209, Sala 4 e Sala 5"
COMPANY_EMAIL = "contato@eductech.com.br"
COMPANY_TYPE = "Instituição de Educação Autônoma e EAD"

SERVICES = [
    {
        "slug": "orientacao-de-tcc",
        "name": "Orientação acadêmica",
        "short": "Apoio para planejar o projeto, delimitar o tema e relacionar pergunta, objetivos e método.",
        "path": "/servicos/orientacao-de-tcc/",
        "description": "Orientação acadêmica para delimitar tema, organizar problema e objetivos e planejar etapas de TCC e monografia. O estudante conduz a pesquisa e escreve o trabalho.",
        "blocks": [
            ("h2", "Comece por uma pergunta que possa ser pesquisada"),
            ("p", "Uma ideia inicial costuma reunir muitos assuntos. A orientação ajuda a reduzir o recorte, formular uma pergunta clara e verificar se há fontes acessíveis para responder a ela dentro do prazo do curso."),
            ("p", "O trabalho considera o roteiro da instituição, as observações do orientador e o que você já produziu. A partir disso, são discutidas opções para objetivos, justificativa, referencial e método."),
            ("h2", "O que pode entrar no acompanhamento"),
            ("list", [
                "Delimitação do tema, do período, do grupo ou das fontes.",
                "Relação entre problema, objetivo geral e objetivos específicos.",
                "Planejamento de leituras, coleta de dados e redação.",
                "Discussão sobre viabilidade, acesso a fontes e limites do recorte.",
                "Organização de um cronograma compatível com as etapas restantes."
            ]),
            ("h2", "Materiais que ajudam na primeira conversa"),
            ("p", "Envie as instruções do curso, o projeto ou texto que já existe, a data de entrega e os comentários recebidos. Se o tema ainda estiver em aberto, apresente os assuntos que despertaram seu interesse e as fontes a que você tem acesso."),
            ("callout", "Autoria preservada", "A orientação explica opções e registra próximos passos. A pesquisa, as decisões acadêmicas e a redação da versão entregue ficam com o estudante."),
            ("h2", "Quando procurar orientação"),
            ("p", "O apoio pode ser útil no início do projeto, quando o tema ficou amplo, quando os objetivos parecem desconectados do método ou quando você precisa reorganizar etapas após uma devolutiva do orientador. [Veja como funciona o atendimento]( /como-funciona/ ).")
        ],
        "faq": [
            ("Vocês escolhem o tema por mim?", "A equipe conversa sobre opções e critérios. A decisão do tema precisa considerar seu interesse, as regras do curso e as fontes que você consegue consultar."),
            ("Posso pedir ajuda depois de começar a escrever?", "Sim. Envie a versão atual e as observações do orientador para delimitar o que precisa de orientação."),
            ("Vocês escrevem ou entregam o TCC?", "Não. O serviço é de orientação. O estudante pesquisa, escreve e apresenta o próprio trabalho.")
        ]
    },
    {
        "slug": "revisao-academica",
        "name": "Revisão de texto acadêmico",
        "short": "Leitura de gramática, pontuação, coesão e clareza, com decisões de conteúdo mantidas pelo autor.",
        "path": "/servicos/revisao-academica/",
        "description": "Revisão de texto acadêmico para TCC, monografia e artigo, com foco em gramática, pontuação, coesão e clareza textual.",
        "blocks": [
            ("h2", "Uma leitura cuidadosa começa pelo escopo"),
            ("p", "Antes da revisão, definimos o tipo de leitura necessário. Um arquivo pode pedir correções gramaticais e de pontuação; outro pode precisar de comentários sobre a organização dos parágrafos, a transição entre seções e a clareza das frases."),
            ("p", "A leitura considera o material que você escreveu, o estágio do trabalho e as regras da instituição. Comentários sobre conteúdo são apresentados como questões para o autor avaliar, sem substituir escolhas do estudante nem a orientação do curso."),
            ("h2", "Pontos que podem ser conferidos"),
            ("list", [
                "Ortografia, acentuação, pontuação e concordância.",
                "Fluidez, clareza das frases e repetição de termos.",
                "Coesão entre parágrafos e transições entre seções.",
                "Padronização de siglas, termos e títulos.",
                "Trechos que pedem fonte, definição ou explicação adicional."
            ]),
            ("h2", "Como preparar o arquivo"),
            ("p", "Envie o documento editável, o manual do curso e o prazo. Se houver comentários do orientador, inclua-os junto da versão atual. Informe se você prefere receber marcações no próprio arquivo ou uma lista de observações, caso essa opção esteja disponível no escopo combinado."),
            ("callout", "Conteúdo continua sob sua responsabilidade", "A revisão melhora a apresentação do texto. O autor confere cada alteração e responde pelo argumento, pelas fontes e pelas conclusões."),
            ("h2", "Revisão textual e orientação são trabalhos diferentes"),
            ("p", "A revisão trata da leitura e da apresentação do texto. Dúvidas sobre recorte, método, objetivos ou interpretação podem pedir uma conversa de [orientação acadêmica](/servicos/orientacao-de-tcc/). A equipe explica o escopo antes do início.")
        ],
        "faq": [
            ("A revisão garante aprovação?", "Não existe promessa de nota ou aprovação. A avaliação é feita pela instituição e pela banca, conforme seus critérios."),
            ("Vocês reescrevem os argumentos?", "As sugestões ficam para a avaliação do autor. Mudanças de argumento e conclusão precisam ser decididas por quem assina o trabalho."),
            ("Posso enviar somente um capítulo?", "Sim. O escopo pode abranger um trecho ou o documento completo, conforme prazo e necessidade.")
        ]
    },
    {
        "slug": "normalizacao-abnt",
        "name": "Normalização e formatação acadêmica",
        "short": "Conferência da apresentação, das citações e das referências com base no manual do curso.",
        "path": "/servicos/normalizacao-abnt/",
        "description": "Apoio de formatação ABNT e normalização acadêmica para TCC, monografia e artigo, conforme o manual da instituição.",
        "blocks": [
            ("h2", "O manual da instituição vem primeiro"),
            ("p", "Cursos e programas podem adotar instruções próprias para além das normas técnicas. Por isso, a normalização começa com a leitura do manual da instituição e das orientações do professor. O serviço segue os materiais que você envia e confirma o escopo antes do início."),
            ("h2", "Elementos que podem ser conferidos"),
            ("list", [
                "Estrutura do trabalho e elementos pré-textuais.",
                "Hierarquia de títulos, seções e sumário.",
                "Apresentação de citações diretas e indiretas.",
                "Lista de referências e consistência entre citação e referência.",
                "Legendas, fontes e chamada de tabelas e figuras.",
                "Paginação, margens e demais definições do guia do curso."
            ]),
            ("h2", "O que enviar"),
            ("p", "Encaminhe o arquivo editável, o manual da instituição e a lista de exigências mais recente. Se o professor solicitou ajustes específicos, inclua essa devolutiva. A equipe verifica a apresentação e registra os pontos que precisam de decisão do autor."),
            ("callout", "Uma conferência, não uma certificação institucional", "A versão final deve ser conferida pelo estudante e pelo orientador. A faculdade pode atualizar seu manual ou adotar regras próprias."),
            ("h2", "Citações e referências precisam conversar"),
            ("p", "Uma lista de referências bem apresentada não resolve citações sem fonte ou trechos cuja origem não está identificada. O autor deve conferir se cada citação corresponde à obra consultada e se os dados bibliográficos estão corretos. Para apoio de leitura, veja também o guia sobre [organização de referências](/artigos/como-organizar-referencias/).")
        ],
        "faq": [
            ("Vocês formatam por qualquer padrão?", "O atendimento pode seguir ABNT ou outro padrão solicitado, desde que o manual e o escopo sejam enviados antes da análise."),
            ("A instituição usa regras próprias. Vocês seguem?", "Sim. Envie o guia oficial do curso para que a conferência use as instruções aplicáveis ao seu trabalho."),
            ("Vocês conferem se todas as fontes existem?", "A conferência bibliográfica depende dos dados e dos materiais enviados. O autor precisa validar a correspondência com as obras que realmente consultou.")
        ]
    },
    {
        "slug": "metodologia-e-analise",
        "name": "Metodologia e apoio à análise",
        "short": "Apoio didático para escolher procedimentos, organizar informações e compreender os próprios dados.",
        "path": "/servicos/metodologia-e-analise/",
        "description": "Apoio didático em metodologia de pesquisa, organização de dados e leitura de resultados para TCC e monografia.",
        "blocks": [
            ("h2", "Relacione a pergunta ao procedimento"),
            ("p", "O método descreve como a pesquisa foi conduzida. Para escolher os procedimentos, o estudante precisa considerar a pergunta, os objetivos, as fontes disponíveis, o prazo e as exigências do curso. O atendimento ajuda a compreender essas relações antes de iniciar ou reorganizar a coleta."),
            ("h2", "Assuntos que podem ser trabalhados"),
            ("list", [
                "Diferenças entre abordagens qualitativas, quantitativas e combinadas.",
                "Critérios para seleção de documentos, participantes ou observações.",
                "Organização de variáveis, categorias, planilhas e registros.",
                "Noções de estatística descritiva e leitura de tabelas.",
                "Limites de interpretação e apresentação dos resultados."
            ]),
            ("h2", "Apoio para estudantes que já têm dados"),
            ("p", "Se a coleta já ocorreu, compartilhe o instrumento, a planilha sem dados identificáveis de participantes e as instruções do curso. A conversa pode ajudar a organizar variáveis, conferir valores ausentes e entender quais descrições respondem aos objetivos."),
            ("callout", "Integridade dos dados", "Não fabricamos observações, respostas, fontes ou resultados. O estudante acompanha as escolhas analíticas e explica no próprio trabalho como os dados foram produzidos e interpretados."),
            ("h2", "O que fica com o pesquisador"),
            ("p", "A autorização ética, o acesso aos dados, a validação dos registros, a interpretação e a redação dos resultados dependem do estudante e das regras do programa. Quando a dúvida envolve o desenho do projeto, pode ser útil combinar este serviço com a [orientação acadêmica](/servicos/orientacao-de-tcc/).")
        ],
        "faq": [
            ("Vocês fazem análise estatística completa para eu entregar?", "O serviço oferece apoio didático e orientação sobre procedimentos e leitura de dados. O estudante acompanha as decisões e responde pela análise apresentada."),
            ("Posso enviar uma planilha com dados pessoais?", "Envie apenas o necessário e remova nomes, documentos e outros identificadores. A instituição pode exigir medidas adicionais de proteção."),
            ("Vocês criam dados para preencher a pesquisa?", "Não. Os dados precisam corresponder ao processo de pesquisa realmente realizado.")
        ]
    }
]

ARTICLES = [
    {
        "slug": "como-escolher-tema-de-tcc", "category": "Planejamento",
        "title": "Como escolher e delimitar um tema de TCC",
        "description": "Um roteiro prático para sair de um assunto amplo e chegar a uma pergunta de pesquisa viável.",
        "intro": "Escolher um tema fica mais simples quando você separa interesse, recorte, pergunta e viabilidade em decisões próprias.",
        "blocks": [
            ("p", "Um assunto amplo reúne muitos recortes possíveis. Para transformá-lo em pesquisa, você precisa especificar o que pretende observar, em qual contexto e com quais fontes. O tema pode mudar durante a leitura inicial; a pergunta e o plano devem ganhar contorno antes da coleta."),
            ("h2", "1. Liste assuntos que você consegue explicar"),
            ("p", "Anote temas discutidos no curso, em leituras, no trabalho ou em experiências que despertaram curiosidade. Para cada assunto, escreva uma frase sobre o que deseja compreender. Se a ideia ficar abstrata, registre um exemplo concreto que ajude a situar o problema."),
            ("h2", "2. Escolha um recorte"),
            ("p", "Pergunte qual fenômeno será estudado, em que período, em qual contexto e por meio de quais fontes. Um recorte pode se concentrar em um grupo, conjunto de documentos, local, prática ou intervalo temporal. Cada limite ajuda a dimensionar o trabalho."),
            ("h2", "3. Formule uma pergunta investigável"),
            ("p", "A pergunta precisa ser compreensível e possível de responder com os recursos disponíveis. Evite formular uma conclusão como pergunta. Verifique se as fontes podem ser consultadas, se a instituição permite o procedimento e se há tempo para a coleta e a análise."),
            ("callout", "Exemplo de refinamento", "“Tecnologia na educação” nomeia uma área ampla. Uma pesquisa precisa indicar qual ferramenta ou prática será observada, em que contexto e a partir de quais registros. O recorte final depende das fontes a que o estudante tem acesso."),
            ("h2", "4. Confira o acesso às fontes"),
            ("p", "Antes de fechar o tema, verifique se os documentos, dados ou participantes estão disponíveis. Pesquisas com pessoas podem pedir autorização ética e aprovação institucional. Esses prazos precisam entrar no planejamento desde o início."),
            ("h2", "5. Compare pergunta, objetivos e método"),
            ("p", "O objetivo geral descreve o que a pesquisa fará para responder à pergunta. Os objetivos específicos dividem esse percurso em tarefas observáveis. O método explica quais procedimentos serão usados. Se cada parte aponta para um assunto diferente, revise o recorte."),
            ("h2", "Lista de conferência"),
            ("list", [
                "Consigo explicar o tema em uma frase?",
                "Sei quais fontes vou consultar e como acessá-las?",
                "A pergunta cabe no prazo e nas regras do curso?",
                "Os objetivos ajudam a responder à pergunta?",
                "Consigo explicar por que o método serve ao problema?"
            ]),
            ("p", "A escolha pode amadurecer após as primeiras leituras. Registre as alterações e converse com o orientador antes de mudar o escopo do projeto. Para organizar essa etapa, conheça a [orientação acadêmica](/servicos/orientacao-de-tcc/).")
        ]
    },
    {
        "slug": "estrutura-de-tcc", "category": "Estrutura",
        "title": "Estrutura de TCC: o que cada seção precisa explicar",
        "description": "Veja a função da introdução, do referencial, do método, dos resultados e das considerações finais.",
        "intro": "As seções ajudam o leitor a acompanhar a pergunta de pesquisa, o percurso do estudo e o alcance das conclusões.",
        "blocks": [
            ("p", "A estrutura varia conforme o curso, o tipo de estudo e o manual institucional. Consulte as instruções do orientador antes de usar um modelo genérico. O roteiro abaixo descreve a função de partes frequentes em trabalhos de conclusão."),
            ("h2", "Elementos pré-textuais"),
            ("p", "Capa, folha de rosto, resumo, listas e sumário identificam o documento e ajudam a navegar pelo conteúdo. A instituição define quais itens são exigidos e como devem ser apresentados."),
            ("h2", "Introdução"),
            ("p", "A introdução situa o tema e o recorte, apresenta o problema, registra os objetivos e explica a justificativa do estudo. O texto pode indicar a organização do trabalho. Cada parte precisa corresponder ao projeto que será desenvolvido."),
            ("h2", "Referencial teórico"),
            ("p", "O referencial reúne conceitos e pesquisas usados para interpretar o problema. O texto precisa comparar ideias, explicar definições e apontar como as fontes ajudam a responder à pergunta. Uma sequência de citações sem relação entre si não substitui a exposição do argumento."),
            ("h2", "Metodologia"),
            ("p", "A metodologia descreve o desenho da pesquisa, as fontes ou participantes, os critérios de seleção e os procedimentos de produção e análise. Registre o que foi realizado com precisão, incluindo mudanças de percurso e limites que afetam a leitura dos resultados."),
            ("h2", "Resultados e discussão"),
            ("p", "Os resultados apresentam o material encontrado ou produzido. A discussão interpreta esse material à luz da pergunta, dos objetivos e das fontes consultadas. Tabelas e figuras precisam de título, identificação da fonte e explicação no texto."),
            ("h2", "Considerações finais"),
            ("p", "Retome a pergunta e os objetivos, sintetize os principais achados e delimite o que o estudo não conseguiu responder. Evite apresentar dados novos sem análise ou ampliar conclusões para além do material pesquisado."),
            ("h2", "Referências, apêndices e anexos"),
            ("p", "As referências identificam as obras citadas. Apêndices reúnem materiais elaborados pelo autor; anexos podem apresentar documentos de terceiros usados na pesquisa. Confira o manual para saber quando cada elemento é apropriado."),
            ("callout", "Conferência final", "Compare a estrutura com o guia atualizado do curso e verifique se a pergunta aparece ligada aos objetivos, ao método, aos resultados e às conclusões."),
            ("p", "Para a apresentação do documento, consulte o serviço de [normalização acadêmica](/servicos/normalizacao-abnt/).")
        ]
    },
    {
        "slug": "projeto-de-pesquisa", "category": "Projeto",
        "title": "Projeto de pesquisa: problema, objetivos e método",
        "description": "Como organizar problema, objetivos, justificativa e método em um projeto acadêmico coerente.",
        "intro": "Um projeto explica o que será investigado, por que a questão importa e como o estudo será conduzido.",
        "blocks": [
            ("p", "O projeto de pesquisa transforma uma ideia inicial em um plano que pode ser discutido com o orientador e avaliado pela instituição. A forma e os itens obrigatórios variam; use o roteiro do curso como referência principal."),
            ("h2", "Problema e pergunta"),
            ("p", "O problema descreve a situação que motiva a pesquisa. A pergunta define o que o estudo pretende compreender. Um recorte claro ajuda a limitar tema, fontes e período; uma questão ampla pode gerar objetivos e métodos difíceis de cumprir."),
            ("h2", "Objetivos"),
            ("p", "O objetivo geral apresenta a ação central da pesquisa. Os objetivos específicos descrevem etapas necessárias para chegar a esse resultado. Use verbos que expressem ações observáveis e confira se cada etapa aparece no método."),
            ("h2", "Justificativa"),
            ("p", "A justificativa explica por que a questão merece investigação dentro do curso ou da área. Ela pode apresentar o contexto, o problema prático ou teórico e a contribuição esperada, sem prometer efeitos que a pesquisa não pode comprovar."),
            ("h2", "Referencial e método"),
            ("p", "O referencial delimita os conceitos e estudos que ajudam a interpretar o problema. O método descreve fontes, critérios de seleção, procedimentos e forma de análise. Escolher uma técnica sem relacioná-la à pergunta deixa o projeto difícil de avaliar."),
            ("h2", "Cronograma e viabilidade"),
            ("p", "Distribua leitura, autorizações, coleta, análise, redação e revisão em etapas. Inclua prazos institucionais e tempo para ajustes. Se alguma etapa depende de terceiros, considere essa dependência ao planejar a data de entrega."),
            ("callout", "Antes de enviar ao orientador", "Confira se problema, objetivo geral, objetivos específicos e método tratam do mesmo recorte. Anexe o roteiro oficial e identifique as decisões que ainda estão em aberto."),
            ("p", "Se seu projeto ainda está em definição, a página de [orientação de TCC](/servicos/orientacao-de-tcc/) descreve o tipo de suporte oferecido.")
        ]
    },
    {
        "slug": "cronograma-de-tcc", "category": "Planejamento",
        "title": "Cronograma de TCC: como distribuir as etapas",
        "description": "Monte um cronograma de TCC que considere leituras, aprovações, coleta, análise, escrita e revisão.",
        "intro": "Um cronograma útil mostra as dependências entre etapas e reserva tempo para imprevistos e devolutivas.",
        "blocks": [
            ("p", "O cronograma começa pela data real de entrega e pelas regras do curso. Liste o que ainda falta, estime o tempo de cada atividade e identifique quais etapas dependem de autorização, acesso a dados ou retorno de outras pessoas."),
            ("h2", "Separe o trabalho em atividades observáveis"),
            ("p", "Em vez de escrever apenas “fazer o TCC”, divida o percurso: finalizar recorte, revisar literatura, preparar instrumento, solicitar autorização, coletar dados, analisar, escrever capítulos, receber devolutiva e fazer ajustes."),
            ("h2", "Registre dependências"),
            ("p", "A coleta pode depender de aprovação ética, permissão de acesso ou agenda dos participantes. A redação das considerações finais depende da análise. Marque essas relações no plano para evitar reservar tempo para uma tarefa antes de obter os materiais necessários."),
            ("h2", "Use entregas intermediárias"),
            ("p", "Defina produtos menores, como um sumário provisório, uma matriz de leitura, uma versão do método ou um capítulo para revisão. Uma entrega intermediária facilita a conversa com o orientador e mostra quais decisões ainda precisam de resposta."),
            ("h2", "Reserve tempo para revisar"),
            ("p", "Guarde uma etapa para leitura completa, conferência de citações, referências, tabelas e formatação. Ajustes finais podem levar mais tempo quando o documento tem muitas seções ou quando o manual institucional define regras específicas."),
            ("h2", "Atualize o plano quando algo mudar"),
            ("p", "Se uma fonte ficar indisponível ou a coleta atrasar, registre o que mudou, quais etapas dependem disso e qual alternativa cabe nas regras do curso. Converse com o orientador antes de alterar o desenho da pesquisa."),
            ("callout", "Modelo simples de tabela", "Atividade | início previsto | conclusão prevista | dependência | situação. Atualize as datas quando receber uma nova orientação ou quando uma etapa terminar."),
            ("p", "Se precisar rever recorte e etapas, veja o serviço de [orientação acadêmica](/servicos/orientacao-de-tcc/).")
        ]
    },
    {
        "slug": "como-organizar-referencias", "category": "Normalização",
        "title": "Como organizar referências de um trabalho acadêmico",
        "description": "Boas práticas para registrar fontes durante a pesquisa e conferir citações e referências antes da entrega.",
        "intro": "Anotar os dados bibliográficos no momento da leitura reduz retrabalho e ajuda a manter cada citação ligada à fonte consultada.",
        "blocks": [
            ("p", "A lista de referências identifica materiais citados no trabalho. Sua apresentação depende das normas aplicáveis e do manual institucional. O processo mais seguro começa antes da redação final: registre os dados completos de cada fonte enquanto pesquisa."),
            ("h2", "Guarde a origem de cada ideia"),
            ("p", "Ao fazer uma anotação, registre autor, título, ano, endereço ou identificador e a página consultada quando houver. Marque se o trecho é uma citação direta, uma paráfrase ou uma observação sua. Essa distinção ajuda a evitar confusão na escrita."),
            ("h2", "Mantenha uma lista única de fontes"),
            ("p", "Use uma planilha ou gerenciador bibliográfico para guardar as referências. Evite criar várias listas locais em arquivos diferentes. Inclua um campo de situação, como “lida”, “citada” ou “conferir dados”, para localizar pendências."),
            ("h2", "Confira a relação entre texto e lista"),
            ("list", [
                "Cada citação no texto deve apontar para uma fonte identificável.",
                "Cada referência listada deve corresponder a material consultado e citado.",
                "Nomes, datas e títulos precisam ser iguais no texto e na lista.",
                "Links devem abrir o documento ou a página da fonte, quando aplicável."
            ]),
            ("h2", "Não complete dados por suposição"),
            ("p", "Se um dado bibliográfico estiver ausente, procure a página editorial, o repositório ou o documento original. Não invente número, página, editora ou data para preencher um campo. Registre a pendência e peça orientação quando o padrão do curso não estiver claro."),
            ("h2", "Use ferramentas com conferência humana"),
            ("p", "Gerenciadores podem formatar entradas, mas os dados importados podem conter erros. Compare cada registro com a fonte consultada e siga o manual da instituição, que pode trazer exemplos próprios."),
            ("callout", "Revisão final", "Faça uma passagem só para comparar citações e referências. Depois confira a apresentação conforme as instruções do curso."),
            ("p", "A página de [normalização acadêmica](/servicos/normalizacao-abnt/) explica o escopo do serviço de formatação.")
        ]
    },
    {
        "slug": "qualitativa-ou-quantitativa", "category": "Metodologia",
        "title": "Pesquisa qualitativa ou quantitativa: como escolher",
        "description": "Entenda a diferença entre objetivos qualitativos e quantitativos e como relacionar abordagem e pergunta de pesquisa.",
        "intro": "A escolha da abordagem depende do tipo de pergunta, das fontes e dos procedimentos que o estudo consegue realizar.",
        "blocks": [
            ("p", "Qualitativa e quantitativa descrevem modos diferentes de produzir e interpretar evidências. A escolha não deve começar pelo programa de computador disponível, mas pela pergunta, pelos objetivos e pelo material que será estudado."),
            ("h2", "Quando a pergunta busca compreender significados"),
            ("p", "Uma abordagem qualitativa pode ser adequada quando a pesquisa investiga interpretações, práticas, experiências ou sentidos em documentos, entrevistas ou observações. O projeto precisa definir o material, os critérios de seleção e os passos de análise."),
            ("h2", "Quando a pergunta descreve medidas ou relações"),
            ("p", "Uma abordagem quantitativa trabalha com variáveis e registros que podem ser organizados numericamente. O desenho precisa explicar a população ou amostra, a forma de coleta, as medidas e os procedimentos usados para resumir ou comparar os dados."),
            ("h2", "Combinar abordagens pede integração"),
            ("p", "Um estudo pode usar dados qualitativos e quantitativos, desde que explique por que os dois materiais são necessários e como serão relacionados. Reunir uma entrevista e uma tabela, sem explicar a função de cada uma, não define por si só um método combinado."),
            ("h2", "Perguntas para decidir"),
            ("list", [
                "Que tipo de resposta a pergunta de pesquisa busca?",
                "Quais fontes ou dados estão disponíveis?",
                "Como cada registro será selecionado e analisado?",
                "O curso exige autorizações ou procedimentos específicos?",
                "Você consegue explicar os limites da abordagem escolhida?"
            ]),
            ("callout", "Escolha coerente", "A abordagem e os procedimentos precisam responder à mesma pergunta. Descreva o percurso com clareza para que o leitor compreenda o que foi feito."),
            ("p", "Para discutir desenho, dados e procedimentos, consulte o serviço de [metodologia e análise](/servicos/metodologia-e-analise/).")
        ]
    }
]

PAGES = [
    {
        "path":"index.html","kind":"home","nav":"home",
        "title":"Comprar TCC e Monografia | EDUC TECH LTDA",
        "description":"Comprar TCC e Monografia é uma marca da EDUC TECH LTDA, CNPJ 68.211.989/0001-16, Instituição de Educação Autônoma e EAD. Orientação acadêmica, revisão e formatação ABNT.",
        "h1":"Orçamento para TCC e monografia.",
        "intro":"Apoio técnico para você desenvolver o próprio trabalho: orientação acadêmica, revisão textual, normalização e metodologia.",
        "blocks":[
            ("h2","Apoio adequado à etapa do trabalho"),
            ("p","Cada curso tem regras próprias. O atendimento considera o manual da instituição, o prazo, as observações do orientador e o material já produzido. A proposta descreve o escopo e a forma de devolutiva antes do início."),
            ("h2","Serviços técnicos para pesquisa e escrita"),
            ("p","O apoio pode envolver delimitação do tema, revisão de texto, normalização acadêmica, organização de referências ou compreensão de procedimentos metodológicos. O serviço é definido conforme a necessidade informada e os documentos enviados."),
            ("h2","Autoria preservada"),
            ("p","O estudante conduz a pesquisa, escolhe e confere as fontes, decide como aplicar os comentários e responde pelo documento apresentado. Não há venda de trabalho pronto, fabricação de dados ou promessa de aprovação."),
            ("h2","Orçamento sem surpresa"),
            ("p","Como referência inicial, os serviços cobrados por página ficam entre R$ 10 e R$ 40. O valor final depende do tipo de apoio, da extensão, do prazo e das condições do arquivo. A equipe confirma o escopo e o preço antes de iniciar."),
        ],
        "faqs":[
            ("Quanto custa o apoio para TCC?", "As faixas orientativas começam em R$ 10 a R$ 12 por página e podem chegar a R$ 30 a R$ 40, conforme o serviço e o nível de trabalho. O orçamento final é confirmado após a análise do escopo."),
            ("Vocês vendem um TCC pronto?", "Não. A equipe oferece orientação, revisão, normalização e apoio metodológico. O estudante pesquisa, escreve e apresenta o próprio trabalho."),
            ("Como recebo um orçamento?", "Informe o tipo de trabalho, a etapa atual, o número aproximado de páginas e o prazo. A equipe confirma o que está incluído e envia o valor antes do início."),
            ("O atendimento é presencial?", "O atendimento é on-line pelo WhatsApp, para estudantes de todo o Brasil."),
            ("Quando devo pagar pela assessoria técnica?", "O pagamento é realizado após a entrega do serviço contratado, sem adiantamento. O escopo e o valor são combinados antes do início."),
            ("O preço por página vale para todos os serviços?", "Não necessariamente. A faixa é orientativa para solicitações cobradas por página. A proposta explica o critério usado para cada pedido.")
        ]
    },
    {
        "path":"servicos/index.html","kind":"services","nav":"services",
        "title":"Serviços de Apoio Acadêmico | TCC, Revisão, ABNT e Metodologia",
        "description":"Veja os serviços de orientação de TCC, revisão acadêmica, formatação ABNT e apoio em metodologia e análise de dados.",
        "h1":"Serviços de apoio acadêmico",
        "intro":"Escolha o apoio de acordo com a etapa do seu trabalho. O escopo e as condições são explicados antes do início.",
        "blocks":[
            ("h2","Qual apoio faz sentido para sua etapa?"),
            ("p","A descrição abaixo ajuda a identificar o tipo de demanda. Se houver dúvida, envie o arquivo atual e o roteiro do curso pelo WhatsApp. A equipe conversa com você antes de definir uma proposta."),
            ("h2","Como escolher"),
            ("list",[
                "Projeto ainda sem recorte definido: orientação acadêmica.",
                "Texto já escrito que pede correção e comentários: revisão de texto.",
                "Documento pronto para conferir apresentação: normalização acadêmica.",
                "Dúvida sobre fontes, procedimentos ou dados: apoio em metodologia."
            ]),
            ("callout","O estudante continua no centro do trabalho","A equipe trabalha com os materiais enviados e explica as devolutivas. Pesquisa, autoria, validação de fontes e apresentação final ficam com o estudante.")
        ]
    },
    {
        "path":"como-funciona/index.html","kind":"standard","nav":"process",
        "title":"Como Funciona o Atendimento Acadêmico | Etapas, Escopo e Prazo",
        "description":"Entenda as etapas do atendimento: conversa inicial, avaliação do material, proposta clara e devolutiva por WhatsApp.",
        "h1":"Como funciona o atendimento",
        "intro":"Você explica a necessidade. A equipe avalia o material e combina o escopo antes de iniciar qualquer atividade.",
        "blocks":[
            ("steps",[
                ("1. Envie as informações principais","Conte o curso, o tipo de trabalho, a etapa atual, o prazo e a dúvida que deseja resolver. Envie o manual da instituição e a versão do documento, se houver."),
                ("2. Avaliação da demanda","A equipe lê as informações para identificar o serviço adequado e confirmar se o pedido está dentro do escopo de orientação, revisão, normalização ou metodologia."),
                ("3. Proposta antes do início","A proposta descreve atividades, prazo, arquivos necessários e condições. Leia os itens e peça esclarecimentos antes de aceitar."),
                ("4. Atendimento e devolutiva","A equipe realiza o escopo combinado e envia as orientações pelo canal acordado. Você confere o material e decide como aplicar cada comentário ao próprio trabalho.")
            ]),
            ("h2","Informações que ajudam na avaliação"),
            ("list",[
                "Tipo de trabalho e curso.",
                "Manual ou roteiro da instituição.",
                "Data de entrega e observações do orientador.",
                "Arquivo atual e indicação da etapa que pede apoio."
            ]),
            ("h2","Decisões que permanecem com o estudante"),
            ("p","Você escolhe as fontes, confere a precisão das informações, aprova as mudanças no próprio texto e responde pela versão enviada à instituição. O atendimento não inclui produção de trabalhos para entrega em nome do estudante."),
            ("callout","Atendimento pelo WhatsApp","+55 (41) 98501-5076. Envie o prazo, a etapa atual e o tipo de apoio que você procura.")
        ]
    },
    {
        "path":"artigos/index.html","kind":"articles","nav":"articles",
        "title":"Guias de TCC, Metodologia e ABNT | Caderno Acadêmico",
        "description":"Guias práticos sobre escolha do tema, projeto de pesquisa, cronograma, estrutura de TCC, referências e metodologia.",
        "h1":"Caderno acadêmico",
        "intro":"Conteúdo de apoio para organizar decisões de pesquisa, escrever com mais clareza e conferir o trabalho antes da entrega."
    },
    {
        "path":"sobre/index.html","kind":"about","nav":"about",
        "title":"Sobre a Empresa | EDUC TECH LTDA",
        "description":"Identificação da EDUC TECH LTDA, CNPJ 68.211.989/0001-16, responsável pela marca Comprar TCC e Monografia.",
        "h1":"Apoio acadêmico com escopo definido",
        "intro":"Atendimento on-line para orientar, revisar e normalizar trabalhos que continuam sendo escritos pelos próprios estudantes.",
        "blocks":[
            ("h2","Identificação da empresa"),
            ("p","Comprar TCC e Monografia é uma marca da EDUC TECH LTDA, CNPJ 68.211.989/0001-16, Instituição de Educação Autônoma e EAD. Endereço: Praia de Botafogo, 316, 1209, Sala 4 e Sala 5. E-mail: contato@eductech.com.br. Telefone: +55 (41) 98501-5076."),
            ("h2","Uma proposta técnica e transparente"),
            ("p","O atendimento começa pela necessidade apresentada, pelas instruções do curso, pelo prazo e pelo material já produzido. A equipe explica o tipo de apoio indicado, os limites do serviço e a forma de devolutiva antes de iniciar."),
            ("h2","Serviços oferecidos"),
            ("p","A empresa atende demandas de orientação de TCC, revisão acadêmica, normalização e apoio metodológico. O escopo é definido antes do início, com explicação sobre os materiais necessários e as atividades previstas."),
            ("h2","Como a proposta funciona"),
            ("p","O atendimento usa os materiais enviados pelo estudante e as regras do curso. A equipe pode registrar dúvidas, apontar ajustes e explicar opções. O estudante decide como usar a devolutiva e continua responsável pelo conteúdo apresentado."),
            ("h2","Transparência sobre autoria"),
            ("p","A empresa não oferece trabalho pronto para ser apresentado como produção do aluno, não fabrica dados e não promete aprovação. Os serviços têm finalidade de orientação e revisão; o estudante produz e entrega o próprio trabalho."),
            ("h2","Canal de atendimento"),
            ("p","O contato é feito pelo WhatsApp, no número +55 (41) 98501-5076. Consulte a [página de contato](/contato/) para iniciar uma conversa e solicitar um orçamento.")
        ]
    },
    {
        "path":"contato/index.html","kind":"contact","nav":"contact",
        "title":"Contato e Orçamento | Comprar TCC e Monografia",
        "description":"Fale pelo WhatsApp sobre curso, prazo e etapa do trabalho. Atendimento on-line em todo o Brasil.",
        "h1":"Fale com a equipe",
        "intro":"Envie os detalhes da etapa acadêmica e receba uma avaliação do escopo antes de contratar.",
        "blocks":[
            ("h2","O que informar na primeira mensagem"),
            ("list",[
                "Curso e tipo de trabalho.",
                "Prazo de entrega e etapa atual.",
                "Orientações do curso ou do orientador.",
                "O tipo de suporte que você procura."
            ]),
            ("p","Envie somente documentos necessários para compreender o pedido. Remova dados pessoais de terceiros e informações sensíveis que não tenham relação com a demanda.")
        ]
    },
    {
        "path":"politica-de-privacidade/index.html","kind":"legal","nav":"privacy",
        "title":"Política de Privacidade | Comprar TCC e Monografia",
        "description":"Informações sobre a navegação no site e os dados enviados pelo visitante ao iniciar contato pelo WhatsApp.",
        "h1":"Política de Privacidade",
        "intro":"Esta página explica quais dados podem ser tratados durante a navegação e no contato pelo WhatsApp.",
        "blocks":[
            ("h2","Responsável pelo atendimento"),
            ("p","O site Comprar TCC e Monografia é operado pela EDUC TECH LTDA, CNPJ 68.211.989/0001-16, Instituição de Educação Autônoma e EAD. Endereço: Praia de Botafogo, 316, 1209, Sala 4 e Sala 5. Para assuntos sobre dados pessoais e atendimento, escreva para contato@eductech.com.br ou fale pelo WhatsApp +55 (41) 98501-5076."),
            ("h2","Dados tratados pela navegação"),
            ("p","O site não possui cadastro, área de usuário, pagamento, envio de arquivos ou ferramenta de medição de audiência. O simulador de orçamento calcula uma faixa no navegador. Se você escolher abrir o WhatsApp, os dados incluídos na mensagem só serão enviados quando você decidir enviá-la pelo próprio aplicativo."),
            ("h2","Contato pelo WhatsApp"),
            ("p","Ao abrir o WhatsApp, o visitante passa a usar um serviço de terceiro e envia as informações que decidir compartilhar. A equipe pode usar os dados recebidos para responder à solicitação, avaliar o escopo e acompanhar o atendimento. A política e as opções de privacidade do WhatsApp são definidas pelo próprio provedor."),
            ("h2","Envio de arquivos"),
            ("p","O site não recebe arquivos. Se a equipe pedir materiais durante o atendimento, compartilhe somente o necessário e remova identificadores de participantes e dados de terceiros sempre que possível. O prazo de guarda e descarte dos materiais recebidos deve constar nas condições do atendimento."),
            ("h2","Direitos e pedidos"),
            ("p","Para pedir informação sobre dados enviados à equipe, use o canal de contato acima e descreva a conversa ou arquivo a que o pedido se refere. A empresa poderá pedir informações proporcionais para localizar o atendimento sem expor dados de outra pessoa."),
            ("h2","Cookies e preferências"),
            ("p","O banner permite aceitar ou recusar categorias opcionais e reabrir as preferências. No protótipo, nenhuma ferramenta de análise ou publicidade está conectada. A escolha fica guardada no navegador para manter a decisão entre visitas. Consulte a [Política de Cookies](/politica-de-cookies/)."),
            ("h2","Identificação e canal de privacidade"),
            ("callout","Identificação da empresa","Controladora dos dados no contexto deste site: EDUC TECH LTDA, CNPJ 68.211.989/0001-16, marca Comprar TCC e Monografia. Endereço: Praia de Botafogo, 316, 1209, Sala 4 e Sala 5. Canal de contato e privacidade: contato@eductech.com.br.")
        ]
    },
    {
        "path":"termos-de-uso/index.html","kind":"legal","nav":"terms",
        "title":"Termos de Uso | Comprar TCC e Monografia",
        "description":"Termos de navegação e informações sobre o escopo educacional dos serviços de orientação, revisão, ABNT e metodologia.",
        "h1":"Termos de Uso",
        "intro":"Condições para navegação neste site e informações gerais sobre os serviços apresentados.",
        "blocks":[
            ("h2","Finalidade do conteúdo"),
            ("p","O site apresenta informações sobre orientação acadêmica, revisão de texto, normalização e apoio metodológico. Os guias são materiais de apoio e não substituem o manual do curso, a orientação do professor ou as regras da instituição."),
            ("h2","Autoria e responsabilidade acadêmica"),
            ("p","O estudante conduz a pesquisa, seleciona e confere as fontes, escreve o trabalho e responde pela versão submetida. Os serviços apresentados não incluem a venda ou a entrega de trabalho pronto para avaliação, fabricação de dados ou promessa de nota, aprovação ou publicação."),
            ("h2","Propostas de atendimento"),
            ("p","Cada pedido passa por avaliação de escopo. Atividades, materiais, prazo e condições são apresentados antes do início. O cliente deve conferir as condições e esclarecer dúvidas antes de aceitar a proposta."),
            ("h2","Pagamento após a entrega"),
            ("p","O preço e o escopo do serviço são acordados antes do início. O pagamento é devido após a entrega da orientação, revisão, normalização ou apoio metodológico contratado, sem cobrança antecipada. As condições comerciais devem constar da proposta escrita, preservados os direitos legais do consumidor."),
            ("h2","Uso dos artigos"),
            ("p","Os guias podem ser consultados para estudo pessoal. A reprodução integral para fins comerciais depende de autorização do titular dos direitos aplicáveis. Citações devem identificar a fonte e seguir as regras acadêmicas do curso."),
            ("h2","Links externos"),
            ("p","Links para WhatsApp e outros provedores levam a serviços que têm políticas próprias. A empresa não controla a disponibilidade ou o conteúdo de páginas externas."),
            ("h2","Contato"),
            ("p","Este site e a marca Comprar TCC e Monografia são operados pela EDUC TECH LTDA, CNPJ 68.211.989/0001-16, Instituição de Educação Autônoma e EAD. Endereço: Praia de Botafogo, 316, 1209, Sala 4 e Sala 5. Contato: contato@eductech.com.br ou WhatsApp +55 (41) 98501-5076.")
        ]
    },
    {
        "path":"orcamento/index.html","kind":"quote","nav":"quote",
        "title":"Orçamento para TCC e Monografia | Estimativa por Página",
        "description":"Simule uma faixa de orçamento para apoio acadêmico por página e envie os dados do seu pedido pelo WhatsApp.",
        "h1":"Peça um orçamento claro para seu TCC",
        "intro":"Informe o serviço, o tamanho do arquivo e o prazo. A estimativa aparece antes da conversa e o valor final é confirmado com o escopo.",
        "blocks":[]
    },
    {
        "path":"universidades/index.html","kind":"universities","nav":"universities",
        "title":"Apoio para TCC por Universidade e Estado | Comprar TCC e Monografia",
        "description":"Encontre apoio acadêmico por região, estado e universidade. Consulte o manual do curso e solicite orçamento pelo WhatsApp.",
        "h1":"Guias de TCC por universidade e estado",
        "intro":"Escolha sua região e estado para localizar o guia institucional. Cada página será baseada no manual e no repositório oficial da universidade.",
        "blocks":[]
    },
    {
        "path":"politica-de-cookies/index.html","kind":"legal","nav":"cookies",
        "title":"Política de Cookies | Comprar TCC e Monografia",
        "description":"Saiba como as preferências de cookies são registradas e como aceitar ou recusar categorias opcionais.",
        "h1":"Política de Cookies",
        "intro":"Veja quais tecnologias o site usa, como suas preferências ficam guardadas e como alterá-las.",
        "blocks":[
            ("h2","Estado atual do site"),
            ("p","O site não utiliza ferramentas de análise de audiência, publicidade ou rastreamento de comportamento. O banner de consentimento é funcional; as categorias opcionais permanecem sem scripts conectados."),
            ("h2","Preferências armazenadas no navegador"),
            ("p","Quando você escolhe uma opção no banner, o site grava essa escolha no armazenamento local do navegador para não perguntar a cada visita. O registro não inclui nome, telefone ou conteúdo de mensagens."),
            ("h2","Categorias disponíveis"),
            ("list",["Essenciais: permitem lembrar a escolha feita no banner e manter recursos básicos do site.","Análise: opção apresentada no painel, sem ferramenta de medição conectada nesta versão.","Publicidade: opção apresentada no painel, sem ferramenta de publicidade conectada nesta versão."]),
            ("h2","Como mudar sua escolha"),
            ("p","Use o link “Preferências de cookies” no rodapé para reabrir o painel. Você pode aceitar, recusar ou guardar uma escolha personalizada."),
            ("h2","Serviços externos"),
            ("p","Ao abrir o WhatsApp, você passa a utilizar um serviço externo sujeito às políticas próprias do provedor. O site não controla os dados tratados dentro desse aplicativo.")
        ]
    },
    {
        "path":"acessibilidade/index.html","kind":"standard","nav":"about",
        "title":"Acessibilidade do Site | Comprar TCC e Monografia",
        "description":"Recursos de navegação, leitura e acessibilidade do site e canal para relatar barreiras.",
        "h1":"Acessibilidade",
        "intro":"Recursos de leitura, navegação por teclado e adaptação a diferentes tamanhos de tela.",
        "blocks":[
            ("h2","Recursos da interface"),
            ("list",[
                "Estrutura semântica de navegação, títulos e conteúdo principal.",
                "Atalho para pular ao conteúdo.",
                "Foco visível em links, botões e controles.",
                "Contraste legível e texto que se adapta à largura da tela.",
                "Menu móvel com controle de abrir e fechar.",
                "Respeito à preferência do dispositivo por movimento reduzido."
            ]),
            ("h2","Relatar uma barreira"),
            ("p","Se encontrar uma dificuldade de leitura ou navegação, descreva a página e o recurso utilizado pelo [canal de contato](/contato/). A equipe pode avaliar a necessidade de ajustes.")
        ]
    }
]

for service in SERVICES:
    PAGES.append({
        "path": "servicos/" + service["slug"] + "/index.html",
        "kind": "service",
        "nav": "services",
        "title": service["name"] + " | Comprar TCC e Monografia",
        "description": service["description"],
        "h1": service["name"],
        "intro": service["short"],
        "service": service,
        "blocks": service["blocks"],
        "faqs": service["faq"]
    })

for article in ARTICLES:
    PAGES.append({
        "path": "artigos/" + article["slug"] + "/index.html",
        "kind": "article",
        "nav": "articles",
        "title": article["title"] + " | Caderno Acadêmico",
        "description": article["description"],
        "h1": article["title"],
        "intro": article["intro"],
        "article": article,
        "blocks": article["blocks"]
    })

NAV = [
    ("Serviços", "/servicos/", "services"),
    ("Como funciona", "/como-funciona/", "process"),
    ("Universidades", "/universidades/", "universities"),
    ("Artigos", "/artigos/", "articles"),
    ("Sobre", "/sobre/", "about"),
    ("Contato", "/contato/", "contact")
]

REGIONS = [
    ("Norte", [("AC","Acre"),("AP","Amapá"),("AM","Amazonas"),("PA","Pará"),("RO","Rondônia"),("RR","Roraima"),("TO","Tocantins")]),
    ("Nordeste", [("AL","Alagoas"),("BA","Bahia"),("CE","Ceará"),("MA","Maranhão"),("PB","Paraíba"),("PE","Pernambuco"),("PI","Piauí"),("RN","Rio Grande do Norte"),("SE","Sergipe")]),
    ("Centro-Oeste", [("DF","Distrito Federal"),("GO","Goiás"),("MT","Mato Grosso"),("MS","Mato Grosso do Sul")]),
    ("Sudeste", [("ES","Espírito Santo"),("MG","Minas Gerais"),("RJ","Rio de Janeiro"),("SP","São Paulo")]),
    ("Sul", [("PR","Paraná"),("RS","Rio Grande do Sul"),("SC","Santa Catarina")])
]

LABELS = {
    "servicos":"Serviços",
    "orcamento":"Orçamento",
    "universidades":"Universidades",
    "regioes":"Regiões",
    "politica-de-cookies":"Cookies",
    "orientacao-de-tcc":"Orientação acadêmica",
    "revisao-academica":"Revisão acadêmica",
    "normalizacao-abnt":"Normalização ABNT",
    "metodologia-e-analise":"Metodologia e análise",
    "como-funciona":"Como funciona",
    "artigos":"Artigos",
    "como-escolher-tema-de-tcc":"Escolha do tema",
    "estrutura-de-tcc":"Estrutura de TCC",
    "projeto-de-pesquisa":"Projeto de pesquisa",
    "cronograma-de-tcc":"Cronograma de TCC",
    "como-organizar-referencias":"Referências",
    "qualitativa-ou-quantitativa":"Abordagens de pesquisa",
    "sobre":"Sobre",
    "contato":"Contato",
    "politica-de-privacidade":"Privacidade",
    "termos-de-uso":"Termos",
    "acessibilidade":"Acessibilidade"
}

def esc(value):
    return html.escape(str(value), quote=True)

def inline(value):
    value = esc(value)
    value = re.sub(r"\[([^\]]+)\]\(\s*(/[^)\s]+)\s*\)", r'<a href="\2">\1</a>', value)
    value = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", value)
    return value

def route_url(path):
    if path == "index.html":
        return BASE + "/"
    route = path[:-10] if path.endswith("index.html") else path
    return BASE + "/" + route.strip("/") + "/"

def render_blocks(blocks):
    output = []
    for item in blocks:
        kind = item[0]
        if kind == "h2":
            output.append("<h2>" + inline(item[1]) + "</h2>")
        elif kind == "h3":
            output.append("<h3>" + inline(item[1]) + "</h3>")
        elif kind == "p":
            output.append("<p>" + inline(item[1]) + "</p>")
        elif kind == "list":
            output.append("<ul class=\"editor-list\">" + "".join("<li>" + inline(x) + "</li>" for x in item[1]) + "</ul>")
        elif kind == "callout":
            output.append('<aside class="editor-callout"><strong>' + inline(item[1]) + "</strong><p>" + inline(item[2]) + "</p></aside>")
        elif kind == "steps":
            cards = "".join('<article><h3>' + inline(title) + "</h3><p>" + inline(text) + "</p></article>" for title, text in item[1])
            output.append('<div class="steps-grid">' + cards + "</div>")
        elif kind == "faq":
            output.append(render_faq(item[1]))
        elif kind == "table":
            head = "".join("<th>" + inline(x) + "</th>" for x in item[1])
            rows = "".join("<tr>" + "".join("<td>" + inline(c) + "</td>" for c in row) + "</tr>" for row in item[2])
            output.append('<div class="table-scroll"><table><thead><tr>' + head + "</tr></thead><tbody>" + rows + "</tbody></table></div>")
    return "\n".join(output)

def render_faq(faqs):
    return '<div class="faq-list">' + "".join(
        '<details><summary>' + inline(q) + '<span aria-hidden="true">+</span></summary><p>' + inline(a) + "</p></details>"
        for q,a in faqs
    ) + "</div>"

def article_time(article):
    words = 0
    for block in article["blocks"]:
        for value in block[1:]:
            if isinstance(value,str):
                words += len(value.split())
            elif isinstance(value,list):
                words += sum(len(str(x).split()) for x in value)
    return max(3,round(words/180))

def schema_for(page, canonical):
    org_id = BASE + "/#organization"
    data = []
    if page["kind"] == "home":
        org = {
            "@context":"https://schema.org",
            "@type":["Organization","EducationalOrganization"],
            "@id":org_id,
            "name":ORG_NAME,
            "legalName":LEGAL_NAME,
            "alternateName":"Comprar TCC",
            "taxID":CNPJ,
            "url":BASE + "/",
            "email":COMPANY_EMAIL,
            "address":{
                "@type":"PostalAddress",
                "streetAddress":ADDRESS,
                "addressCountry":"BR"
            },
            "logo":{"@type":"ImageObject","url":BASE + "/assets/logo.svg"},
            "image":BASE + "/assets/social-card.webp",
            "description":"EDUC TECH LTDA (CNPJ 68.211.989/0001-16), Instituição de Educação Autônoma e EAD, responsável pela marca Comprar TCC e Monografia. Atua com orientação acadêmica, revisão textual, normalização e metodologia.",
            "telephone":"+55-41-98501-5076",
            "areaServed":{"@type":"Country","name":"Brasil"},
            "contactPoint":{
                "@type":"ContactPoint",
                "telephone":"+55-41-98501-5076",
                "email":COMPANY_EMAIL,
                "contactType":"customer service",
                "availableLanguage":["Portuguese"]
            },
            "knowsAbout":["Orientação acadêmica","Revisão textual","Normalização acadêmica","Metodologia de pesquisa"]
        }
        data = [org,{"@context":"https://schema.org","@type":"WebSite","name":ORG_NAME,"url":BASE+"/","inLanguage":"pt-BR","publisher":{"@id":org_id}}]
    elif page["kind"] == "service":
        service = page["service"]
        data = [{"@context":"https://schema.org","@type":"Service","name":service["name"],"serviceType":service["name"],"provider":{"@id":org_id},"areaServed":{"@type":"Country","name":"Brasil"},"url":canonical,"description":page["description"]}]
    elif page["kind"] == "article":
        article = page["article"]
        author = {"@type":"Organization","@id":org_id,"name":ORG_NAME,"url":BASE+"/sobre/"}
        data = [{"@context":"https://schema.org","@type":"Article","headline":article["title"],"description":article["description"],"mainEntityOfPage":{"@type":"WebPage","@id":canonical},"inLanguage":"pt-BR","author":author,"publisher":{"@id":org_id},"articleSection":article["category"]}]
    elif page["kind"] == "about":
        data = [{"@context":"https://schema.org","@type":"AboutPage","name":page["title"],"url":canonical,"mainEntity":{"@id":org_id}}]
    elif page["kind"] == "contact":
        data = [{"@context":"https://schema.org","@type":"ContactPage","name":page["title"],"url":canonical,"mainEntity":{"@id":org_id}}]
    elif page["kind"] == "universities":
        data = [{"@context":"https://schema.org","@type":"CollectionPage","name":page["title"],"description":page["description"],"url":canonical,"isPartOf":{"@type":"WebSite","url":BASE+"/","name":ORG_NAME}}]
    else:
        data = [{"@context":"https://schema.org","@type":"WebPage","name":page["title"],"description":page["description"],"url":canonical,"isPartOf":{"@type":"WebSite","url":BASE+"/","name":ORG_NAME}}]
    if page.get("faqs"):
        data.append({
            "@context":"https://schema.org",
            "@type":"FAQPage",
            "mainEntity":[
                {
                    "@type":"Question",
                    "name":question,
                    "acceptedAnswer":{"@type":"Answer","text":answer}
                }
                for question,answer in page["faqs"]
            ]
        })
    return "\n".join('<script type="application/ld+json">' + json.dumps(x,ensure_ascii=False,separators=(",",":")) + "</script>" for x in data)

def breadcrumb_html(path):
    if path == "index.html":
        return ""
    bits = [x for x in path.split("/") if x and x != "index.html"]
    visible = ['<a href="/">Início</a>']
    items = [{"@type":"ListItem","position":1,"name":"Início","item":BASE+"/"}]
    cumulative = []
    for pos, bit in enumerate(bits, 2):
        cumulative.append(bit)
        label = LABELS.get(bit,bit.replace("-"," ").title())
        if pos == len(bits)+1:
            visible.append('<span aria-current="page">' + esc(label) + "</span>")
        else:
            visible.append('<a href="/' + "/".join(cumulative) + '/">' + esc(label) + "</a>")
        items.append({"@type":"ListItem","position":pos,"name":label,"item":BASE+"/"+"/".join(cumulative)+"/"})
    nav = '<nav class="breadcrumbs container" aria-label="Trilha de navegação">' + '<span class="crumb-sep">/</span>'.join(visible) + "</nav>"
    data = {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":items}
    return nav + '<script type="application/ld+json">' + json.dumps(data,ensure_ascii=False,separators=(",",":")) + "</script>"

def service_cards():
    return '<div class="service-list">' + "".join(
        '<article class="service-row"><div><p class="service-type">SERVIÇO</p><h3><a href="' + s["path"] + '">' + esc(s["name"]) + "</a></h3><p>" + esc(s["short"]) + '</p></div><a class="service-row-link" href="' + s["path"] + '">Ver escopo</a></article>'
        for s in SERVICES
    ) + "</div>"

def article_cards():
    return '<div class="article-grid">' + "".join(
        '<article class="article-card"><p class="article-category">' + esc(a["category"]) + '</p><h2><a href="/artigos/' + a["slug"] + '/">' + esc(a["title"]) + '</a></h2><p>' + esc(a["description"]) + '</p><a class="text-link" href="/artigos/' + a["slug"] + '/">Ler o guia</a></article>'
        for a in ARTICLES
    ) + "</div>"

def quote_widget(compact=False):
    label_id = "quick-pages" if compact else "quote-pages"
    out_id = "quick-estimate" if compact else "quote-estimate"
    return f'''<div class="quote-widget{' quote-widget-compact' if compact else ''}">
<p class="quote-kicker">ORÇAMENTO POR PÁGINA</p>
<label for="{label_id}">Quantas páginas, aproximadamente?<input id="{label_id}" data-quote-pages type="number" min="1" max="500" value="20" inputmode="numeric"></label>
<div class="estimate-result"><span>Faixa inicial estimada</span><output id="{out_id}" data-quote-output>R$ 200–R$ 800</output></div>
<p class="quote-disclaimer">Referência de R$ 10 a R$ 40 por página. O valor final depende do serviço, do prazo e do arquivo.</p>
<a class="button button-primary" href="/orcamento/">Completar orçamento</a>
</div>'''

def quote_form_html():
    return f'''<div class="quote-page-layout">
<div class="quote-context">
<p class="eyebrow eyebrow-blue">ESTIMATIVA TRANSPARENTE</p>
<h2>O valor é combinado antes do trabalho começar.</h2>
<p>As faixas orientativas informadas vão de R$ 10 a R$ 40 por página. A estimativa calcula esse intervalo; a equipe confirma o preço final depois de entender o tipo de serviço, a extensão, o prazo e as condições do arquivo.</p>
<div class="price-reference"><div><strong>R$ 10–12</strong><span>faixa inicial informada</span></div><div><strong>R$ 30–40</strong><span>faixa técnica informada</span></div></div>
<p class="small-note">As categorias de serviço ainda não foram associadas a uma faixa específica. O orçamento individual explica o critério aplicado.</p>
</div>
<form class="quote-form" action="/contato/" method="get" data-quote-form>
<h2>Monte sua solicitação</h2>
<label for="quote-service">Tipo de apoio<select id="quote-service" name="servico"><option>Orientação acadêmica</option><option>Revisão de texto</option><option>Normalização acadêmica</option><option>Metodologia e análise</option><option>Ainda não sei</option></select></label>
<label for="quote-pages-full">Número aproximado de páginas<input id="quote-pages-full" data-quote-pages type="number" min="1" max="500" value="20" inputmode="numeric" required></label>
<label for="quote-state">Estado onde você estuda<select id="quote-state" name="estado"><option value="">Selecione (opcional)</option>{''.join('<option value="'+uf+'">'+name+' ('+uf+')</option>' for _,states in REGIONS for uf,name in states)}</select></label>
<label for="quote-deadline">Prazo desejado<input id="quote-deadline" name="prazo" type="date"></label>
<div class="estimate-result estimate-result-large"><span>Faixa orientativa</span><output id="quote-estimate" data-quote-output>R$ 200–R$ 800</output><small>Estimativa, não é proposta final.</small></div>
<a class="button button-primary button-wide" id="quote-whatsapp" href="{WHATSAPP}" target="_blank" rel="noopener noreferrer">Enviar pedido pelo WhatsApp</a>
<p class="form-privacy">O cálculo acontece no seu navegador. Os dados só seguem para o WhatsApp se você abrir e enviar a mensagem.</p>
</form>
</div>'''

def region_navigation():
    return '<div class="region-list">' + ''.join('<section class="region-block" id="region-'+re.sub(r"[^a-z]+","-",name.lower())+'"><h3>'+esc(name)+'</h3><div class="state-list">'+''.join('<button type="button" class="state-button" data-state="'+uf+'" data-region="'+esc(name)+'" data-state-name="'+esc(state)+'">'+uf+' <span>'+esc(state)+'</span></button>' for uf,state in states)+'</div></section>' for name,states in REGIONS) + '</div>'

def universities_html():
    region_options = ''.join('<option value="'+esc(name)+'">'+esc(name)+'</option>' for name,_ in REGIONS)
    state_options = ''.join('<option value="'+uf+'" data-region="'+esc(region)+'">'+esc(name)+' ('+uf+')</option>' for region,states in REGIONS for uf,name in states)
    return f'''<section class="university-search section-tight">
<div class="directory-intro"><p class="eyebrow eyebrow-blue">BRASIL · 5 REGIÕES · 27 UFS</p><h2>Comece pelo lugar onde você estuda.</h2><p>Escolha região e estado, ou procure pelo nome da instituição. O guia específico será construído com o manual do curso, o repositório institucional e as regras oficiais disponíveis.</p></div>
<div class="directory-controls"><label for="region-filter">Região<select id="region-filter"><option value="">Todas as regiões</option>{region_options}</select></label><label for="state-filter">Estado<select id="state-filter"><option value="">Todos os estados</option>{state_options}</select></label><label class="institution-search" for="institution-search">Universidade<input id="institution-search" type="search" placeholder="Digite o nome da instituição"></label></div>
<p class="directory-status" id="directory-status" aria-live="polite">Selecione um estado para abrir a conversa de orçamento com essa informação preenchida.</p>
{region_navigation()}
<div class="institution-feature" id="institution-feature"><div><p class="eyebrow">PESQUISA INSTITUCIONAL</p><h2>Um guia útil começa no manual oficial.</h2><p>Informe sua instituição para localizar as regras acadêmicas aplicáveis. A conferência parte do manual do curso, do repositório institucional e das instruções oficiais disponíveis.</p><p>As orientações de formatação podem variar entre cursos da mesma universidade. Envie o nome do curso e o manual mais recente para que a conversa use as fontes corretas.</p></div><img src="/assets/images/revision-study.webp" width="1200" height="675" loading="lazy" decoding="async" alt="Pessoa consulta um trabalho acadêmico impresso"></div>
<div class="directory-cta"><div><p class="eyebrow eyebrow-blue">SEU CURSO NÃO APARECE?</p><h2>Informe a universidade no orçamento.</h2><p>A equipe confirma o manual e o escopo do pedido durante a conversa.</p></div><a class="button button-primary" id="directory-whatsapp" href="{WHATSAPP}" target="_blank" rel="noopener noreferrer">Pedir orçamento pelo WhatsApp</a></div>
</section>'''

def home_html(page):
    service_previews = ''.join(
        '<article class="service-card"><span class="service-index">0' + str(index) +
        '</span><div><p class="service-type">APOIO ACADÊMICO</p><h3><a href="' +
        service["path"] + '">' + esc(service["name"]) + '</a></h3><p>' +
        esc(service["short"]) + '</p><a class="card-link" href="' + service["path"] +
        '">Conhecer o serviço</a></div></article>'
        for index, service in enumerate(SERVICES, 1)
    )
    article_preview = ''.join(
        '<article class="article-line"><span class="article-number">0' + str(index) +
        '</span><div><p class="article-category">' + esc(article["category"]) +
        '</p><h3><a href="/artigos/' + article["slug"] + '/">' +
        esc(article["title"]) + '</a></h3></div><a class="article-arrow" href="/artigos/' +
        article["slug"] + '/" aria-label="Ler ' + esc(article["title"]) +
        '">Ler</a></article>'
        for index, article in enumerate(ARTICLES[:3], 1)
    )
    return f'''<main id="conteudo">
<section class="hero"><div class="container hero-layout">
<nav class="portal-directory" aria-label="Diretório universitário"><strong>EXPLORE O PORTAL</strong><a href="/servicos/">Serviços</a><a href="/orcamento/">Preços e orçamento</a><a href="/universidades/">Universidades</a><a href="/artigos/">Caderno acadêmico</a><a href="/servicos/normalizacao-abnt/">Normas ABNT</a><a href="/servicos/metodologia-e-analise/">Metodologia</a><a href="/como-funciona/">Como funciona</a><a href="/contato/">Atendimento</a><div class="portal-sticker" aria-hidden="true"><span class="pixel-star">★</span><br>ESTUDE<br>ONLINE</div><div class="retro-status" aria-hidden="true"><span>WEB 2.0</span><i></i><i></i><i></i><i></i><i></i></div></nav>
<div class="hero-copy"><p class="hero-kicker"><span aria-hidden="true"></span> APOIO ACADÊMICO · ATENDIMENTO ON-LINE</p><h1>{esc(page["h1"])}</h1><p class="hero-lede">{esc(page["intro"])}</p>
<div class="hero-price"><span class="price-label">FAIXA INFORMADA</span><strong>R$ 10–40</strong><span>por página, conforme o escopo</span></div>
<div class="hero-actions"><a class="button button-primary" href="/orcamento/">Fazer orçamento</a><a class="button button-secondary" href="{WHATSAPP}" target="_blank" rel="noopener noreferrer">WhatsApp · {PHONE_LABEL}</a></div>
<div class="payment-highlight"><strong>Pagamento após a entrega</strong><p>Contrate assessoria técnica acadêmica com escopo e preço combinados por escrito. Pague após receber o serviço contratado, sem adiantamento. A autoria do trabalho fica com você.</p></div></div>
<div class="hero-side"><div class="study-panel" aria-hidden="true"><div class="study-panel-top"><span>SEU PROJETO, PASSO A PASSO</span><span class="window-controls" aria-hidden="true"><i></i><i></i><i></i></span></div>
<svg class="study-illustration" viewBox="0 0 560 250" width="560" height="250" role="presentation">
<rect x="18" y="18" width="524" height="214" rx="16" fill="#d6f5ff"/>
<path d="M383 56h103v45H383z" fill="#a4e8ff"/><path d="M395 65h14v36h-14zm25 0h14v36h-14zm25 0h14v36h-14zm25 0h8v36h-8z" fill="#1748c9"/>
<path d="M373 55h123v8H373zM366 102h137v8H366zM351 111h165v8H351z" fill="#17253a"/>
<rect x="75" y="65" width="275" height="143" rx="8" fill="#fff" stroke="#17253a" stroke-width="3"/>
<path d="M75 83h275" stroke="#ff72b8" stroke-width="7"/><path d="M101 104h183M101 120h211M101 136h161M101 167h92M101 182h136" stroke="#a8bddc" stroke-width="4" stroke-linecap="round"/>
<path d="M295 153h29v38h-29z" fill="#ffe14d"/><path d="M301 162h17m-17 8h17m-17 8h12" stroke="#17253a" stroke-width="2" stroke-linecap="round"/>
<path d="m226 58 14-16 98 84-14 16z" fill="#ff72b8" stroke="#17253a" stroke-width="3"/><path d="m226 58-6 27 20-13" fill="#ffe14d" stroke="#17253a" stroke-width="3"/>
<circle cx="410" cy="173" r="35" fill="#ffe14d"/><path d="M392 173h36m-18-18v36" stroke="#17253a" stroke-width="4" stroke-linecap="round"/>
<path d="M448 144h52M448 157h34M448 189h51M448 202h28" stroke="#17253a" stroke-width="3" stroke-linecap="round"/>
<circle cx="64" cy="45" r="5" fill="#ff72b8"/><circle cx="510" cy="145" r="5" fill="#1748c9"/>
</svg><div class="study-panel-caption"><strong>Projeto</strong><span>Pesquisa · escrita · revisão</span></div></div>
{quote_widget(True)}</div>
</div></section>
<section class="proof-strip" aria-label="Informações do atendimento"><div class="container proof-grid"><div><b>01</b><span><strong>Escopo claro</strong><small>o que será feito</small></span></div><div><b>02</b><span><strong>Preço combinado</strong><small>pagamento após a entrega</small></span></div><div><b>03</b><span><strong>Contato direto</strong><small>pelo WhatsApp</small></span></div><div><b>04</b><span><strong>Autoria sua</strong><small>pesquisa e entrega</small></span></div></div></section>
<div class="container campus-portal" id="servicos">
<div class="campus-mast"><span>EDIÇÃO UNIVERSITÁRIA</span><span>Pesquisa · escrita · revisão</span><a href="/artigos/">Biblioteca de guias</a></div>
<div class="campus-columns">
<aside class="campus-left" aria-label="Navegação por assunto">
<section class="portal-box tone-blue"><h2 class="portal-bar">Central acadêmica</h2><nav class="portal-links" aria-label="Etapas do trabalho"><a href="/artigos/como-escolher-tema-de-tcc/">Escolher o tema</a><a href="/artigos/projeto-de-pesquisa/">Projeto de pesquisa</a><a href="/artigos/cronograma-de-tcc/">Planejar o cronograma</a><a href="/artigos/estrutura-de-tcc/">Estrutura do TCC</a><a href="/artigos/como-organizar-referencias/">Citações e referências</a><a href="/artigos/qualitativa-ou-quantitativa/">Métodos de pesquisa</a></nav></section>
<section class="portal-box tone-lilac"><h2 class="portal-bar">Universidades</h2><div class="portal-pad"><p>Localize sua região e informe a instituição no atendimento.</p><nav class="campus-regions" aria-label="Regiões do Brasil">{''.join('<a href="/universidades/#region-'+re.sub(r"[^a-z]+","-",name.lower())+'"><strong>'+esc(name)+'</strong><small>'+str(len(states))+' UFs</small></a>' for name,states in REGIONS)}</nav><a class="portal-more" href="/universidades/">Todas as universidades</a></div></section>
<section class="portal-box tone-yellow"><h2 class="portal-bar">Antes de começar</h2><div class="portal-pad"><p>Separe o manual do curso, o prazo e o material que já escreveu.</p><a class="portal-more" href="/como-funciona/">Veja o passo a passo</a></div></section>
</aside>
<div class="campus-center">
<section class="portal-box tone-pink"><h2 class="portal-bar">Serviços para cada etapa da pesquisa</h2><div class="portal-pad"><p class="portal-intro">Orientação, revisão, normalização e metodologia para seu próprio trabalho acadêmico.</p><div class="campus-service-grid">{service_previews}</div><a class="portal-more" href="/servicos/">Conheça todos os serviços</a></div></section>
<section class="portal-box tone-teal"><h2 class="portal-bar">Caderno acadêmico</h2><div class="portal-pad"><div class="campus-feature"><svg viewBox="0 0 160 100" width="160" height="100" aria-hidden="true"><rect x="8" y="9" width="144" height="82" fill="#fff" stroke="#26334d" stroke-width="2"/><path d="M8 9h144v15H8z" fill="#035b8e"/><path d="M20 36h68v45H20z" fill="#f7d9e7" stroke="#26334d"/><path d="M28 46h50m-50 10h43m-43 10h46" stroke="#b81963" stroke-width="3"/><path d="M100 36h40v45h-40z" fill="#ffcc00" stroke="#26334d"/><path d="m106 66 9-14 7 9 6-16 7 21z" fill="#00aeb7"/><circle cx="16" cy="16" r="3" fill="#ffcc00"/><circle cx="26" cy="16" r="3" fill="#dc4c80"/></svg><div><h3><a href="/artigos/estrutura-de-tcc/">Estrutura de TCC: o que cada seção precisa explicar</a></h3><p>Entenda a função de cada parte do trabalho, do projeto às considerações finais.</p></div></div><div class="article-lines">{article_preview}</div><a class="portal-more" href="/artigos/">Ler todos os guias</a></div></section>
<section class="portal-box tone-blue"><h2 class="portal-bar">Perguntas frequentes</h2><div class="portal-pad">{render_faq(page["faqs"])}</div></section>
</div>
<aside class="campus-right" aria-label="Informações e atendimento">
<section class="portal-box tone-yellow"><h2 class="portal-bar">Seu orçamento</h2><div class="portal-pad portal-price"><span>Faixa orientativa</span><strong>R$ 10–40</strong><small>por página, conforme escopo</small><p>O valor final é combinado antes de iniciar. <strong>Pagamento após a entrega do serviço contratado.</strong></p><a class="button button-primary" href="/orcamento/">Calcular orçamento</a></div></section>
<section class="portal-box tone-magenta"><h2 class="portal-bar">Como funciona</h2><ol class="portal-steps"><li><b>01</b><div><strong>Conte sua necessidade</strong><small>Curso, etapa e prazo.</small></div></li><li><b>02</b><div><strong>Receba a proposta</strong><small>Escopo, prazo e preço.</small></div></li><li><b>03</b><div><strong>Decida com calma</strong><small>Início após confirmação.</small></div></li></ol><div class="portal-pad"><a class="portal-more" href="/como-funciona/">Entenda o atendimento</a></div></section>
<section class="portal-box tone-teal"><h2 class="portal-bar">Contato direto</h2><div class="portal-pad"><p>Converse sobre seu projeto e os materiais que você já possui.</p><a class="portal-phone" href="tel:+{PHONE}">{PHONE_LABEL}</a><a class="button button-secondary" href="{WHATSAPP}" target="_blank" rel="noopener noreferrer">Falar no WhatsApp</a></div></section>
<section class="portal-box tone-lilac"><h2 class="portal-bar">Autoria e confiança</h2><div class="portal-pad"><p>A pesquisa e a redação do trabalho permanecem com o estudante. O apoio técnico tem escopo definido.</p><a class="portal-more" href="/termos-de-uso/">Condições do serviço</a><a class="portal-more" href="/politica-de-privacidade/">Privacidade</a></div></section>
</aside>
</div>
<section class="campus-bottom"><div><h2>Qual é a próxima etapa do seu TCC?</h2><p>Organize o que falta e converse com a equipe sobre o apoio necessário.</p></div><a class="button button-primary" href="/orcamento/">Começar orçamento</a></section>
</div></main>'''

def body_html(page):
    if page["kind"] == "home":
        return home_html(page)
    intro = '<section class="page-hero"><div class="container"><p class="eyebrow">' + ("CADERNO ACADÊMICO" if page["kind"] in ("article","articles") else "COMPRAR TCC E MONOGRAFIA") + "</p><h1>" + esc(page["h1"]) + "</h1><p>" + esc(page["intro"]) + "</p></div></section>"
    crumbs = breadcrumb_html(page["path"])
    if page["kind"] == "quote":
        return '<main id="conteudo">' + intro + crumbs + '<section class="section content-section quote-section"><div class="container">' + quote_form_html() + '</div></section></main>'
    if page["kind"] == "universities":
        return '<main id="conteudo">' + intro + crumbs + '<div class="container">' + universities_html() + '</div></main>'
    if page["kind"] == "services":
        content = service_cards() + render_blocks(page["blocks"])
    elif page["kind"] == "articles":
        content = article_cards()
    elif page["kind"] == "contact":
        content = '<div class="contact-card"><p class="eyebrow eyebrow-blue">WHATSAPP</p><h2>' + PHONE_LABEL + '</h2><p>Converse com a equipe sobre o serviço e o escopo do atendimento.</p><p class="contact-hours">' + esc(CONTACT_HOURS) + '</p><a class="button button-primary" href="' + WHATSAPP + '" target="_blank" rel="noopener noreferrer">Conversar pelo WhatsApp</a></div>' + render_blocks(page["blocks"]) + '<div class="editor-callout"><strong>Antes de enviar</strong><p>Remova dados de terceiros e compartilhe somente o material necessário para explicar a demanda.</p></div>'
    else:
        content = render_blocks(page.get("blocks",[]))
    if page.get("faqs"):
        content += '<section class="service-faq"><h2>Dúvidas sobre ' + esc(page.get("service",{}).get("name","o serviço")) + "</h2>" + render_faq(page["faqs"]) + "</section>"
    if page["kind"] == "service":
        content += '<div class="end-cta"><h2>Converse sobre o escopo do atendimento</h2><p>Envie o material e as orientações da instituição para a equipe.</p><a class="button button-primary" href="' + WHATSAPP + '" target="_blank" rel="noopener noreferrer">Falar pelo WhatsApp</a></div>'
    if page["kind"] == "article":
        article = page["article"]
        content = '<div class="article-byline"><span>' + esc(article["category"]) + '</span><span>Guia de leitura: cerca de ' + str(article_time(article)) + ' min</span><a href="/sobre/">Comprar TCC e Monografia</a></div>' + content + '<aside class="related-box"><strong>Conteúdos relacionados</strong><a href="/artigos/">Voltar ao Caderno Acadêmico</a><a href="/servicos/orientacao-de-tcc/">Orientação acadêmica</a></aside>'
    page_class = "article-content" if page["kind"] == "article" else "page-content"
    aside = ""
    if page["kind"] == "service":
        aside = '<aside class="page-aside"><p class="aside-label">ATENDIMENTO</p><h2>' + esc(page["service"]["name"]) + '</h2><p>' + esc(page["service"]["short"]) + '</p><p class="aside-hours">' + esc(CONTACT_HOURS) + '</p><a class="text-link" href="/como-funciona/">Como funciona</a><a class="button button-primary" href="' + WHATSAPP + '" target="_blank" rel="noopener noreferrer">Consultar a equipe</a></aside>'
    if page["kind"] == "article":
        aside = '<aside class="article-aside"><p class="aside-label">NESTA SEÇÃO</p><a href="/artigos/">Todos os guias</a><a href="/artigos/projeto-de-pesquisa/">Projeto de pesquisa</a><a href="/artigos/como-organizar-referencias/">Organizar referências</a><a href="/servicos/metodologia-e-analise/">Apoio metodológico</a></aside>'
    return '<main id="conteudo">' + intro + crumbs + '<section class="section content-section"><div class="container content-layout"><article class="' + page_class + '">' + content + "</article>" + aside + "</div></section></main>"

HOME_CSS = ""

def minify_css(css):
    # Conservative tokenizer: preserve strings, descendant selectors and calc spacing.
    tokens = re.compile(r'("(?:\\.|[^"\\])*"|\'(?:\\.|[^\'\\])*\'|/\*[\s\S]*?\*/|[ \t\r\n\f]+)')
    out = []
    pos = 0
    for match in tokens.finditer(css):
        out.append(css[pos:match.start()])
        token = match.group()
        if token.startswith("/*"):
            out.append(" ")
        elif token[0] in ('"', "'"):
            out.append(token)
        else:
            out.append(" ")
        pos = match.end()
    out.append(css[pos:])
    return "".join(out).strip()

def stylesheet_for(page):
    if page["kind"] == "home" and HOME_CSS:
        return "<style>" + HOME_CSS + "</style>"
    return '<link rel="stylesheet" href="/assets/css/site.css">'

def page_html(page):
    canonical = route_url(page["path"])
    desc = esc(page["description"])
    title = esc(page["title"])
    schema = schema_for(page,canonical)
    nav = "".join('<a href="' + href + '"' + (' aria-current="page"' if page.get("nav") == key else "") + ">" + label + "</a>" for label,href,key in NAV)
    return f'''<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="theme-color" content="#1748c9">
<meta name="referrer" content="strict-origin-when-cross-origin">
<meta name="description" content="{desc}">
<meta name="robots" content="index,follow,max-image-preview:large">
<title>{title}</title>
<link rel="canonical" href="{esc(canonical)}">
<link rel="icon" type="image/svg+xml" href="/assets/favicon.svg">
{stylesheet_for(page)}
<meta property="og:type" content="{'article' if page['kind']=='article' else 'website'}">
<meta property="og:locale" content="pt_BR">
<meta property="og:site_name" content="{ORG_NAME}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{esc(canonical)}">
<meta property="og:image" content="{BASE}/assets/social-card.webp">
<meta property="og:image:alt" content="Comprar TCC e Monografia — orientação acadêmica on-line">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{BASE}/assets/social-card.webp">
{schema}
</head>
<body class="page-{page['kind']}" id="topo">
<a class="skip-link" href="#conteudo">Ir ao conteúdo principal</a>
<div class="utility-bar"><div class="container utility-inner"><span><i aria-hidden="true"></i> Apoio acadêmico on-line · todo o Brasil</span><span><a href="tel:+{PHONE}">{PHONE_LABEL}</a><b aria-hidden="true">/</b><a href="{WHATSAPP}" target="_blank" rel="noopener noreferrer">Chamar no WhatsApp</a></span></div></div>
<header class="site-header"><div class="container header-inner">
<a class="brand" href="/" aria-label="{ORG_NAME}, página inicial"><img src="/assets/logo.svg" width="48" height="48" alt=""><span>{ORG_NAME}<small>Orientação · Revisão · Normalização</small></span></a>
<button class="menu-toggle" type="button" aria-expanded="false" aria-controls="primary-nav" aria-label="Abrir menu"><i></i><i></i></button>
<nav id="primary-nav" class="primary-nav" aria-label="Navegação principal">{nav}<a class="nav-mobile-cta" href="/orcamento/">Pedir orçamento</a></nav>
<a class="header-cta" href="/orcamento/">Pedir orçamento</a>
</div><div class="portal-ribbon"><div class="container"><span>★ PORTAL UNIVERSITÁRIO</span><span>GUIAS · PESQUISA · REVISÃO · ABNT</span><a href="/orcamento/">ORÇAMENTO</a></div></div></header>
{body_html(page)}
<footer class="site-footer"><div class="container footer-main">
<div class="footer-about"><a class="brand brand-footer" href="/"><img src="/assets/logo-light.svg" width="48" height="48" alt=""><span>{ORG_NAME}<small>Orientação · Revisão · Normalização</small></span></a><p>Apoio técnico para quem está desenvolvendo o próprio trabalho acadêmico.</p><p class="company-identity"><strong>Marca:</strong> {ORG_NAME}<br><strong>Razão social:</strong> {LEGAL_NAME} · <strong>CNPJ:</strong> {CNPJ}<br><strong>Atividade:</strong> {COMPANY_TYPE}<br><strong>Endereço:</strong> {ADDRESS}<br><a href="mailto:{COMPANY_EMAIL}">{COMPANY_EMAIL}</a></p><a class="footer-contact" href="tel:+{PHONE}">{PHONE_LABEL}</a><a class="footer-contact" href="{WHATSAPP}" target="_blank" rel="noopener noreferrer">Pedir orçamento pelo WhatsApp</a></div>
<div class="footer-column"><h2>Atendimento</h2><a href="/sobre/">Sobre</a><a href="/como-funciona/">Como funciona</a><a href="/universidades/">Universidades e estados</a><a href="/contato/">Fale com a equipe</a><a href="/orcamento/">Orçamento e valores</a></div>
<div class="footer-column"><h2>Serviços</h2>{''.join('<a href="'+s['path']+'">'+esc(s['name'])+'</a>' for s in SERVICES)}<a href="/artigos/">Caderno acadêmico</a></div>
<div class="footer-column"><h2>Informações</h2><a href="/politica-de-privacidade/">Privacidade</a><a href="/politica-de-cookies/">Cookies</a><a href="/termos-de-uso/">Termos de uso</a><a href="/acessibilidade/">Acessibilidade</a><button class="footer-cookie-link" type="button" data-cookie-open>Preferências de cookies</button></div>
</div><div class="container footer-bottom"><span>© <span id="year">2026</span> {ORG_NAME}</span><span>Atendimento on-line · Brasil</span><a href="#topo">Voltar ao início</a></div></footer>
<a class="floating-whatsapp" href="{WHATSAPP}" target="_blank" rel="noopener noreferrer" aria-label="Solicitar orçamento pelo WhatsApp no número {PHONE_LABEL}"><span>Orçamento no WhatsApp</span></a>
<section class="cookie-consent" id="cookie-consent" aria-label="Preferências de cookies" hidden><div class="cookie-copy"><p class="cookie-title">Preferências de privacidade</p><p>Este site não carrega ferramentas de análise ou publicidade. Você pode aceitar, recusar ou personalizar categorias opcionais.</p><a href="/politica-de-cookies/">Sobre cookies</a></div><div class="cookie-actions"><button type="button" class="cookie-button" data-cookie-reject>Somente essenciais</button><button type="button" class="cookie-button" data-cookie-customize>Personalizar</button><button type="button" class="cookie-button cookie-button-primary" data-cookie-accept>Aceitar opcionais</button></div></section>
<dialog class="cookie-dialog" id="cookie-dialog" aria-labelledby="cookie-dialog-title"><div class="cookie-dialog-head"><div><p class="eyebrow">PREFERÊNCIAS</p><h2 id="cookie-dialog-title">Escolha as categorias opcionais.</h2></div><button type="button" class="dialog-close" data-cookie-close aria-label="Fechar preferências">×</button></div><p>As opções ficam guardadas neste navegador. Nenhuma ferramenta de medição ou publicidade está conectada nesta versão.</p><label class="cookie-choice"><input type="checkbox" checked disabled><span><strong>Essenciais</strong><small>Guardam sua preferência e mantêm recursos básicos.</small></span><em>Sempre ativos</em></label><label class="cookie-choice"><input type="checkbox" id="cookie-analytics"><span><strong>Análise</strong><small>Nenhuma ferramenta de medição está conectada.</small></span></label><label class="cookie-choice"><input type="checkbox" id="cookie-marketing"><span><strong>Publicidade</strong><small>Nenhuma ferramenta de publicidade está conectada.</small></span></label><div class="cookie-dialog-actions"><button type="button" class="cookie-button" data-cookie-reject>Recusar opcionais</button><button type="button" class="cookie-button cookie-button-primary" data-cookie-save>Guardar escolha</button></div></dialog>
<script src="/assets/js/site.js" defer></script>
</body>
</html>'''

def write_file(path, contents):
    target = DIST / path
    target.parent.mkdir(parents=True,exist_ok=True)
    target.write_text(contents,encoding="utf-8")

def main():
    if DIST.exists():
        shutil.rmtree(DIST)
    DIST.mkdir(parents=True)
    shutil.copytree(ROOT/"assets",DIST/"assets",dirs_exist_ok=True)
    css = minify_css((ROOT / "assets/css/site.css").read_text(encoding="utf-8"))
    if re.search(r"(?i)</style|@import|url\s*\(", css):
        raise ValueError("Review stylesheet before inlining: external resource or closing tag")
    write_file("assets/css/site.css", css)
    global HOME_CSS
    HOME_CSS = css
    for page in PAGES:
        write_file(page["path"],page_html(page))
    write_file("404.html",'''<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,follow"><title>Página não encontrada | Comprar TCC e Monografia</title><link rel="stylesheet" href="/assets/css/site.css"></head><body><main class="error-page"><p class="eyebrow">404 · ENDEREÇO NÃO ENCONTRADO</p><h1>Esta página não está disponível.</h1><p>Confira o endereço ou volte para a página inicial.</p><a class="button button-primary" href="/">Ir para o início</a></main></body></html>''')
    routes = [route_url(page["path"]) for page in PAGES]
    write_file("robots.txt","User-agent: *\nAllow: /\nSitemap: "+BASE+"/sitemap.xml\n")
    xml = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join("  <url><loc>"+html.escape(url)+"</loc></url>\n" for url in routes) + "</urlset>\n"
    write_file("sitemap.xml",xml)
    print(str(len(PAGES))+" páginas atualizadas.")

if __name__ == "__main__":
    main()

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

if __name__ == '__main__':
    semantic_seo_release(DIST, BASE, ORG_NAME, '#organization')


# ANALYTICS_RELEASE: GA4 com consentimento básico, sem integração de Ads.
def analytics_release(root):
    import json as _json, re as _re
    from pathlib import Path as _Path
    cfg=_json.loads("{\"id\":\"G-973941JP5S\",\"key\":\"cctm-cookie-consent-v1\",\"newkey\":\"cctm-cookie-consent-v2\",\"asset\":\"assets/js/site.js\",\"legal\":[\"politica-de-cookies/index.html\",\"politica-de-privacidade/index.html\"],\"replace\":[[\"Este site não carrega ferramentas de análise ou publicidade.\",\"O Google Analytics é carregado somente quando você autoriza Análise. Não usamos publicidade.\"],[\"Nenhuma ferramenta de medição ou publicidade está conectada nesta versão.\",\"A categoria Análise ativa o Google Analytics; publicidade permanece desativada.\"],[\"Nenhuma ferramenta de medição está conectada.\",\"Google Analytics, somente com autorização.\"],[\"O site não utiliza ferramentas de análise de audiência, publicidade ou rastreamento de comportamento. O banner de consentimento é funcional; as categorias opcionais permanecem sem scripts conectados.\",\"O Google Analytics mede a audiência somente após autorização; não há publicidade ou remarketing.\"],[\"Análise: opção apresentada no painel, sem ferramenta de medição conectada nesta versão.\",\"Análise: medição de audiência pelo Google Analytics após autorização.\"],[\"O site não possui cadastro, área de usuário, pagamento, envio de arquivos ou ferramenta de medição de audiência.\",\"O site não possui cadastro, área de usuário, pagamento ou envio de arquivos. A medição de audiência depende da autorização do visitante.\"],[\"No protótipo, nenhuma ferramenta de análise ou publicidade está conectada.\",\"O Google Analytics é ativado mediante autorização de Análise. Publicidade permanece desativada.\"]],\"note\":\"O Google Analytics 4 mede visitas, páginas, origem do tráfego, localização aproximada, dispositivos e interações de navegação quando você autoriza a categoria de estatísticas. A medição não é necessária para acessar o site. Não ativamos personalização de anúncios ou remarketing no código. Você pode recusar ou revogar a escolha nas preferências de cookies. Os cookies de medição incluem _ga e _ga_*. A escolha é armazenada localmente; a duração dos cookies e a retenção dos dados dependem também das configurações do Google Analytics. O tratamento pode envolver transferência internacional ao Google. Consulte https://policies.google.com/privacy?hl=pt-BR e https://support.google.com/analytics/answer/6004245?hl=pt-BR.\",\"panel\":\"\",\"js\":\"(()=>{\\\"use strict\\\";const id=\\\"G-973941JP5S\\\",key=\\\"cctm-cookie-consent-v2\\\",field=\\\"analytics\\\",disable=\\\"ga-disable-\\\"+id;let started=false,allowed=false,queued=false;\\nwindow[disable]=true;\\nconst read=()=>{try{const v=JSON.parse(localStorage.getItem(key)||\\\"null\\\"),t=Number.isFinite(v?.at)?v.at:Date.parse(v?.savedAt||\\\"\\\");return v?.[field]===true&&Number.isFinite(t)&&Date.now()>=t&&Date.now()-t<180*864e5}catch{return false}};\\nconst deny={ad_storage:\\\"denied\\\",ad_user_data:\\\"denied\\\",ad_personalization:\\\"denied\\\",analytics_storage:\\\"denied\\\"};\\nconst grant={...deny,analytics_storage:\\\"granted\\\"};\\nconst loc=()=>location.origin+location.pathname;\\nconst ref=()=>{try{const u=new URL(document.referrer);return u.origin===location.origin?u.origin+u.pathname:u.origin+\\\"/\\\"}catch{return \\\"\\\"}};\\nfunction purge(){for(const c of document.cookie.split(\\\";\\\")){const n=c.split(\\\"=\\\")[0].trim();if(!/^_ga(?:_|$)/.test(n))continue;for(const d of [\\\"\\\",location.hostname,location.hostname.replace(/^www\\\\./,\\\"\\\")])document.cookie=n+\\\"=; Max-Age=0; Path=/; SameSite=Lax\\\"+(d?\\\"; Domain=\\\"+d:\\\"\\\")}}\\nfunction start(){if(started||!read())return;started=true;window[disable]=false;window.dataLayer=window.dataLayer||[];window.gtag=window.gtag||function(){window.dataLayer.push(arguments)};gtag(\\\"consent\\\",\\\"default\\\",deny);gtag(\\\"consent\\\",\\\"update\\\",grant);gtag(\\\"js\\\",new Date());gtag(\\\"set\\\",\\\"ads_data_redaction\\\",true);gtag(\\\"set\\\",\\\"url_passthrough\\\",false);gtag(\\\"config\\\",id,{allow_google_signals:false,allow_ad_personalization_signals:false,send_page_view:false,page_location:loc(),page_referrer:ref()});gtag(\\\"event\\\",\\\"page_view\\\",{send_to:id,page_location:loc(),page_referrer:ref()});const s=document.createElement(\\\"script\\\");s.async=true;s.src=\\\"https://www.googletagmanager.com/gtag/js?id=\\\"+encodeURIComponent(id);document.head.appendChild(s)}\\nfunction sync(){const ok=read();if(ok===allowed&&(!ok||started||queued))return;allowed=ok;window[disable]=!ok;if(!ok){if(started&&typeof window.gtag===\\\"function\\\")gtag(\\\"consent\\\",\\\"update\\\",deny);purge();return}if(started){gtag(\\\"consent\\\",\\\"update\\\",grant);return}if(!queued){queued=true;const go=()=>{queued=false;if(read())start()};if(document.readyState===\\\"complete\\\")setTimeout(go,0);else window.addEventListener(\\\"load\\\",go,{once:true})}}\\nfunction event(name){if(allowed&&started&&read()&&typeof window.gtag===\\\"function\\\")gtag(\\\"event\\\",name,{send_to:id,page_location:loc()})}\\ndocument.addEventListener(\\\"click\\\",e=>{const b=e.target.closest?.(\\\"a[href]\\\");if(b){try{const u=new URL(b.href);if([\\\"wa.me\\\",\\\"api.whatsapp.com\\\",\\\"web.whatsapp.com\\\",\\\"www.whatsapp.com\\\"].includes(u.hostname)||u.protocol===\\\"whatsapp:\\\")event(\\\"whatsapp_click\\\")}catch{}}queueMicrotask(sync)});\\ndocument.addEventListener(\\\"submit\\\",e=>{if(e.target instanceof HTMLFormElement&&e.target.matches(\\\"#leadform,.lead-form,.home-lead-form,[data-whatsapp]\\\"))event(\\\"quote_form_submit\\\")},true);\\ndocument.addEventListener(\\\"ctb:consent\\\",sync);window.addEventListener(\\\"storage\\\",e=>{if(e.key===key||e.key===null)sync()});window.addEventListener(\\\"pageshow\\\",sync);\\n\\nsync()})();\"}")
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

if __name__ == '__main__':
    analytics_release(DIST)


# SEMANTIC_PAA_V2 - page-specific visible answers and coherent Schema.org graph.
def semantic_paa_v2(root):
    from xml.etree import ElementTree as ET
    from html.parser import HTMLParser
    from copy import deepcopy
    qas = {
        "index.html": [
            ("O que está incluído na assessoria acadêmica para TCC e monografia?", "A assessoria pode incluir orientação para delimitar o tema e o método, revisão de texto, formatação conforme o manual da instituição e apoio didático à análise de dados. O estudante desenvolve e assina o próprio trabalho. O escopo é definido antes do início."),
            ("Qual é a diferença entre TCC e monografia?", "TCC é o trabalho de conclusão de curso exigido conforme as regras da instituição. A monografia é um formato de trabalho acadêmico concentrado em um tema delimitado. Um TCC pode assumir a forma de monografia, artigo ou outro formato previsto pelo curso.")
        ],
        "servicos/orientacao-de-tcc/index.html": [
            ("O que faz um serviço de orientação de TCC?", "A orientação acadêmica ajuda a delimitar o tema, formular o problema de pesquisa, relacionar objetivos e método e organizar um cronograma. O estudante escolhe as fontes, realiza a pesquisa e redige o próprio trabalho.")
        ],
        "servicos/revisao-academica/index.html": [
            ("O que é revisado em um texto acadêmico?", "A revisão acadêmica verifica ortografia, pontuação, concordância, clareza, coesão e consistência de termos. Também pode apontar trechos que precisam de explicação ou fonte. As decisões de conteúdo e de argumento permanecem com o autor.")
        ],
        "servicos/normalizacao-abnt/index.html": [
            ("O que inclui a formatação ABNT de um TCC?", "A formatação acadêmica pode conferir margens, paginação, títulos, sumário, citações, referências e apresentação de tabelas e figuras. A versão das normas aplicáveis e as instruções específicas devem ser verificadas no manual atualizado da instituição.")
        ],
        "servicos/metodologia-e-analise/index.html": [
            ("Como escolher a metodologia de um TCC?", "Comece pela pergunta e pelos objetivos da pesquisa. Identifique as fontes ou participantes, defina os procedimentos de coleta e análise e verifique a viabilidade e as exigências éticas. O método deve permitir responder à pergunta com os dados disponíveis.")
        ],
        "artigos/como-escolher-tema-de-tcc/index.html": [
            ("Como escolher um tema de TCC?", "Escolha um assunto que você consiga explicar, delimite o contexto e o período, formule uma pergunta investigável e confirme o acesso às fontes. Compare a pergunta, os objetivos e o método com o prazo e as regras do curso."),
            ("Qual é a diferença entre tema e problema de pesquisa?", "O tema identifica o assunto estudado. O problema de pesquisa formula a pergunta específica que o estudo busca responder. A delimitação do tema define o contexto, as fontes e os limites da investigação.")
        ],
        "artigos/estrutura-de-tcc/index.html": [
            ("Qual é a estrutura de um TCC?", "Um TCC costuma reunir elementos pré-textuais, introdução, referencial teórico, metodologia, resultados e discussão, considerações finais e referências. Apêndices e anexos são incluídos quando pertinentes. A estrutura exata depende do curso, do tipo de pesquisa e do manual institucional."),
            ("O que deve conter a introdução do TCC?", "A introdução situa o tema e o recorte, apresenta o problema de pesquisa, registra os objetivos e explica a justificativa. Pode apresentar a organização das demais seções, de acordo com as instruções do curso.")
        ],
        "artigos/projeto-de-pesquisa/index.html": [
            ("O que deve conter um projeto de pesquisa?", "Um projeto de pesquisa apresenta o problema, os objetivos, a justificativa, o referencial teórico, a metodologia e o cronograma. Esses elementos precisam ser coerentes com a pergunta de pesquisa, o acesso às fontes e a viabilidade do estudo."),
            ("Qual é a diferença entre objetivo geral e objetivos específicos?", "O objetivo geral descreve o que a pesquisa busca alcançar. Os objetivos específicos dividem esse propósito em tarefas delimitadas, relacionadas ao problema e aos procedimentos que serão utilizados.")
        ],
        "artigos/cronograma-de-tcc/index.html": [
            ("Como montar um cronograma de TCC?", "Divida o trabalho em atividades verificáveis, organize as dependências entre elas, defina entregas intermediárias e reserve tempo para revisão. Atualize o cronograma quando houver mudanças nas fontes, na coleta ou nas orientações recebidas."),
            ("Por que reservar tempo para revisar o TCC?", "A revisão exige tempo para conferir a redação, as fontes, a apresentação e as observações do orientador. Incluir essa etapa no cronograma evita concentrar todas as correções perto da entrega.")
        ],
        "artigos/como-organizar-referencias/index.html": [
            ("Como organizar as referências de um TCC?", "Registre os dados bibliográficos durante a leitura, mantenha uma lista única de fontes e confira a correspondência entre citações e referências. Verifique as informações nas obras consultadas e aplique o padrão adotado pela instituição."),
            ("Toda citação precisa aparecer nas referências?", "As obras citadas devem ser identificadas na lista de referências conforme o padrão da instituição. Confira a correspondência entre o texto e a lista e não complete dados bibliográficos por suposição.")
        ],
        "artigos/qualitativa-ou-quantitativa/index.html": [
            ("Qual é a diferença entre pesquisa qualitativa e quantitativa?", "A pesquisa qualitativa busca compreender significados, experiências e contextos. A quantitativa trabalha com medidas, distribuições e relações entre variáveis. A escolha depende da pergunta, das fontes e dos procedimentos possíveis."),
            ("É possível combinar pesquisa qualitativa e quantitativa?", "Sim. A combinação exige planejamento e integração entre os procedimentos e os resultados das duas abordagens. A escolha deve corresponder à pergunta de pesquisa e aos recursos disponíveis.")
        ],
        "servicos/index.html": [
            ("Quais são os tipos de apoio acadêmico para TCC?", "Os serviços apresentados incluem orientação acadêmica, revisão de texto, normalização e formatação, e apoio em metodologia e análise. O estudante escolhe o suporte conforme a etapa do trabalho e mantém a autoria da pesquisa.")
        ],
        "como-funciona/index.html": [
            ("Como funciona a orientação e revisão de TCC?", "O atendimento começa com o envio das informações do curso, da etapa e do prazo. A equipe avalia a demanda, apresenta o escopo e as condições antes do início e envia a devolutiva pelo canal combinado. O estudante confere e aplica as orientações.")
        ],
        "artigos/index.html": [
            ("O que estudar para começar um TCC?", "Os guias do Caderno Acadêmico tratam de escolha do tema, projeto de pesquisa, cronograma, estrutura do TCC, organização das referências e abordagens qualitativa e quantitativa. Consulte também o manual do curso.")
        ],
        "sobre/index.html": [
            ("O que é a assessoria técnica acadêmica?", "É um apoio de orientação, revisão textual, normalização ou metodologia, definido conforme as necessidades do estudante. A pesquisa, a redação e a responsabilidade pelo trabalho apresentado permanecem com o estudante.")
        ],
        "contato/index.html": [
            ("Quais informações enviar para solicitar um orçamento acadêmico?", "Informe o curso, o tipo de trabalho, o prazo, a etapa atual, as orientações da instituição e o suporte desejado. Compartilhe somente os materiais necessários e remova dados pessoais de terceiros antes do contato.")
        ],
        "orcamento/index.html": [
            ("Quanto custa a orientação, revisão ou formatação de TCC?", "A faixa orientativa para serviços cobrados por página é de R$ 10 a R$ 40. O valor final depende do tipo de apoio, da extensão, do prazo e das condições do arquivo. O escopo e o preço são combinados antes do início, com pagamento após a entrega do serviço contratado."),
            ("Como calcular uma estimativa de orçamento para TCC?", "Selecione o tipo de apoio, informe a quantidade de páginas e o prazo no simulador. A faixa exibida é uma estimativa; a proposta final depende da avaliação do material e do escopo do serviço.")
        ],
        "universidades/index.html": [
            ("Como encontrar as regras de TCC da minha universidade?", "Consulte o manual de trabalhos acadêmicos e as orientações oficiais do seu curso. Verifique o formato aceito, os elementos exigidos, os critérios de avaliação e as regras de citações e referências. As exigências podem variar entre cursos da mesma instituição.")
        ],
        "politica-de-privacidade/index.html": [
            ("Como o site trata dados enviados pelo WhatsApp?", "As informações que você decide enviar pelo WhatsApp podem ser utilizadas para responder ao pedido, avaliar o escopo e acompanhar o atendimento. Consulte a política de privacidade para conhecer os detalhes e o canal de contato. Evite enviar dados de terceiros sem necessidade.")
        ],
        "politica-de-cookies/index.html": [
            ("Como alterar as preferências de cookies?", "Abra o controle de preferências de cookies no rodapé e selecione as categorias desejadas. A medição de audiência pelo Google Analytics depende da autorização da categoria de análise. Você pode revogar essa escolha no mesmo painel.")
        ],
        "termos-de-uso/index.html": [
            ("Quando é devido o pagamento pelo apoio acadêmico?", "O pagamento é devido após a entrega do serviço de orientação, revisão, normalização ou apoio metodológico contratado, sem adiantamento. O escopo, o valor e as condições devem ser definidos por escrito antes do início.")
        ],
        "acessibilidade/index.html": [
            ("Como relatar uma dificuldade de acessibilidade neste site?", "Use o canal de contato, informe a página em que encontrou a dificuldade e descreva o recurso utilizado, como navegação por teclado ou leitor de tela. A equipe pode avaliar os ajustes necessários.")
        ]
    }

    class VisibleText(HTMLParser):
        def __init__(self):
            super().__init__(convert_charrefs=True)
            self.skip = 0
            self.parts = []
        def handle_starttag(self, tag, attrs):
            if tag in ('script', 'style'):
                self.skip += 1
        def handle_endtag(self, tag):
            if tag in ('script', 'style'):
                self.skip = max(0, self.skip - 1)
        def handle_data(self, data):
            if not self.skip:
                self.parts.append(data)

    def norm(s):
        return ' '.join(s.split())

    def visible(s):
        parser = VisibleText()
        parser.feed(s)
        return norm(' '.join(parser.parts))

    def types(n):
        t = n.get('@type', [])
        return {t} if isinstance(t, str) else set(t)

    script_rx = re.compile(r'<script\b[^>]*type=["\x27]application/ld\+json["\x27][^>]*>(.*?)</script\s*>', re.I | re.S)

    def extract_nodes(s):
        out = []
        for m in script_rx.finditer(s):
            obj = json.loads(m.group(1))
            for n in (obj if isinstance(obj, list) else obj.get('@graph', [obj])):
                if isinstance(n, dict):
                    n = deepcopy(n)
                    n.pop('@context', None)
                    out.append(n)
        return out

    def graph_tag(nodes):
        return '<script type="application/ld+json">' + json.dumps(
            {'@context': 'https://schema.org', '@graph': nodes},
            ensure_ascii=False, separators=(',', ':')
        ).replace('<', '\\u003c') + '</script>'

    # Existing published entities are retained; canonical links connect all nodes.
    orgid = BASE + '/#organization'
    webid = BASE + '/#website'
    page_types = {'WebPage','AboutPage','ContactPage','CollectionPage','FAQPage','ItemPage','ProfilePage'}
    home_nodes = extract_nodes((root / 'index.html').read_text(encoding='utf-8'))
    org = next(n for n in home_nodes if 'Organization' in types(n))
    org['@id'] = orgid
    org['url'] = BASE + '/'
    website = next(n for n in home_nodes if 'WebSite' in types(n))
    website.update({'@id': webid, 'url': BASE+'/', 'publisher': {'@id':orgid}, 'inLanguage':'pt-BR'})
    paths = {p['path'] for p in PAGES}
    if paths != set(qas):
        raise ValueError('Semantic answer coverage mismatch: ' + repr(paths.symmetric_difference(qas)))

    howto_paths = {
        'artigos/como-escolher-tema-de-tcc/index.html',
        'artigos/cronograma-de-tcc/index.html',
        'artigos/como-organizar-referencias/index.html'
    }
    report = []
    for page in PAGES:
        path = page['path']
        file = root / path
        old = file.read_text(encoding='utf-8')
        h = old
        url = route_url(path)
        pid = url + '#webpage'
        kind = page['kind']
        original_nodes = extract_nodes(h)
        graph = [deepcopy(org), deepcopy(website)]
        extra = []
        wp = {'@type': 'WebPage', '@id': pid, 'url': url,
              'name': page['h1'], 'description': page['description'],
              'inLanguage':'pt-BR','isPartOf':{'@id':webid}, 'publisher':{'@id':orgid}}
        parts = []
        mains = []
        old_faq = []
        for n in original_nodes:
            ts = types(n)
            if ts & {'Organization','WebSite','OfferCatalog'}:
                continue
            if 'SiteNavigationElement' in ts:
                n['@id'] = url+'#navigation-'+str(len(extra)+1)
                parts.append({'@id':n['@id']})
                extra.append(n)
                continue
            if 'FAQPage' in ts:
                old_faq.extend(n.get('mainEntity', []))
                continue
            if ts & page_types:
                wp.update({k:v for k,v in n.items() if k not in ('@id','name','url','isPartOf','publisher','mainEntity')})
                wp['@id'] = pid
                if n.get('mainEntity'):
                    mains.append(n['mainEntity'])
                continue
            if ts & {'Article','BlogPosting'}:
                n.update({'@type':'BlogPosting','@id':url+'#article','url':url,
                          'mainEntityOfPage':{'@id':pid},'publisher':{'@id':orgid},
                          'author':{'@id':orgid},'inLanguage':'pt-BR',
                          'abstract':page['intro']})
                # Author is the organization already identified in the visible byline.
                n['author'] = {'@type':'Organization','@id':orgid,'name':ORG_NAME,'url':BASE+'/'}
                mains.append({'@id':n['@id']})
            elif 'Service' in ts:
                n.update({'@id':url+'#service','url':url,'provider':{'@id':orgid},
                          'mainEntityOfPage':{'@id':pid}})
                mains.append({'@id':n['@id']})
            elif 'BreadcrumbList' in ts:
                n['@id'] = url+'#breadcrumb'
                wp['breadcrumb'] = {'@id':n['@id']}
            extra.append(n)
        if kind in ('services','articles','universities'):
            wp['@type'] = 'CollectionPage'
        if kind in ('home','services'):
            cid = url+'#catalogo'
            extra.append({'@type':'OfferCatalog','@id':cid,'name':'Serviços de apoio acadêmico',
                          'itemListElement':[{'@type':'Offer','itemOffered':{
                              '@type':'Service','@id':BASE+s['path']+'#service',
                              'name':s['name'],'url':BASE+s['path'],'provider':{'@id':orgid}}}
                              for s in SERVICES]})
            mains.append({'@id':cid})
        if kind == 'articles':
            iid = url+'#lista-artigos'
            extra.append({'@type':'ItemList','@id':iid,'name':'Guias do Caderno Acadêmico',
                          'itemListElement':[{'@type':'ListItem','position':i,'name':a['title'],
                              'url':BASE+'/artigos/'+a['slug']+'/'} for i,a in enumerate(ARTICLES,1)]})
            mains.append({'@id':iid})

        # Put complete direct answers near the start of the main content, not in hidden markup.
        qa = qas[path]
        section = '<section class="section content-section" id="respostas-diretas" aria-labelledby="respostas-diretas-titulo"><div class="container"><h2 id="respostas-diretas-titulo">Perguntas e respostas</h2>'
        questions = []
        for i,(q,a) in enumerate(qa,1):
            anchor = 'resposta-'+str(i)
            section += '<div><h3 id="'+anchor+'">'+esc(q)+'</h3><p>'+esc(a)+'</p></div>'
            questions.append({'@type':'Question','@id':url+'#'+anchor,'name':q,
                              'acceptedAnswer':{'@type':'Answer','text':a}})
        section += '</div></section>'
        # Insertion follows existing hero and breadcrumbs, preserving layout and all original content.
        if kind == 'home':
            marker = '</div></section>\n<section class="proof-strip"'
            if marker not in h:
                raise ValueError('Homepage insertion anchor missing')
            h = h.replace(marker, '</div></section>'+section+'\n<section class="proof-strip"', 1)
        else:
            marker = '<section class="section content-section'
            if marker in h:
                h = h.replace(marker, section+marker, 1)
            else:
                h = h.replace('</main>', section+'</main>', 1)
        for n in old_faq:
            q = n.get('name','')
            a = n.get('acceptedAnswer',{}).get('text','')
            if q and a:
                questions.append({'@type':'Question','@id':url+'#faq-'+str(len(questions)+1),
                                  'name':q,'acceptedAnswer':{'@type':'Answer','text':a}})
        # FAQPage is used only where the original page contains a dedicated FAQ.
        # For other pages, the supplemental questions are CreativeWork parts.
        if old_faq:
            faqid=url+'#faq'
            extra.append({'@type':'FAQPage','@id':faqid,'url':url+'#respostas-diretas',
                          'name':'Perguntas frequentes','inLanguage':'pt-BR',
                          'isPartOf':{'@id':pid}, 'mainEntity':questions})
            parts.append({'@id':faqid})
        else:
            for q in questions:
                extra.append(q)
                parts.append({'@id':q['@id']})
        # Procedural guides have genuine visible ordered instructions in the existing article.
        if path in howto_paths:
            blocks = page.get('blocks',[])
            steps = []
            for i,b in enumerate(blocks[:-1]):
                if b[0]=='h2' and blocks[i+1][0]=='p' and b[1]!='Lista de conferência':
                    steps.append({'@type':'HowToStep','position':len(steps)+1,
                                  'name':b[1],'text':visible(inline(blocks[i+1][1]))})
            if len(steps)>=2:
                hid=url+'#howto'
                extra.append({'@type':'HowTo','@id':hid,'name':qa[0][0],
                              'description':qa[0][1],'inLanguage':'pt-BR',
                              'step':steps})
                parts.append({'@id':hid})

        if mains:
            wp['mainEntity'] = mains[0] if len(mains)==1 else mains
        if parts:
            wp['hasPart'] = parts
        graph.append(wp)
        graph.extend(extra)
        # Preserve original robot directives and explicitly permit snippet extraction.
        h = h.replace('index,follow,max-image-preview:large"', 'index,follow,max-image-preview:large,max-snippet:-1,max-video-preview:-1"', 1)
        # Boilerplate is not useful as a search excerpt; it remains fully visible and functional.
        h = h.replace('<footer class="site-footer"', '<footer class="site-footer" data-nosnippet',1)
        # data-nosnippet is supported on div/span/section; footer itself is not relied on.
        h = h.replace('<footer class="site-footer" data-nosnippet', '<footer class="site-footer"',1)
        h = h.replace('<div class="container footer-main">','<div class="container footer-main" data-nosnippet>',1)
        h = h.replace('<section class="cookie-consent"', '<section class="cookie-consent" data-nosnippet',1)
        h = h.replace('<div class="cookie-dialog-head">','<div class="cookie-dialog-head" data-nosnippet>',1)
        # Remove redundant JSON-LD scripts only, not visible HTML.
        h = script_rx.sub('',h)
        h = h.replace('</head>',graph_tag(graph)+'</head>',1)

        # Regression checks: removing only inserted answers and markup must retain original visible text.
        without_answers = h.replace(section,'',1)
        assert visible(without_answers)==visible(old), 'Original visible text changed: '+path
        assert h.count('id="respostas-diretas"')==1, path
        assert len(re.findall(r'<h1\b',h,re.I))==1, path
        assert len(re.findall(r'<main\b',h,re.I))==1, path
        assert 'rel="canonical" href="'+esc(url)+'"' in h, path
        assert 'max-snippet:-1' in h, path
        actual = extract_nodes(h)
        ids = [n['@id'] for n in actual if '@id' in n]
        assert len(ids)==len(set(ids)), 'Duplicate entity ID: '+path
        t = set().union(*(types(n) for n in actual))
        assert 'Organization' in t and 'WebSite' in t and bool(t & page_types), path
        if kind!='home':
            assert 'BreadcrumbList' in t, path
        if kind=='article':
            assert 'BlogPosting' in t, path
        if kind=='service':
            assert 'Service' in t, path
        text = visible(h)
        for q in questions:
            assert norm(q['name']) in text and norm(q['acceptedAnswer']['text']) in text, 'Invisible FAQ: '+path
        file.write_text(h,encoding='utf-8')
        report.append({'url':url,'schemas':sorted(t),'new_answers':len(qa),
                       'questions':len(questions),'visible_text_preserved':True,
                       'canonical':True,'h1':1,'main':1,'jsonld':True})
    sitemap = ET.parse(root/'sitemap.xml')
    urls = {n.text for n in sitemap.findall('.//{http://www.sitemaps.org/schemas/sitemap/0.9}loc')}
    assert urls=={r['url'] for r in report}, 'Sitemap coverage mismatch'
    assert len(report)==len(paths)
    summary = {'pages':len(report),'new_answers':sum(r['new_answers'] for r in report),
               'questions':sum(r['questions'] for r in report),
               'howto_pages':sum('HowTo' in r['schemas'] for r in report),
               'articles':sum('BlogPosting' in r['schemas'] for r in report),
               'services':sum('Service' in r['schemas'] for r in report),
               'content_preserved':True,'sitemap_coverage':True}
    print('SEMANTIC_PAA_V2 '+json.dumps(summary,ensure_ascii=False))
    for r in report:
        print('SEMANTIC_PAGE '+json.dumps(r,ensure_ascii=False))

if __name__ == '__main__':
    semantic_paa_v2(DIST)
