# Relatório Estágio Pronto
Portal editorial independente com 34 URLs públicas, área de conta (noindex), página 404, busca, formulário, checklist, calculadora e roteiro de referência. Paleta azul-petróleo; hierarquia inspirada em portais de notícias, sem reproduzir código, marca ou identidade do G1.

## Teste local
Python 3.10+, sem dependências externas.
```
python build.py
python server.py
```
Abra http://localhost:8000. SQLite local em data/portal.sqlite3. Utilize apenas dados fictícios. Cadastro com PBKDF2, sessão HttpOnly, limite básico de tentativas e consultas parametrizadas. Solicitações autenticadas aparecem na conta. Sem envio automático de e-mail, recuperação de senha, verificação de e-mail, painel administrativo, pagamentos, emissão, assinatura ou validação de documentos. Servidor de demonstração, não destinado a produção.

## GitHub e Render
Crie um repositório separado, preferencialmente privado inicialmente. Faça commit de todos os arquivos, exceto data/ e credenciais. O render.yaml descreve hospedagem estática (gratuita quando disponível). A versão estática não recebe formulários nem autentica contas; exibe mensagem de indisponibilidade. Para operar com dados reais, use servidor de produção, armazenamento persistente, TLS, política de privacidade revisada, confirmação de e-mail, administração e revisão de segurança. Não use disco efêmero para dados reais. Nenhum serviço pago foi contratado.

## SEO
HTML pré-gerado, títulos, descrições, canonicals, Open Graph, JSON-LD, sitemap.xml, robots.txt e links internos. Canonicals apontam para https://relatorioestagiopronto.com.br. Confirmar domínio/HTTPS antes de indexar. Revisar conteúdo, ampliar exemplos próprios e inserir identificação jurídica, CNPJ, contato e políticas definitivas antes de lançamento comercial. Não há número mínimo de páginas para rankear. Pronto significa prontidão para orientar; não vendemos relatórios para entrega como próprios, horas, estágios ou assinaturas fictícias. A Lei 11.788/2008 proíbe cobrar estudantes por serviços de agente de integração previstos no artigo 5º. Termos de compromisso dependem de partes reais, conferência e assinatura efetiva.

Fontes: https://www.planalto.gov.br/ccivil_03/_ato2007-2010/2008/lei/l11788.htm e https://developers.google.com/search/docs/fundamentals/seo-starter-guide

## Fase seguinte
Contratos e assinaturas: definir papéis de estudante, empresa e instituição; identidade e consentimento de signatários; aprovação de minuta; trilha de auditoria; provedor de assinatura; integridade; privacidade e retenção. Não há assinatura simulada nem alegação de validade nesta versão.

## V2 — verificação local
Sitemap XML e mapa HTML por editoria, 34 URLs públicas, 36 documentos HTML (incluindo conta e 404), 31 guias e páginas institucionais. O script audit.py verifica unicidade de títulos e descrições, canonical, H1, JSON-LD, existência de arquivos e links internos, cobertura do sitemap e ausência de páginas órfãs. Para regenerar a auditoria e a prévia, instale beautifulsoup4 e execute python audit.py e python make_preview.py. A prévia foi renderizada em Chromium com injeção do HTML, já que o ambiente bloqueia navegação file://. As 35 rotas navegáveis foram verificadas a 390px sem overflow horizontal; busca, calculadora e checklist foram testados. Não equivale a auditoria Lighthouse, Rich Results ou validação de indexação real.

## V3 — expansão editorial em três lotes
75 URLs públicas candidatas no sitemap, 76 rotas navegáveis com a conta, 77 documentos HTML incluindo 404. A V3 é material de pré-publicação. Dez guias prioritários têm mais de 1.200 palavras no corpo dos parágrafos editoriais (sem navegação, fontes, rodapé ou formulários). Outros 56 guias ainda estão abaixo da meta e devem ser aprofundados antes do lançamento integral; nove páginas utilitárias/institucionais não têm meta artificial de palavras. Consulte o plano editorial CSV anexo (três lotes de 25 URLs). Não publique todos os rascunhos como se fossem conteúdos finalizados. O Google não impõe uma quantidade mínima de palavras.

Foi realizado teste de renderização da prévia via Chromium com injeção local de HTML (acesso direto file:// bloqueado no ambiente), incluindo 76 rotas em 390 px, sem rolagem horizontal do documento nem erros JS observados. Busca, calculadora, navegação interna e geração local do roteiro diário de campo testadas. Links internos, canonicals, sitemap, metadados e JSON-LD conferidos localmente. URLs externas selecionadas por pesquisa pública; não houve teste HTTP exaustivo, PageSpeed ou validação de indexação. Formulários da prévia não enviam dados. A V3 não foi publicada nem enviada ao GitHub.

## V5 — identidade editorial independente, preços e atendimento
77 páginas públicas candidatas, 78 rotas na prévia. Nova paleta terracota, ameixa e verde-musgo. Ilustrações principais em WebP de até 74 KB; demais imagens de guias em SVG temático de cerca de 1 KB. Endereço e telefone conforme dados informados; CEP 22250-905 localizado para Praia de Botafogo, 300. E-mail interpretado como contato@relatorioestagio.com.br, a confirmar. Perfis profissionais baseados somente em informações fornecidas pelo responsável; sem depoimentos atribuídos ou credenciais inventadas. Revisar e aprovar os perfis antes de publicar. Preços iniciais: R$ 600 e R$ 700, sujeitos ao escopo. O formulário prepara texto e abre WhatsApp, não registra um atendimento confirmado. Resumo de atendimento local não é protocolo. A conta e o servidor continuam demonstrativos. Para gerar: `pip install -r requirements.txt && python build.py`. A auditoria técnica não verifica indexação, PageSpeed ou operação de e-mail. Removidos blocos editoriais repetitivos da V4; os guias curtos ainda precisam de conteúdo original para alcançar a meta editorial. Nenhuma promessa de aprovação acadêmica. Confirmar razão social, CNPJ, controlador LGPD e política final antes da publicação.
