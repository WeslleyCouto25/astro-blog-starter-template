import fs from 'node:fs';
import path from 'node:path';
const descriptions={"index.html":"Assessoria acadêmica para TCC e monografia: orientação, metodologia, revisão de texto e formatação ABNT. Atendimento online no Brasil e orçamento individual.","servicos/index.html":"Conheça os serviços de orientação de TCC, revisão acadêmica, metodologia científica, normalização ABNT e preparação para banca. Escolha o apoio por etapa.","servicos/formatacao-abnt/index.html":"Formatação ABNT para TCC e monografia: confira citações, referências, sumário, tabelas e normas atualizadas conforme o manual da sua instituição.","servicos/metodologia-cientifica/index.html":"Orientação em metodologia científica para TCC: delimitação do problema, objetivos, revisão bibliográfica, coleta e análise de dados com autoria preservada.","servicos/orientacao-tcc/index.html":"Orientação acadêmica para TCC e monografia. Discuta tema, objetivos, fontes, método e dúvidas com acompanhamento humano e proposta individualizada.","servicos/revisao-academica/index.html":"Revisão acadêmica de TCC e monografia: leitura crítica, clareza textual, coerência argumentativa, citações e referências do trabalho escrito pelo estudante.","servicos/assessoria-tcc-monografia/index.html":"Assessoria para TCC e monografia, do projeto à revisão final. Conheça as etapas de orientação, metodologia, normalização e preparação acadêmica.","servicos/preparacao-banca/index.html":"Prepare a defesa do seu TCC: organize a apresentação, explique o método e os resultados, ensaie respostas e discuta as limitações da pesquisa.","servicos/artigo-cientifico/index.html":"Orientação e revisão de artigo científico: estrutura do manuscrito, metodologia, discussão, referências e instruções aos autores do periódico.","monografia/index.html":"Apoio à elaboração autoral de monografia: problema de pesquisa, objetivos, revisão de literatura, metodologia, análise e preparação da apresentação.","universidades/index.html":"Orientação para alunos da UNIASSELVI, Estácio, UNINTER, UNIP, Anhanguera e Cruzeiro do Sul. Consulte canais oficiais e apoio acadêmico independente.","como-funciona/index.html":"Saiba como funciona a assessoria acadêmica: análise inicial, proposta, orientação por etapas e revisão. Entenda os limites do atendimento antes de contratar.","valores/index.html":"Entenda como é calculado o preço da assessoria para TCC e monografia. Compare escopo, prazo, modalidade de revisão e condições de contratação.","privacidade/index.html":"Política de Privacidade da Assessoria Brasil LTDA: tratamento de dados, canais de atendimento, direitos previstos na LGPD e informações sobre fornecedores.","cookies/index.html":"Política de Cookies do Comprar TCC Brasil: armazenamento local, escolhas de privacidade, recusa de recursos opcionais e gerenciamento de preferências.","integridade-academica/index.html":"Conheça os compromissos de integridade acadêmica: autoria do estudante, conferência de fontes, dados reais e limites da orientação e da revisão.","contato/index.html":"Fale com o Comprar TCC Brasil para solicitar orientação, metodologia, revisão ou ABNT. Consulte e-mail, telefone e WhatsApp da Assessoria Brasil LTDA.","areas/index.html":"Orientação de TCC por curso: Direito, Pedagogia, Enfermagem, Psicologia, Administração, Engenharia, TI e Serviço Social. Veja métodos e fontes de pesquisa.","areas/servico-social/index.html":"Orientação para TCC em Serviço Social: políticas públicas, assistência social, direitos, pesquisa territorial, Censo SUAS, LOAS e revisão acadêmica.","areas/direito/index.html":"Orientação de TCC em Direito: pesquisa legislativa, jurisprudência, delimitação do problema, fundamentos jurídicos e revisão da argumentação.","areas/enfermagem/index.html":"Orientação de TCC em Enfermagem: saúde coletiva, segurança do paciente, revisão de literatura, indicadores de saúde, metodologia e ética em pesquisa.","areas/engenharia/index.html":"Assessoria para TCC em Engenharias: projetos técnicos, requisitos, modelagem, simulação, experimentos, documentação e avaliação de resultados.","areas/administracao/index.html":"Orientação de TCC em Administração: gestão, marketing, operações, pesquisa de mercado, estudo de caso, indicadores e revisão acadêmica.","areas/pedagogia/index.html":"Orientação de TCC em Pedagogia: alfabetização, inclusão, gestão escolar, formação docente, Censo Escolar e métodos de pesquisa educacional.","areas/psicologia/index.html":"Orientação de TCC em Psicologia: saúde mental, desenvolvimento, psicologia social, métodos de pesquisa, fundamentação teórica e ética.","areas/tecnologia-da-informacao/index.html":"Orientação de TCC em TI e Computação: software, ciência de dados, inteligência artificial, testes, avaliação de desempenho e documentação técnica.","tcc-com-ia/index.html":"Entenda os cuidados com inteligência artificial no TCC: regras da instituição, verificação de referências, proteção de dados e preservação da autoria.","conteudos/tcc-sem-inteligencia-artificial/index.html":"Organize uma pesquisa acadêmica autoral: fichas de leitura, histórico de versões, fontes verificáveis e cuidados com ferramentas de IA generativa.","conteudos/relatorio-e-monografia-abnt/index.html":"Conheça diferenças entre relatório, monografia e projeto de pesquisa e consulte normas ABNT de apresentação, citações e referências.","conteudos/como-escolher-professor-tcc/index.html":"Saiba avaliar a formação, experiência, disponibilidade e escopo de um profissional de orientação complementar para TCC e monografia.","conteudos/comprar-tcc-ou-contratar-assessoria/index.html":"Entenda a diferença entre comprar um TCC pronto e contratar orientação acadêmica legítima, revisão e metodologia com responsabilidade autoral.","perguntas-frequentes/index.html":"Tire dúvidas sobre orientação de TCC, revisão acadêmica, metodologia, formatação ABNT, orçamento e responsabilidade do estudante.","sobre/index.html":"Conheça o Comprar TCC Brasil, marca da Assessoria Brasil LTDA, os serviços de apoio acadêmico e os compromissos de autoria e transparência.","professores/index.html":"Conheça as áreas de orientação acadêmica e os critérios de seleção de profissionais para revisão, metodologia e apoio ao TCC.","atendimento/index.html":"Assessoria acadêmica online nas capitais brasileiras. Consulte orientações por região, possíveis fontes de pesquisa e canais de atendimento.","estados/index.html":"Encontre orientações para TCC e monografia nos estados brasileiros, com exemplos de pesquisa regional e atendimento acadêmico online.","unidades/index.html":"Consulte as informações sobre unidades e canais de atendimento do Comprar TCC Brasil. Confirme a disponibilidade antes de comparecer.","orcamento/index.html":"Solicite orçamento de orientação, revisão de TCC, metodologia ou formatação ABNT pelo WhatsApp. Informe a etapa e as dúvidas do seu projeto.","conteudos/index.html":"Guias acadêmicos sobre TCC, monografia, normas ABNT, escolha de orientação, integridade científica e uso de inteligência artificial.","seja-especialista/index.html":"Conheça os critérios para profissionais interessados em atuar na orientação e revisão acadêmica, com respeito à autoria e integridade científica."};
const titles={"index.html":"Comprar TCC Brasil | Orientação e Assessoria Acadêmica","servicos/formatacao-abnt/index.html":"Formatação ABNT para TCC e Monografia | Comprar TCC Brasil","servicos/metodologia-cientifica/index.html":"Metodologia Científica para TCC | Comprar TCC Brasil","universidades/index.html":"TCC na UNIASSELVI, Estácio e outras IES | Comprar TCC Brasil"};

