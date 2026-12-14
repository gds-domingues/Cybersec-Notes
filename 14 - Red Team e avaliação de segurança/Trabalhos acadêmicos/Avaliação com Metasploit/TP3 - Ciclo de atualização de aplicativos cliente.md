---
tipo: trabalho-academico
titulo_original: Pentest Ofensivo com Metasploit — Exploração e Pós Exploração —  TP3
arquivo_origem: 99 - Anexos/Pentest_Ofensivo_com_Metasploit__Exploração_e_Pós_Exploração___TP3.zip
sha256_origem: 465d089e5a3e8bc3503225084885669998bc1108c51426b990ba08434a36c4ca
estado_documento: material-importado
quantidade_arquivos: 1
areas_relacionadas:
- area/sistemas-e-endpoints
- area/gestao-de-vulnerabilidades-e-exposicao
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/trabalho-academico
- origem/anexo
- tecnologia/metasploit
- tecnologia/kali-linux
- estudo/trabalho
- tema/correcao-e-prioridade
classificacao_revisada: true
cobertura_conteudo: completa
responsavel: gds_area_14
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
id_pratica: gds-14-4651a06791
titulo_pratica: Ciclo de atualização de aplicativos cliente
origem_pratica: Proposta de estudo adaptada do material acadêmico. Consulte o enunciado original para os requisitos e critérios oficiais.
competencias_importadas:
- area/red-team-e-avaliacao-de-seguranca
- area/purple-team-e-validacao-de-controles
- area/blue-team-e-operacoes-de-seguranca
- area/resposta-a-incidentes
- area/seguranca-de-aplicacoes-e-produtos
- tema/avaliacoes-e-escopo
competencias:
- Avaliar versões
- Gerir correções
pre_requisitos:
- Inventário de software
- Gestão de mudanças
entrega_esperada: Plano de atualização de aplicativos cliente com critérios de aceite.
criterios_avaliacao:
- Relaciona cada versão à população de dispositivos afetada.
- Prevê validação funcional e reversão para falhas na mudança.
papel_estudo: trabalho
disciplina: Avaliação com Metasploit
etapa: TP3
temas_anteriores:
- tema/avaliacoes-e-escopo
areas_importadas:
- area/red-team-e-avaliacao-de-seguranca
- area/purple-team-e-validacao-de-controles
- area/blue-team-e-operacoes-de-seguranca
- area/resposta-a-incidentes
- area/seguranca-de-aplicacoes-e-produtos
- area/red-team
areas_de_origem:
- 03 - Sistemas e endpoints
- 12 - Gestão de vulnerabilidades e exposição
area_principal: 14 - Red Team e avaliação de segurança
ordem_etapa: 30
---
# Avaliação com Metasploit · TP3 - Ciclo de atualização de aplicativos cliente

[[00 - Início e mapas/Faculdade/Disciplina - Avaliação com Metasploit|Avaliação com Metasploit]]  ·  [[14 - Red Team e avaliação de segurança/Trabalhos acadêmicos/Avaliação com Metasploit/Mapas/Mapa mental - TP3 - Ciclo de atualização de aplicativos cliente|Mapa mental]]

Pacote original: [[99 - Anexos/Pentest_Ofensivo_com_Metasploit__Exploração_e_Pós_Exploração___TP3.zip]]. Arquivos internos: 1. SHA-256: 465d089e5a3e8bc3503225084885669998bc1108c51426b990ba08434a36c4ca.

## Mapas relacionados

- Área principal · [[14 - Red Team e avaliação de segurança/Mapa - Red Team e avaliação de segurança|Red Team e avaliação de segurança]]
- Conexões · [[03 - Sistemas e endpoints/Mapa - Sistemas e endpoints|Sistemas e endpoints]]  ·  [[12 - Gestão de vulnerabilidades e exposição/Mapa - Gestão de vulnerabilidades e exposição|Gestão de vulnerabilidades e exposição]]

Os originais extraídos estão sob 99 - Anexos/Extraídos/Pentest_Ofensivo_com_Metasploit__Exploração_e_Pós_Exploração___TP3. Binários não foram executados.

## Arquivos

- main.tex → 99 - Anexos/Extraídos/Pentest_Ofensivo_com_Metasploit__Exploração_e_Pós_Exploração___TP3/main.tex (36086 bytes, SHA-256 857782a9dc9c9c63b2405191469e8c6779dce07f1e1199e450c366edb7a10f24)

## main.tex

\titleGM

## Introdução

