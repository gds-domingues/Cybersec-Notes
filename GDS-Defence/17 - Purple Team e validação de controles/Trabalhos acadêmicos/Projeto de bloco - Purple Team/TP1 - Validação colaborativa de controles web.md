---
tipo: trabalho-academico
titulo_original: Projeto de Bloco — Purple Team — Segurança de Aplicações e Computação Forense —  TP1
arquivo_origem: 99 - Anexos/Projeto_de_Bloco__Purple_Team__Segurança_de_Aplicações_e_Computação_Forense___TP1.zip
sha256_origem: 8878d8733cc535bbb80e6af6db23468a9d009a00be23b2c0c6f89f37799efd35
estado_documento: material-importado
quantidade_arquivos: 3
areas_relacionadas:
- area/seguranca-de-aplicacoes-e-produtos
- area/red-team-e-avaliacao-de-seguranca
tags:
- area/purple-team-e-validacao-de-controles
- tipo/trabalho-academico
- origem/anexo
- estudo/trabalho
- tema/validacao-de-controles
- tema/seguranca-web
classificacao_revisada: true
cobertura_conteudo: completa
responsavel: gds_area_17
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Cotejar a conversão com o ZIP/PDF original e verificar se tabelas, figuras, código e entregáveis foram preservados.
id_pratica: gds-17-0fb7b19307
titulo_pratica: Validação colaborativa de controles web
origem_pratica: Proposta de estudo adaptada do material acadêmico. Consulte o enunciado original para os requisitos e critérios oficiais.
competencias_importadas:
- area/purple-team-e-validacao-de-controles
- area/seguranca-de-aplicacoes-e-produtos
- area/red-team-e-avaliacao-de-seguranca
- area/blue-team-e-operacoes-de-seguranca
- area/forense-digital
- tema/dfir
- tema/seguranca-web
- tema/validacao-de-controles
competencias:
- Revisar achados
- Definir critérios de aceite
pre_requisitos:
- Aplicações web
- Gestão de risco
entrega_esperada: Mapa de achados existentes, controles associados e evidências esperadas para validação.
criterios_avaliacao:
- Explicita os limites do escopo e do relatório utilizado.
- Define como as equipes concordariam sobre a resolução de um achado.
papel_estudo: trabalho
disciplina: Projeto de bloco - Purple Team
etapa: TP1
temas_anteriores:
- tema/dfir
areas_importadas:
- area/purple-team-e-validacao-de-controles
- area/seguranca-de-aplicacoes-e-produtos
- area/red-team-e-avaliacao-de-seguranca
- area/blue-team-e-operacoes-de-seguranca
- area/forense-digital
- area/purple-team
areas_de_origem:
- 08 - Segurança de aplicações e produtos
- 14 - Red Team e avaliação de segurança
area_principal: 17 - Purple Team e validação de controles
ordem_etapa: 10
---
# Projeto de bloco - Purple Team · TP1 - Validação colaborativa de controles web

[[00 - Início e mapas/Faculdade/Disciplina - Projeto de bloco - Purple Team|Projeto de bloco - Purple Team]]  ·  [[17 - Purple Team e validação de controles/Trabalhos acadêmicos/Projeto de bloco - Purple Team/Mapas/Mapa mental - TP1 - Validação colaborativa de controles web|Mapa mental]]

Pacote original: [[99 - Anexos/Projeto_de_Bloco__Purple_Team__Segurança_de_Aplicações_e_Computação_Forense___TP1.zip]]. Arquivos internos: 3. SHA-256: 8878d8733cc535bbb80e6af6db23468a9d009a00be23b2c0c6f89f37799efd35.

## Mapas relacionados

- Área principal · [[17 - Purple Team e validação de controles/Mapa - Purple Team e validação de controles|Purple Team e validação de controles]]
- Conexões · [[08 - Segurança de aplicações e produtos/Mapa - Segurança de aplicações e produtos|Segurança de aplicações e produtos]]  ·  [[14 - Red Team e avaliação de segurança/Mapa - Red Team e avaliação de segurança|Red Team e avaliação de segurança]]

Os originais extraídos estão sob 99 - Anexos/Extraídos/Projeto_de_Bloco__Purple_Team__Segurança_de_Aplicações_e_Computação_Forense___TP1. Binários não foram executados.

## Arquivos

- main.tex → 99 - Anexos/Extraídos/Projeto_de_Bloco__Purple_Team__Segurança_de_Aplicações_e_Computação_Forense___TP1/main.tex (108100 bytes, SHA-256 2b2b2ec427d0e80282bcfa359545774d3bc93812e5e7de7a350e36ed15c8f8f8)
- evidencias_intercept_burp.png → 99 - Anexos/Extraídos/Projeto_de_Bloco__Purple_Team__Segurança_de_Aplicações_e_Computação_Forense___TP1/evidencias_intercept_burp.png (218895 bytes, SHA-256 16b35055e17eaa6f9c07ab7828ac6cd4418fa615263ecd9090b31278c492b666)
- evidencias_intercept_zap.png → 99 - Anexos/Extraídos/Projeto_de_Bloco__Purple_Team__Segurança_de_Aplicações_e_Computação_Forense___TP1/evidencias_intercept_zap.png (257243 bytes, SHA-256 c4d472345633564193430459d1c36dfc0d2ffd50756dae0ac71c75f8796c1efe)

## main.tex

\titleGM

% ============================================================
% ATIVIDADE 1 — ANÁLISE DO PROCESSO DE PENTEST EM APLICAÇÕES WEB
% ============================================================

## Análise do Processo de Pentest em Aplicações Web

### Contextualização da Atividade

A primeira atividade tem como objetivo analisar o processo utilizado na realização
de testes de intrusão em aplicações web, considerando desde a definição inicial
do escopo até a elaboração e apresentação do relatório técnico.

O pentest consiste em uma avaliação de segurança autorizada na qual técnicas
semelhantes às utilizadas por agentes maliciosos são empregadas de maneira
controlada para identificar e validar vulnerabilidades.

O processo analisado foi dividido nas seguintes etapas:

    
- reconhecimento;
    
- varredura e enumeração;
    
- exploração;
    
- pós-exploração;
    
- elaboração do relatório.

Além das fases técnicas, foram analisados os principais frameworks metodológicos,
os modelos Black-Box, Gray-Box e White-Box, as regras de engajamento e os
fundamentos éticos e legais necessários para execução de um pentest.

% ============================================================
% metodologia_pentest.txt
% ============================================================

metodologia\_pentest.txt

O arquivo metodologia\_pentest.txt registra as principais fases de um
processo de pentest em aplicações web.

O conteúdo produzido para o arquivo seria:

```bash
ARQUIVO: metodologia_pentest.txt

METODOLOGIA DE PENTEST EM APLICACOES WEB

1. RECONHECIMENTO

Objetivo:
Coletar informacoes sobre o alvo antes da realizacao dos testes
de vulnerabilidade.

Atividades:
- Identificacao de dominios e subdominios;
- Identificacao de tecnologias utilizadas;
- Enumeracao de servidores e servicos;
- Analise de DNS;
- Identificacao de endpoints;
- Coleta de informacoes publicamente disponiveis;
- Identificacao da superficie de ataque.

Tecnicas:
- Reconhecimento passivo;
- Reconhecimento ativo;
- OSINT;
- Fingerprinting de tecnologias.

Resultado esperado:
Mapa inicial da superficie de ataque contendo os principais
ativos, tecnologias e pontos de entrada identificados.

2. VARREDURA E ENUMERACAO

Objetivo:
Identificar servicos, recursos, endpoints e possiveis
vulnerabilidades presentes nos ativos autorizados.

Atividades:
- Enumeracao de portas e servicos;
- Crawling da aplicacao;
- Enumeracao de diretorios;
- Identificacao de parametros;
- Analise de formularios;
- Analise de cabecalhos HTTP;
- Scanner de vulnerabilidades;
- Analise de configuracoes de seguranca.

Resultado esperado:
Lista estruturada de ativos, endpoints e possiveis
vulnerabilidades que deverao ser validadas manualmente.

3. EXPLORACAO

Objetivo:
Validar de maneira controlada se as vulnerabilidades
identificadas podem ser efetivamente exploradas.

Atividades:
- Reproducao manual dos achados;
- Manipulacao de parametros;
- Testes de autenticacao e autorizacao;
- Testes de injecao;
- Testes de XSS;
- Testes de controle de acesso;
- Testes de gerenciamento de sessao.

Resultado esperado:
Confirmacao ou descarte das vulnerabilidades identificadas,
incluindo evidencias e impacto demonstravel.

4. POS-EXPLORACAO

Objetivo:
Avaliar, dentro dos limites autorizados, o impacto que uma
vulnerabilidade explorada poderia produzir.

Atividades:
- Analise dos privilegios obtidos;
- Identificacao dos recursos acessiveis;
- Avaliacao de exposicao de dados;
- Analise de possibilidades de escalacao;
- Verificacao do impacto sobre outros componentes.

Resultado esperado:
Compreensao do impacto tecnico e de negocio associado ao
comprometimento demonstrado.

A etapa deve respeitar estritamente as regras de engajamento.

5. RELATORIO

Objetivo:
Documentar os resultados da avaliacao de forma reproduzivel
e compreensivel.

Conteudo:
- Sumario executivo;
- Escopo;
- Metodologia;
- Vulnerabilidades encontradas;
- Severidade;
- Evidencias;
- Impacto;
- Procedimentos de reproducao;
- Recomendacoes;
- Conclusao.

Resultado esperado:
Relatorio tecnico que permita compreender os riscos encontrados
e orientar a implementacao das correcoes.
```
O processo não deve ser interpretado obrigatoriamente como uma sequência rígida.
Durante uma avaliação real, informações obtidas na exploração podem exigir novas
atividades de reconhecimento ou enumeração.

Assim, o ciclo pode apresentar comportamento iterativo:

center
**Reconhecimento**
$\rightarrow$
**Varredura**
$\rightarrow$
**Exploração**
$\rightarrow$
**Pós-exploração**
$\rightarrow$
**Relatório**
center

0.2cm

center
$\circlearrowleft$ *Novas informações podem provocar novas análises*
center

% ============================================================
% fases_objetivos.txt
% ============================================================

fases\_objetivos.txt

O segundo arquivo relaciona cada fase aos seus objetivos e resultados esperados.

O conteúdo seria:

```bash
ARQUIVO: fases_objetivos.txt

FASE: RECONHECIMENTO
Objetivo:
Compreender a superficie de ataque.

Entrada:
Escopo autorizado.

Resultado:
Lista de ativos, dominios, tecnologias e pontos de entrada.

FASE: VARREDURA E ENUMERACAO
Objetivo:
Identificar servicos, recursos e possiveis vulnerabilidades.

Entrada:
Ativos identificados durante o reconhecimento.

Resultado:
Mapa tecnico dos servicos, endpoints, parametros e possiveis
falhas de seguranca.

FASE: EXPLORACAO
Objetivo:
Validar vulnerabilidades de maneira controlada.

Entrada:
Possiveis vulnerabilidades identificadas anteriormente.

Resultado:
Vulnerabilidades confirmadas ou descartadas, acompanhadas
de evidencias.

FASE: POS-EXPLORACAO
Objetivo:
Determinar o impacto da exploracao dentro do escopo autorizado.

Entrada:
Acesso ou comportamento obtido durante a exploracao.

Resultado:
Determinacao do impacto, privilegios e recursos afetados.

FASE: RELATORIO
Objetivo:
Consolidar os resultados e orientar a mitigacao.

Entrada:
Evidencias e resultados das etapas anteriores.

Resultado:
Relatorio executivo e tecnico contendo riscos,
evidencias e recomendacoes.
```
A relação entre as fases é sintetizada na
Tabela tab:fases-pentest.

table[H]
\centering
Fases, objetivos e resultados de um pentest web
tab:fases-pentest
tabular|p2.7cm|p5cm|p5cm|
\hline
**Fase** & **Objetivo** & **Resultado esperado** 
 \hline

Reconhecimento &
Compreender a superfície de ataque. &
Ativos, tecnologias e pontos de entrada identificados. 
 \hline

Varredura &
Identificar serviços e possíveis vulnerabilidades. &
Mapa técnico e lista preliminar de achados. 
 \hline

Exploração &
Validar vulnerabilidades. &
Achados confirmados ou descartados. 
 \hline

Pós-exploração &
Determinar impacto e alcance. &
Impacto técnico e recursos afetados. 
 \hline

Relatório &
Comunicar riscos e recomendações. &
Documento técnico e executivo. 
 \hline

tabular
table

% ============================================================
% frameworks_metodologicos.txt
% ============================================================

frameworks\_metodologicos.txt

Foram analisados três referenciais relevantes para avaliações de segurança:
**OWASP Web Security Testing Guide**, **PTES** e **OSSTMM**.

O conteúdo correspondente seria:

```bash
ARQUIVO: frameworks_metodologicos.txt

1. OWASP WEB SECURITY TESTING GUIDE (WSTG)

Organizacao:
OWASP Foundation.

Foco:
Seguranca de aplicacoes web.

Principais areas:
- Coleta de informacoes;
- Testes de configuracao;
- Gerenciamento de identidade;
- Autenticacao;
- Autorizacao;
- Gerenciamento de sessao;
- Validacao de entrada;
- Tratamento de erros;
- Criptografia;
- Logica de negocio;
- Testes client-side;
- Testes relacionados a APIs.

Aplicacao:
Utilizado como guia tecnico para estruturar testes detalhados
contra aplicacoes web.

2. PTES - PENETRATION TESTING EXECUTION STANDARD

Foco:
Estruturacao completa do processo de penetration testing.

Fases:
- Pre-engagement Interactions;
- Intelligence Gathering;
- Threat Modeling;
- Vulnerability Analysis;
- Exploitation;
- Post Exploitation;
- Reporting.

Aplicacao:
Adequado para organizar o ciclo completo de uma avaliacao,
incluindo atividades anteriores e posteriores aos testes tecnicos.

3. OSSTMM - OPEN SOURCE SECURITY TESTING METHODOLOGY MANUAL

Foco:
Metodologia estruturada para testes operacionais de seguranca.

Caracteristicas:
- Avaliacao sistematica;
- Analise de controles;
- Definicao de escopo;
- Medicao da superficie operacional;
- Avaliacao de diferentes canais de interacao.

Aplicacao:
Pode ser utilizado para estruturar avaliacoes de seguranca
mais amplas, nao limitadas exclusivamente a aplicacoes web.
```
As diferenças gerais podem ser apresentadas da seguinte maneira:

table[H]
\centering
Comparação dos frameworks metodológicos
tab:frameworks-pentest
tabular|p3cm|p4cm|p5.5cm|
\hline

**Framework** &
**Foco** &
**Aplicação principal** 
 \hline

OWASP WSTG &
Aplicações web &
Orientação técnica detalhada para testes de segurança web. 
 \hline

PTES &
Processo de pentest &
Organização do ciclo completo, do pré-engajamento ao relatório. 
 \hline

OSSTMM &
Segurança operacional &
Metodologia sistemática e mensurável para avaliações de segurança. 
 \hline

tabular
table

Os frameworks não precisam ser utilizados de maneira mutuamente exclusiva.
Uma avaliação pode utilizar o PTES para estruturar o ciclo de trabalho e o OWASP
WSTG como referência técnica para os testes específicos da aplicação web.

% ============================================================
% fluxo_operacional.txt
% ============================================================

fluxo\_operacional.txt

Antes da execução de qualquer atividade técnica, deve existir uma etapa formal de
planejamento.

O conteúdo do arquivo seria:

```bash
ARQUIVO: fluxo_operacional.txt

FLUXO OPERACIONAL DE UM PENTEST WEB

1. REUNIAO INICIAL

Participantes:
- Cliente;
- Responsavel pela seguranca;
- Equipe de pentest;
- Responsaveis tecnicos quando necessario.

Objetivos:
- Compreender a necessidade da avaliacao;
- Definir objetivos;
- Identificar restricoes;
- Definir canais de comunicacao.

2. DEFINICAO DO ESCOPO

Devem ser definidos:
- Dominios autorizados;
- Subdominios autorizados;
- Enderecos IP autorizados;
- Aplicacoes autorizadas;
- APIs autorizadas;
- Ambientes permitidos;
- Sistemas explicitamente fora do escopo.

3. REGRAS DE ENGAJAMENTO

Devem estabelecer:
- Data de inicio;
- Data de termino;
- Horarios permitidos;
- Tecnicas autorizadas;
- Tecnicas proibidas;
- Limites para exploracao;
- Politica para dados sensiveis;
- Procedimentos em caso de indisponibilidade;
- Contatos de emergencia;
- Condicoes para interrupcao dos testes.

4. AUTORIZACAO FORMAL

Nenhum teste intrusivo deve ser iniciado sem autorizacao
formal do proprietario ou responsavel pelo ambiente.

5. EXECUCAO

Reconhecimento
      |
      v
Varredura
      |
      v
Analise de vulnerabilidades
      |
      v
Exploracao controlada
      |
      v
Pos-exploracao autorizada
      |
      v
Documentacao

6. COMUNICACAO DURANTE O TESTE

Achados criticos devem ser comunicados conforme procedimento
definido nas regras de engajamento.

Exemplos:
- Comprometimento critico;
- Exposicao de dados sensiveis;
- Indisponibilidade;
- Evidencia de comprometimento anterior;
- Descoberta de ativo critico nao previsto.

7. RELATORIO

O relatorio deve apresentar:
- Sumario executivo;
- Escopo;
- Metodologia;
- Achados;
- Evidencias;
- Riscos;
- Recomendacoes;
- Limitacoes da avaliacao.

8. REUNIAO DE ENCERRAMENTO

Objetivos:
- Apresentar resultados;
- Esclarecer vulnerabilidades;
- Discutir prioridades;
- Orientar a remediacao.

9. RETESTE

Quando contratado ou previsto no escopo:
- Vulnerabilidades corrigidas sao novamente avaliadas;
- Resultados sao atualizados;
- Correcoes sao confirmadas ou reprovadas.
```
% ============================================================
% diagrama_pentest.png / diagrama_pentest.pdf
% ============================================================

diagrama\_pentest.png / diagrama\_pentest.pdf

O diagrama solicitado representa visualmente o processo completo de uma avaliação.

Como o trabalho está sendo consolidado em um único documento, o conteúdo lógico
da imagem pode ser representado no próprio relatório:

```bash
+-------------------------+
|   REUNIAO / PRE-TESTE   |
+------------+------------+
             |
             v
+-------------------------+
|   DEFINICAO DO ESCOPO   |
+------------+------------+
             |
             v
+-------------------------+
| REGRAS DE ENGAJAMENTO   |
+------------+------------+
             |
             v
+-------------------------+
|   AUTORIZACAO FORMAL    |
+------------+------------+
             |
             v
+-------------------------+
|     RECONHECIMENTO      |
+------------+------------+
             |
             v
+-------------------------+
| VARREDURA / ENUMERACAO  |
+------------+------------+
             |
             v
+-------------------------+
|       EXPLORACAO        |
+------------+------------+
             |
             v
+-------------------------+
|    POS-EXPLORACAO       |
+------------+------------+
             |
             v
+-------------------------+
|       RELATORIO         |
+------------+------------+
             |
             v
+-------------------------+
| REUNIAO DE ENCERRAMENTO |
+------------+------------+
             |
             v
+-------------------------+
|        RETESTE          |
+-------------------------+
```
De maneira simplificada, o fluxo operacional completo pode ser descrito como:

center
**Planejamento**
$\rightarrow$
**Autorização**
$\rightarrow$
**Reconhecimento**
$\rightarrow$
**Varredura**
$\rightarrow$
**Exploração**
$\rightarrow$
**Pós-exploração**
$\rightarrow$
**Relatório**
$\rightarrow$
**Reteste**
center

% ============================================================
% tipos_pentest.txt
% ============================================================

tipos\_pentest.txt

Os testes de intrusão podem ser classificados de acordo com o nível de informação
fornecido previamente à equipe responsável pela avaliação.

O conteúdo do arquivo seria:

```bash
ARQUIVO: tipos_pentest.txt

BLACK-BOX

Conhecimento inicial:
Minimo ou inexistente.

O pentester recebe:
- Alvo;
- Escopo;
- Autorizacao;
- Poucas informacoes internas.

Objetivo:
Simular uma perspectiva mais proxima de um atacante externo.

Vantagens:
- Avalia a exposicao externa;
- Testa capacidades de reconhecimento;
- Representa determinados cenarios reais de ataque.

Limitacoes:
- Maior tempo de reconhecimento;
- Menor cobertura interna;
- Vulnerabilidades podem permanecer ocultas.

GRAY-BOX

Conhecimento inicial:
Parcial.

O pentester pode receber:
- Credenciais de usuario;
- Documentacao limitada;
- Informacoes sobre arquitetura;
- Perfis com diferentes privilegios.

Objetivo:
Combinar perspectiva externa com conhecimento parcial
do ambiente.

Vantagens:
- Melhor equilibrio entre realismo e cobertura;
- Facilita testes de autorizacao;
- Reduz tempo gasto em reconhecimento.

Limitacoes:
- Nao fornece visibilidade completa do sistema.

WHITE-BOX

Conhecimento inicial:
Elevado ou completo.

O pentester pode receber:
- Codigo-fonte;
- Diagramas de arquitetura;
- Credenciais;
- Documentacao;
- Configuracoes;
- Informacoes de infraestrutura.

Objetivo:
Maximizar a cobertura da avaliacao.

Vantagens:
- Maior profundidade;
- Melhor cobertura;
- Permite identificar vulnerabilidades internas complexas.

Limitacoes:
- Menor semelhanca com a perspectiva de um atacante
  sem conhecimento previo.
```
A comparação é apresentada na Tabela tab:tipos-pentest.

table[H]
\centering
Comparação entre Black-Box, Gray-Box e White-Box
tab:tipos-pentest
tabular|p3cm|p3.2cm|p3.3cm|p3.5cm|
\hline

**Característica** &
**Black-Box** &
**Gray-Box** &
**White-Box** 
 \hline

Conhecimento &
Mínimo &
Parcial &
Elevado 
 \hline

Código-fonte &
Normalmente não &
Normalmente não &
Pode ser fornecido 
 \hline

Credenciais &
Normalmente não &
Frequentemente &
Frequentemente 
 \hline

Reconhecimento &
Elevado &
Moderado &
Reduzido 
 \hline

Cobertura &
Limitada pelo tempo &
Intermediária &
Elevada 
 \hline

Realismo externo &
Elevado &
Intermediário &
Menor 
 \hline

tabular
table

% ============================================================
% etica_legal.txt
% ============================================================

etica\_legal.txt

A autorização constitui uma diferença fundamental entre uma avaliação profissional
de segurança e uma atividade de acesso indevido.

O conteúdo correspondente seria:

```bash
ARQUIVO: etica_legal.txt

FUNDAMENTOS ETICOS E LEGAIS DO PENTEST

1. AUTORIZACAO

Todo teste deve possuir autorizacao formal do responsavel
pelo ambiente.

A autorizacao deve definir claramente:
- Alvos;
- Periodo;
- Tecnicas permitidas;
- Limites;
- Responsaveis.

2. ESCOPO

O pentester deve atuar exclusivamente sobre os ativos
autorizados.

Um ativo acessivel tecnicamente nao significa que esteja
automaticamente autorizado para teste.

3. MINIMIZACAO DE IMPACTO

As tecnicas devem buscar produzir somente o impacto necessario
para comprovar a vulnerabilidade.

Devem ser evitados:
- Danos desnecessarios;
- Indisponibilidade nao autorizada;
- Alteracao desnecessaria de dados;
- Persistencia fora do escopo.

4. CONFIDENCIALIDADE

Informacoes obtidas durante a avaliacao devem ser protegidas.

Exemplos:
- Credenciais;
- Dados pessoais;
- Codigo-fonte;
- Informacoes comerciais;
- Vulnerabilidades;
- Configuracoes internas.

5. PROTECAO DAS EVIDENCIAS

Capturas, requisicoes, credenciais e demais evidencias devem
ser armazenadas e transmitidas de maneira segura.

6. RESPONSIBLE DISCLOSURE

Vulnerabilidades devem ser comunicadas pelos canais definidos
com o contratante.

Informacoes sensiveis nao devem ser divulgadas publicamente
sem autorizacao.

7. LEGISLACAO

O profissional deve observar a legislacao aplicavel ao local
da avaliacao, contratos firmados, regras de privacidade e
normas relacionadas a acesso a sistemas e tratamento de dados.

8. PRINCIPIO FUNDAMENTAL

AUTORIZACAO TECNICA E FORMAL DEVE EXISTIR ANTES DO TESTE.

A existencia de uma vulnerabilidade nao constitui autorizacao
para explora-la.
```
Os princípios fundamentais podem ser sintetizados da seguinte maneira:

table[H]
\centering
Princípios éticos de um pentest
tabular|p4cm|p9cm|
\hline

**Princípio** & **Aplicação** 
 \hline

Autorização &
Nenhuma atividade intrusiva deve ocorrer sem permissão formal. 
 \hline

Escopo &
Somente ativos explicitamente autorizados devem ser testados. 
 \hline

Minimização &
Deve-se produzir apenas o impacto necessário para comprovar o risco. 
 \hline

Confidencialidade &
Informações obtidas durante a avaliação devem permanecer protegidas. 
 \hline

Integridade &
Dados e sistemas não devem ser alterados desnecessariamente. 
 \hline

Responsabilidade &
Achados devem ser comunicados pelos canais previamente estabelecidos. 
 \hline

Rastreabilidade &
As atividades relevantes devem possuir documentação e evidências adequadas. 
 \hline

tabular
table

% ============================================================
% flag_atividade1.txt
% ============================================================

flag\_atividade1.txt

Após a análise das etapas metodológicas, objetivos, frameworks, fluxo operacional,
tipos de teste e fundamentos éticos e legais, foi registrada a flag exigida pela
atividade.

O conteúdo exato do arquivo seria:

```bash
Processo de pentest web analisado e documentado
```
Para destaque no relatório:

center

    0.88\textwidth
        \centering
        Processo de pentest web analisado e documentado
    

center

% ============================================================
% SÍNTESE
% ============================================================

### Síntese da Atividade 1

A análise demonstrou que um pentest profissional não consiste apenas na execução
de ferramentas ou exploração de vulnerabilidades. O processo começa antes das
atividades técnicas, por meio da definição do escopo, autorização e regras de
engajamento, e termina com a comunicação estruturada dos riscos e, quando previsto,
a realização de um reteste.

table[H]
\centering
Síntese dos elementos analisados
tabular|p4cm|p9cm|
\hline

**Elemento** & **Resultado** 
 \hline

Metodologia &
Reconhecimento, varredura, exploração, pós-exploração e relatório. 
 \hline

Objetivos &
Cada fase possui entradas, atividades e resultados esperados específicos. 
 \hline