const base='https://comprartccbrasil.com.br', brand='Comprar TCC Brasil';
const esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const unesc=s=>s.replace(/&amp;/g,'&').replace(/&quot;/g,'"').replace(/&#39;/g,"'").replace(/&lt;/g,'<').replace(/&gt;/g,'>');
const strip=s=>unesc(s.replace(/<[^>]+>/g,' ').replace(/\s+/g,' ').trim());
const headOf=h=>h.match(/<head\b[^>]*>([\s\S]*?)<\/head>/i)?.[1]||'';
const meta=(h,key,value,attr='name')=>h.replace(new RegExp('<meta\\b[^>]*\\b'+attr+'="'+key+'"[^>]*>','gi'),'').replace('</head>','<meta '+attr+'="'+key+'" content="'+esc(value)+'"></head>');
const getMeta=(h,k,a='name')=>unesc(h.match(new RegExp('<meta\\b[^>]*\\b'+a+'="'+k+'"[^>]*content="([^"]*)"','i'))?.[1]||'');
export function setupV10(out){fs.appendFileSync(path.join(out,'assets/site.css'),'\n/* V10 transparent footer brand */\n.footer.v9-footer .v9-foot-brand{display:block;text-decoration:none!important}.footer.v9-footer .v9-foot-brand img{display:block;width:190px;height:auto;max-width:100%;background:transparent!important;padding:0!important;border:0!important;border-radius:0!important;filter:brightness(0) invert(1)}.footer.v9-footer .v9-foot-brand small{margin-top:7px;text-decoration:none}.footer.v9-footer .v9-foot-brand:hover{text-decoration:none!important}\n');}

/* Lote editorial 01 — 15 páginas de atendimento. Conteúdo independente por município. */
const regionalBatch01={
  "atendimento/aracaju/index.html": {
    "city": "Aracaju",
    "title": "TCC em Aracaju: pesquisa em atenção primária à saúde",
    "description": "Planeje um TCC em Aracaju sobre atenção primária, cobertura assistencial e indicadores de saúde. Orientação acadêmica online para metodologia e revisão.",
    "sections": [
      [
        "Da pergunta sobre saúde à unidade de observação",
        "Uma estudante de Enfermagem interessada na atenção primária em Aracaju pode começar pelo percurso de acesso a uma unidade básica, em vez de adotar um título amplo sobre a saúde brasileira. Um projeto baseado em fontes secundárias pode investigar a evolução dos registros de equipes de saúde da família no município e as mudanças na população residente durante um intervalo determinado. Escolha inicialmente se o objeto são equipes, estabelecimentos, atendimentos ou pessoas. Essas categorias não são intercambiáveis. Uma consulta à quantidade de unidades cadastradas não mede a qualidade do acolhimento nem o tempo de espera experimentado pelos usuários."
      ],
      [
        "Como preparar uma tabela de indicadores",
        "O Cadastro Nacional de Estabelecimentos de Saúde, disponível nas plataformas do DATASUS, é uma referência para identificar estabelecimentos e equipes. Antes de selecionar arquivos, leia os metadados e confira o município, a competência mensal, a situação cadastral e os tipos de estabelecimento. Guarde a planilha original separada da planilha de trabalho. Crie um dicionário com o nome de cada variável, sua unidade e as transformações efetuadas. Se o objetivo for calcular uma taxa por habitantes, use um denominador populacional compatível com o ano e com a delimitação municipal. Uma alteração de cobertura cadastral pode produzir variação aparente sem mudança correspondente no atendimento."
      ],
      [
        "Escolhas para a revisão de literatura",
        "Uma revisão sobre saúde da família ganha precisão quando diferencia organização da atenção, acesso geográfico, continuidade do cuidado e coordenação com serviços especializados. Pesquise combinações desses conceitos em bases como a Biblioteca Virtual em Saúde. Registre o idioma, a data e a estratégia empregada. Não restrinja a literatura a Sergipe se a discussão teórica for nacional, mas identifique separadamente os trabalhos que tratam do Nordeste e do município. Um artigo de opinião e uma pesquisa com desenho epidemiológico respondem a perguntas diferentes; descreva a contribuição específica de cada publicação."
      ],
      [
        "Um exemplo de correção metodológica",
        "Imagine que uma versão preliminar apresente dois números anuais e conclua que houve melhoria no acesso ao SUS. A revisão precisa conferir se o numerador mede equipes ativas, procedimentos ou usuários distintos. Depois, verifica se a série é contínua e se a definição permaneceu estável. Quando os registros são insuficientes, a conclusão deve limitar-se ao fenômeno mensurado. Para uma pesquisa que inclua entrevistas com pacientes ou prontuários, converse com o orientador sobre autorização institucional, sigilo e avaliação ética antes de coletar qualquer informação. Não envie documentos com identificação de usuários ao solicitar orçamento."
      ],
      [
        "O apoio acadêmico que faz sentido neste caso",
        "No atendimento remoto a estudantes de Aracaju, a proposta pode delimitar uma sessão para conferir o desenho de estudo, uma leitura crítica da metodologia ou a revisão das tabelas produzidas pelo aluno. Leve o regulamento do curso, a pergunta provisória, os arquivos públicos já selecionados e o calendário de entrega. O serviço não fornece dados fictícios, não realiza procedimentos clínicos e não substitui a autoria. Para uma devolutiva útil, apresente também as dúvidas que o orientador já levantou."
      ]
    ],
    "refs": [
      "https://datasus.saude.gov.br/",
      "DATASUS",
      "https://bvsalud.org/",
      "Biblioteca Virtual em Saúde"
    ]
  },
  "atendimento/belem/index.html": {
    "city": "Belém",
    "title": "TCC em Belém: planejamento urbano, água e território",
    "description": "Orientação para TCC em Belém com roteiro de investigação urbana: recorte territorial, mapas, dados de infraestrutura e análise de documentos públicos.",
    "sections": [
      [
        "Comece pelo território e não pela conclusão",
        "Em um trabalho de Arquitetura, Geografia ou Engenharia Civil sobre Belém, o desenho da pesquisa muda quando se escolhe estudar um bairro, uma bacia hidrográfica ou todo o município. Um recorte possível trata da distribuição de infraestrutura urbana em áreas com condições ambientais distintas. Defina previamente o que a expressão infraestrutura significa no seu estudo: rede de drenagem, abastecimento de água, esgotamento sanitário ou acesso por vias públicas. A pergunta precisa ser respondida pelas informações que estarão ao alcance do pesquisador. A observação de uma rua, isoladamente, não representa a totalidade da cidade."
      ],
      [
        "Organização do material cartográfico",
        "Consulte as malhas territoriais e os dados censitários do IBGE. Em um projeto que utilize mapas, anote o sistema de coordenadas, a escala, a data da base cartográfica e a origem de cada camada. Um limite de setor censitário pode sofrer alteração entre levantamentos; sobrepor arquivos de anos distintos sem harmonização espacial gera comparações enganosas. Faça uma primeira figura apenas com o recorte territorial, seguida de figuras temáticas acompanhadas por legenda, fonte e unidade de medida. Se houver informação espacial muito agregada, não atribua valores específicos a imóveis que a fonte não individualiza."
      ],
      [
        "Leitura de documentos de planejamento",
        "O plano diretor, relatórios de obras e documentos de planejamento urbano podem ser pesquisados nos canais oficiais do poder público municipal. Uma análise documental deve distinguir uma diretriz de política urbana, uma obra anunciada, um contrato em execução e uma intervenção concluída. Monte uma tabela com data, órgão emissor, instrumento, área abrangida e situação descrita no documento. Quando uma informação estiver ausente, registre ausência de informação, em vez de inferir que a medida não existe. A discussão bibliográfica pode relacionar o material às pesquisas sobre urbanização amazônica, sem transportar automaticamente interpretações de outras metrópoles."
      ],
      [
        "Do mapa ao argumento escrito",
        "Um mapa de cobertura não explica sozinho as causas da desigualdade espacial. Para formular uma hipótese, identifique mecanismos discutidos na literatura, como ocupação do solo, disponibilidade de infraestrutura e distribuição de investimentos. Verifique quais mecanismos são efetivamente observáveis com suas fontes. Uma comparação de dois bairros pode oferecer um estudo de caso, mas não autoriza uma generalização estatística para toda Belém. Se houver visitas de campo, utilize registros datados e descreva o critério de seleção dos pontos. Fotografe espaços públicos sem expor indevidamente moradores."
      ],
      [
        "Quando solicitar revisão técnica",
        "O aluno pode apresentar ao atendimento online um projeto com arquivos geográficos, um esboço de mapa, as referências bibliográficas e as observações do professor. A orientação pode discutir a viabilidade do recorte, a correspondência entre legendas e variáveis ou a interpretação dos documentos. A confecção e validação dos resultados permanecem sob responsabilidade do pesquisador. Um trabalho com geoprocessamento também deve entregar procedimentos que o estudante consiga explicar na banca."
      ]
    ],
    "refs": [
      "https://www.ibge.gov.br/",
      "IBGE",
      "https://bdtd.ibict.br/",
      "Biblioteca Digital Brasileira de Teses e Dissertações"
    ]
  },
  "atendimento/belo-horizonte/index.html": {
    "city": "Belo Horizonte",
    "title": "TCC em Belo Horizonte: emprego, ocupações e economia",
    "description": "Prepare uma pesquisa sobre trabalho em Belo Horizonte: dados de admissões, desligamentos, setores econômicos e limites da análise de séries históricas.",
    "sections": [
      [
        "Escolha a pergunta econômica antes da base",
        "Uma pesquisa de Administração ou Ciências Econômicas sobre Belo Horizonte pode investigar a composição do emprego formal em setores selecionados. Há diferenças entre estudar o número de vínculos ativos em dezembro, o saldo de admissões e desligamentos durante um período e a distribuição de remunerações. A seleção da medida depende da pergunta. Uma investigação sobre mudanças na atividade de serviços, por exemplo, pode comparar categorias econômicas dentro de um mesmo recorte municipal. Não use expressões como criação de empresas ou geração de renda quando os registros analisados tratam apenas de vínculos empregatícios."
      ],
      [
        "O que fazer com RAIS e Novo Caged",
        "As bases disponibilizadas pelo Programa de Disseminação das Estatísticas do Trabalho têm metodologias próprias. Consulte as notas técnicas antes de juntar séries e determine se cada arquivo registra estoque ou movimentação. Identifique o período de referência, a classificação das atividades e os códigos municipais. Em uma planilha de análise, reserve colunas para admissões, desligamentos, saldo e categoria econômica, sem converter ausência de registro em zero automaticamente. Um saldo positivo em determinado mês não informa, por si só, o número de pessoas diferentes contratadas."
      ],
      [
        "Como comparar setores com tamanhos diferentes",
        "Imagine dois setores fictícios: o primeiro tem 1.000 vínculos e incorpora 50; o segundo tem 200 vínculos e incorpora 20. A variação absoluta do primeiro é maior, enquanto a variação proporcional ilustrativa corresponde a 5% e 10%, respectivamente. Esse exemplo serve apenas para compreender a diferença entre volume e proporção. No trabalho real, as bases e os denominadores precisam ser compatíveis. Se houver valores monetários em uma série de vários anos, discuta a distinção entre valores nominais e reais e registre o procedimento de atualização escolhido."
      ],
      [
        "Apresente as limitações antes de interpretar",
        "A economia municipal não se resume ao emprego formal. Trabalhadores por conta própria e vínculos não captados por determinada fonte podem ficar fora do universo analisado. Um levantamento sobre atividades econômicas de Belo Horizonte deve explicitar essa restrição. Ao comparar a capital com municípios vizinhos, verifique se o registro se refere ao local do estabelecimento ou à residência do trabalhador. Essa diferença afeta interpretações sobre deslocamento, oferta de emprego e concentração de atividades. A revisão bibliográfica pode abordar a estrutura metropolitana sem misturar recortes geográficos."
      ],
      [
        "Preparação da devolutiva",
        "Para solicitar orientação online, compartilhe a pergunta, os anos escolhidos, a descrição das variáveis e uma tabela preliminar sem informações identificáveis. A leitura técnica pode conferir fórmulas, consistência dos conceitos e clareza da interpretação. Se o aluno já produziu gráficos, a revisão pode verificar se títulos e eixos correspondem aos dados. A proposta de atendimento deve deixar claro se inclui discussão metodológica, revisão escrita ou conferência de referências, sem prometer resultados econômicos predeterminados."
      ]
    ],
    "refs": [
      "https://www.gov.br/trabalho-e-emprego/",
      "Ministério do Trabalho e Emprego",
      "https://sidra.ibge.gov.br/",
      "SIDRA/IBGE"
    ]
  },
  "atendimento/boa-vista/index.html": {
    "city": "Boa Vista",
    "title": "TCC em Boa Vista: população e serviços públicos",
    "description": "Desenvolva um projeto em Boa Vista sobre população, migração e acesso a serviços públicos, com fontes demográficas e análise documental responsável.",
    "sections": [
      [
        "A unidade territorial tem consequências",
        "Em Boa Vista, um projeto de Serviço Social ou Gestão Pública pode discutir como a organização da oferta de serviços acompanha mudanças demográficas. A primeira decisão é definir se a análise se refere ao município, a uma rede de equipamentos ou a registros de atendimentos. População residente e população atendida não são necessariamente idênticas. Se o estudo mencionar mobilidade populacional, estabeleça quais fontes registram residência, deslocamento ou demanda por serviço. Não atribua a um grupo social características que não foram efetivamente investigadas."
      ],
      [
        "Monte um inventário de fontes demográficas",
        "O IBGE oferece informações censitárias e estimativas populacionais que podem auxiliar na caracterização municipal. Compare os anos e as definições antes de calcular crescimento. Relatórios institucionais sobre políticas sociais podem apresentar outros universos de observação, como famílias cadastradas ou beneficiários. Registre em uma matriz a fonte, a cobertura territorial, a periodicidade, a população de referência e o significado de cada coluna. Se dois registros utilizarem critérios diferentes, apresente-os separadamente até verificar se existe uma transformação metodologicamente defensável."
      ],
      [
        "Um estudo documental sobre capacidade de atendimento",
        "Escolha um serviço específico e procure planos públicos, relatórios de gestão e informações agregadas sobre a rede. Uma questão viável é comparar a descrição das metas de atendimento com a forma como os indicadores são divulgados em anos selecionados. A análise não deve confundir previsão orçamentária com execução nem quantidade de equipamentos com satisfação dos usuários. Diferencie o que aparece como compromisso normativo, como registro administrativo e como avaliação independente. Uma tabela cronológica pode organizar a documentação sem converter ausências de dados em diagnósticos definitivos."
      ],
      [
        "Cuidados na abordagem de migração",
        "Pesquisas sobre deslocamento e acesso a direitos devem tratar categorias administrativas com precisão e evitar generalizações sobre nacionalidade ou condição migratória. Fontes públicas agregadas podem ser adequadas a uma monografia que não possui autorização para entrevistar pessoas. Caso o projeto inclua relatos pessoais, o aluno deve conversar com sua instituição sobre procedimentos éticos, consentimento e armazenamento seguro. Não utilize identificação individual obtida em cadastros como material de demonstração para a assessoria."
      ],
      [
        "Como a revisão acadêmica pode ser organizada",
        "Em uma consulta online, apresente o objetivo, os documentos que já reuniu, as categorias adotadas e os pontos de incerteza. A orientação pode separar perguntas respondíveis com dados existentes daquelas que exigiriam uma etapa de campo. Uma revisão do capítulo metodológico pode conferir o alinhamento entre período de análise, unidade territorial e fontes. Estudantes de Boa Vista devem consultar o calendário e as regras de sua própria instituição, inclusive quando utilizarem acervos da UFRR. A consulta a uma universidade não representa vínculo comercial."
      ]
    ],
    "refs": [
      "https://www.ibge.gov.br/",
      "IBGE",
      "https://www.gov.br/mds/",
      "Ministério do Desenvolvimento e Assistência Social"
    ]
  },
  "atendimento/brasilia/index.html": {
    "city": "Brasília",
    "title": "TCC em Brasília: políticas públicas e regiões administrativas",
    "description": "Apoio metodológico para TCC em Brasília: análise de políticas do Distrito Federal, indicadores territoriais, orçamento e documentos de gestão.",
    "sections": [
      [
        "Diferencie Distrito Federal e regiões administrativas",
        "Um projeto de Administração Pública ou Direito sobre Brasília pode investigar a implementação de uma política em regiões administrativas do Distrito Federal. Não trate essas regiões como municípios: a divisão administrativa, os órgãos competentes e a forma de divulgação dos indicadores são diferentes. Antes de formular o objetivo, escolha uma política delimitada e identifique o ente responsável pela sua execução. Uma comparação territorial pode discutir acesso a equipamentos públicos, distribuição de investimentos ou características da população, desde que a unidade de análise seja explícita."
      ],
      [
        "Transforme legislação em corpus documental",
        "Selecione um conjunto de instrumentos que possa ser lido integralmente: normas, planos, atos administrativos, relatórios e documentos de acompanhamento. No catálogo da pesquisa, anote data, autoria institucional, abrangência, status e referência original. Diferencie uma proposição legislativa de uma norma em vigor e uma medida prevista de uma ação implementada. A interpretação jurídica precisa considerar o texto aplicável e seu contexto, sem tratar uma declaração de intenção como prova de execução. Se utilizar documentos federais e distritais, identifique a esfera de cada um."
      ],
      [
        "Orçamento: três etapas que não significam a mesma coisa",
        "Uma análise sobre gastos públicos deve definir se observará dotação, empenho, liquidação ou pagamento. São registros de etapas distintas. Um relatório que compara valores de duas políticas precisa usar critérios equivalentes e explicar o período consultado. Verifique se há despesas compartilhadas que não podem ser atribuídas integralmente a uma região administrativa. Quando a fonte não permite a desagregação pretendida, registre a limitação. Uma planilha de valores sem identificação da classificação orçamentária torna a interpretação difícil para o leitor."
      ],
      [
        "Indicadores territoriais e leitura de evidências",
        "Os estudos e bases do Instituto de Pesquisa e Estatística do Distrito Federal são referências para investigar características territoriais e socioeconômicas. Confira a definição de região, o ano e a metodologia do levantamento. Um indicador agregado não descreve cada domicílio ou cada usuário. Se o objetivo for comparar duas regiões, justifique a escolha com critérios pertinentes ao objeto e evite generalizações para todo o DF. A literatura acadêmica sobre implementação de políticas pode ajudar a formular categorias, mas os resultados devem partir da documentação efetivamente analisada."
      ],
      [
        "Solicitação de apoio e planejamento da banca",
        "O atendimento remoto pode discutir a seleção dos documentos, revisar a organização das evidências ou comentar a redação autoral de um capítulo. Apresente os links oficiais, a questão de pesquisa e a estrutura exigida pelo curso. Em uma defesa, o estudante deve explicar por que escolheu aquelas regiões, como identificou a vigência das normas e quais limites existem nos indicadores. Não é necessário contratar um estudo inteiro quando a dificuldade se limita à estrutura da análise documental ou à conferência das citações."
      ]
    ],
    "refs": [
      "https://www.ipe.df.gov.br/",
      "Instituto de Pesquisa e Estatística do Distrito Federal",
      "https://www.transparencia.df.gov.br/",
      "Portal da Transparência do Distrito Federal"
    ]
  },
  "atendimento/campo-grande/index.html": {
    "city": "Campo Grande",
    "title": "TCC em Campo Grande: resíduos, saneamento e gestão urbana",
    "description": "Roteiro para estudantes de Campo Grande pesquisarem resíduos sólidos, saneamento, planejamento municipal e indicadores ambientais com método claro.",
    "sections": [
      [
        "Escolha uma dimensão da gestão ambiental",
        "Um trabalho sobre gestão ambiental em Campo Grande pode estudar a coleta de resíduos urbanos, a cobertura de saneamento ou o planejamento de áreas públicas. Evite reunir todos esses temas em uma pergunta única. Um projeto de Engenharia Ambiental, por exemplo, pode comparar indicadores de coleta e destinação em anos nos quais as definições sejam compatíveis. Um estudante de Administração pode investigar a documentação de planejamento e monitoramento do serviço. Os desenhos de pesquisa são diferentes e não produzem necessariamente os mesmos resultados."
      ],
      [
        "Não confunda massa coletada com taxa de cobertura",
        "Antes de calcular indicadores, verifique a unidade de medida: toneladas, quilogramas por habitante, população atendida ou quantidade de domicílios. Uma cidade pode apresentar aumento da massa coletada por mudanças populacionais, econômicas ou operacionais. Não é possível inferir a causa somente pela série de massa. Dados de cobertura também dependem de definições e da população de referência. Crie uma ficha por variável com a origem, o período, a fórmula e os casos sem informação. Essa ficha evita que diferenças de preenchimento sejam interpretadas como resultados ambientais."
      ],
      [
        "A documentação do serviço municipal",
        "Procure planos de saneamento, documentos sobre resíduos, contratos e relatórios disponíveis nos canais públicos do município. Na leitura, separe as metas, os prazos previstos e os registros posteriores de acompanhamento. Um plano publicado em um ano pode descrever objetivos para diversos períodos futuros. A análise de implementação deve identificar as evidências utilizadas para caracterizar a situação observada. Se o documento não detalhar a execução de determinada etapa, não conclua automaticamente que a ação foi abandonada. Anote a lacuna para discutir no capítulo de limitações."
      ],
      [
        "Construa uma série que seja reproduzível",
        "Sistemas nacionais de informação sobre saneamento e dados censitários podem servir como pontos de partida. Confirme o nome do sistema e a metodologia do arquivo no ano selecionado, pois as bases e seus procedimentos podem mudar. Organize os resultados em gráficos com unidade de medida e fonte no próprio elemento visual. Uma tendência percentual deve partir de valores comparáveis; explicite o tratamento dado a anos sem registro. Se o projeto incluir pesagem, visita técnica ou observação de uma instalação, obtenha as permissões necessárias antes do procedimento."
      ],
      [
        "Qual tipo de assessoria solicitar",
        "O estudante pode trazer uma tabela ainda sem interpretação, o regulamento de TCC e o conjunto documental já localizado. Uma orientação metodológica pode ajudar a identificar indicadores incompatíveis e a melhorar a estrutura da discussão. A revisão de texto pode verificar se os resultados descritos correspondem aos valores da tabela, sem criar medições inexistentes. O atendimento a Campo Grande é remoto nesta modalidade; a disponibilidade e o escopo de cada serviço devem ser confirmados na proposta."
      ]
    ],
    "refs": [
      "https://www.gov.br/cidades/",
      "Ministério das Cidades",
      "https://www.ibge.gov.br/",
      "IBGE"
    ]
  },
  "atendimento/cuiaba/index.html": {
    "city": "Cuiabá",
    "title": "TCC em Cuiabá: cadeias produtivas, logística e qualificação",
    "description": "Planeje um TCC em Cuiabá sobre cadeias produtivas, logística e formação profissional, distinguindo dados municipais, setoriais e estaduais.",
    "sections": [
      [
        "Escolha onde começa e termina a cadeia",
        "Um estudante de Logística ou Administração em Cuiabá pode investigar a conexão entre atividades produtivas, transporte e formação profissional. Delimite se o foco são empresas prestadoras de serviços, etapas de distribuição ou ocupações de um setor econômico. Um recorte sobre a capital não equivale automaticamente a um recorte sobre todo o agronegócio de Mato Grosso. A origem e o destino dos produtos também podem ultrapassar limites municipais. Desenhe um esquema da cadeia escolhida e assinale quais etapas possuem dados acessíveis para o trabalho."
      ],
      [
        "Separe indicadores de atividade e de qualificação",
        "A produção física de um setor, o número de estabelecimentos, os vínculos formais e a oferta de cursos são medidas distintas. Se a pesquisa pretende discutir formação profissional, não trate a simples existência de uma instituição de ensino como evidência de disponibilidade de trabalhadores qualificados. Um roteiro documental pode reunir classificações de ocupações, informações de emprego e descrições públicas de cursos. Registre os códigos utilizados e explique por que os grupos selecionados são pertinentes ao problema. A comparação precisa respeitar a abrangência de cada fonte."
      ],
      [
        "Uma planilha com três escalas",
        "Organize o material em conjuntos municipal, estadual e nacional. O primeiro pode caracterizar Cuiabá; o segundo pode contextualizar atividades que se estendem pelo território mato-grossense; o terceiro serve para discutir conceitos e tendências mais amplas. Não some os três conjuntos como se fossem observações independentes. Em uma tabela de série temporal, identifique claramente a localização e a unidade de medida. Um mapa conceitual da cadeia pode ser útil mesmo quando não existem dados suficientes para desenhar fluxos quantitativos de mercadorias."
      ],
      [
        "Estudo de caso sem informação empresarial inventada",
        "Se houver acesso autorizado a uma empresa, descreva os critérios de seleção e os processos observados. Documente as etapas de coleta e diferencie indicadores fornecidos pela organização de estimativas feitas pelo pesquisador. Quando não for possível acessar custos de transporte ou informações comerciais, considere uma investigação baseada em fontes públicas, em vez de preencher as lacunas com números hipotéticos. Cenários simulados podem fazer parte de um projeto, desde que sejam identificados como simulação e não como observações reais."
      ],
      [
        "Leitura crítica do projeto",
        "Na assessoria online, o aluno pode apresentar o fluxograma inicial, a revisão bibliográfica e os campos da planilha. A orientação pode discutir se o recorte é exequível no calendário do curso e se a técnica de análise corresponde à pergunta. O estudante deve manter controle sobre os dados, as escolhas de classificação e o texto final. Consulte o regulamento da sua instituição e as informações oficiais sobre o curso antes de definir a estrutura do relatório ou da monografia."
      ]
    ],
    "refs": [
      "https://www.ibge.gov.br/",
      "IBGE",
      "https://www.gov.br/trabalho-e-emprego/",
      "Ministério do Trabalho e Emprego"
    ]
  },
  "atendimento/curitiba/index.html": {
    "city": "Curitiba",
    "title": "TCC em Curitiba: mobilidade urbana, transporte e acessibilidade",
    "description": "Orientação para TCC em Curitiba sobre mobilidade, linhas de transporte e acessibilidade. Atendimento online e presencial somente com agendamento confirmado.",
    "sections": [
      [
        "Mobilidade é mais do que quantidade de linhas",
        "Um projeto de Engenharia, Urbanismo ou Sistemas de Informação em Curitiba pode analisar a distribuição espacial de pontos de transporte coletivo em relação a destinos selecionados. Defina o que será avaliado: distância a pé, frequência planejada, disponibilidade de informação ou tempo de deslocamento. São dimensões diferentes da acessibilidade. Uma rota desenhada no mapa não informa sozinha o tempo que uma pessoa levará para chegar ao destino. Escolha um conjunto de bairros ou equipamentos públicos que seja compatível com os recursos disponíveis para a investigação."
      ],
      [
        "Como trabalhar com horários e mapas",
        "Consulte os canais oficiais da URBS e os materiais de planejamento do IPPUC. Se utilizar arquivos de linhas e horários, identifique a data da consulta e o período de validade. Horário programado não equivale a horário observado. Para analisar caminhabilidade, verifique se dispõe de uma rede de vias adequada; a distância em linha reta deve ser identificada como tal. Em um projeto computacional, teste um pequeno conjunto de origens e destinos manualmente antes de processar a base inteira. Registre a unidade usada em cada cálculo e guarde os arquivos originais."
      ],
      [
        "O tratamento de situações diferentes",
        "Considere, como exemplo de desenho de estudo, três destinos hipotéticos e uma origem residencial representada por um ponto agregado. Uma medida pode contabilizar a menor distância até uma parada; outra pode avaliar o tempo previsto de deslocamento com uma combinação de linhas. O projeto precisa justificar como cada medida responde à pergunta. Não registre endereços individuais de moradores quando a pesquisa puder trabalhar com uma malha agregada. Se incluir trajetos de campo, identifique o dia, o período e o procedimento empregado, sem extrapolar uma observação para todos os horários."
      ],
      [
        "Como comunicar a análise",
        "Uma figura sobre acessibilidade deve apresentar legenda, escala, recorte territorial e fonte. Uma tabela de viagens precisa distinguir deslocamentos com e sem integração e identificar os critérios de cálculo. Discuta a cobertura dos dados e as características que ficaram fora da pesquisa, como diferenças de mobilidade entre pessoas ou condições temporárias das vias. Ao preparar a banca, o aluno deve conseguir explicar os passos do algoritmo, da consulta ou do levantamento, independentemente da ferramenta usada para gerar as figuras."
      ],
      [
        "Atendimento e preparação de material",
        "O site informa unidade na Rua XV de Novembro, 120, apartamento 41, em Curitiba; confirme previamente a possibilidade e o horário de encontro presencial pelos canais de contato. O atendimento também pode ocorrer online. Para uma orientação sobre mobilidade, reúna a pergunta de pesquisa, os arquivos de transporte, o manual acadêmico e um exemplo de cálculo. A proposta pode focar na revisão do método, na leitura crítica dos resultados ou na normalização do documento. A assessoria é independente de universidades e órgãos de transporte."
      ]
    ],
    "refs": [
      "https://www.urbs.curitiba.pr.gov.br/",
      "URBS",
      "https://ippuc.org.br/",
      "IPPUC"
    ]
  },
  "atendimento/florianopolis/index.html": {
    "city": "Florianópolis",
    "title": "TCC em Florianópolis: tecnologia, inovação e serviços digitais",
    "description": "Orientação para TCC em Florianópolis sobre inovação e serviços digitais: desenho de estudo de caso, métricas, avaliação de interfaces e documentação.",
    "sections": [
      [
        "Do interesse por tecnologia a um problema delimitado",
        "Uma pesquisa de Sistemas de Informação ou Administração em Florianópolis pode investigar a qualidade de um serviço digital público, a adoção de um processo tecnológico por uma organização ou a organização de um ecossistema de inovação. Não trate inovação como sinônimo de qualquer uso de software. Identifique o fenômeno que será observado e os usuários, processos ou organizações relacionados à pergunta. Uma investigação sobre facilidade de uso de um portal, por exemplo, precisa de critérios diferentes daqueles empregados em um estudo sobre abertura de empresas."
      ],
      [
        "Desenhe um protocolo de avaliação de interface",
        "Uma avaliação exploratória pode selecionar tarefas públicas, como localizar um formulário, consultar informações ou identificar etapas de um atendimento. Registre o dispositivo, a versão do navegador, a data, o percurso e o critério de avaliação. Evite confundir uma impressão subjetiva do pesquisador com uma medição de usabilidade. Se houver participantes, o desenho deve tratar de seleção, consentimento e avaliação ética conforme as orientações da instituição. Para uma avaliação sem participantes, descreva as heurísticas e não apresente resultados de satisfação que não foram coletados."
      ],
      [
        "Estudo de caso e documentação de processos",
        "Ao estudar uma organização tecnológica, delimite o processo observado: atendimento, desenvolvimento de software, gestão de requisitos ou acompanhamento de indicadores. Procure registros cuja utilização esteja autorizada. Em vez de publicar informações internas, descreva categorias agregadas e explique quais dados foram excluídos. Uma comparação entre versões de um sistema deve registrar as mudanças de contexto e os critérios de seleção. Um estudo de caso pode aprofundar a compreensão do processo, sem pretender representar todas as organizações de Florianópolis."
      ],
      [
        "A diferença entre métrica técnica e resultado organizacional",
        "Tempo de carregamento, taxa de erros e disponibilidade são métricas técnicas. Satisfação do usuário, redução de retrabalho e economia de recursos são resultados que exigem desenhos de avaliação próprios. Se o estudante calcular um tempo médio, documente como selecionou as observações e se existem valores extremos. Um gráfico de métricas técnicas não comprova automaticamente benefício econômico. A discussão bibliográfica pode relacionar as medidas a conceitos de engenharia de software ou gestão da inovação, mantendo explícito o alcance da análise."
      ],
      [
        "Como pedir uma orientação útil",
        "Leve o problema, o protocolo de avaliação, as referências e uma amostra de registros que não contenha credenciais ou dados pessoais. O atendimento online pode revisar a estratégia de coleta, discutir critérios de avaliação e conferir a apresentação de resultados. Em projetos de implementação, o estudante deve conservar o código, os testes e a documentação, de modo que consiga reproduzir a demonstração perante a banca. A assessoria não representa a UFSC nem organizações tecnológicas da região."
      ]
    ],
    "refs": [
      "https://www.gov.br/governodigital/",
      "Governo Digital",
      "https://repositorio.ufsc.br/",
      "Repositório institucional da UFSC"
    ]
  },
  "atendimento/fortaleza/index.html": {
    "city": "Fortaleza",
    "title": "TCC em Fortaleza: aprendizagem, escolas e dados educacionais",
    "description": "Planeje uma pesquisa educacional em Fortaleza com Censo Escolar, indicadores de aprendizagem, recortes por rede de ensino e revisão bibliográfica.",
    "sections": [
      [
        "Escolha o fenômeno educacional",
        "Em uma monografia de Pedagogia sobre Fortaleza, uma pergunta viável pode examinar diferenças na oferta de recursos educacionais entre escolas de uma etapa selecionada. Outra possibilidade é estudar indicadores de fluxo escolar ou documentos de planejamento pedagógico. Não confunda matrícula, frequência, abandono e desempenho: cada categoria descreve uma dimensão específica. O projeto precisa identificar a etapa de ensino, o período, a rede e a unidade de observação antes de buscar os números."
      ],
      [
        "Como lidar com microdados do Censo Escolar",
        "O Inep publica documentação associada às bases educacionais. Leia o dicionário de variáveis, identifique os códigos de dependência administrativa e confira a abrangência geográfica. Se o objeto for escola, não conte cada matrícula como uma instituição diferente. Quando houver arquivos com estruturas distintas, documente as chaves de associação e teste a contagem antes e depois da junção. Em pesquisas de infraestrutura, confira a diferença entre presença declarada de um recurso e seu uso efetivo em sala de aula."
      ],
      [
        "Desempenho e desigualdades: cuidado com as comparações",
        "Resultados de avaliações educacionais podem depender da participação, do ano, da população avaliada e do instrumento aplicado. Uma comparação entre redes deve identificar esses fatores. Evite atribuir diferenças a uma política específica com base apenas em médias agregadas. Para uma análise descritiva, apresente as distribuições e os recortes efetivamente disponíveis. Se o conjunto de dados não permite identificar uma variável individual de contexto, não invente características dos estudantes. Uma associação entre indicadores escolares também não comprova, isoladamente, uma relação causal."
      ],
      [
        "Uma alternativa documental para quem não fará campo",
        "O aluno pode comparar documentos pedagógicos públicos, diretrizes curriculares e planos de educação, escolhendo um tema como alfabetização, formação docente ou inclusão. A unidade de análise passa a ser o documento ou um conjunto explícito de trechos. Crie categorias antes de consolidar a interpretação e registre o critério de inclusão de cada texto. Diferencie disposições normativas de resultados empíricos. Se o estudo passar a incluir crianças, docentes identificáveis ou registros escolares não públicos, discuta as exigências de ética e proteção de dados antes de coletar."
      ],
      [
        "Revisão de resultados e discussão",
        "Para solicitar apoio remoto, prepare os arquivos utilizados, a descrição do recorte e uma tabela com o significado de cada indicador. Uma devolutiva pode identificar inconsistências entre o método e o capítulo de resultados ou revisar a redação de categorias qualitativas. A escolha da abordagem e a defesa das interpretações continuam com o aluno. Consulte o manual do curso e o calendário institucional; a consulta a materiais da UFC ou de órgãos educacionais não representa parceria comercial."
      ]
    ],
    "refs": [
      "https://www.gov.br/inep/",
      "Inep",
      "https://www.ibge.gov.br/",
      "IBGE"
    ]
  },
  "atendimento/goiania/index.html": {
    "city": "Goiânia",
    "title": "TCC em Goiânia: empreendedorismo e formalização empresarial",
    "description": "Organize um TCC em Goiânia sobre empreendedorismo, abertura de empresas e setores de atividade com dados públicos, classificação econômica e revisão técnica.",
    "sections": [
      [
        "O que exatamente será chamado de empreendedorismo",
        "Um projeto de Administração em Goiânia pode investigar alterações no número de registros empresariais em atividades econômicas selecionadas. Abertura de CNPJ, sobrevivência de empresas, atividade econômica e faturamento são fenômenos diferentes. Um cadastro ativo não comprova faturamento, geração de lucro ou funcionamento efetivo de uma unidade. Antes da coleta, defina o conceito de empreendedorismo utilizado e a variável que realmente estará disponível. Uma monografia baseada em registros administrativos pode discutir formalização, sem fazer afirmações sobre desempenho financeiro que a fonte não oferece."
      ],
      [
        "Como classificar atividades econômicas",
        "A Classificação Nacional de Atividades Econômicas é uma referência para agrupar estabelecimentos segundo categorias econômicas. Decida se a análise utilizará seção, divisão, grupo ou outra granularidade. Um recorte muito detalhado pode gerar categorias pequenas ou inconsistentes ao longo do tempo. Confira se o registro contém atividade principal ou secundária; contar ambas sem tratamento pode duplicar estabelecimentos. Na planilha de trabalho, preserve o código original e inclua uma coluna separada para o agrupamento escolhido. Explique como o agrupamento foi formado."
      ],
      [
        "Duas abordagens que respondem a perguntas distintas",
        "Um estudo longitudinal pode acompanhar a quantidade de registros em anos selecionados, enquanto uma análise transversal pode descrever a distribuição por atividade em um momento definido. A primeira abordagem precisa lidar com alterações de critérios e cobertura; a segunda não informa, por si só, trajetórias. Se utilizar dados sobre microempreendedores individuais, confira a população de referência e as categorias de enquadramento. Um aumento de formalizações pode refletir diferentes processos, como abertura de negócios ou regularização de atividades existentes. A pesquisa deve evitar uma conclusão causal sem fontes adicionais."
      ],
      [
        "Uso responsável de dados empresariais",
        "Consulte bases e relatórios públicos, observando os termos aplicáveis à utilização de dados. Não reproduza endereços residenciais ou informações identificáveis de empreendedores em exemplos de trabalho quando não forem indispensáveis. Para um estudo com entrevistas, prepare um roteiro coerente com a questão e discuta o procedimento ético com a instituição. Questionários por conveniência podem gerar respostas úteis para um estudo exploratório, mas não representam automaticamente todo o universo empresarial da cidade."
      ],
      [
        "Da tabela ao capítulo escrito",
        "Um gráfico sobre distribuição setorial precisa identificar o universo contabilizado e a data de referência. Um quadro de definições ajuda o leitor a entender o significado de abertura, baixa e situação cadastral. No atendimento online em Goiânia, o aluno pode solicitar revisão metodológica da classificação, da estrutura dos resultados ou das referências. Apresente o recorte, o manual acadêmico e os registros agregados já produzidos. A contratação não substitui a participação intelectual do estudante."
      ]
    ],
    "refs": [
      "https://concla.ibge.gov.br/",
      "Comissão Nacional de Classificação",
      "https://www.gov.br/empresas-e-negocios/",
      "Portal Empresas e Negócios"
    ]
  },
  "atendimento/joao-pessoa/index.html": {
    "city": "João Pessoa",
    "title": "TCC em João Pessoa: turismo, sazonalidade e economia local",
    "description": "Pesquise turismo em João Pessoa com recortes de sazonalidade, serviços, documentação de políticas públicas e interpretação cuidadosa de indicadores.",
    "sections": [
      [
        "A pergunta precisa distinguir visitantes e atividades econômicas",
        "Uma monografia de Turismo ou Administração sobre João Pessoa pode investigar a sazonalidade de indicadores associados a hospedagem e serviços ou analisar os objetivos descritos em documentos de planejamento turístico. Não considere toda movimentação econômica da cidade como receita do turismo. Um estabelecimento de alimentação pode atender moradores e visitantes. Escolha uma variável que tenha definição compatível com a pergunta e informe qual parcela do fenômeno permanece fora da observação."
      ],
      [
        "Como organizar um calendário de observações",
        "Uma série mensal precisa ser examinada com atenção à diferença entre variação sazonal e mudança de longo prazo. Compare meses equivalentes quando a pergunta envolve anos distintos e anote eventos ou mudanças de metodologia documentados na fonte. Se houver períodos sem informação, não preencha automaticamente os valores com a média. Em um gráfico, preserve a ordem dos meses e a unidade de medida. Um exemplo hipotético de alta em janeiro e redução em março pode ilustrar o conceito de sazonalidade, mas não representa dados observados em João Pessoa."
      ],
      [
        "Fontes para uma investigação documental",
        "O Ministério do Turismo disponibiliza informações e canais de consulta relacionados à atividade turística. O aluno também pode pesquisar documentos municipais de planejamento, notícias oficiais sobre programas públicos e publicações acadêmicas. Registre a data de acesso, o responsável pelo documento e a finalidade original da informação. Um material promocional não deve receber o mesmo tratamento analítico que uma pesquisa estatística com metodologia publicada. Se a fonte apresenta estimativas, preserve a nomenclatura usada pelo órgão."
      ],
      [
        "Pesquisas com visitantes e trabalhadores",
        "Um questionário de percepção pode tratar de mobilidade, acesso a serviços, informação turística ou avaliação de uma experiência específica. Defina a população de interesse e o procedimento de abordagem. Uma amostra obtida em determinado local e horário pode não captar outros perfis de visitantes. Se a investigação envolver trabalhadores de empresas, assegure que a autorização e o tratamento das informações estejam de acordo com as orientações institucionais. O capítulo metodológico deve descrever o procedimento realmente utilizado, sem aumentar artificialmente o alcance dos resultados."
      ],
      [
        "Preparação de uma revisão autoral",
        "No atendimento remoto, o aluno pode trazer a série mensal, o esboço do questionário ou o conjunto de documentos selecionados. A orientação pode conferir se a interpretação distingue estimativas, contagens e percepções e se o trabalho mantém uma estrutura compatível com as exigências do curso. A revisão bibliográfica deve discutir conceitos de turismo, territorialidade ou serviços relacionados à pergunta. O apoio não inclui fabricação de respostas de questionários ou garantia de resultado na banca."
      ]
    ],
    "refs": [
      "https://www.gov.br/turismo/",
      "Ministério do Turismo",
      "https://sidra.ibge.gov.br/",
      "SIDRA/IBGE"
    ]
  },
  "atendimento/macapa/index.html": {
    "city": "Macapá",
    "title": "TCC em Macapá: conectividade, educação e acesso digital",
    "description": "Roteiro de TCC em Macapá sobre conectividade e acesso a serviços digitais, com recortes por escola, infraestrutura e disponibilidade de informação.",
    "sections": [
      [
        "Conectividade não é uma variável única",
        "Um estudante de Computação, Pedagogia ou Gestão Pública em Macapá pode investigar condições de acesso a recursos digitais em escolas ou serviços públicos. A disponibilidade de internet, a existência de equipamentos, a velocidade da conexão e a capacidade de utilizar um serviço são dimensões distintas. Antes de escrever a introdução, escolha qual delas será observada. Uma pergunta sobre infraestrutura escolar pode ser respondida por registros declarados; uma pergunta sobre experiência de uso exige outras evidências. Não use um único indicador para representar toda a inclusão digital."
      ],
      [
        "Escolha a unidade de análise",
        "Um conjunto de registros de escolas pode ser adequado para descrever infraestrutura, desde que o dicionário de variáveis e o universo sejam conhecidos. Um conjunto de dados de domicílios descreve outra população. Ao associar informações territoriais, confira se o nível geográfico das duas fontes é comparável. Não atribua a uma escola a condição média de seu bairro sem uma justificativa metodológica. Em uma pesquisa sobre Macapá, identifique se o recorte abrange a área urbana, outras áreas do município ou uma rede específica de estabelecimentos."
      ],
      [
        "Procedimento para auditar um serviço eletrônico",
        "Uma investigação exploratória pode selecionar páginas públicas de informação e avaliar tarefas como localizar instruções, encontrar um contato ou identificar requisitos de acesso. Registre a data e as condições do teste. Caso a análise utilize ferramentas de desempenho, documente a configuração e repita o procedimento para compreender a variabilidade das medições. Diferencie limitações do portal de limitações do ambiente de teste. Não utilize credenciais reais nem informações privadas de usuários para elaborar um exemplo de navegação."
      ],
      [
        "Fontes de conectividade e educação",
        "O Inep oferece documentação sobre bases educacionais; a Anatel disponibiliza informações relacionadas a serviços de telecomunicações. Consulte a descrição de cada indicador antes de relacioná-los. Uma medida de acessos contratados, por exemplo, não representa necessariamente a quantidade de pessoas que utilizam internet. Uma variável escolar declarada não informa automaticamente a qualidade da conexão durante uma aula. Um trabalho descritivo pode apresentar separadamente as medidas disponíveis e discutir as limitações na comparação, sem produzir inferências que ultrapassem o material consultado."
      ],
      [
        "Quando utilizar orientação acadêmica",
        "O aluno pode apresentar um quadro de variáveis, um roteiro de avaliação ou um relatório de testes. A assessoria online pode discutir a correspondência entre objetivo e procedimento, revisar a organização das referências ou comentar a clareza dos resultados. Projetos com participação de estudantes, docentes ou usuários devem observar as regras de ética e proteção de dados da instituição. Não compartilhe listas de matrícula ou credenciais. Consulte as normas do curso e fontes institucionais antes de iniciar a coleta."
      ]
    ],
    "refs": [
      "https://www.gov.br/anatel/",
      "Anatel",
      "https://www.gov.br/inep/",
      "Inep"
    ]
  },
  "atendimento/maceio/index.html": {
    "city": "Maceió",
    "title": "TCC em Maceió: saneamento, saúde ambiental e território",
    "description": "Desenvolva um TCC em Maceió sobre saneamento e saúde ambiental, com dados territoriais, critérios de comparação e limites da inferência epidemiológica.",
    "sections": [
      [
        "Duas dimensões que precisam ser medidas separadamente",
        "Um projeto de Saúde Coletiva ou Engenharia Ambiental em Maceió pode estudar diferenças territoriais de infraestrutura de saneamento e indicadores de saúde selecionados. O primeiro passo consiste em definir a variável ambiental e o desfecho de interesse. Abastecimento de água, esgotamento sanitário, coleta de resíduos e drenagem não descrevem o mesmo serviço. Internações, notificações e óbitos também têm universos distintos. Uma pesquisa que pretende relacionar esses fenômenos deve demonstrar a compatibilidade territorial e temporal dos registros antes de calcular associações."
      ],
      [
        "O risco de interpretar correlações agregadas",
        "Um bairro com menor cobertura de determinado serviço e maior frequência de um agravo não oferece, isoladamente, prova de que cada pessoa exposta desenvolveu a condição. Essa limitação é particularmente importante em análises ecológicas. Identifique possíveis fatores de contexto descritos pela literatura e diferencie aqueles que podem ser mensurados dos que ficaram fora do estudo. Se a base só apresenta valores municipais, não elabore mapas por bairro com números atribuídos sem fonte. Prefira reformular a pergunta quando a granularidade necessária não estiver disponível."
      ],
      [
        "Preparação das taxas e dos denominadores",
        "Uma contagem de ocorrências pode ser transformada em taxa quando o denominador corresponde à população e ao período relevantes. Defina se a unidade será por mil, dez mil ou cem mil habitantes conforme o fenômeno e a convenção utilizada. Se houver mudanças de classificação, alterações cadastrais ou dados ausentes, documente o tratamento. Uma tabela deve apresentar as contagens e os denominadores utilizados, ou apontar onde podem ser consultados. Use exemplos hipotéticos somente como demonstração de fórmula, jamais como substituição de dados municipais."
      ],
      [
        "Documentos de planejamento e evidências observadas",
        "Para discutir as políticas de saneamento, procure planos e relatórios públicos, registrando a data de publicação e o período abrangido. Diferencie objetivos anunciados, recursos previstos e resultados efetivamente reportados. Informações de sistemas nacionais de saneamento, do IBGE e do DATASUS podem servir como fontes iniciais, desde que a compatibilidade seja examinada. Em uma investigação com dados individuais de saúde, converse previamente com a instituição sobre autorizações, sigilo e avaliação ética. Registros identificáveis não devem ser enviados à assessoria como demonstração."
      ],
      [
        "Como revisar o capítulo de resultados",
        "No atendimento remoto a Maceió, uma revisão metodológica pode conferir a definição de exposição e desfecho, o cálculo de taxas e a redação das limitações. Apresente as fontes agregadas, o problema de pesquisa e as tabelas já elaboradas. Se o estudo possuir apenas dois períodos ou poucos territórios, a estratégia descritiva pode ser mais coerente que um modelo estatístico complexo. A interpretação final deve corresponder aos procedimentos realizados pelo próprio estudante."
      ]
    ],
    "refs": [
      "https://datasus.saude.gov.br/",
      "DATASUS",
      "https://www.gov.br/cidades/",
      "Ministério das Cidades"
    ]
  },
  "atendimento/manaus/index.html": {
    "city": "Manaus",
    "title": "TCC em Manaus: logística amazônica e acesso a serviços",
    "description": "Orientação acadêmica para TCC em Manaus sobre logística, transportes e acesso a serviços: rede, tempo de viagem, fontes públicas e recorte territorial.",
    "sections": [
      [
        "Defina o problema logístico a partir do deslocamento",
        "Uma pesquisa de Logística, Engenharia ou Gestão Pública em Manaus pode investigar a organização de deslocamentos para distribuição de mercadorias ou acesso a determinados serviços. São problemas diferentes: um estudo sobre abastecimento pode considerar volumes e etapas de transporte, enquanto um estudo de acesso pode utilizar tempo de viagem, frequência de conexões ou disponibilidade de serviços. Delimite a origem, o destino e o tipo de deslocamento estudado. A posição geográfica de um município não permite deduzir automaticamente sua conectividade efetiva."
      ],
      [
        "Distância em linha reta não é tempo de viagem",
        "Uma análise de rede deve distinguir distância geodésica, extensão de percurso e tempo observado ou estimado. Em contextos com trajetos fluviais ou combinações de modos de transporte, a diferença entre essas medidas pode ser particularmente importante. Registre a fonte das rotas, o período consultado e as condições contempladas. Não calcule velocidade a partir de valores de origem incerta. Caso a pesquisa seja baseada em cenários, identifique os parâmetros escolhidos e apresente os resultados como simulação, sem alegar que descrevem deslocamentos efetivamente observados."
      ],
      [
        "Como estruturar a documentação de transportes",
        "Consulte informações públicas de órgãos de transporte, dados territoriais do IBGE e estudos acadêmicos sobre mobilidade amazônica. Separe registros de infraestrutura, autorizações de operação e dados de movimentação. Um porto ou terminal cadastrado não representa necessariamente uma conexão disponível para todos os destinos. Se houver séries mensais, observe o calendário de referência e as possíveis mudanças de cobertura da base. Em uma tabela de análise, descreva origem, destino, modo de transporte, medida e fonte, sem misturar registros de natureza distinta."
      ],
      [
        "Uma alternativa de estudo com simulação",
        "Um projeto computacional pode representar localidades por vértices e conexões autorizadas por arestas em um grafo simplificado. O estudante precisa declarar se os pesos representam distância, custo ou tempo. Um algoritmo que encontra o caminho com menor peso responde à métrica escolhida, não necessariamente à rota mais acessível para uma pessoa. Teste a implementação com um grafo hipotético pequeno e verifique os resultados manualmente. Depois, caso existam dados adequados, documente a forma de conversão para a estrutura computacional. Se faltarem conexões reais, não as invente."
      ],
      [
        "Preparação de apoio técnico",
        "No atendimento online a Manaus, o estudante pode trazer o projeto, a estrutura dos dados, um trecho de código ou o mapa elaborado. A orientação pode discutir a modelagem da rede, a diferença entre cenários e observações ou a revisão das referências. O aluno conserva os arquivos, documenta o procedimento e explica as decisões na banca. Uma revisão científica não deve substituir a coleta efetiva por números de conveniência nem atribuir à assessoria vínculo com instituições de ensino ou órgãos de transporte."
      ]
    ],
    "refs": [
      "https://www.gov.br/antaq/",
      "ANTAQ",
      "https://www.ibge.gov.br/",
      "IBGE"
    ]
  }
};
function applyRegionalBatch01(h,p){
 const d=regionalBatch01[p];if(!d)return h;
 const sections=d.sections.map(([title,copy])=>'<h2>'+esc(title)+'</h2><p>'+esc(copy)+'</p>').join('');
 const refs='<h2>Fontes para iniciar a consulta</h2><ul>'+[0,2].map(i=>'<li><a href="'+esc(d.refs[i])+'">'+esc(d.refs[i+1])+'</a></li>').join('')+'</ul>';
 const related='<p>Conheça os serviços de <a href="/servicos/metodologia-cientifica/">metodologia científica</a>, <a href="/servicos/revisao-academica/">revisão acadêmica</a> e <a href="/servicos/formatacao-abnt/">formatação ABNT</a>. <a href="/orcamento/">Solicite uma proposta individualizada.</a></p>';
 const article=/<article\b[^>]*class="article-content"[^>]*>[\s\S]*?<\/article>/i;
 if(!article.test(h))throw Error('Lote editorial 01: artigo não encontrado em '+p);
 h=h.replace(article,'<article class="article-content" data-editorial-batch="01">'+sections+refs+related+'</article>');
 h=h.replace(/<h1\b[^>]*>[\s\S]*?<\/h1>/i,'<h1>'+esc(d.title)+'</h1>');
 h=h.replace(/<p class="lead">[\s\S]*?<\/p>/i,'<p class="lead">'+esc(d.description)+'</p>');
 return h;
}
export function applyV10(h,p){
 h=applyRegionalBatch01(h,p);
 const canonical=base+'/'+p.replace(/index\.html$/,'');
 h=h.replace(/<a class="v9-foot-brand"[^>]*>[\s\S]*?<\/a>/i,'<a class="v9-foot-brand" href="/" aria-label="Comprar TCC Brasil, início"><img src="/assets/comprartccbrasil/logo.webp" alt="Comprar TCC Brasil" width="480" height="100" loading="lazy" decoding="async"><small>Assessoria acadêmica</small></a>');
 const oldTitle=strip(headOf(h).match(/<title>([\s\S]*?)<\/title>/i)?.[1]||'');
 const title=regionalBatch01[p]?.title||titles[p]||oldTitle;
 let description=regionalBatch01[p]?.description||descriptions[p]||getMeta(headOf(h),'description');
 if(!description)description=strip(h.match(/<p class="lead">([\s\S]*?)<\/p>/i)?.[1]||'');
 h=h.replace(/<title>[\s\S]*?<\/title>/i,'<title>'+esc(title)+'</title>');
 h=meta(h,'description',description);
 h=meta(h,'og:title',title,'property');h=meta(h,'og:description',description,'property');h=meta(h,'og:url',canonical,'property');h=meta(h,'og:site_name',brand,'property');h=meta(h,'theme-color','#1559ba');
 h=meta(h,'twitter:title',title);h=meta(h,'twitter:description',description);
 const main=h.match(/<main\b[\s\S]*?<\/main>/i)?.[0]||'';
 const image=main.match(/<img\b[^>]*src="(\/assets\/comprartccbrasil\/[^"]+\.webp)"/i)?.[1];
 h=meta(h,'twitter:card',image?'summary_large_image':'summary');
 if(image){h=meta(h,'og:image',base+image,'property');h=meta(h,'twitter:image',base+image);}
 h=h.replace(/<link\b[^>]*rel="(?:shortcut )?icon"[^>]*>/gi,'').replace('</head>','<link rel="icon" type="image/png" sizes="96x96" href="/assets/comprartccbrasil/favicon.png"></head>');
 const head=headOf(h), currentRobots=getMeta(head,'robots');
 if(p==='obrigado/index.html')h=meta(h,'robots','noindex,follow');else if(!currentRobots)h=meta(h,'robots','index,follow,max-image-preview:large');
 h=h.replace(/<script\b[^>]*type="application\/ld\+json"[^>]*>([\s\S]*?)<\/script>/gi,(all,raw)=>{
  const o=JSON.parse(raw);for(const n of Array.isArray(o)?o:o['@graph']||[o]){
   if(['WebPage','CollectionPage','AboutPage','ContactPage'].includes(n['@type'])){n.name=title;n.description=description;n.url=canonical;n.inLanguage='pt-BR';}
   if(n['@type']==='Service'){n.url=canonical;n.description=description;n.provider={'@id':base+'/#organizacao'};if(!n['@id'])n['@id']=canonical+'#servico';}
   if(n['@type']==='Article'){n.description=description;n.mainEntityOfPage={'@id':canonical+'#webpage'};}
   if(n['@type']==='Organization'){n.legalName='Assessoria Brasil LTDA';n.url=base+'/';n.logo={'@type':'ImageObject',url:base+'/assets/comprartccbrasil/logo-quadrado.webp',width:192,height:192};}
  }return '<script type="application/ld+json">'+JSON.stringify(o).replace(/</g,'\\u003c')+'</script>';
 });
 return h;
}
export function auditV10(out,pages){
 const sitemap=fs.readFileSync(path.join(out,'sitemap.xml'),'utf8'), robotsTxt=fs.readFileSync(path.join(out,'robots.txt'),'utf8');
 const urls=[...sitemap.matchAll(/<loc>([^<]+)<\/loc>/g)].map(x=>x[1]);
 const rows=[],errors=[],descriptionGroups=new Map(),titleGroups=new Map(),geo=[],short=[];
 for(const p of pages){
  const h=fs.readFileSync(path.join(out,p),'utf8'),head=headOf(h),main=h.match(/<main\b[\s\S]*?<\/main>/i)?.[0]||'',url=base+'/'+p.replace(/index\.html$/,'');
  const title=strip(head.match(/<title>([\s\S]*?)<\/title>/i)?.[1]||''),description=getMeta(head,'description'),canonical=head.match(/<link\b[^>]*rel="canonical"[^>]*href="([^"]+)"/i)?.[1]||'',robots=getMeta(head,'robots'),indexable=!/\bnoindex\b/i.test(robots);
  const types=[],schemaErrors=[];
  for(const x of head.matchAll(/<script\b[^>]*type="application\/ld\+json"[^>]*>([\s\S]*?)<\/script>/gi)){try{const o=JSON.parse(x[1]);for(const n of Array.isArray(o)?o:o['@graph']||[o]){types.push(...[].concat(n['@type']||[]));if(n['@type']==='BreadcrumbList'&&(!Array.isArray(n.itemListElement)||n.itemListElement.length<2||n.itemListElement.some((v,i)=>v.position!==i+1||!v.name||!v.item)))schemaErrors.push('breadcrumb');if(n['@type']==='Organization'&&(!n.name||!n.logo||!n.legalName||!n.url))schemaErrors.push('organization');if(n['@type']==='Service'&&(!n.name||!n.provider||!n.url))schemaErrors.push('service');}}catch{schemaErrors.push('JSON inválido')}}
  const checks={title:!!title&&(head.match(/<title>/gi)||[]).length===1,description:!!description&&(head.match(/name="description"/gi)||[]).length===1,canonical:canonical===url||(!indexable&&p==='obrigado/index.html'),h1:(main.match(/<h1\b/gi)||[]).length===1,viewport:/name="viewport"/i.test(head),language:/<html\b[^>]*lang="pt-BR"/i.test(h),og:getMeta(head,'og:title','property')===title&&getMeta(head,'og:description','property')===description&&getMeta(head,'og:url','property')===url,favicon:/rel="icon"[^>]*href="\/assets\/comprartccbrasil\/favicon\.png"/i.test(head),sitemap:indexable===urls.includes(url),schema:schemaErrors.length===0&&(!indexable||types.length>0),logo:/class="v9-foot-brand"[^>]*><img src="\/assets\/comprartccbrasil\/logo\.webp"/.test(h)};
  for(const [k,v] of Object.entries(checks))if(!v)errors.push({page:p,check:k});
  if(indexable){for(const [map,value] of [[descriptionGroups,description],[titleGroups,title]]){const list=map.get(value)||[];list.push(p);map.set(value,list)}}
  const words=strip(main).split(/\s+/).filter(Boolean).length;
  if(indexable&&words<300)short.push({page:p,words});
  if(/^(atendimento|estados)\/[^/]+\/index\.html$/.test(p))geo.push({page:p,words});
  rows.push({url,title,description,titleLength:title.length,descriptionLength:description.length,canonical,robots,indexable,words,types:[...new Set(types)],schemaErrors,checks});
 }
 const duplicateDescriptions=[...descriptionGroups].filter(([,v])=>v.length>1).map(([description,pages])=>({description,pages})),duplicateTitles=[...titleGroups].filter(([,v])=>v.length>1).map(([title,pages])=>({title,pages}));
 const summary={audited:rows.length,indexable:rows.filter(x=>x.indexable).length,excluded:rows.filter(x=>!x.indexable).length,sitemapUrls:urls.length,uniqueSitemapUrls:new Set(urls).size,errors,duplicateDescriptions,duplicateTitles,shortPages:short,geographicPages:geo.length,geographicReview:'Revisar utilidade local e similaridade editorial; não é teste de ranqueamento.',robotsSitemap:robotsTxt.includes('Sitemap: '+base+'/sitemap.xml'),googleTag:headOf(fs.readFileSync(path.join(out,'index.html'),'utf8')).includes('name="google-site-verification" content="XcWx80EDXlEutExNfnqFi8cnnx2iefdtWgDrPhUfjzY"'),shortDescriptions:rows.filter(x=>x.indexable&&x.descriptionLength<90).map(x=>({url:x.url,length:x.descriptionLength})),longTitles:rows.filter(x=>x.indexable&&x.titleLength>70).map(x=>({url:x.url,length:x.titleLength}))};
 const dir=path.join(out,'painel-seo');fs.mkdirSync(dir,{recursive:true});
 fs.writeFileSync(path.join(dir,'metadados.json'),JSON.stringify({summary,pages:rows},null,2));
 const table=rows.map(x=>'<article><a href="'+esc(x.url)+'">'+esc(x.url)+'</a><h2>'+esc(x.title)+'</h2><p>'+esc(x.description)+'</p><small>Title: '+x.titleLength+' caracteres · descrição: '+x.descriptionLength+' · '+x.words+' palavras · '+esc(x.types.join(', '))+' · '+(x.indexable?'Indexável por diretivas':'Noindex')+'</small></article>').join('');
 fs.writeFileSync(path.join(dir,'metadados.html'),'<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow"><title>Metadados e prévias de busca | Comprar TCC Brasil</title><style>body{font:15px/1.6 Arial,sans-serif;color:#172b48;max-width:850px;margin:30px auto;padding:0 16px}article{border-top:1px solid #dce4ef;padding:20px 0}h2{font-size:19px;font-weight:normal;color:#174ea6;margin:4px 0}a{color:#155dc0;overflow-wrap:anywhere}p{margin:5px 0}small{color:#52647c}</style></head><body><p><a href="/painel-seo/">Voltar ao painel</a> · <a href="/painel-seo/metadados.json">JSON completo</a></p><h1>Prévia dos resultados de busca</h1><p>Metadados reais do HTML gerado. O Google pode selecionar outro título, descrição ou apresentação. Indexável por diretivas não significa indexado.</p>'+table+'</body></html>');
 return summary;
}