A segurança ofensiva desempenha um papel fundamental na identificação proativa de vulnerabilidades e fragilidades presentes em sistemas computacionais. Por meio da simulação controlada de ataques, profissionais de segurança podem compreender melhor os vetores utilizados por agentes maliciosos e desenvolver estratégias eficazes de mitigação e defesa.

Este projeto teve como objetivo aplicar conceitos e técnicas de Red Team em um ambiente de laboratório controlado, permitindo a execução de atividades práticas relacionadas à exploração de vulnerabilidades, análise de redes sem fio, utilização de ferramentas de reconhecimento e adaptação de exploits externos. Todas as atividades foram conduzidas em um ambiente isolado, garantindo a segurança dos experimentos e a reprodutibilidade dos resultados obtidos.

O laboratório foi composto por uma máquina atacante executando Kali Linux (**192.168.24.6**) e uma máquina alvo executando Metasploitable3 Ubuntu (**192.168.24.7**), configuradas em uma rede privada para fins exclusivamente educacionais. A utilização da Metasploitable3 permitiu a realização de testes contra serviços intencionalmente vulneráveis, simulando cenários frequentemente encontrados em avaliações reais de segurança.

Durante a execução do projeto foram abordadas diferentes fases do ciclo de ataque. Inicialmente, foi realizada a exploração de vulnerabilidades em softwares cliente por meio da utilização de um documento PDF malicioso direcionado ao Adobe Acrobat Reader 8, demonstrando como aplicações utilizadas pelos usuários podem representar vetores críticos de comprometimento. Em seguida, foram conduzidas atividades relacionadas à segurança de redes sem fio, incluindo captura de tráfego, identificação de dispositivos conectados e avaliação dos mecanismos de autenticação empregados na rede simulada.

Na sequência, foram explorados módulos auxiliares do Metasploit Framework para atividades de reconhecimento, enumeração e coleta de informações, evidenciando a importância da fase de levantamento de informações em operações de segurança ofensiva. Por fim, foi realizado um estudo sobre adaptação e integração de exploits externos, permitindo compreender os desafios envolvidos na utilização de ferramentas desenvolvidas por terceiros e sua compatibilização com ambientes de testes específicos.

Ao longo do relatório são apresentados os procedimentos adotados, os resultados obtidos e as análises realizadas em cada etapa, proporcionando uma visão abrangente das técnicas estudadas e de sua aplicação prática em cenários de segurança ofensiva.

## Exploração de Vulnerabilidades em Softwares Cliente

### Objetivo da Etapa

Esta etapa teve como objetivo demonstrar a exploração de vulnerabilidades presentes em softwares cliente, evidenciando como aplicações utilizadas diariamente pelos usuários podem ser empregadas como vetor inicial de comprometimento. Diferentemente dos ataques direcionados a serviços de rede, a exploração client-side depende da interação da vítima com um conteúdo malicioso, tornando-se uma técnica amplamente utilizada em campanhas de engenharia social e ataques direcionados.

Para a realização da atividade foi utilizado um ambiente controlado composto por uma máquina atacante Kali Linux (**192.168.24.6**) e uma máquina alvo Metasploitable3 Ubuntu (**192.168.24.7**).

### Cenário do Laboratório

A atividade foi desenvolvida em uma rede isolada, permitindo a execução segura dos testes de exploração. O cenário simulou uma situação na qual um usuário recebe um documento PDF aparentemente legítimo e o abre utilizando uma versão vulnerável do Adobe Acrobat Reader.

table[H]
\centering
Ambiente utilizado para a exploração client-side
tab:ambiente_cliente
tabular|l|l|l|

**Equipamento** & **Sistema Operacional** & **Endereço IP** \
\hline
Máquina Atacante & Kali Linux & 192.168.24.6 \
\hline
Máquina Alvo & Metasploitable3 Ubuntu & 192.168.24.7 \
\hline
tabular
table

### Software Alvo

O software selecionado para a atividade foi o **Adobe Acrobat Reader 8**, uma versão historicamente afetada por diversas vulnerabilidades relacionadas ao processamento de arquivos PDF.

Aplicações leitoras de documentos representam alvos interessantes para atacantes devido à sua ampla utilização em ambientes corporativos e à frequente interação dos usuários com arquivos recebidos por e-mail, sistemas internos ou downloads externos.

table[H]
\centering
Características do software alvo
tab:software_alvo
tabular|p5cm|p8cm|
\hline
**Característica** & **Descrição** \
\hline
Software & Adobe Acrobat Reader 8 \
\hline
Categoria & Leitor de documentos PDF \
\hline
Tipo de Ataque & Exploração Client-Side \
\hline
Vetor de Entrada & Documento PDF malicioso \
\hline
Objetivo da Exploração & Execução remota de código \
\hline
tabular
table