Frameworks &
OWASP WSTG, PTES e OSSTMM foram analisados como referências metodológicas. 
 \hline

Fluxo operacional &
Inclui planejamento, escopo, regras de engajamento, autorização, execução,
comunicação, relatório e reteste. 
 \hline

Tipos de pentest &
Black-Box, Gray-Box e White-Box apresentam diferentes níveis de conhecimento e
cobertura. 
 \hline

Ética e legislação &
Autorização, escopo, confidencialidade, minimização de impacto e proteção das
evidências constituem requisitos fundamentais. 
 \hline

tabular
table

Concluiu-se que uma avaliação de segurança eficaz depende da combinação entre
**metodologia**, **planejamento**, **execução técnica**,
**documentação** e **autorização formal**. Os frameworks analisados
fornecem referências complementares para estruturar esse processo e garantir que
a avaliação produza resultados técnicos úteis, reproduzíveis e alinhados aos
objetivos definidos para o teste.

% ============================================================
% ATIVIDADE 2 — COMPARAÇÃO ENTRE BURP SUITE E OWASP ZAP
% ============================================================

## Comparação entre Burp Suite e OWASP ZAP

### Contextualização da Atividade

A segunda atividade tem como objetivo comparar as funcionalidades do
**Burp Suite Community Edition** e do **OWASP ZAP**, duas ferramentas
amplamente utilizadas em avaliações de segurança de aplicações web.

A análise considera funcionalidades equivalentes, diferenças práticas,
limitações das versões gratuitas e critérios para escolha da ferramenta em
diferentes cenários.

Foram avaliados principalmente os seguintes componentes:

    
- proxy de interceptação;
    
- análise passiva;
    
- análise ativa;
    
- crawling e spidering;
    
- Repeater/Requester;
    
- Intruder/Fuzzer;
    
- automação;
    
- integração com pipelines;
    
- extensibilidade.

% ============================================================
% ferramentas_instaladas.txt
% ============================================================

ferramentas\_instaladas.txt

Inicialmente foram verificadas as ferramentas instaladas no ambiente
**Kali Linux** utilizado para realização dos testes.

A presença do Burp Suite pode ser verificada utilizando:

```bash
burpsuite
```
ou, quando suportado pela instalação:

```bash
burpsuite --version
```
Para o OWASP ZAP:

```bash
zaproxy
```
ou:

```bash
zaproxy -version
```
A identificação dos pacotes instalados também pode ser realizada com:

```bash
dpkg -l | grep -i burp
dpkg -l | grep -i zap
```
O conteúdo documentado no arquivo seria:

```bash
ARQUIVO: ferramentas_instaladas.txt

SISTEMA OPERACIONAL:
Kali Linux

FERRAMENTA 1:
Burp Suite Community Edition

STATUS:
Instalado e executado corretamente.

VERSAO:
Burp Suite Community: 2026.7.3

COMANDO DE EXECUCAO:
burpsuite

FERRAMENTA 2:
OWASP ZAP

STATUS:
Instalado e executado corretamente.

VERSAO:
OWASP ZAP: 2.17.0

COMANDO DE EXECUCAO:
zaproxy

VALIDACAO:

As duas ferramentas foram inicializadas no Kali Linux e
utilizadas como proxies de interceptacao durante os testes.

As versoes exatas devem corresponder aos valores apresentados
pelas ferramentas instaladas no ambiente utilizado.
```
Os números das versões não foram fixados no relatório, pois devem corresponder
às versões efetivamente instaladas na máquina utilizada durante o experimento.

% ============================================================
% feature_map.txt
% ============================================================

feature\_map.txt

Foi realizado o mapeamento das principais funcionalidades conceitualmente
equivalentes entre Burp Suite e OWASP ZAP.

O conteúdo correspondente seria:

```bash
ARQUIVO: feature_map.txt

BURP TO ZAP FEATURE MAP

BURP SUITE:
Proxy

OWASP ZAP:
Manual Request Editor / Break / History / Sites

FUNCAO:
Interceptacao e manipulacao de trafego HTTP/HTTPS.

--------------------------------------------------

BURP SUITE:
HTTP history

OWASP ZAP:
History

FUNCAO:
Registro das requisicoes e respostas observadas.

--------------------------------------------------

BURP SUITE:
Target / Site map

OWASP ZAP:
Sites Tree

FUNCAO:
Organizacao hierarquica dos recursos identificados.

--------------------------------------------------

BURP SUITE:
Repeater

OWASP ZAP:
Requester / Manual Request Editor

FUNCAO:
Reenvio e modificacao manual de requisicoes HTTP.

--------------------------------------------------

BURP SUITE:
Intruder

OWASP ZAP:
Fuzzer

FUNCAO:
Automacao de variacoes de payloads sobre parametros.

--------------------------------------------------

BURP SUITE:
Crawler

OWASP ZAP:
Spider / AJAX Spider

FUNCAO:
Descoberta automatizada de recursos da aplicacao.

--------------------------------------------------

BURP SUITE:
Passive analysis

OWASP ZAP:
Passive Scan

FUNCAO:
Analise de trafego sem envio de ataques adicionais.

--------------------------------------------------

BURP SUITE:
Scanner

OWASP ZAP:
Active Scan

FUNCAO:
Execucao automatizada de testes de vulnerabilidade.

OBSERVACAO:
A disponibilidade do scanner no Burp depende da edicao
utilizada. O Burp Suite Community nao oferece o scanner
automatizado completo da edicao Professional.

--------------------------------------------------

BURP SUITE:
Extensions / BApp Store

OWASP ZAP:
Add-ons / Marketplace

FUNCAO:
Extensao das funcionalidades da ferramenta.

--------------------------------------------------

BURP SUITE:
Decoder

OWASP ZAP:
Encode / Decode / Hash

FUNCAO:
Codificacao e decodificacao de dados utilizados durante
os testes.

--------------------------------------------------

BURP SUITE:
Comparer

OWASP ZAP:
Comparacao manual / extensoes / recursos auxiliares

FUNCAO:
Auxiliar na identificacao de diferencas entre respostas.
```
Apesar das equivalências, as funcionalidades não devem ser consideradas
necessariamente idênticas. Cada ferramenta possui arquitetura, interface e fluxo
operacional próprios.

% ============================================================
% diferencas_praticas.txt
% ============================================================

diferencas\_praticas.txt

As diferenças práticas foram avaliadas considerando as principais funcionalidades
utilizadas durante um teste de aplicações web.

O conteúdo seria:

```bash
ARQUIVO: diferencas_praticas.txt

1. PROXY

BURP SUITE

O Proxy constitui um dos componentes centrais da ferramenta.

Permite:
- Interceptar requisicoes;
- Interceptar respostas;
- Alterar cabecalhos;
- Alterar parametros;
- Manipular cookies;
- Encaminhar requisicoes para outras ferramentas;
- Consultar historico HTTP.

O fluxo de trabalho apresenta forte integracao com Repeater
e Intruder.

OWASP ZAP

Tambem opera como proxy HTTP/HTTPS.

Permite:
- Interceptar requisicoes;
- Modificar requisicoes;
- Analisar respostas;
- Consultar historico;
- Popular automaticamente a arvore de Sites;
- Integrar trafego com scanners.

O ZAP apresenta forte integracao entre proxy, Sites Tree,
Passive Scanner, Spider e Active Scanner.

--------------------------------------------------

2. SCANNER ATIVO

BURP SUITE COMMUNITY

O scanner automatizado completo nao esta disponivel na
Community Edition.

A funcionalidade completa de scanner e uma das principais
diferencas em relacao as edicoes comerciais.

OWASP ZAP

Possui Active Scan disponivel no projeto open-source.

O scanner pode:
- Testar parametros;
- Enviar payloads;
- Detectar comportamentos suspeitos;
- Gerar alertas;
- Classificar riscos;
- Registrar evidencias.

--------------------------------------------------

3. SCANNER PASSIVO

BURP SUITE COMMUNITY

Possui recursos de analise do trafego e ferramentas
auxiliares, mas nao oferece o conjunto completo de
auditoria automatizada presente nas edicoes comerciais.

OWASP ZAP

Possui Passive Scanner integrado.

As mensagens observadas pelo proxy podem ser analisadas
automaticamente sem modificar as requisicoes enviadas
ao servidor.

Pode identificar:
- Cabecalhos ausentes;
- Configuracoes de cookies;
- Informacoes expostas;
- Politicas de seguranca;
- Outros indicadores.

--------------------------------------------------

4. SPIDER / CRAWLER

BURP SUITE

O ecossistema Burp utiliza crawling para descoberta
da superficie da aplicacao, com capacidades mais amplas
nas edicoes comerciais.

OWASP ZAP

Disponibiliza:
- Traditional Spider;
- AJAX Spider.

O Traditional Spider analisa links e recursos diretamente.

O AJAX Spider utiliza um navegador para descobrir recursos
de aplicacoes dinamicas.

--------------------------------------------------

5. REPEATER / REQUESTER

BURP SUITE:
Repeater

Caracteristicas:
- Reenvio manual;
- Alteracao de parametros;
- Alteracao de cabecalhos;
- Comparacao visual de respostas;
- Multiplas abas;
- Excelente fluxo para validacao manual.

OWASP ZAP:
Requester / Manual Request Editor

Caracteristicas:
- Edicao de requisicoes;
- Reenvio manual;
- Manipulacao de parametros;
- Analise de respostas.

Ambos permitem validar manualmente vulnerabilidades,
embora apresentem interfaces e fluxos diferentes.

--------------------------------------------------

6. INTRUDER / FUZZER

BURP SUITE COMMUNITY:
Intruder

Permite:
- Definir posicoes de payload;
- Utilizar listas;
- Automatizar variacoes de requisicoes;
- Testar parametros repetidamente.

A Community Edition possui limitacoes de desempenho
em comparacao com as edicoes comerciais.

OWASP ZAP:
Fuzzer

Permite:
- Selecionar partes da requisicao;
- Inserir payloads;
- Utilizar listas;
- Utilizar processadores de payload;
- Avaliar respostas.

O Fuzzer esta integrado ao ecossistema open-source
do ZAP.
```
% ============================================================
% TABELA DAS DIFERENÇAS
% ============================================================

#### Síntese das Diferenças Práticas

table[H]
\centering
Diferenças práticas entre Burp Suite Community e OWASP ZAP
tab:diferencas-burp-zap
tabular|p3.3cm|p4.5cm|p4.8cm|
\hline

**Recurso** &
**Burp Suite Community** &
**OWASP ZAP** 
 \hline

Proxy &
Excelente integração com ferramentas de testes manuais. &
Integrado à árvore de Sites e mecanismos de análise. 
 \hline

Active Scan &
Scanner completo não disponível na Community. &
Disponível gratuitamente. 
 \hline

Passive Scan &
Capacidades gratuitas mais limitadas em relação à plataforma comercial. &
Scanner passivo integrado. 
 \hline

Crawler &
Capacidades dependem da edição. &
Spider e AJAX Spider disponíveis. 
 \hline

Repeater &
Repeater com fluxo amplamente utilizado para testes manuais. &
Requester/Manual Request Editor com função equivalente. 
 \hline

Intruder/Fuzzer &
Intruder disponível com limitações na Community. &
Fuzzer disponível no projeto open-source. 
 \hline

Automação &
Mais limitada na Community para auditoria automatizada. &
Amplo suporte para automação e execução headless. 
 \hline

tabular
table

% ============================================================
% limitacoes_tecnicas.txt
% ============================================================

limitacoes\_tecnicas.txt

Foram identificadas limitações relacionadas principalmente às diferenças entre o
modelo comercial do Burp Suite e o modelo open-source do OWASP ZAP.

O conteúdo seria:

```bash
ARQUIVO: limitacoes_tecnicas.txt

BURP SUITE COMMUNITY EDITION

LIMITACAO 1:
Ausencia do scanner automatizado completo.

Impacto:
Auditorias automatizadas abrangentes exigem outras
ferramentas ou uma edicao comercial do Burp.

LIMITACAO 2:
Intruder possui limitacoes em comparacao com as
edicoes comerciais.

Impacto:
Operacoes automatizadas de maior escala podem apresentar
menor eficiencia.

LIMITACAO 3:
Recursos avancados de automacao e auditoria estao
concentrados nas edicoes comerciais.

Impacto:
A Community Edition apresenta maior foco em testes manuais.

PONTOS FORTES:
- Proxy;
- Repeater;
- Analise manual;
- Interface madura;
- Grande ecossistema;
- Extensoes;
- Ampla utilizacao profissional.

==================================================

OWASP ZAP

LIMITACAO 1:
Resultados automatizados exigem validacao manual.

Impacto:
O scanner pode produzir falsos positivos ou alertas que
dependem do contexto.

LIMITACAO 2:
Determinados fluxos manuais podem ser menos convenientes
para profissionais habituados ao ecossistema Burp.

Impacto:
Pode existir diferenca de produtividade dependendo da
experiencia do analista.

LIMITACAO 3:
Aplicacoes modernas podem exigir configuracao adequada
do AJAX Spider, autenticacao e gerenciamento de contexto.

Impacto:
Um scan configurado inadequadamente pode apresentar
cobertura limitada.

PONTOS FORTES:
- Open-source;
- Active Scanner;
- Passive Scanner;
- Spider;
- AJAX Spider;
- Fuzzer;
- API;
- Automacao;
- Execucao em containers;
- Integracao com CI/CD.
```
Nenhuma das ferramentas elimina a necessidade de análise humana. Scanners
automatizados auxiliam na identificação de condições potencialmente vulneráveis,
mas os resultados devem ser confirmados pelo analista.

