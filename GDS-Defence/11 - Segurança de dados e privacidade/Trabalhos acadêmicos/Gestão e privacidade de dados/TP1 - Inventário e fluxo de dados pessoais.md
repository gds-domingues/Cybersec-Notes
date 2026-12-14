---
tipo: trabalho-academico
titulo_original: Gestão e Privacidade de Dados —  TP1
arquivo_origem: 99 - Anexos/Gestão_e_Privacidade_de_Dados___TP1.zip
sha256_origem: 9ecb6ddb5474e59282961b7dede2c675e56832fad9f898ef7af7256265661276
estado_documento: material-importado
quantidade_arquivos: 1
areas_relacionadas:
- area/governanca-riscos-e-conformidade
tags:
- area/seguranca-de-dados-e-privacidade
- tipo/trabalho-academico
- origem/anexo
- estudo/trabalho
- tema/privacidade
- tema/ciclo-de-vida-dos-dados
classificacao_revisada: true
cobertura_conteudo: a_revisar
responsavel: gds_area_11
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Cotejar a conversão com main.tex no ZIP e corrigir artefatos LaTeX, tabelas e possíveis omissões.
id_pratica: gds-11-133af9a7ac
titulo_pratica: Inventário e fluxo de dados pessoais
origem_pratica: Proposta de estudo adaptada do material acadêmico. Consulte o enunciado original para os requisitos e critérios oficiais.
competencias_importadas:
- area/seguranca-de-dados-e-privacidade
- area/governanca-riscos-e-conformidade
- area/criptografia-e-confianca-digital
- tema/privacidade
competencias:
- Mapear tratamento
- Definir responsáveis
pre_requisitos:
- Conceito de dado pessoal
- Processos de negócio
entrega_esperada: Inventário acompanhado de um fluxo da coleta ao descarte.
criterios_avaliacao:
- Identifica origem, finalidade, responsável e destino de cada categoria.
- Distingue dados armazenados de transferências entre sistemas.
papel_estudo: trabalho
disciplina: Gestão e privacidade de dados
etapa: TP1
areas_importadas:
- area/seguranca-de-dados-e-privacidade
- area/governanca-riscos-e-conformidade
- area/criptografia-e-confianca-digital
areas_de_origem:
- 22 - Governança, riscos e conformidade
area_principal: 11 - Segurança de dados e privacidade
ordem_etapa: 10
---
# Gestão e privacidade de dados · TP1 - Inventário e fluxo de dados pessoais

[[00 - Início e mapas/Faculdade/Disciplina - Gestão e privacidade de dados|Gestão e privacidade de dados]]  ·  [[11 - Segurança de dados e privacidade/Trabalhos acadêmicos/Gestão e privacidade de dados/Mapas/Mapa mental - TP1 - Inventário e fluxo de dados pessoais|Mapa mental]]

Pacote original: [[99 - Anexos/Gestão_e_Privacidade_de_Dados___TP1.zip]]. Arquivos internos: 1. SHA-256: 9ecb6ddb5474e59282961b7dede2c675e56832fad9f898ef7af7256265661276.

## Mapas relacionados

- Área principal · [[11 - Segurança de dados e privacidade/Mapa - Segurança de dados e privacidade|Segurança de dados e privacidade]]
- Conexões · [[22 - Governança, riscos e conformidade/Mapa - Governança, riscos e conformidade|Governança, riscos e conformidade]]

Os originais extraídos estão sob 99 - Anexos/Extraídos/Gestão_e_Privacidade_de_Dados___TP1. Binários não foram executados.

## Arquivos

- main.tex → 99 - Anexos/Extraídos/Gestão_e_Privacidade_de_Dados___TP1/main.tex (11447 bytes, SHA-256 9d9e8886a5b69ac1b311d0d1ce4ec3755d3ff071a00679fd5524496ce784a6b6)

## main.tex

\titleGM % Título gerado pelo comando personalizado
 % Geração automática do índice

## Ponto de Partida

### Formatos de Tags e Exemplos de Uso no Mercado

Os formatos de tags são estruturas utilizadas para rotular, identificar e organizar informações em ambientes corporativos. A rotulagem adequada é essencial para classificação, rastreamento e proteção de dados.