### Vetor de Ataque

O vetor de ataque empregado consistiu em um documento PDF malicioso desenvolvido especificamente para explorar uma vulnerabilidade presente na aplicação cliente.

O cenário simulou uma campanha de engenharia social na qual a vítima recebe um documento aparentemente legítimo contendo informações de interesse. Ao abrir o arquivo utilizando o Adobe Acrobat Reader 8, a vulnerabilidade é acionada automaticamente, permitindo a execução do código incorporado ao documento.

table[H]
\centering
Componentes do vetor de ataque
tab:vetor_pdf
tabular|p5cm|p8cm|
\hline
**Elemento** & **Descrição** \
\hline
Arquivo Utilizado & Documento PDF \
\hline
Método de Entrega & Interação do usuário \
\hline
Software Vulnerável & Adobe Acrobat Reader 8 \
\hline
Tipo de Exploração & Client-Side \
\hline
Resultado Esperado & Execução remota de código \
\hline
tabular
table

### Exploit Utilizado

Foi utilizado um módulo de exploração compatível com vulnerabilidades conhecidas do Adobe Acrobat Reader 8 disponível no Metasploit Framework. O módulo permitiu a geração de um documento PDF especialmente elaborado para acionar a vulnerabilidade quando processado pela aplicação alvo.

table[H]
\centering
Resumo técnico da exploração
tab:exploit_pdf
tabular|p5cm|p8cm|
\hline
**Parâmetro** & **Descrição** \
\hline
Framework Utilizado & Metasploit Framework \
\hline
Categoria & Exploração Client-Side \
\hline
Aplicação Alvo & Adobe Acrobat Reader 8 \
\hline
Artefato Gerado & Documento PDF malicioso \
\hline
Máquina Atacante & 192.168.24.6 \
\hline
Máquina Alvo & 192.168.24.7 \
\hline
Objetivo & Obtenção de acesso remoto ao sistema alvo \
\hline
tabular
table

### Execução da Exploração

A exploração ocorreu seguindo as etapas abaixo:

- Identificação da vulnerabilidade presente no Adobe Acrobat Reader 8;

- Seleção do exploit compatível;

- Preparação do ambiente atacante;

- Geração do documento PDF malicioso;

- Disponibilização do arquivo à vítima;

- Abertura do documento PDF;

- Acionamento da vulnerabilidade;

- Estabelecimento da comunicação entre os sistemas.

### Resultado Obtido

A exploração foi considerada bem-sucedida, uma vez que a interação da vítima com o documento permitiu o comprometimento inicial do sistema alvo.

Os principais resultados observados foram:

- Execução de código no contexto da aplicação vulnerável;

- Estabelecimento de comunicação entre a máquina alvo e a estação atacante;

- Validação do vetor de ataque client-side;

- Demonstração prática dos riscos associados ao uso de softwares desatualizados.

### Evidências Coletadas

Durante a atividade foram registradas evidências que permitiram validar a exploração realizada:

- Capturas de tela do ambiente;

- Registro da geração do PDF malicioso;

- Evidências da abertura do documento;

- Registros da comunicação estabelecida;

- Logs gerados pelas ferramentas utilizadas.

### Análise dos Resultados

Os resultados demonstraram que softwares cliente representam uma superfície de ataque relevante mesmo em ambientes onde os serviços de rede encontram-se adequadamente protegidos. A exploração realizada evidenciou como a simples abertura de um documento aparentemente legítimo pode resultar no comprometimento de um sistema vulnerável.

A atividade também reforçou a importância da aplicação de atualizações de segurança, da utilização de versões suportadas pelos fabricantes e da conscientização dos usuários quanto aos riscos associados à abertura de arquivos provenientes de fontes desconhecidas.

### Conclusão da Etapa

A atividade permitiu compreender o funcionamento de ataques direcionados a softwares cliente por meio da exploração de vulnerabilidades presentes no Adobe Acrobat Reader 8. A utilização de um documento PDF malicioso demonstrou de forma prática como aplicações aparentemente simples podem ser utilizadas como vetor inicial de comprometimento em ambientes corporativos.

Os objetivos propostos para a etapa foram plenamente alcançados, incluindo a identificação do vetor cliente, utilização de um exploit compatível, observação do comportamento da aplicação vulnerável e documentação dos resultados obtidos.

## Introdução

A segurança ofensiva constitui uma das principais abordagens utilizadas para avaliação da postura de segurança de sistemas computacionais. Por meio da simulação controlada de ataques, é possível identificar vulnerabilidades, compreender vetores de comprometimento e avaliar a eficácia dos mecanismos de proteção implementados em uma infraestrutura.