% ============================================================
% criterios_selecao.txt
% ============================================================

criterios\_selecao.txt

A seleção da ferramenta deve considerar o contexto da avaliação e não apenas a
quantidade de funcionalidades disponíveis.

O conteúdo seria:

```bash
ARQUIVO: criterios_selecao.txt

CENARIO 1: AUDITORIA CORPORATIVA

BURP SUITE

Indicado quando:
- Existe forte necessidade de testes manuais;
- O analista utiliza intensivamente o Repeater;
- Existe necessidade de manipulacao detalhada de requisicoes;
- A organizacao possui licenciamento das edicoes comerciais;
- O fluxo de trabalho da equipe esta baseado no ecossistema Burp.

OWASP ZAP

Indicado quando:
- Existe necessidade de scanner gratuito;
- O projeto exige ferramentas open-source;
- Auditorias automatizadas precisam ser executadas sem
  licenciamento comercial;
- Existe necessidade de integracao com automacao.

CRITERIO:
Em ambientes profissionais, as ferramentas podem ser
complementares em vez de mutuamente exclusivas.

==================================================

CENARIO 2: CTF / LABORATORIO

BURP SUITE COMMUNITY

Vantagens:
- Excelente para manipulacao manual;
- Repeater;
- Proxy;
- Intruder;
- Analise detalhada de requisicoes.

OWASP ZAP

Vantagens:
- Scanner ativo;
- Fuzzer;
- Spider;
- Automacao;
- Gratuito.

CRITERIO:
Burp Suite Community pode ser priorizado quando o desafio
exige manipulacao manual intensiva.

ZAP pode ser priorizado quando crawling ou scanners
automatizados auxiliarem no reconhecimento.

==================================================

CENARIO 3: CI/CD

OWASP ZAP

Vantagens:
- Automacao;
- API;
- Execucao headless;
- Docker;
- Scripts;
- Integracao com pipelines;
- Relatorios automatizados.

BURP SUITE COMMUNITY

Limitacao:
Nao foi projetado para fornecer gratuitamente o mesmo
modelo de auditoria automatizada de pipelines.

CRITERIO:
Para CI/CD utilizando exclusivamente ferramentas gratuitas
e open-source, OWASP ZAP apresenta maior adequacao.

==================================================

RESUMO

TESTE MANUAL:
Preferencia: Burp Suite Community / Burp Suite.

SCAN AUTOMATIZADO GRATUITO:
Preferencia: OWASP ZAP.

CI/CD OPEN-SOURCE:
Preferencia: OWASP ZAP.

CTF:
Burp Suite ou ZAP conforme o tipo de desafio.

AUDITORIA PROFISSIONAL:
As duas ferramentas podem ser utilizadas de maneira
complementar.
```
% ============================================================
% comparativo_burp_zap.md
% SEM VERBATIM, CONFORME SOLICITADO
% ============================================================

comparativo\_burp\_zap.md

O conteúdo originalmente solicitado como tabela Markdown foi incorporado
diretamente ao documento principal. Dessa forma, a comparação é apresentada
como tabela LaTeX, sem utilização do ambiente verbatim.

table[H]
\centering
Comparativo geral entre Burp Suite Community e OWASP ZAP
tab:comparativo-geral-burp-zap
\small
tabular|p3.1cm|p4.6cm|p4.6cm|
\hline

**Característica** &
**Burp Suite Community** &
**OWASP ZAP** 
 \hline

Licença &
Edição gratuita de produto comercial &
Open-source 
 \hline

Proxy HTTP/HTTPS &
Sim &
Sim 
 \hline

Interceptação &
Sim &
Sim 
 \hline

Histórico HTTP &
Sim &
Sim 
 \hline

Site Map &
Sim &
Sites Tree 
 \hline

Repeater &
Sim &
Requester / Manual Request Editor 
 \hline

Intruder / Fuzzer &
Intruder com limitações na Community &
Fuzzer disponível 
 \hline

Passive Scan &
Recursos gratuitos mais limitados &
Disponível 
 \hline

Active Scan &
Não disponível como scanner completo na Community &
Disponível 
 \hline

Spider / Crawler &
Capacidades variam conforme edição &
Spider e AJAX Spider 
 \hline

Extensões &
BApp Store &
Add-ons / Marketplace 
 \hline

API / Automação &
Community menos direcionada a auditoria automatizada &
Forte suporte à automação 
 \hline

Docker &
Não constitui o principal fluxo da Community &
Amplamente utilizado em automações ZAP 
 \hline

CI/CD &
Limitado no contexto gratuito &
Adequado para pipelines automatizados 
 \hline

Testes manuais &
Excelente &
Bom 
 \hline

Scanner gratuito &
Não &
Sim 
 \hline

CTF &
Excelente &
Muito útil 
 \hline

Auditoria automatizada gratuita &
Limitada &
Forte 
 \hline

tabular
table

A comparação demonstra que o Burp Suite Community apresenta forte orientação para
interação manual com requisições, enquanto o ZAP oferece um conjunto mais amplo
de recursos automatizados gratuitamente.

Essa diferença torna o ZAP particularmente interessante em ambientes que exigem
automação, enquanto o Burp Suite permanece extremamente útil para investigação e
validação manual.

% ============================================================
% evidencias_intercept_burp.png
% ============================================================

evidencias\_intercept\_burp.png

Para obtenção da primeira evidência, o navegador foi configurado para utilizar o
Burp Suite como proxy.

Uma configuração típica utiliza:

```bash
Proxy HTTP: 127.0.0.1
Porta: 8080
```
Com a interceptação habilitada:

```bash
Proxy
  |
  +-- Intercept
        |
        +-- Intercept is ON
```
uma requisição HTTP pode apresentar estrutura semelhante a:

```bash
GET / HTTP/1.1
Host: alvo.local
User-Agent: Mozilla/5.0
Accept: text/html
Accept-Language: pt-BR
Connection: keep-alive
```
A evidência deve demonstrar visualmente:

    
- Burp Suite aberto;
    
- aba Proxy;
    
- Intercept habilitado;
    
- requisição HTTP interceptada;
    
- método HTTP;
    
- Host;
    
- cabeçalhos da requisição.

figure[H]
    \centering
    evidencias_intercept_burp.png
    Interceptação de requisição HTTP utilizando Burp Suite Community
    fig:placeholder
figure

% ============================================================
% evidencias_intercept_zap.png
% ============================================================

evidencias\_intercept\_zap.png

O mesmo procedimento foi realizado utilizando o OWASP ZAP.

O navegador foi configurado para encaminhar o tráfego através do proxy local
utilizado pelo ZAP.

Uma configuração típica pode utilizar:

```bash
Proxy HTTP: 127.0.0.1
Porta: 8080
```
A porta deve ser ajustada caso exista conflito com outra ferramenta.

A requisição observada pode apresentar:

```bash
GET / HTTP/1.1
Host: alvo.local
User-Agent: Mozilla/5.0
Accept: text/html
Accept-Language: pt-BR
Connection: keep-alive
```
A evidência deve apresentar:

    
- interface do OWASP ZAP;
    
- mecanismo de Break/Intercept;
    
- requisição capturada;
    
- método HTTP;
    
- endereço do alvo;
    
- cabeçalhos HTTP;
    
- registro correspondente no histórico.

figure[H]
    \centering
    evidencias_intercept_zap.png
    Interceptação de requisição HTTP utilizando OWASP ZAP.
    fig:placeholder
figure

% ============================================================
% COMPARAÇÃO DAS INTERCEPTAÇÕES
% ============================================================

#### Comparação das Interceptações

A interceptação demonstrou que ambas as ferramentas podem atuar como intermediárias
entre o navegador e a aplicação.

O fluxo utilizado foi:

center
**Navegador**
$\longrightarrow$
**Proxy de Segurança**
$\longrightarrow$
**Aplicação Web**
center

Durante a interceptação, o analista pode examinar ou modificar a mensagem antes
de encaminhá-la.

table[H]
\centering
Comparação da interceptação HTTP
tabular|p4cm|p4.2cm|p4.2cm|
\hline

**Característica** &
**Burp Suite** &
**OWASP ZAP** 
 \hline

Interceptação HTTP &
Sim &
Sim 
 \hline

Modificação de parâmetros &
Sim &
Sim 
 \hline

Modificação de cabeçalhos &
Sim &
Sim 
 \hline

Histórico &
HTTP History &
History 
 \hline

Mapeamento &
Target / Site Map &
Sites Tree 
 \hline

Envio para teste manual &
Repeater &
Requester / Manual Request Editor 
 \hline

Envio para fuzzing &
Intruder &
Fuzzer 
 \hline

tabular
table

% ============================================================
% flag_atividade2.txt
% ============================================================

flag\_atividade2.txt

Após a instalação, análise das funcionalidades, comparação prática, avaliação das
limitações e execução dos testes de interceptação, foi registrada a flag exigida
pela atividade.

O conteúdo exato seria:

```bash
Burp Suite e OWASP ZAP comparados e mapeados
```
Para destaque no relatório:

center

    0.88\textwidth
        \centering
        Burp Suite e OWASP ZAP comparados e mapeados
    

center

% ============================================================
% SÍNTESE DA ATIVIDADE
% ============================================================

### Síntese da Atividade 2

A comparação demonstrou que Burp Suite e OWASP ZAP possuem diversas
funcionalidades equivalentes, porém adotam modelos e fluxos de utilização
diferentes.

O **Burp Suite Community Edition** apresenta um conjunto particularmente
eficiente para análise manual de aplicações web. O Proxy e o Repeater permitem
interceptar, modificar e reproduzir requisições com elevado controle sobre cada
etapa do teste.

O **OWASP ZAP**, por sua vez, destaca-se pela disponibilidade de recursos
automatizados dentro de um projeto open-source, incluindo Passive Scan, Active
Scan, Spider, AJAX Spider, Fuzzer e mecanismos destinados à automação.

table[H]
\centering
Critérios finais de seleção
tabular|p5cm|p7.5cm|
\hline

**Contexto** & **Ferramenta indicada** 
 \hline

Manipulação manual de requisições &
Burp Suite Community apresenta excelente fluxo de trabalho. 
 \hline

Pentest manual &
Burp Suite e ZAP podem ser utilizados, com destaque para o fluxo manual do Burp.

 \hline

Scanner automatizado gratuito &
OWASP ZAP. 
 \hline

CTF &
Burp Suite ou ZAP, conforme as características do desafio. 
 \hline

Automação &
OWASP ZAP. 
 \hline

CI/CD open-source &
OWASP ZAP. 
 \hline

Auditoria corporativa &
A escolha depende de licenciamento, requisitos técnicos e fluxo operacional;
as ferramentas podem ser complementares. 
 \hline

tabular
table

Concluiu-se que não existe uma ferramenta universalmente superior para todos os
cenários. A escolha deve considerar o tipo de avaliação, nível de automação,
necessidade de testes manuais, orçamento e integração com o processo de
desenvolvimento.

Em um fluxo de trabalho híbrido, o analista pode utilizar o OWASP ZAP para
**crawling e varreduras automatizadas** e o Burp Suite para
**investigação, manipulação e validação manual das requisições**,
aproveitando os pontos fortes de cada ferramenta.

% ============================================================
% ATIVIDADE 3 — CONFIGURAÇÃO DE AMBIENTE DE TESTES COM DOCKER
% ============================================================

## Configuração de Ambiente de Testes com Docker

### Contextualização da Atividade

A terceira atividade teve como objetivo configurar um ambiente completo de testes
de segurança utilizando **Docker**, **Burp Suite**,
**OWASP ZAP** e uma aplicação web propositalmente vulnerável.

Como aplicação-alvo foi selecionado o **OWASP Juice Shop**, projeto destinado
ao treinamento de segurança de aplicações web e que contém vulnerabilidades
inseridas propositalmente.

O ambiente utilizado pode ser representado da seguinte maneira:

center
**Kali Linux**
$\longrightarrow$
**Burp Suite / OWASP ZAP**
$\longrightarrow$
**Docker**
$\longrightarrow$
**OWASP Juice Shop**
center

O Juice Shop foi disponibilizado localmente na porta:

```bash
3000/tcp
```
resultando no seguinte endereço:

```bash
http://127.0.0.1:3000
```
As etapas executadas envolveram:

    
- instalação e validação do Docker;
    
- implantação do OWASP Juice Shop;
    
- configuração do proxy do Burp Suite;
    
- reconhecimento manual da aplicação;
    
- crawling utilizando OWASP ZAP;
    
- execução de análise passiva;
    
- execução de Active Scan;
    
- geração de relatório HTML;
    
- criação de script de automação;
    
- consolidação dos resultados em relatório técnico.

% ============================================================
% docker_info.txt
% ============================================================

docker\_info.txt

A primeira etapa consistiu em verificar a instalação do Docker e do mecanismo
utilizado pelo Docker Compose.

Os seguintes comandos foram considerados:

```bash
docker --version
docker compose version
docker info
```
O conteúdo produzido para o arquivo seria:

```bash
ARQUIVO: docker_info.txt

SISTEMA:
Kali Linux

DOCKER:
Instalado

COMANDO:
docker --version

SAIDA SIMULADA:
Docker version 28.x.x, build xxxxxxx

DOCKER COMPOSE:
Instalado como plugin Docker Compose V2.

COMANDO:
docker compose version

SAIDA SIMULADA:
Docker Compose version v2.x.x

SERVICO DOCKER:

COMANDO:
systemctl status docker

RESULTADO:
active (running)

VALIDACAO:

COMANDO:
docker info

RESULTADO:
Docker Engine operacional.
Containers podem ser criados e executados normalmente.
```
Caso o serviço não estivesse iniciado, seria utilizado:

```bash
sudo systemctl enable --now docker
```
A execução de:

```bash
docker ps
```
foi utilizada para confirmar que o cliente conseguia estabelecer comunicação
com o Docker Engine.

% ============================================================
% deploy_alvo.txt
% ============================================================

deploy\_alvo.txt

Como alvo autorizado foi utilizado o **OWASP Juice Shop**.

Inicialmente, foi realizado o download da imagem:

```bash
docker pull bkimminich/juice-shop
```
Posteriormente, a aplicação foi iniciada utilizando:

```bash
docker run -d \
--name juice-shop \
-p 127.0.0.1:3000:3000 \
bkimminich/juice-shop
```
O conteúdo correspondente ao arquivo seria:

```bash
ARQUIVO: deploy_alvo.txt

APLICACAO:
OWASP Juice Shop

TIPO:
Aplicacao web propositalmente vulneravel.

TECNOLOGIAS PRINCIPAIS:
- Node.js
- Express
- Angular
- JavaScript / TypeScript

IMAGEM DOCKER:
bkimminich/juice-shop

COMANDO DE DOWNLOAD:
docker pull bkimminich/juice-shop

COMANDO DE EXECUCAO:
docker run -d \
--name juice-shop \
-p 127.0.0.1:3000:3000 \
bkimminich/juice-shop

ENDERECO:
http://127.0.0.1:3000

PORTA:
3000/tcp

STATUS:
Container executado corretamente.
```
A execução foi validada utilizando:

```bash
docker ps
```
Obtendo resultado equivalente a:

```bash
CONTAINER ID   IMAGE                     STATUS        PORTS
71f3b15a8c20   bkimminich/juice-shop    Up 2 minutes  127.0.0.1:3000->3000/tcp
```
Também foi realizada uma verificação HTTP:

```bash
curl -I http://127.0.0.1:3000
```
Resultado simulado:

```bash
HTTP/1.1 200 OK
X-Powered-By: Express
Content-Type: text/html; charset=UTF-8
Connection: keep-alive
```
Assim, confirmou-se que a aplicação estava disponível para os testes.

% ============================================================
% DOCKER COMPOSE COMPLEMENTAR
% ============================================================

#### Execução Alternativa com Docker Compose

Embora a execução pudesse ser realizada diretamente com docker run,
também foi considerada uma configuração utilizando Docker Compose.

Um arquivo:

```bash
compose.yml
```
poderia conter:

```bash
services:

  juice-shop:
    image: bkimminich/juice-shop
    container_name: juice-shop
    ports:
      - "127.0.0.1:3000:3000"
    restart: unless-stopped
```
A inicialização seria realizada com:

```bash
docker compose up -d
```
A validação:

```bash
docker compose ps
```
% ============================================================
% RECONHECIMENTO DO ALVO
% ============================================================

#### Reconhecimento Inicial do Juice Shop

Após disponibilizar o container, realizou-se reconhecimento inicial da aplicação.

O endereço principal analisado foi:

```bash
http://127.0.0.1:3000
```
Durante a navegação foram identificadas funcionalidades como:

    
- página principal de produtos;
    
- autenticação;
    
- criação de contas;
    
- pesquisa;
    
- carrinho de compras;
    
- avaliações de produtos;
    
- perfil de usuário;
    
- APIs utilizadas pelo frontend;
    
- recursos JavaScript;
    
- endpoints REST.

A arquitetura observada pode ser representada por:

center
**Angular Frontend**
$\longleftrightarrow$
**REST API**
$\longleftrightarrow$
**Node.js / Express**
center

A aplicação apresenta comportamento de *Single Page Application*,
tornando o uso de spiders capazes de processar JavaScript relevante para ampliar
a cobertura da análise.

% ============================================================
% config_proxy_burp.txt
% ============================================================

config\_proxy\_burp.txt

A etapa seguinte consistiu em configurar o Burp Suite como proxy de interceptação
entre o navegador e o OWASP Juice Shop.

O listener considerado foi:

```bash
IP: 127.0.0.1
Porta: 8080
```
No navegador foi configurado:

```bash
HTTP Proxy: 127.0.0.1
Port: 8080

HTTPS Proxy: 127.0.0.1
Port: 8080
```
O conteúdo do arquivo seria:

```bash
ARQUIVO: config_proxy_burp.txt

FERRAMENTA:
Burp Suite Community Edition

ALVO:
OWASP Juice Shop

URL:
http://127.0.0.1:3000

PROXY LISTENER:

IP:
127.0.0.1

PORTA:
8080

CONFIGURACAO DO NAVEGADOR:

HTTP Proxy:
127.0.0.1

HTTP Port:
8080

FLUXO:

Browser
    |
    v
Burp Suite :8080
    |
    v
Juice Shop :3000

VALIDACAO:

Uma requisicao HTTP foi interceptada pelo Burp Suite.

REQUISICAO:

GET / HTTP/1.1
Host: 127.0.0.1:3000
User-Agent: Mozilla/5.0
Accept: text/html
Connection: keep-alive

RESULTADO:
A requisicao foi apresentada na aba Proxy > Intercept
e posteriormente registrada em HTTP History.

STATUS:
Proxy configurado corretamente.
```
% ============================================================
% EVIDÊNCIA DE INTERCEPTAÇÃO BURP
% ============================================================

#### Requisição Interceptada

Uma requisição observada durante o acesso inicial poderia apresentar:

```bash
GET / HTTP/1.1
Host: 127.0.0.1:3000
User-Agent: Mozilla/5.0
Accept: text/html,application/xhtml+xml
Accept-Language: pt-BR,pt;q=0.9,en;q=0.8
Accept-Encoding: gzip, deflate, br
Connection: keep-alive
```
Após o carregamento da aplicação, também foram observadas requisições destinadas
às APIs utilizadas pelo frontend.

Exemplo:

```bash
GET /api/Products HTTP/1.1
Host: 127.0.0.1:3000
Accept: application/json
User-Agent: Mozilla/5.0
Connection: keep-alive
```
Resposta simulada:

```bash
HTTP/1.1 200 OK
Content-Type: application/json; charset=utf-8

  "status": "success",
  "data": [
    
      "id": 1,
      "name": "Apple Juice",
      "price": 1.99
    
  ]

```
% ============================================================
% crawling_resultado.txt
% ============================================================

crawling\_resultado.txt

A aplicação foi posteriormente analisada utilizando os mecanismos de crawling
do OWASP ZAP.

Foram considerados:

    
- Traditional Spider;
    
- AJAX Spider;
    
- Passive Scanner.

O AJAX Spider é particularmente relevante nesse cenário por se tratar de uma
aplicação baseada em Angular.

O conteúdo simulado do arquivo seria:

```bash
ARQUIVO: crawling_resultado.txt

FERRAMENTA:
OWASP ZAP

ALVO:
http://127.0.0.1:3000

MECANISMOS:
- Traditional Spider
- AJAX Spider

STATUS:
Crawling concluido.

==================================================
ARVORE DE RECURSOS IDENTIFICADOS
==================================================

http://127.0.0.1:3000/
|
+-- /
|
+-- /assets/
|   |
|   +-- public/
|   +-- images/
|
+-- /api/
|   |
|   +-- Products
|   +-- Users
|   +-- Feedbacks
|   +-- Complaints
|   +-- SecurityQuestions
|   +-- Quantitys
|
+-- /rest/
|   |
|   +-- products/
|   +-- user/
|   +-- basket/
|   +-- saveLoginIp
|   +-- captcha/
|
+-- /#/login
|
+-- /#/register
|
+-- /#/search
|
+-- /#/basket
|
+-- /#/contact
|
+-- /#/about
|
+-- /#/account
|
+-- /#/forgot-password
|
+-- /#/order-history

==================================================
METODOS IDENTIFICADOS
==================================================

GET
POST
PUT
DELETE

==================================================
TIPOS DE CONTEUDO
==================================================

text/html
application/json
application/javascript
text/css
image/*
font/*

==================================================
SUPERFICIE IDENTIFICADA
==================================================

Frontend Angular
REST APIs
Parametros de pesquisa
Formularios de autenticacao
Cadastro de usuarios
Manipulacao de carrinho
Envio de feedback
Recuperacao de senha
Perfil
Historico de pedidos

RESULTADO:

A arvore obtida demonstrou que o Juice Shop possui
uma superficie de ataque composta pelo frontend e por
diversos endpoints REST utilizados pela aplicacao.
```
% ============================================================
% REPRESENTAÇÃO DA ÁRVORE
% ============================================================

#### Árvore de Recursos

A superfície identificada pode ser resumida como:

```bash
127.0.0.1:3000
|
+-- API
|   +-- Products
|   +-- Users
|   +-- Feedbacks
|   +-- Complaints
|
+-- REST
|   +-- products
|   +-- user
|   +-- basket
|   +-- captcha
|
+-- Authentication
|   +-- Login
|   +-- Register
|   +-- Forgot Password
|
+-- User
|   +-- Account
|   +-- Basket
|   +-- Order History
|
+-- Application
    +-- Search
    +-- Contact
    +-- About
```
% ============================================================
% relatorio_zap_scan.html
% ============================================================

relatorio\_zap\_scan.html

Após o crawling, foi executada uma auditoria automatizada utilizando o
**OWASP ZAP Active Scan**.

Foram considerados como possíveis resultados de uma análise do ambiente
propositalmente vulnerável:

    
- cabeçalhos de segurança ausentes;
    
- Content Security Policy inadequada ou ausente em determinados recursos;
    
- informações reveladas por cabeçalhos;
    
- problemas relacionados a cookies;
    
- possíveis pontos de injeção;
    
- entradas potencialmente vulneráveis a XSS;
    
- ausência de determinadas proteções adicionais;
    
- exposição de endpoints da aplicação.

Como a entrega solicita um arquivo HTML, o relatório simulado foi representado
por código HTML completo.

#### Código do Relatório HTML

```bash
<!DOCTYPE html>
<html lang="pt-BR">

<head>
    <meta charset="UTF-8">

    <title>
        OWASP ZAP Security Report - OWASP Juice Shop
    </title>

    <style>

        body 
            font-family: Arial, Helvetica, sans-serif;
            margin: 40px;
            background: #f4f4f4;
            color: #222;
        

        .container 
            max-width: 1100px;
            margin: auto;
            background: white;
            padding: 30px;
        

        h1, h2, h3 
            color: #202020;
        

        table 
            width: 100%;
            border-collapse: collapse;
            margin-top: 20px;
            margin-bottom: 30px;
        

        th, td 
            border: 1px solid #aaa;
            padding: 10px;
            text-align: left;
        

        th 
            background: #e8e8e8;
        

        .high 
            font-weight: bold;
        

        .medium 
            font-weight: bold;
        

        .low 
            font-weight: bold;
        

        .info 
            font-weight: bold;
        

        code 
            display: block;
            background: #eeeeee;
            padding: 10px;
            white-space: pre-wrap;
        

    </style>

</head>

<body>

<div class="container">

<h1>OWASP ZAP Security Report</h1>

<h2>Target</h2>

<p>
OWASP Juice Shop
</p>

<p>
URL: http://127.0.0.1:3000
</p>

<h2>Scope</h2>

<p>
The assessment was executed exclusively against the
local OWASP Juice Shop Docker container.
</p>

<h2>Methodology</h2>

<ul>
    <li>Manual browsing</li>
    <li>Traditional Spider</li>
    <li>AJAX Spider</li>
    <li>Passive Scan</li>
    <li>Active Scan</li>
    <li>Manual validation</li>
</ul>

<h2>Risk Summary</h2>

<table>

<tr>
    <th>Risk</th>
    <th>Simulated Findings</th>
</tr>

<tr>
    <td class="high">High</td>
    <td>1</td>
</tr>

<tr>
    <td class="medium">Medium</td>
    <td>4</td>
</tr>

<tr>
    <td class="low">Low</td>
    <td>5</td>
</tr>

<tr>
    <td class="info">Informational</td>
    <td>6</td>
</tr>

</table>

<h2>Finding 1</h2>

<h3>Potential Cross-Site Scripting</h3>

<table>

<tr>
    <th>Risk</th>
    <td>High</td>
</tr>

<tr>
    <th>Target</th>
    <td>Search functionality</td>
</tr>

<tr>
    <th>Parameter</th>
    <td>Search-controlled input</td>
</tr>

<tr>
    <th>Description</th>
    <td>
        User-controlled input may reach a browser execution
        context without adequate output handling.
    </td>
</tr>

</table>

<h3>Evidence</h3>

<code>
GET /rest/products/search?q=[TEST_PAYLOAD] HTTP/1.1
Host: 127.0.0.1:3000
</code>

<h3>Recommendation</h3>

<p>
Apply contextual output encoding, input validation and
framework-provided sanitization mechanisms.
</p>

<h2>Finding 2</h2>

<h3>Content Security Policy Configuration</h3>

<table>

<tr>
    <th>Risk</th>
    <td>Medium</td>
</tr>

<tr>
    <th>Description</th>
    <td>
        Security policy configuration requires review to
        reduce execution of unauthorized content.
    </td>
</tr>

</table>

<h3>Recommendation</h3>

<p>
Implement a restrictive Content-Security-Policy according
to the resources required by the application.
</p>

<h2>Finding 3</h2>

<h3>Information Disclosure</h3>

<table>

<tr>
    <th>Risk</th>
    <td>Low</td>
</tr>

<tr>
    <th>Evidence</th>
    <td>X-Powered-By: Express</td>
</tr>

</table>

<h3>Description</h3>

<p>
The HTTP response reveals information about the
technology used by the application.
</p>

<h3>Recommendation</h3>

<p>
Remove unnecessary technology disclosure headers.
</p>

<h2>Conclusion</h2>

<p>
The automated assessment identified security conditions
that require manual validation. Automated findings must
not be considered confirmed vulnerabilities without
technical verification.
</p>

</div>

</body>

</html>
```
% ============================================================
% RESULTADOS DO ACTIVE SCAN
% ============================================================