#### Principais formatos de tags:

    
- **Tags Alfanuéricas:** Compostas por letras e números. Exemplo: CL-INF-001 (Classificação: Informação Confidencial, ID 001).
    
- **Tags Baseadas em Cores:** Utilizam cores para indicar o nível de sensibilidade da informação. Exemplo: VERMELHO para informações sigilosas.
    
- **Tags Hierárquicas (ou em árvore):** Estruturadas por categorias e subcategorias. Exemplo: Finanças/Relatórios/2025.
    
- **Tags Temporais:** Indicam a validade ou data de expiração de um dado. Exemplo: EXPIRA:2025-12-31.
    
- **Tags de Classificação Sensível (usadas em DLP - Data Loss Prevention):** PUBLICO, INTERNO, RESTRITO, CONFIDENCIAL.

#### Exemplos de uso no mercado:

    
- **Microsoft Purview (antigo Azure Information Protection):** Utiliza etiquetas como Confidencial, Público, Regulamentado, integradas ao Microsoft 365.
    
- **Google Workspace:** Permite a criação de etiquetas personalizadas (tags) para e-mails e documentos, como Pessoal, RH, Financeiro.
    
- **Amazon Web Services (AWS):** Utiliza tags para organização de recursos, como Projeto=CloudMigration ou Ambiente=Produção.

### Papéis e Responsabilidades no Processo de Classificação e Tratamento das Informações

Segundo a **ISO/IEC 27001** e a **ISO/IEC 27002**, o processo de classificação e tratamento da informação exige definição clara de papéis e responsabilidades.

#### Papéis envolvidos:

    
- **Proprietário da Informação (Information Owner):**
        

            
- Define o nível de classificação da informação.
            
- Aprova o uso e o compartilhamento dos dados.
            
- Responsável pela integridade e atualização da informação.
        

    
- **Usuário da Informação (Information User):**
        

            
- Acessa e utiliza as informações conforme os níveis de permissão.
            
- Reporta incidentes de segurança ou uso indevido.
        

    
- **Administrador de Sistemas/Segurança da Informação:**
        

            
- Garante os controles técnicos de acesso e proteção dos dados.
            
- Implementa soluções de criptografia, DLP e monitoramento.
        

    
- **Data Protection Officer (DPO) ou Encarregado de Dados (LGPD):**
        

            
- Supervisiona o tratamento adequado de dados pessoais.
            
- Atua como canal entre a organização, os titulares dos dados e a ANPD.
        

### Principais Fases de Tratamento das Informações

De acordo com a **Lei Geral de Proteção de Dados (LGPD)** e normas ISO como a **ISO/IEC 27701**, o tratamento de informações compreende diversas fases. Abaixo estão as principais:

    
- **Coleta:** Recebimento dos dados, podendo ser de forma direta (formulários, cadastros) ou indireta (cookies, sensores).
    
- **Armazenamento:** Guarda segura da informação, respeitando políticas de retenção e criptografia.
    
- **Uso:** Utilização para as finalidades previamente definidas e consentidas.
    
- **Compartilhamento:** Transferência de dados entre departamentos ou para terceiros, devendo obedecer aos princípios da minimização e necessidade.
    
- **Eliminação ou descarte:** Quando os dados deixam de ser necessários ou expira a base legal, devem ser eliminados de forma segura.
    
- **Auditoria e Monitoramento:** Avaliação contínua dos processos para garantir conformidade com normas e leis.

### Diferença entre Mapeamento de Dados e Inventário de Dados

#### Mapeamento de Dados (Data Mapping):

Processo técnico que identifica como os dados fluem dentro da organização. Visa entender a origem, transformação e destino dos dados.

    
- **Objetivo:** Documentar fluxos de dados (data flow), conexões entre sistemas, integrações e pontos de vulnerabilidade.
    
- **Exemplo:** Dado coletado via app → processado em servidor interno → enviado à nuvem → compartilhado com parceiro.

**Ferramentas comuns:** Microsoft Purview, Collibra, OneTrust.

#### Inventário de Dados (Data Inventory):

Catálogo estruturado de todos os ativos de informação da empresa, com suas classificações, localização, base legal, e finalidade.

    
- **Objetivo:** Permitir governança e rastreabilidade sobre os dados armazenados e tratados.
    
- **Exemplo:** Nome do ativo: Base de clientes 2024; Tipo: Dados pessoais; Local: Servidor interno X; Finalidade: Marketing.