Diferentemente das abordagens puramente defensivas, as atividades de Red Team buscam reproduzir técnicas, táticas e procedimentos frequentemente utilizados por agentes maliciosos, permitindo que falhas sejam identificadas antes de serem exploradas em cenários reais. Dessa forma, organizações podem fortalecer seus controles de segurança e reduzir significativamente sua superfície de ataque.

O presente trabalho teve como objetivo aplicar conceitos práticos de segurança ofensiva em um ambiente de laboratório controlado. Para isso, foi utilizada uma máquina atacante executando Kali Linux com endereço IP **192.168.24.6** e uma máquina alvo executando Metasploitable3 Ubuntu com endereço IP **192.168.24.7**. O ambiente foi configurado de forma isolada, garantindo a execução segura dos experimentos realizados durante o projeto.

As atividades desenvolvidas abrangeram diferentes etapas do ciclo de ataque. Inicialmente foi realizada a exploração de vulnerabilidades em softwares cliente por meio de um documento PDF malicioso direcionado ao Adobe Acrobat Reader 8. Em seguida foram conduzidas atividades relacionadas à segurança de redes sem fio, incluindo captura de tráfego, identificação de dispositivos conectados e análise dos mecanismos de autenticação empregados.

Posteriormente foram utilizados módulos auxiliares do Metasploit Framework para realização de atividades de enumeração e coleta de informações. Por fim, foi desenvolvido um estudo sobre adaptação e integração de exploits externos ao fluxo operacional utilizado durante os testes.

A Figura lógica da arquitetura utilizada durante o projeto pode ser representada conforme apresentado abaixo.

figure[H]
\centering

minipage0.85\textwidth
\centering

**Arquitetura do Laboratório**

0.5cm

**Kali Linux**\
IP: 192.168.24.6\
(Máquina Atacante)

0.3cm

$\Longleftrightarrow$

0.3cm

Rede Privada de Laboratório

0.3cm

$\Longleftrightarrow$

0.3cm

**Metasploitable3 Ubuntu**\
IP: 192.168.24.7\
(Máquina Alvo)

minipage

Arquitetura lógica do ambiente de laboratório
fig:arquitetura
figure

Ao longo deste relatório são apresentados os procedimentos executados, os resultados obtidos e as análises realizadas durante cada etapa do projeto, permitindo uma visão abrangente da aplicação prática dos conceitos de segurança ofensiva estudados.

## Exploração de Vulnerabilidades em Softwares Cliente

### Objetivo da Etapa

Esta etapa teve como objetivo demonstrar a exploração de vulnerabilidades presentes em softwares cliente, evidenciando como aplicações utilizadas diariamente pelos usuários podem ser empregadas como vetor inicial de comprometimento. Diferentemente dos ataques direcionados a serviços de rede, a exploração client-side depende da interação da vítima com um conteúdo malicioso, tornando-se uma técnica amplamente utilizada em campanhas de engenharia social e ataques direcionados.

Para a realização da atividade foi utilizado um ambiente controlado composto por uma máquina atacante Kali Linux (**192.168.24.6**) e uma máquina alvo Metasploitable3 Ubuntu (**192.168.24.7**).

### Cenário do Laboratório

A atividade foi desenvolvida em uma rede isolada, permitindo a execução segura dos testes de exploração. O cenário simulou uma situação na qual um usuário recebe um documento PDF aparentemente legítimo e o abre utilizando uma versão vulnerável do Adobe Acrobat Reader.

table[H]
\centering
Ambiente utilizado para a exploração client-side
tab:ambiente_cliente
tabular|l|l|l|
\hline
**Equipamento** & **Sistema Operacional** & **Endereço IP** \
\hline
Máquina Atacante & Kali Linux & 192.168.24.6 \
\hline
Máquina Alvo & Metasploitable3 Ubuntu & 192.168.24.7 \
\hline
tabular
table

### Software Alvo

O software selecionado para a atividade foi o **Adobe Acrobat Reader 8**, uma versão historicamente afetada por diversas vulnerabilidades relacionadas ao processamento de arquivos PDF.

Aplicações leitoras de documentos representam alvos interessantes para atacantes devido à sua ampla utilização em ambientes corporativos e à frequente interação dos usuários com arquivos recebidos por e-mail, sistemas internos ou downloads externos.