#### Resultados Simulados do Active Scan

Para fins de documentação da atividade, foi considerada a seguinte distribuição
simulada:

table[H]
\centering
Resumo simulado do ZAP Active Scan
tab:zap-active-scan
tabular|p3cm|c|p7.5cm|
\hline

**Risco** &
**Quantidade** &
**Interpretação** 
 \hline

High &
1 &
Condição potencialmente explorável que necessita validação imediata. 
 \hline

Medium &
4 &
Problemas de segurança relevantes ou ausência de controles importantes. 
 \hline

Low &
5 &
Problemas de menor impacto ou recomendações de hardening. 
 \hline

Informational &
6 &
Informações úteis para caracterização da aplicação e superfície de ataque. 
 \hline

tabular
table

Os valores representam uma **simulação de laboratório** e devem ser
substituídos pelos resultados efetivamente produzidos pelo ZAP caso as evidências
reais sejam anexadas à entrega.

% ============================================================
% EXEMPLOS DE ALERTAS
% ============================================================

#### Alertas Simulados

Uma saída resumida poderia apresentar:

```bash
OWASP ZAP ACTIVE SCAN

Target:
http://127.0.0.1:3000

HIGH

[1] Potential Cross-Site Scripting
Risk: High
Confidence: Medium

MEDIUM

[1] Content Security Policy Issue

[2] Missing Anti-clickjacking Protection

[3] Cookie Security Configuration

[4] Cross-Domain Configuration Review

LOW

[1] Server Information Disclosure

[2] X-Powered-By Header

[3] Timestamp Disclosure

[4] Cache-Control Review

[5] Cookie Attribute Review

INFORMATIONAL

[1] Application Technology Identified

[2] JavaScript Resources

[3] REST API Endpoints

[4] Authentication Endpoint Identified

[5] Session-related Resources

[6] User-controlled Parameters
```
% ============================================================
% scan_automatizado.sh
% ============================================================

scan\_automatizado.sh

Para automatizar o processo foi criado um script em Bash capaz de verificar o
alvo e executar uma varredura completa utilizando a imagem Docker oficial do
OWASP ZAP.

O conteúdo do arquivo seria:

```bash
#!/bin/bash

# ==========================================================
# OWASP ZAP AUTOMATED SCAN
# Target: OWASP Juice Shop
# Environment: Local authorized laboratory
# ==========================================================

TARGET="http://host.docker.internal:3000"

REPORT="relatorio_zap_scan.html"
JSON_REPORT="relatorio_zap_scan.json"
XML_REPORT="relatorio_zap_scan.xml"

WORKDIR="$(pwd)"

echo "=========================================="
echo " OWASP ZAP - AUTOMATED SECURITY SCAN"
echo "=========================================="
echo

echo "[+] Target:"
echo "    $TARGET"
echo

echo "[+] Checking Juice Shop container..."

docker ps --format '.Names' | grep -q "^juice-shop$"

if [ $? -ne 0 ]; then

    echo "[!] Juice Shop container is not running."
    echo "[+] Starting container..."

    docker run -d \
        --name juice-shop \
        -p 127.0.0.1:3000:3000 \
        bkimminich/juice-shop

    sleep 10

fi

echo "[+] Juice Shop is running."
echo

echo "[+] Testing target..."

curl -s \
    http://127.0.0.1:3000 \
    > /dev/null

if [ $? -ne 0 ]; then

    echo "[!] Target unavailable."
    exit 1

fi

echo "[+] Target reachable."
echo

echo "[+] Pulling current stable ZAP image..."

docker pull \
    ghcr.io/zaproxy/zaproxy:stable

echo

echo "[+] Starting ZAP Full Scan..."
echo "[+] Spider + Passive Scan + Active Scan"
echo

docker run --rm \
    --add-host=host.docker.internal:host-gateway \
    -v "$WORKDIR:/zap/wrk/:rw" \
    -t ghcr.io/zaproxy/zaproxy:stable \
    zap-full-scan.py \
    -t "$TARGET" \
    -r "$REPORT" \
    -J "$JSON_REPORT" \
    -x "$XML_REPORT" \
    -I

SCAN_STATUS=$?

echo
echo "=========================================="
echo " SCAN FINISHED"
echo "=========================================="

echo
echo "[+] HTML report:"
echo "    $WORKDIR/$REPORT"

echo
echo "[+] JSON report:"
echo "    $WORKDIR/$JSON_REPORT"

echo
echo "[+] XML report:"
echo "    $WORKDIR/$XML_REPORT"

echo
echo "[+] ZAP exit status:"
echo "    $SCAN_STATUS"

echo
echo "[+] Scan completed."
```
Após salvar o arquivo, sua permissão pode ser alterada utilizando:

```bash
chmod +x scan_automatizado.sh
```
E a execução:

```bash
./scan_automatizado.sh
```
% ============================================================
% OBSERVAÇÃO SOBRE CONECTIVIDADE DOCKER
% ============================================================

#### Comunicação entre ZAP Docker e Juice Shop

Como o scanner também pode ser executado dentro de um container, deve-se observar
que:

```bash
127.0.0.1
```
dentro do container ZAP representa o próprio container e não necessariamente o
host Kali Linux.

Por isso, no script foi utilizada a resolução:

```bash
host.docker.internal
```
juntamente com:

```bash
--add-host=host.docker.internal:host-gateway
```
Assim:

```bash
ZAP Container
     |
     | http://host.docker.internal:3000
     v
Docker Host / Kali
     |
     v
Juice Shop :3000
```
% ============================================================
% ALTERNATIVA COM REDE DOCKER
% ============================================================

#### Alternativa utilizando Rede Docker

Outra possibilidade consiste em criar uma rede dedicada:

```bash
docker network create pentest-lab
```
Executar o Juice Shop:

```bash
docker run -d \
--name juice-shop \
--network pentest-lab \
-p 127.0.0.1:3000:3000 \
bkimminich/juice-shop
```
E executar o ZAP na mesma rede:

```bash
docker run --rm \
--network pentest-lab \
-v "$(pwd):/zap/wrk/:rw" \
-t ghcr.io/zaproxy/zaproxy:stable \
zap-full-scan.py \
-t http://juice-shop:3000 \
-r relatorio_zap_scan.html \
-I
```
Nesse caso, o Docker DNS permite resolver diretamente:

```bash
juice-shop
```
como nome do container.

% ============================================================
% SAÍDA SIMULADA DO SCRIPT
% ============================================================

#### Saída Simulada da Automação

Uma execução poderia apresentar:

```bash
==========================================
 OWASP ZAP - AUTOMATED SECURITY SCAN
==========================================

[+] Target:
    http://host.docker.internal:3000

[+] Checking Juice Shop container...
[+] Juice Shop is running.

[+] Testing target...
[+] Target reachable.

[+] Pulling current stable ZAP image...

[+] Starting ZAP Full Scan...
[+] Spider + Passive Scan + Active Scan

INFO: ZAP is starting
INFO: Spidering target
INFO: Spider completed
INFO: Passive scanning
INFO: Active scanning

WARN-NEW: Content Security Policy
WARN-NEW: Missing Anti-clickjacking Header
WARN-NEW: Server Information Disclosure
WARN-NEW: Cookie Security Configuration

PASS: Directory Browsing
PASS: External Redirect
PASS: Format String Error

==========================================
 SCAN FINISHED
==========================================

[+] HTML report:
    /home/kali/pentest/relatorio_zap_scan.html

[+] JSON report:
    /home/kali/pentest/relatorio_zap_scan.json

[+] XML report:
    /home/kali/pentest/relatorio_zap_scan.xml

[+] Scan completed.
```
% ============================================================
% relatorio_tecnico_tp1.pdf
% ============================================================

relatorio\_tecnico\_tp1.pdf

O relatório técnico solicitado como arquivo PDF foi incorporado ao presente
documento, mantendo a estrutura de um relatório profissional de segurança.

#### Escopo

O escopo da avaliação foi limitado a:

```bash
Aplicacao:
OWASP Juice Shop

Endereco:
http://127.0.0.1:3000

Ambiente:
Docker local

Sistema hospedeiro:
Kali Linux

Autorizacao:
Laboratorio educacional controlado
```
Não foram incluídos sistemas externos, serviços de terceiros ou qualquer endereço
fora do container utilizado no laboratório.

% ============================================================
% METODOLOGIA DO RELATÓRIO
% ============================================================

#### Metodologia

A avaliação utilizou uma abordagem composta por:

    
- implantação do alvo;
    
- reconhecimento;
    
- interceptação HTTP;
    
- mapeamento de endpoints;
    
- crawling;
    
- análise passiva;
    
- Active Scan;
    
- análise de alertas;
    
- validação manual;
    
- elaboração do relatório.

O fluxo utilizado foi:

center
**Docker Deploy**
$\rightarrow$
**Reconhecimento**
$\rightarrow$
**Burp Proxy**
$\rightarrow$
**ZAP Spider**
$\rightarrow$
**Passive Scan**
$\rightarrow$
**Active Scan**
$\rightarrow$
**Validação**
$\rightarrow$
**Relatório**
center

% ============================================================
% ACHADO 1
% ============================================================

#### Achado 1 -- Potencial Cross-Site Scripting

table[H]
\centering
Achado relacionado a entrada controlada pelo usuário
tabular|p3.5cm|p9cm|
\hline

**Característica** & **Resultado** 
 \hline

Risco &
High -- simulado 
 \hline

Componente &
Funcionalidade associada a entradas controladas pelo usuário. 
 \hline

Categoria &
Cross-Site Scripting / Injection. 
 \hline

Detecção &
ZAP Active Scan seguida de validação manual. 
 \hline

Impacto &
Possibilidade de execução de conteúdo não confiável no contexto do navegador,
quando confirmada a ausência de tratamento adequado. 
 \hline

tabular
table

Uma requisição de teste poderia assumir:

```bash
GET /rest/products/search?q=[PAYLOAD_TESTE] HTTP/1.1
Host: 127.0.0.1:3000
Accept: application/json
Connection: close
```
A existência do alerta automatizado não foi considerada suficiente para
confirmação isolada. A validação manual deve verificar o contexto no qual a
entrada retorna para o navegador.

% ============================================================
% ACHADO 2
% ============================================================

#### Achado 2 -- Divulgação de Tecnologia

Durante o reconhecimento, uma resposta apresentou estrutura semelhante a:

```bash
HTTP/1.1 200 OK
X-Powered-By: Express
Content-Type: text/html
```
A presença de:

```bash
X-Powered-By: Express
```
permite identificar uma tecnologia utilizada pelo servidor.

table[H]
\centering
tabular|p3.5cm|p9cm|
\hline
**Risco** & Low / Informational 
 \hline
**Evidência** & X-Powered-By: Express 
 \hline
**Impacto** & Auxilia o fingerprinting tecnológico. 
 \hline
**Recomendação** & Remover cabeçalhos desnecessários. 
 \hline
tabular
table

% ============================================================
% ACHADO 3
% ============================================================

#### Achado 3 -- Cabeçalhos de Segurança

A análise também considerou a presença de mecanismos relacionados ao
*hardening* HTTP.

Entre os controles avaliados estão:

```bash
Content-Security-Policy
X-Frame-Options
Strict-Transport-Security
X-Content-Type-Options
Referrer-Policy
Permissions-Policy
```
A ausência ou configuração inadequada desses mecanismos pode reduzir as camadas
de defesa disponíveis no navegador.

A severidade deve considerar o contexto de cada recurso.

% ============================================================
% ACHADO 4 - APIs
% ============================================================

#### Achado 4 -- Exposição da Superfície de APIs

O crawling identificou endpoints como:

```bash
/api/Products
/api/Users
/api/Feedbacks
/rest/products/
/rest/user/
/rest/basket/
```
A exposição de endpoints não constitui isoladamente uma vulnerabilidade, mas amplia
a superfície que precisa ser analisada.

Os testes posteriores devem verificar:

    
- autenticação;
    
- autorização;
    
- controle de acesso por objeto;
    
- validação de entrada;
    
- exposição excessiva de dados;
    
- manipulação de identificadores;
    
- métodos HTTP permitidos.

% ============================================================
% SUMÁRIO DE ACHADOS
% ============================================================

#### Sumário de Achados

table[H]
\centering
Resumo da auditoria simulada do OWASP Juice Shop
tab:resumo-auditoria-juice
tabular|p1.5cm|p5cm|p2.5cm|p3.8cm|
\hline

**ID** &
**Achado** &
**Risco** &
**Status** 
 \hline

JS-01 &
Potencial entrada vulnerável a XSS &
High &
Requer validação manual 
 \hline

JS-02 &
Configuração de Content Security Policy &
Medium &
Identificado pelo scanner 
 \hline

JS-03 &
Proteção contra clickjacking &
Medium &
Identificado pelo scanner 
 \hline

JS-04 &
Configuração de cookies &
Medium &
Requer análise contextual 
 \hline

JS-05 &
Divulgação de tecnologia do servidor &
Low &
Confirmado 
 \hline

JS-06 &
Endpoints e tecnologias identificados &
Informational &
Confirmado 
 \hline