**Diferencial entre os dois:**

    
- **Mapeamento:** Foca no “caminho” que o dado percorre.
    
- **Inventário:** Foca em “o que” está sendo armazenado e tratado.

**Ambos são essenciais para:**

    
- Cumprimento da **LGPD** (art. 37 – registro das atividades de tratamento).
    
- Implementação eficaz da **ISO/IEC 27701** e controles do **Anexo A da ISO/IEC 27002**.

## Estudo de Caso 1 – Inventário de Dados

A construção de um inventário de dados é essencial para a governança da informação e conformidade com a **Lei Geral de Proteção de Dados (LGPD)**. A tabela a seguir apresenta 6 informações críticas para esse processo, suas descrições e exemplos práticos.

table[H]
\centering
\arraystretch1.5
tabular|p3cm|p3cm|p3cm|p3cm|p3cm|
\hline
**Informação** & **Descrição** & **Exemplo 1** & **Exemplo 2** & **Observações** 

\hline

**Nome do Ativo** & Nome do conjunto de dados ou sistema que armazena informações & Base de Dados de Clientes & Sistema de Folha de Pagamento & Identificação do ativo facilita rastreabilidade. 

\hline

**Tipo de Dado** & Categoria da informação armazenada (pessoal, sensível, financeiro etc.) & Dados Pessoais & Dados Financeiros e de Saúde & Define o nível de proteção necessário. 

\hline

**Finalidade do Tratamento** & Razão pela qual o dado é coletado, armazenado ou processado & Marketing Direto & Gestão de Benefícios de Funcionários & Fundamenta a base legal do tratamento. 

\hline

**Base Legal** & Fundamento jurídico que autoriza o tratamento (consentimento, contrato etc.) & Consentimento do Titular & Execução de Contrato Trabalhista & Alinhada com o art. 7º da LGPD. 

\hline

**Responsável pelo Dado** & Pessoa ou departamento que administra e garante a conformidade da informação & Departamento de Marketing & Recursos Humanos & Papel alinhado à ISO/IEC 27001 e 27701. 

\hline

**Local de Armazenamento** & Onde o dado é mantido, fisicamente ou em nuvem & Servidor Local (Data Center) & Google Workspace (nuvem) & Essencial para análise de risco e segurança. 

\hline
tabular
Informações utilizadas na construção de um Inventário de Dados
tab:inventario-dados
table

Estudo de Caso 2 – Levantamento e Classificação de Informações 
 Empresa MetaData

A tabela a seguir apresenta informações extraídas do processo de desenvolvimento da MetaData, com respectivos responsáveis e classificações segundo os projetos ProntoMed e PJ-SToC-2025:

table[H]
\centering
\arraystretch1.5
tabular|p3.2cm|p3.6cm|p2.2cm|p2.2cm|p2.8cm|p2.8cm|
\hline
**Informação** & **Descrição** & **Gestor** & **Custodiante** & **Classificação ProntoMed** & **Classificação PJ-SToC-2025** 

\hline

Relatório de Requisitos & Documento contendo requisitos funcionais e não funcionais definidos com o cliente & Gerente de Projetos & Setor de TI & **Confidencial** & **Sensível** 

\hline

Código Fonte & Scripts e módulos do software armazenados em biblioteca de software da TI & Coordenador de Desenvolvimento & Setor de Desenvolvimento & **Confidencial** & **Sensível** 

\hline

Documentos de Homologação & Registro formal da aprovação das funcionalidades desenvolvidas pelo cliente & Gerente de Projetos & Setor de TI & **Sensível** & **Restrito** 

\hline

Relatório de Implementação & Relatório eletrônico de implantação de funcionalidades enviado ao cliente & Coordenador Técnico & Setor de TI & **Sensível** & **Restrito** 

\hline

Emails de Comunicação & Comunicação com cliente sobre entregas, aprovações e atualizações & Gerente de Projetos & Setor de TI & **Restrito** & **Restrito** 

\hline

Planejamento do Projeto & Documento com cronograma, recursos e marcos de entrega dos projetos & Gerente de Projetos & Setor de Desenvolvimento & **Confidencial** & **Sensível** 

\hline

tabular
Levantamento e Classificação de Informações da Empresa MetaData
tab:classificacao-metadata
table