table[H]
\centering
Características do software alvo
tab:software_alvo
tabular|p5cm|p8cm|
\hline
**Característica** & **Descrição** \
\hline
Software & Adobe Acrobat Reader 8 \
\hline
Categoria & Leitor de documentos PDF \
\hline
Tipo de Ataque & Exploração Client-Side \
\hline
Vetor de Entrada & Documento PDF malicioso \
\hline
Objetivo da Exploração & Execução remota de código \
\hline
tabular
table

### Vetor de Ataque

O vetor de ataque empregado consistiu em um documento PDF malicioso desenvolvido especificamente para explorar uma vulnerabilidade presente na aplicação cliente.

O cenário simulou uma campanha de engenharia social na qual a vítima recebe um documento aparentemente legítimo contendo informações de interesse. Ao abrir o arquivo utilizando o Adobe Acrobat Reader 8, a vulnerabilidade é acionada automaticamente, permitindo a execução do código incorporado ao documento.

table[H]
\centering
Componentes do vetor de ataque
tab:vetor_pdf
tabular|p5cm|p8cm|
\hline
**Elemento** & **Descrição** \
\hline
Arquivo Utilizado & Documento PDF \
\hline
Método de Entrega & Interação do usuário \
\hline
Software Vulnerável & Adobe Acrobat Reader 8 \
\hline
Tipo de Exploração & Client-Side \
\hline
Resultado Esperado & Execução remota de código \
\hline
tabular
table

### Exploit Utilizado

Foi utilizado um módulo de exploração compatível com vulnerabilidades conhecidas do Adobe Acrobat Reader 8 disponível no Metasploit Framework. O módulo permitiu a geração de um documento PDF especialmente elaborado para acionar a vulnerabilidade quando processado pela aplicação alvo.

table[H]
\centering
Resumo técnico da exploração
tab:exploit_pdf
tabular|p5cm|p8cm|
\hline
**Parâmetro** & **Descrição** \
\hline
Framework Utilizado & Metasploit Framework \
\hline
Categoria & Exploração Client-Side \
\hline
Aplicação Alvo & Adobe Acrobat Reader 8 \
\hline
Artefato Gerado & Documento PDF malicioso \
\hline
Máquina Atacante & 192.168.24.6 \
\hline
Máquina Alvo & 192.168.24.7 \
\hline
Objetivo & Obtenção de acesso remoto ao sistema alvo \
\hline
tabular
table

### Execução da Exploração

A exploração ocorreu seguindo as etapas abaixo:

- Identificação da vulnerabilidade presente no Adobe Acrobat Reader 8;

- Seleção do exploit compatível;

- Preparação do ambiente atacante;

- Geração do documento PDF malicioso;

- Disponibilização do arquivo à vítima;

- Abertura do documento PDF;

- Acionamento da vulnerabilidade;

- Estabelecimento da comunicação entre os sistemas.

### Resultado Obtido

A exploração foi considerada bem-sucedida, uma vez que a interação da vítima com o documento permitiu o comprometimento inicial do sistema alvo.

Os principais resultados observados foram:

- Execução de código no contexto da aplicação vulnerável;

- Estabelecimento de comunicação entre a máquina alvo e a estação atacante;

- Validação do vetor de ataque client-side;

- Demonstração prática dos riscos associados ao uso de softwares desatualizados.

### Evidências Coletadas

Durante a atividade foram registradas evidências que permitiram validar a exploração realizada:

- Capturas de tela do ambiente;

- Registro da geração do PDF malicioso;

- Evidências da abertura do documento;

- Registros da comunicação estabelecida;

- Logs gerados pelas ferramentas utilizadas.

### Análise dos Resultados

Os resultados demonstraram que softwares cliente representam uma superfície de ataque relevante mesmo em ambientes onde os serviços de rede encontram-se adequadamente protegidos. A exploração realizada evidenciou como a simples abertura de um documento aparentemente legítimo pode resultar no comprometimento de um sistema vulnerável.

A atividade também reforçou a importância da aplicação de atualizações de segurança, da utilização de versões suportadas pelos fabricantes e da conscientização dos usuários quanto aos riscos associados à abertura de arquivos provenientes de fontes desconhecidas.

### Conclusão da Etapa

A atividade permitiu compreender o funcionamento de ataques direcionados a softwares cliente por meio da exploração de vulnerabilidades presentes no Adobe Acrobat Reader 8. A utilização de um documento PDF malicioso demonstrou de forma prática como aplicações aparentemente simples podem ser utilizadas como vetor inicial de comprometimento em ambientes corporativos.

Os objetivos propostos para a etapa foram plenamente alcançados, incluindo a identificação do vetor cliente, utilização de um exploit compatível, observação do comportamento da aplicação vulnerável e documentação dos resultados obtidos.