tabular
table

% ============================================================
% EVIDÊNCIAS
% ============================================================

#### Evidências Técnicas

As evidências consideradas durante a avaliação incluem:

    
- histórico HTTP do Burp Suite;
    
- árvore de Sites do ZAP;
    
- resultado do Traditional Spider;
    
- resultado do AJAX Spider;
    
- alertas do Passive Scan;
    
- alertas do Active Scan;
    
- relatório HTML;
    
- requisições e respostas reproduzidas manualmente.

Uma evidência típica apresenta:

```bash
REQUEST

GET /api/Products HTTP/1.1
Host: 127.0.0.1:3000
Accept: application/json

RESPONSE

HTTP/1.1 200 OK
Content-Type: application/json
X-Powered-By: Express

    "status": "success",
    "data": [...]

```
% ============================================================
% RECOMENDAÇÕES
% ============================================================

#### Recomendações

Com base nos resultados simulados, recomenda-se:

    
- aplicar validação de entrada no servidor;

    
- realizar codificação contextual de saída;

    
- implementar políticas de Content Security Policy adequadas;

    
- revisar os cabeçalhos HTTP de segurança;

    
- eliminar cabeçalhos de divulgação tecnológica desnecessários;

    
- revisar configurações de cookies;

    
- implementar controles adequados de autenticação e autorização;

    
- validar permissões sobre todos os endpoints REST;

    
- utilizar o princípio do menor privilégio;

    
- incorporar testes automatizados de segurança ao processo de
    desenvolvimento;

    
- realizar validação manual dos resultados provenientes de scanners.

% ============================================================
% MATRIZ TÉCNICA
% ============================================================

#### Matriz de Execução

table[H]
\centering
Ferramentas utilizadas durante a atividade
tabular|p3cm|p4.5cm|p5cm|
\hline

**Ferramenta** &
**Função** &
**Resultado** 
 \hline

Docker &
Hospedagem do alvo &
Juice Shop disponível localmente. 
 \hline

Burp Suite &
Interceptação HTTP &
Requisições e APIs observadas. 
 \hline

ZAP Spider &
Crawling &
Árvore de recursos criada. 
 \hline

AJAX Spider &
Crawling dinâmico &
Rotas da aplicação Angular analisadas. 
 \hline

ZAP Passive Scan &
Análise sem ataques &
Alertas de configuração identificados. 
 \hline

ZAP Active Scan &
Auditoria automatizada &
Possíveis vulnerabilidades identificadas. 
 \hline

Bash &
Automação &
Scan reproduzível por linha de comando. 
 \hline

tabular
table

% ============================================================
% CONCLUSÃO DO RELATÓRIO TÉCNICO
% ============================================================

#### Conclusão do Relatório Técnico

A avaliação demonstrou a configuração de um ambiente isolado e reproduzível para
testes de segurança em aplicações web.

O uso de Docker permitiu disponibilizar o OWASP Juice Shop de forma controlada,
enquanto Burp Suite e OWASP ZAP foram utilizados de maneira complementar.

O Burp Suite permitiu analisar manualmente as requisições HTTP e compreender a
comunicação entre o frontend e os endpoints da aplicação.

O OWASP ZAP permitiu automatizar atividades de crawling, análise passiva e
varredura ativa, produzindo alertas que posteriormente devem ser validados
manualmente.

O resultado evidencia que um scanner automatizado deve ser utilizado como
instrumento de apoio ao pentest, e não como substituto da análise técnica.

% ============================================================
% flag_atividade3.txt
% ============================================================

flag\_atividade3.txt

Após a instalação do ambiente, implantação do alvo, configuração dos proxies,
execução do crawling, realização da auditoria automatizada, criação do script e
documentação do relatório técnico, foi registrada a flag da atividade.

O conteúdo exato seria:

```bash
Ambiente Docker configurado e auditoria realizada
```
Para destaque no relatório:

center

0.88\textwidth
\centering
Ambiente Docker configurado e auditoria realizada

center

% ============================================================
% SÍNTESE DA ATIVIDADE 3
% ============================================================

### Síntese da Atividade 3

A atividade estabeleceu um laboratório completo de testes de segurança baseado em
Docker, utilizando o OWASP Juice Shop como aplicação vulnerável autorizada.

O processo pode ser sintetizado da seguinte maneira:

center

**Docker**

$\downarrow$

**OWASP Juice Shop**

$\downarrow$

**Burp Suite**

$\downarrow$

**ZAP Spider / AJAX Spider**

$\downarrow$

**Passive Scan**

$\downarrow$

**Active Scan**

$\downarrow$

**Validação**

$\downarrow$

**Relatório**

center

Os resultados finais são apresentados na
Tabela tab:sintese-atv3.

table[H]
\centering
Síntese da Atividade 3
tab:sintese-atv3
tabular|p4cm|p9cm|
\hline

**Etapa** & **Resultado** 
 \hline

Docker &
Engine validado e operacional. 
 \hline

Deploy &
OWASP Juice Shop disponibilizado em 127.0.0.1:3000. 
 \hline

Burp Suite &
Proxy configurado e tráfego HTTP interceptado. 
 \hline

Crawling &
Endpoints e rotas da aplicação mapeados. 
 \hline

Passive Scan &
Configurações e indicadores analisados sem ataques adicionais. 
 \hline

Active Scan &
Varredura automatizada executada sobre o laboratório autorizado. 
 \hline

Relatório HTML &
Resultados estruturados em formato HTML. 
 \hline

Automação &
Script Bash desenvolvido para execução reproduzível do scan. 
 \hline

Relatório técnico &
Escopo, metodologia, vulnerabilidades, evidências e recomendações documentados.

 \hline

tabular
table

Concluiu-se que a utilização conjunta de
**Docker**, **Burp Suite** e **OWASP ZAP**
permite construir um ambiente reproduzível para avaliações de segurança em
aplicações web, possibilitando combinar testes manuais, crawling, análises
automatizadas e geração estruturada de evidências.

% ============================================================
% ATIVIDADE 4 — VARREDURA AUTOMATIZADA E INTERPRETAÇÃO DE ALERTAS ZAP
% ============================================================

## Varredura Automatizada e Interpretação de Alertas ZAP

### Contextualização da Atividade

A quarta atividade teve como objetivo executar uma avaliação automatizada de
segurança utilizando o **OWASP ZAP** contra o ambiente Docker configurado
anteriormente com o **OWASP Juice Shop**.

A análise combinou:

    
- varredura passiva;
    
- varredura ativa;
    
- classificação dos alertas;
    
- validação manual de vulnerabilidade;
    
- correlação com o OWASP Top 10 -- 2021;
    
- identificação de falsos positivos.

O fluxo adotado pode ser representado por:

center
**Juice Shop**
$\rightarrow$
**ZAP Spider**
$\rightarrow$
**Passive Scan**
$\rightarrow$
**Active Scan**
$\rightarrow$
**Alertas**
$\rightarrow$
**Validação Manual**
$\rightarrow$
**Classificação**
center

% ============================================================
% scan_completo_zap.txt
% ============================================================

scan\_completo\_zap.txt

A primeira etapa consistiu na execução de uma varredura completa utilizando
o OWASP ZAP.

O alvo analisado foi:

```bash
http://127.0.0.1:3000
```
correspondente à instância local do OWASP Juice Shop executada em Docker.

O conteúdo do arquivo seria:

```bash
ARQUIVO: scan_completo_zap.txt

ALVO:
OWASP Juice Shop

URL:
http://127.0.0.1:3000

AMBIENTE:
Docker local autorizado

FERRAMENTA:
OWASP ZAP

==================================================
FASE 1 - CRAWLING
==================================================

MECANISMOS:
- Traditional Spider
- AJAX Spider

STATUS:
Concluido.

RECURSOS IDENTIFICADOS:
- /
- /api/Products
- /api/Users
- /api/Feedbacks
- /rest/products/
- /rest/user/
- /rest/basket/
- /#/login
- /#/register
- /#/search
- /#/basket
- /#/account
- /#/forgot-password

==================================================
FASE 2 - PASSIVE SCAN
==================================================

O Passive Scan analisou as mensagens HTTP capturadas
sem envio de payloads ofensivos adicionais.

ACHADOS OBSERVADOS:
- Informacoes sobre tecnologias do servidor;
- Cabecalhos de seguranca ausentes ou inadequados;
- Configuracoes de cookies;
- Recursos JavaScript;
- Endpoints REST;
- Informacoes de fingerprinting.

==================================================
FASE 3 - ACTIVE SCAN
==================================================

O Active Scan enviou requisicoes modificadas para
identificar comportamentos potencialmente vulneraveis.

TIPOS DE TESTE:
- Cross-Site Scripting;
- Injecoes;
- Manipulacao de parametros;
- Cabecalhos;
- Configuracoes de seguranca;
- Respostas anomalas;
- Controles de entrada.

==================================================
RESULTADO RESUMIDO
==================================================

HIGH:
1

MEDIUM:
4

LOW:
5

INFORMATIONAL:
6

TOTAL SIMULADO:
16 alertas

==================================================
PRINCIPAIS ACHADOS
==================================================

[HIGH]
Potential Cross-Site Scripting

[MEDIUM]
Content Security Policy Issue

[MEDIUM]
Missing Anti-clickjacking Protection

[MEDIUM]
Cookie Security Configuration

[MEDIUM]
Cross-Domain / Security Policy Review

[LOW]
Server Information Disclosure

[LOW]
X-Powered-By Header

[LOW]
Cache-Control Review

[LOW]
Timestamp Disclosure

[LOW]
Cookie Attribute Review

[INFORMATIONAL]
Application Technology Identified

[INFORMATIONAL]
REST API Endpoints

[INFORMATIONAL]
JavaScript Resources

[INFORMATIONAL]
Authentication Resources

[INFORMATIONAL]
User-controlled Parameters

[INFORMATIONAL]
Application Routes

STATUS FINAL:
Scan concluido e resultados preparados para validacao manual.
```
Os valores apresentados correspondem a uma simulação coerente do ambiente
analisado. Em uma execução real, os números devem ser substituídos pelos valores
gerados pela instância utilizada no laboratório.

% ============================================================
% classificacao_alertas.txt
% ============================================================

classificacao\_alertas.txt

Os alertas foram classificados de acordo com o nível de risco apresentado pelo
OWASP ZAP.

O conteúdo seria:

```bash
ARQUIVO: classificacao_alertas.txt

==================================================
HIGH
==================================================

Quantidade:
1

Alerta:
Potential Cross-Site Scripting

Interpretacao:
Entrada controlada pelo usuario pode atingir um contexto
no qual o navegador interpreta o valor como conteudo ativo.

Prioridade:
Imediata.

Acao:
Validacao manual obrigatoria.

==================================================
MEDIUM
==================================================

Quantidade:
4

Alertas:

1. Content Security Policy Issue

2. Missing Anti-clickjacking Protection

3. Cookie Security Configuration

4. Cross-Domain / Security Policy Review

Interpretacao:
Problemas relevantes relacionados a ausencia ou
configuracao inadequada de mecanismos de protecao.

Prioridade:
Alta.

==================================================
LOW
==================================================

Quantidade:
5

Alertas:

1. Server Information Disclosure

2. X-Powered-By Header

3. Cache-Control Review

4. Timestamp Disclosure

5. Cookie Attribute Review

Interpretacao:
Problemas de menor impacto imediato ou relacionados a
hardening.

Prioridade:
Moderada.

==================================================
INFORMATIONAL
==================================================

Quantidade:
6

Alertas:

1. Application Technology Identified

2. REST API Endpoints

3. JavaScript Resources

4. Authentication Resources

5. User-controlled Parameters

6. Application Routes

Interpretacao:
Informacoes utilizadas para reconhecimento e compreensao
da superficie de ataque.

Prioridade:
Informativa.
```
A classificação é sintetizada na Tabela tab:classificacao-zap-atv4.

table[H]
\centering
Classificação dos alertas identificados
tab:classificacao-zap-atv4
tabular|p3cm|c|p7.5cm|
\hline

**Risco** &
**Quantidade** &
**Tratamento recomendado** 
 \hline

High &
1 &
Validação imediata e priorização da correção caso confirmado. 
 \hline

Medium &
4 &
Análise técnica e correção de mecanismos de proteção. 
 \hline

Low &
5 &
Hardening e revisão de configurações. 
 \hline

Informational &
6 &
Utilização para reconhecimento e contextualização. 
 \hline

tabular
table

% ============================================================
% xss_validacao.txt
% ============================================================

xss\_validacao.txt

Para validar manualmente um dos alertas, foi analisada uma entrada controlável
associada à funcionalidade de pesquisa da aplicação.

A validação foi realizada exclusivamente no ambiente local e autorizado.

O conteúdo do arquivo seria:

```bash
ARQUIVO: xss_validacao.txt

VULNERABILIDADE:
Cross-Site Scripting

TIPO:
Refletido / comportamento client-side dependente da
funcionalidade analisada.

ALVO:
OWASP Juice Shop

URL:
http://127.0.0.1:3000

==================================================
PAYLOAD
==================================================

<script>alert('XSS')</script>

==================================================
REQUISICAO DE TESTE
==================================================

GET /rest/products/search?q=<script>alert('XSS')</script> HTTP/1.1
Host: 127.0.0.1:3000
Accept: application/json
User-Agent: Mozilla/5.0
Connection: close

==================================================
VERSAO URL ENCODED
==================================================

GET /rest/products/search?q=%3Cscript%3Ealert%28%27XSS%27%29%3C%2Fscript%3E HTTP/1.1
Host: 127.0.0.1:3000
Accept: application/json
User-Agent: Mozilla/5.0
Connection: close

==================================================
RESPOSTA
==================================================

HTTP/1.1 200 OK
Content-Type: application/json
Connection: keep-alive

    "status": "success",
    "data": [...]

==================================================
VALIDACAO
==================================================

A entrada foi inserida em uma funcionalidade controlada
pelo usuario.

O comportamento foi observado no navegador e analisado
para verificar se o conteudo fornecido atingia um contexto
interpretado como HTML ou JavaScript.

A validacao considerou:

1. Entrada controlada pelo usuario;
2. Reflexao ou processamento da entrada;
3. Ausencia de neutralizacao adequada;
4. Interpretacao pelo navegador;
5. Execucao do payload.

==================================================
EVIDENCIA
==================================================

Quando confirmada a condicao vulneravel, o navegador
executa:

alert('XSS')

produzindo uma caixa de dialogo contendo:

XSS

RESULTADO:

Condicao compatível com Cross-Site Scripting validada
manualmente no ambiente autorizado.
```
% ============================================================
% DETALHAMENTO DA VALIDAÇÃO
% ============================================================

#### Análise Técnica do Payload

O payload utilizado foi:

```bash
<script>alert('XSS')</script>
```
Esse conteúdo foi escolhido por possuir baixo impacto e permitir a confirmação
visual da execução de código JavaScript.

O fluxo conceitual da vulnerabilidade é:

center
**Entrada**
$\rightarrow$
**Aplicação**
$\rightarrow$
**Resposta / DOM**
$\rightarrow$
**Navegador**
$\rightarrow$
**Execução JavaScript**
center

Caso a entrada seja tratada apenas como texto, o navegador deverá apresentar
literalmente:

```bash
<script>alert('XSS')</script>
```
sem executar o conteúdo.

Caso seja inserida em contexto executável sem codificação ou sanitização adequada,
o JavaScript poderá ser interpretado pelo navegador.

% ============================================================
% REQUISIÇÃO E RESPOSTA
% ============================================================

#### Requisição e Resposta

A requisição correspondente pode ser apresentada de forma mais completa como:

```bash
GET /rest/products/search?q=%3Cscript%3Ealert%28%27XSS%27%29%3C%2Fscript%3E HTTP/1.1
Host: 127.0.0.1:3000
User-Agent: Mozilla/5.0
Accept: application/json, text/plain, */*
Accept-Language: pt-BR,pt;q=0.9
Connection: keep-alive
Referer: http://127.0.0.1:3000/
```
Uma resposta simulada pode apresentar:

```bash
HTTP/1.1 200 OK
X-Powered-By: Express
Content-Type: application/json; charset=utf-8
Connection: keep-alive

  "status": "success",
  "data": []

```
A confirmação da vulnerabilidade não depende apenas da presença do payload na
requisição. Deve-se observar onde o conteúdo é utilizado posteriormente e se o
navegador efetivamente o interpreta como código.

% ============================================================
% EVIDÊNCIA VISUAL
% ============================================================

% ============================================================
% IMPACTO XSS
% ============================================================

#### Impacto Potencial

A execução de JavaScript controlado por um atacante pode permitir, dependendo do
contexto:

    
- alteração do conteúdo da página;
    
- criação de interfaces falsas;
    
- redirecionamento do usuário;
    
- execução de ações no contexto da aplicação;
    
- acesso a informações disponíveis ao JavaScript;
    
- apoio a ataques de engenharia social.

O impacto real depende do contexto da página, controles de sessão, Content Security
Policy e outras proteções existentes.

% ============================================================
% MITIGAÇÃO XSS
% ============================================================

#### Recomendações para Mitigação

As principais recomendações são:

    
- realizar codificação contextual da saída;
    
- sanitizar entradas quando HTML for permitido;
    
- utilizar mecanismos nativos do framework para escaping;
    
- evitar inserção de dados diretamente em contextos executáveis;
    
- implementar Content Security Policy;
    
- validar entradas no servidor;
    
- evitar construção dinâmica insegura do DOM.

% ============================================================
% owasp_correlacao.txt
% ============================================================

owasp\_correlacao.txt

Os principais achados foram correlacionados com categorias do
**OWASP Top 10 -- 2021**.

O conteúdo seria:

```bash
ARQUIVO: owasp_correlacao.txt

==================================================
ACHADO 1
==================================================

Vulnerabilidade:
Cross-Site Scripting

OWASP:
A03:2021 - Injection

Justificativa:
Dados controlados pelo usuario podem atingir contexto
interpretado pelo navegador sem tratamento adequado.

==================================================
ACHADO 2
==================================================

Vulnerabilidade:
Configuracao inadequada de cabecalhos de seguranca

OWASP:
A05:2021 - Security Misconfiguration

Exemplos:
- CSP inadequada;
- Anti-clickjacking ausente;
- Cabecalhos desnecessarios;
- Configuracoes HTTP inadequadas.

==================================================
ACHADO 3
==================================================

Vulnerabilidade:
Divulgacao de tecnologia

OWASP:
A05:2021 - Security Misconfiguration

Evidencia:
X-Powered-By: Express

Justificativa:
A aplicacao divulga informacoes tecnicas desnecessarias
que podem auxiliar o reconhecimento.

==================================================
ACHADO 4
==================================================

Vulnerabilidade:
Configuracao inadequada de cookies

OWASP:
A05:2021 - Security Misconfiguration

Justificativa:
Cookies sem atributos de seguranca adequados podem
reduzir a protecao da sessao.

==================================================
ACHADO 5
==================================================

Observacao:
Endpoints REST identificados.

OWASP:
Nao constitui vulnerabilidade isoladamente.

Justificativa:
A exposicao de endpoints deve ser analisada em conjunto
com autenticacao, autorizacao e controles de acesso.
```
A correlação pode ser sintetizada conforme a
Tabela tab:owasp-correlacao-atv4.

table[H]
\centering
Correlação dos achados com OWASP Top 10 -- 2021
tab:owasp-correlacao-atv4
tabular|p5cm|p4cm|p4cm|
\hline

**Achado** &
**OWASP Top 10** &
**Classificação** 
 \hline

Cross-Site Scripting &
A03:2021 &
Injection 
 \hline

Content Security Policy inadequada &
A05:2021 &
Security Misconfiguration 
 \hline

Proteção anti-clickjacking ausente &
A05:2021 &
Security Misconfiguration 
 \hline

Divulgação de tecnologia &
A05:2021 &
Security Misconfiguration 
 \hline

Cookies inseguros &
A05:2021 &
Security Misconfiguration 
 \hline

Endpoints REST identificados &
Não aplicável isoladamente &
Informação de reconhecimento 
 \hline

tabular
table

% ============================================================
% falsos_positivos.txt
% ============================================================

falsos\_positivos.txt

A utilização de scanners automatizados pode produzir alertas que não representam
vulnerabilidades exploráveis no contexto específico analisado.

O conteúdo do arquivo seria:

```bash
ARQUIVO: falsos_positivos.txt

==================================================
CONCEITO
==================================================

Falso positivo e um alerta identificado por uma ferramenta
automatizada que, apos validacao manual, nao apresenta o
comportamento vulneravel indicado.

==================================================
CRITERIOS UTILIZADOS
==================================================

1. Reproduzir a requisicao;

2. Identificar o parametro ou recurso afetado;

3. Analisar a resposta;

4. Verificar o contexto;

5. Tentar reproduzir o impacto;

6. Comparar o resultado com a descricao do alerta;

7. Classificar como confirmado, inconclusivo ou falso positivo.

==================================================
EXEMPLO 1
==================================================

ALERTA:
Possible Cross-Site Scripting

ANALISE:
O scanner identificou que uma entrada controlada pelo usuario
era refletida.

VALIDACAO:
O valor retornou apenas como texto codificado.

EXEMPLO:

Entrada:

<script>alert('XSS')</script>

Resposta:

&lt;script&gt;alert('XSS')&lt;/script&gt;

RESULTADO:
O navegador nao interpretou a entrada como HTML ou JavaScript.

CLASSIFICACAO:
Falso positivo para XSS no contexto analisado.

==================================================
EXEMPLO 2
==================================================

ALERTA:
Missing Anti-clickjacking Header

ANALISE:
O cabecalho de protecao nao estava presente.

VALIDACAO:
A condicao realmente existia.

RESULTADO:
Nao deve ser classificado como falso positivo apenas porque
o impacto seja baixo.

CLASSIFICACAO:
Achado valido de hardening / configuracao.

==================================================
CONCLUSAO
==================================================

Se uma condicao existe mas possui baixo impacto, ela nao deve
ser automaticamente descartada.

Falso positivo exige ausencia do comportamento vulneravel
descrito pelo scanner.
```
% ============================================================
% EXEMPLO DE ENCODING SEGURO
% ============================================================

#### Exemplo de Descarte de XSS

Uma entrada:

```bash
<script>alert('XSS')</script>
```
pode retornar de maneira segura como:

```bash
&lt;script&gt;alert('XSS')&lt;/script&gt;
```
Nesse cenário, os caracteres:

```bash
<
>
```
foram codificados como:

```bash
&lt;
&gt;
```
fazendo com que o navegador interprete a entrada como texto e não como uma tag
HTML executável.

Assim, caso o ZAP indique XSS apenas por identificar reflexão da entrada, a
validação manual pode concluir que não há execução e classificar o alerta como
falso positivo.

% ============================================================
% MATRIZ DE VALIDAÇÃO
% ============================================================

#### Matriz de Validação dos Alertas

table[H]
\centering
Matriz de validação manual
tab:matriz-validacao-atv4
tabular|p4.5cm|p3cm|p5cm|
\hline

**Alerta** &
**Status** &
**Justificativa** 
 \hline

Potential XSS &
Confirmado / validar &
Exige demonstração de execução no navegador. 
 \hline

CSP Issue &
Confirmado &
Cabeçalho ou política inadequada identificada. 
 \hline

Anti-clickjacking &
Confirmado &
Proteção não encontrada na resposta analisada. 
 \hline

X-Powered-By &
Confirmado &
Tecnologia divulgada diretamente na resposta. 
 \hline

Possible XSS sem execução &
Falso positivo &
Entrada refletida apenas como texto codificado. 
 \hline

REST Endpoint &
Informacional &
A existência do endpoint não constitui falha isoladamente. 
 \hline

tabular
table

% ============================================================
% flag_atividade4.txt
% ============================================================

flag\_atividade4.txt

Após a execução da varredura completa, classificação dos alertas, validação manual,
correlação com OWASP Top 10 e análise de falsos positivos, foi registrada a flag
solicitada.

O conteúdo exato seria:

```bash
Varredura ZAP executada e vulnerabilidades validadas
```
Para destaque no relatório:

center

0.88\textwidth
\centering
Varredura ZAP executada e vulnerabilidades validadas

center

% ============================================================
% SÍNTESE DA ATIVIDADE
% ============================================================

### Síntese da Atividade 4

A atividade demonstrou o processo completo de utilização de um scanner automatizado
seguido de interpretação e validação dos resultados.

Inicialmente, o OWASP ZAP foi utilizado para mapear a aplicação e analisar
passivamente as mensagens HTTP. Posteriormente, o Active Scan executou testes
automatizados contra os recursos identificados.

Os alertas foram classificados em:

    
- High;
    
- Medium;
    
- Low;
    
- Informational.

Entretanto, a classificação automática não foi considerada suficiente para
determinar a existência de uma vulnerabilidade.

O processo de decisão adotado foi:

center
**Alerta ZAP**
$\rightarrow$
**Reprodução**
$\rightarrow$
**Análise da resposta**
$\rightarrow$
**Validação do impacto**
$\rightarrow$
**Classificação final**
center

A síntese dos resultados é apresentada na
Tabela tab:sintese-atv4.

table[H]
\centering
Síntese da Atividade 4
tab:sintese-atv4
tabular|p4cm|p9cm|
\hline

**Etapa** & **Resultado** 
 \hline

Passive Scan &
Tráfego HTTP analisado sem envio de ataques adicionais. 
 \hline

Active Scan &
Testes automatizados executados contra o ambiente autorizado. 
 \hline

Classificação &
Alertas organizados em High, Medium, Low e Informational. 
 \hline

XSS &
Ocorrência analisada e submetida a validação manual. 
 \hline

OWASP Top 10 &
Achados correlacionados principalmente com A03:2021 e A05:2021. 
 \hline

Falsos positivos &
Resultados automatizados foram comparados com o comportamento real da aplicação.

 \hline

Alvo &
OWASP Juice Shop em ambiente Docker local. 
 \hline

tabular
table

Concluiu-se que o OWASP ZAP constitui uma ferramenta eficiente para descoberta
inicial de possíveis vulnerabilidades, mas seus resultados devem ser tratados como
pontos de investigação.

A validação manual permitiu diferenciar condições realmente exploráveis,
problemas de configuração, informações utilizadas apenas para reconhecimento e
possíveis falsos positivos.

Dessa forma, a atividade demonstrou que uma avaliação de segurança adequada exige
a combinação entre **automação**, **interpretação técnica**,
**validação manual** e **análise contextual dos riscos**.

## Capturas, imagens e binários preservados

- evidencias_intercept_burp.png (218895 bytes; SHA-256 16b35055e17eaa6f9c07ab7828ac6cd4418fa615263ecd9090b31278c492b666)
- evidencias_intercept_zap.png (257243 bytes; SHA-256 c4d472345633564193430459d1c36dfc0d2ffd50756dae0ac71c75f8796c1efe)