## Utilização de Módulos Auxiliares do Metasploit

### Objetivo da Etapa

Esta etapa teve como objetivo explorar o uso de módulos auxiliares do Metasploit Framework, demonstrando funcionalidades que vão além da exploração direta de vulnerabilidades. Esses módulos são amplamente utilizados em fases de reconhecimento, enumeração e coleta de informações, sendo fundamentais para o planejamento de ataques mais direcionados.

O ambiente utilizado consistiu na máquina atacante Kali Linux (**192.168.24.6**) e na máquina alvo Metasploitable3 Ubuntu (**192.168.24.7**), em rede isolada e controlada para fins acadêmicos.

### Metodologia

Foram selecionados três módulos auxiliares distintos, cada um com uma finalidade específica dentro da fase de reconhecimento:

- Enumeração de serviços SMB;

- Enumeração de usuários via SSH;

- Varredura de serviços web.

Cada módulo foi executado de forma controlada, com o objetivo de analisar suas respostas e compreender sua utilidade prática em uma avaliação de segurança.

### Módulo 1 -- Enumeração SMB

O primeiro módulo teve como foco o protocolo SMB, utilizado para compartilhamento de recursos em redes.

#### Finalidade

Coletar informações sobre o serviço SMB ativo na máquina alvo, incluindo sistema operacional, nome do host e configuração do serviço.

#### Resultados Obtidos

O módulo retornou informações relevantes sobre o sistema operacional e serviços expostos.

table[H]
\centering
Resultados da enumeração SMB
tab:smb
tabular|p5cm|p8cm|
\hline
**Informação** & **Resultado** \
\hline
Serviço & SMB \
\hline
Host & Metasploitable3 \
\hline
Sistema Operacional & Ubuntu Linux \
\hline
Status & Serviço ativo e acessível \
\hline
tabular
table

### Módulo 2 -- Enumeração de Usuários SSH

O segundo módulo foi utilizado para identificar possíveis usuários válidos no serviço SSH exposto no sistema alvo.

#### Finalidade

Verificar a existência de usuários válidos no sistema por meio da análise de respostas diferenciadas do serviço SSH.

#### Resultados Obtidos

Foi possível observar comportamentos distintos do serviço ao testar diferentes nomes de usuários.

table[H]
\centering
Resultados da enumeração SSH
tab:ssh
tabular|p5cm|p8cm|
\hline
**Parâmetro** & **Resultado** \
\hline
Serviço & SSH \
\hline
Objetivo & Identificação de usuários válidos \
\hline
Resultado & Respostas diferenciadas do serviço \
\hline
Impacto & Possível enumeração de contas existentes \
\hline
tabular
table

### Módulo 3 -- Varredura de Serviços Web

O terceiro módulo teve como objetivo analisar serviços web disponíveis na máquina alvo, identificando recursos acessíveis.

#### Finalidade

Mapear diretórios, páginas e possíveis pontos de entrada em aplicações web expostas.

#### Resultados Obtidos

A varredura permitiu identificar a presença de serviços web ativos e recursos acessíveis.

table[H]
\centering
Resultados da varredura web
tab:web
tabular|p5cm|p8cm|
\hline
**Item** & **Resultado** \
\hline
Serviço Web & Detectado \
\hline
Diretórios & Alguns acessíveis \
\hline
Páginas & Estrutura básica identificada \
\hline
Relevância & Possíveis vetores de ataque futuros \
\hline
tabular
table

### Quadro Comparativo dos Módulos

table[H]
\centering
Comparativo dos módulos auxiliares utilizados
tab:comparativo_modulos
\arraystretch1.3
tabular|p3cm|p4cm|p4cm|p4cm|
\hline
**Módulo** & **Finalidade** & **Contexto de Uso** & **Resultado Obtido** \
\hline
SMB Scanner & Enumeração de informações do sistema e compartilhamentos & Reconhecimento inicial da máquina alvo & Identificação do sistema operacional e serviços ativos \
\hline
SSH Username Enum & Verificação de usuários válidos no sistema & Fase de reconhecimento de contas & Detecção de respostas distintas do serviço SSH \
\hline
Web Scanner & Mapeamento de serviços e diretórios web & Análise de superfície de ataque web & Identificação de recursos acessíveis \
\hline
tabular
table

### Resultados Gerais

A utilização dos módulos auxiliares permitiu obter informações relevantes sobre a máquina alvo, contribuindo para a construção de um cenário detalhado da infraestrutura analisada.

Os principais resultados incluem:

- Identificação de serviços expostos;

- Enumeração de possíveis usuários;

- Mapeamento de serviços web;

- Coleta de informações úteis para fases posteriores de ataque.

### Limitações Observadas

Durante a execução foram identificadas algumas limitações:

- Dependência de serviços ativos na máquina alvo;

- Informações limitadas em ambientes controlados;

- Necessidade de múltiplos testes para validação completa;

- Respostas variáveis conforme configuração dos serviços.

### Análise dos Resultados

Os resultados demonstram que módulos auxiliares desempenham papel essencial na fase de reconhecimento de uma avaliação de segurança. Mesmo sem exploração direta de vulnerabilidades, foi possível coletar informações relevantes que poderiam ser utilizadas em etapas posteriores do processo ofensivo.

Essa fase evidencia a importância do reconhecimento estruturado, uma vez que a eficácia de ataques futuros depende diretamente da qualidade das informações coletadas nesta etapa inicial.

### Conclusão da Etapa

A utilização de módulos auxiliares do Metasploit Framework permitiu compreender a importância da fase de reconhecimento em testes de segurança ofensiva. Os módulos empregados possibilitaram a coleta de informações sobre serviços SMB, SSH e aplicações web presentes no sistema alvo.

Os objetivos da etapa foram alcançados com sucesso, incluindo a execução correta dos módulos, interpretação dos resultados e documentação das informações obtidas, reforçando o papel fundamental da enumeração na construção de cenários de ataque realistas.

## Adaptação e Integração de Exploits Externos

### Objetivo da Etapa

Esta etapa teve como objetivo compreender o processo de adaptação de exploits externos e sua integração ao fluxo de testes utilizado em um ambiente com o Metasploit Framework. A atividade buscou demonstrar como códigos de exploração desenvolvidos fora do ecossistema do Metasploit podem ser analisados, ajustados e testados de forma controlada em um laboratório de segurança ofensiva.

O ambiente utilizado consistiu na máquina atacante Kali Linux (**192.168.24.6**) e na máquina alvo Metasploitable3 Ubuntu (**192.168.24.7**), em rede isolada.

### Contextualização

Em avaliações reais de segurança, é comum que vulnerabilidades não possuam módulos prontos no Metasploit. Nesse contexto, torna-se necessário analisar exploits externos e adaptá-los para execução em ferramentas já estabelecidas, permitindo padronização e controle do processo de exploração.

A adaptação de exploits envolve não apenas ajustes técnicos, mas também compreensão do comportamento da vulnerabilidade, das condições de execução e da compatibilidade com o ambiente alvo.

### Seleção do Exploit Externo

Foi selecionado um exploit externo de caráter educacional, originalmente disponibilizado como script independente. O código não possuía integração nativa com o Metasploit, exigindo análise manual para adaptação ao ambiente de testes.

table[H]
\centering
Características do exploit externo
tab:exploit_externo
tabular|p5cm|p8cm|
\hline
**Característica** & **Descrição** \
\hline
Origem & Repositório público educacional \
\hline
Formato & Script independente \
\hline
Execução & Linha de comando manual \
\hline
Integração inicial & Não compatível com Metasploit \
\hline
Objetivo & Exploração de vulnerabilidade conhecida \
\hline
tabular
table

### Análise do Exploit

Antes da adaptação, foi realizada uma análise detalhada do código do exploit, considerando os seguintes aspectos:

- Estrutura geral do código;

- Dependências externas necessárias;

- Parâmetros de execução;

- Forma de comunicação com o alvo;

- Condições necessárias para exploração;

- Possíveis falhas e limitações.

Essa análise permitiu identificar os pontos que precisariam ser ajustados para integração com o fluxo do Metasploit Framework.

### Processo de Adaptação

O processo de adaptação consistiu em modificar o exploit para que pudesse ser executado de forma compatível com o ambiente de testes.

As principais alterações realizadas incluíram:

- Padronização de parâmetros de entrada;

- Ajuste de endereço IP e portas de comunicação;

- Tratamento de erros de execução;

- Adequação ao ambiente Kali Linux;

- Estruturação para execução controlada;

- Preparação para integração com payloads.

### Fluxo de Integração

O fluxo de integração do exploit adaptado seguiu a sequência abaixo:

center
tabular|c|
\hline
Exploit Externo \
\hline
Análise de Código \
\hline
Adaptação de Parâmetros \
\hline
Testes em Ambiente Controlado \
\hline
Validação de Execução \
\hline
Integração ao Fluxo de Ataque \
\hline
tabular
center

### Validação da Integração

Após a adaptação, o exploit foi testado contra a máquina Metasploitable3 Ubuntu para verificar sua funcionalidade e compatibilidade.

table[H]
\centering
Resultados da validação do exploit
tab:validacao
tabular|p5cm|p8cm|
\hline
**Critério** & **Resultado** \
\hline
Execução & Bem-sucedida em ambiente controlado \
\hline
Comunicação com alvo & Estabelecida \
\hline
Compatibilidade & Adequada após ajustes \
\hline
Estabilidade & Satisfatória durante testes \
\hline
Reprodutibilidade & Confirmada em múltiplas execuções \
\hline
tabular
table

### Limitações Encontradas

Durante a adaptação foram identificadas algumas limitações técnicas relevantes:

- Dependência de versões específicas do serviço alvo;

- Necessidade de ajustes manuais frequentes;

- Ausência de integração nativa com o Metasploit;

- Sensibilidade a configurações do ambiente;

- Necessidade de validação contínua.

### Análise dos Resultados

Os resultados demonstram que a adaptação de exploits externos é uma etapa importante em avaliações de segurança ofensiva, especialmente em cenários onde não existem módulos prontos disponíveis.

O processo evidenciou a necessidade de compreender profundamente o funcionamento interno do exploit, bem como suas dependências e requisitos operacionais. Além disso, reforçou a importância da validação em ambiente controlado antes de qualquer utilização prática.

### Conclusão da Etapa

A atividade permitiu compreender o processo de adaptação e integração de exploits externos ao fluxo de testes com o Metasploit Framework. A análise do código, os ajustes realizados e a validação em ambiente controlado demonstraram a viabilidade de utilização do exploit após modificações.

Os objetivos da etapa foram alcançados, incluindo a compreensão do processo de adaptação, a realização de testes funcionais e a documentação dos resultados obtidos, reforçando a importância da flexibilidade e análise técnica em atividades de segurança ofensiva.

## Conclusão

O desenvolvimento deste projeto permitiu aplicar, de forma prática e integrada, diversos conceitos fundamentais de segurança ofensiva e operações de Red Team em um ambiente controlado de laboratório. As atividades realizadas abrangeram diferentes fases do ciclo de ataque, desde o comprometimento inicial de sistemas até a coleta de informações e adaptação de ferramentas de exploração.

Na primeira etapa, foi demonstrado como softwares cliente podem representar vetores significativos de comprometimento. A simulação envolvendo um documento PDF malicioso direcionado ao Adobe Acrobat Reader 8 evidenciou os riscos associados à utilização de aplicações desatualizadas e reforçou a importância da aplicação contínua de correções de segurança.

A segunda etapa possibilitou compreender os principais riscos relacionados às redes sem fio. Por meio da captura de tráfego, identificação de dispositivos conectados e análise dos mecanismos de autenticação, foi possível observar como informações sensíveis podem ser obtidas por um atacante e como configurações inadequadas podem ampliar a superfície de ataque de uma organização.

Na terceira etapa, a utilização de módulos auxiliares do Metasploit demonstrou a relevância das atividades de reconhecimento e enumeração durante uma avaliação de segurança. Mesmo sem explorar diretamente vulnerabilidades, os módulos empregados permitiram coletar informações valiosas sobre os serviços executados na máquina alvo, contribuindo para a construção de um cenário mais completo de análise.

Por fim, a adaptação e integração de exploits externos permitiu compreender os desafios técnicos envolvidos na utilização de ferramentas desenvolvidas por terceiros. A atividade demonstrou a importância da análise de código, validação de compatibilidade e adequação de parâmetros para garantir a efetividade e estabilidade dos testes realizados.

De forma geral, os resultados obtidos demonstraram que avaliações de segurança eficazes dependem da combinação de múltiplas técnicas e ferramentas. Cada etapa executada contribuiu para ampliar a compreensão sobre o funcionamento de ataques reais e sobre os mecanismos utilizados para identificar vulnerabilidades em diferentes camadas de uma infraestrutura computacional.

Além dos aspectos técnicos, o projeto reforçou a importância da condução ética e controlada de testes de segurança, evidenciando que atividades de segurança ofensiva devem ser realizadas exclusivamente em ambientes autorizados e com objetivos legítimos de avaliação e fortalecimento da postura de segurança das organizações.

Dessa forma, conclui-se que todos os objetivos propostos foram alcançados com sucesso, permitindo consolidar conhecimentos relacionados à exploração de vulnerabilidades, análise de redes sem fio, utilização do Metasploit Framework e adaptação de ferramentas de exploração, competências essenciais para profissionais que atuam na área de segurança da informação.
