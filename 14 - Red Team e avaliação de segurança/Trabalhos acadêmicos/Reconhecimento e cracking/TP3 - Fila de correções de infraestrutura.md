---
tipo: trabalho-academico
titulo_original: Reconhecimento e Cracking — OSINT — Nmap — Nessus e Hashcat —  TP3
arquivo_origem: 99 - Anexos/Reconhecimento_e_Cracking__OSINT__Nmap__Nessus_e_Hashcat___TP3.zip
sha256_origem: bde131dfdfa4b4799ec047758dcbbaa6b865d17d6d657ebd64e2fc6b682aab48
estado_documento: material-importado
quantidade_arquivos: 1
areas_relacionadas:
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
id_pratica: gds-14-5014e729b6
titulo_pratica: Fila de correções de infraestrutura
origem_pratica: Proposta de estudo adaptada do material acadêmico. Consulte o enunciado original para os requisitos e critérios oficiais.
competencias_importadas:
- area/red-team-e-avaliacao-de-seguranca
- area/purple-team-e-validacao-de-controles
- area/blue-team-e-operacoes-de-seguranca
- area/resposta-a-incidentes
- area/seguranca-de-aplicacoes-e-produtos
- tema/seguranca-web
- tema/avaliacao-de-exposicao
- tema/fontes-abertas
competencias:
- Avaliar criticidade
- Planejar remediação
pre_requisitos:
- Ciclo de correções
- Inventário de serviços
entrega_esperada: Fila priorizada de achados históricos com prazos e dependências.
criterios_avaliacao:
- Explica a diferença entre gravidade técnica e prioridade local.
- Define uma evidência de correção para cada pendência.
papel_estudo: trabalho
disciplina: Reconhecimento e cracking
etapa: TP3
temas_anteriores:
- tema/seguranca-web
- tema/avaliacao-de-exposicao
- tema/fontes-abertas
areas_importadas:
- area/red-team-e-avaliacao-de-seguranca
- area/purple-team-e-validacao-de-controles
- area/blue-team-e-operacoes-de-seguranca
- area/resposta-a-incidentes
- area/seguranca-de-aplicacoes-e-produtos
- area/red-team
areas_de_origem:
- 12 - Gestão de vulnerabilidades e exposição
area_principal: 14 - Red Team e avaliação de segurança
ordem_etapa: 30
---
# Reconhecimento e cracking · TP3 - Fila de correções de infraestrutura

[[00 - Início e mapas/Faculdade/Disciplina - Reconhecimento e cracking|Reconhecimento e cracking]]  ·  [[14 - Red Team e avaliação de segurança/Trabalhos acadêmicos/Reconhecimento e cracking/Mapas/Mapa mental - TP3 - Fila de correções de infraestrutura|Mapa mental]]

Pacote original: [[99 - Anexos/Reconhecimento_e_Cracking__OSINT__Nmap__Nessus_e_Hashcat___TP3.zip]]. Arquivos internos: 1. SHA-256: bde131dfdfa4b4799ec047758dcbbaa6b865d17d6d657ebd64e2fc6b682aab48.

## Mapas relacionados

- Área principal · [[14 - Red Team e avaliação de segurança/Mapa - Red Team e avaliação de segurança|Red Team e avaliação de segurança]]
- Conexões · [[12 - Gestão de vulnerabilidades e exposição/Mapa - Gestão de vulnerabilidades e exposição|Gestão de vulnerabilidades e exposição]]

Os originais extraídos estão sob 99 - Anexos/Extraídos/Reconhecimento_e_Cracking__OSINT__Nmap__Nessus_e_Hashcat___TP3. Binários não foram executados.

## Arquivos

- main.tex → 99 - Anexos/Extraídos/Reconhecimento_e_Cracking__OSINT__Nmap__Nessus_e_Hashcat___TP3/main.tex (30541 bytes, SHA-256 fb0beae2b30f53a1873d4a584e8d80efb4ab8435c34904cd446fd02115031288)

## main.tex

\titleGM

## Introdução

A segurança da informação é uma área fundamental para a proteção de sistemas computacionais, redes e dados contra acessos não autorizados, falhas de configuração e vulnerabilidades exploráveis. Em ambientes corporativos, a identificação precoce dessas fragilidades é essencial para reduzir riscos operacionais e evitar incidentes de segurança. Nesse contexto, atividades de *Red Team* e testes de segurança ofensiva permitem simular cenários reais de ataque com o objetivo de avaliar o nível de exposição de sistemas e serviços.

O presente trabalho tem como objetivo aplicar técnicas práticas de reconhecimento, enumeração e avaliação de vulnerabilidades em um ambiente controlado de laboratório. Para isso, foi utilizada a máquina vulnerável **Metasploitable3**, configurada propositalmente com diversas falhas de segurança para fins educacionais. A análise foi conduzida a partir de uma máquina **Kali Linux**, utilizando ferramentas amplamente empregadas em testes de segurança.

Inicialmente, foram realizadas varreduras de rede utilizando o **Nmap**, com o objetivo de identificar portas abertas, serviços ativos e protocolos disponíveis no sistema alvo. Em seguida, foi conduzida uma coleta mais detalhada de informações técnicas, incluindo identificação de versões de serviços, sistema operacional e estrutura do ambiente de rede. Posteriormente, foram utilizados scripts do *Nmap Scripting Engine (NSE)* para analisar o comportamento do servidor web presente no sistema, permitindo identificar métodos HTTP habilitados, cabeçalhos de resposta e possíveis configurações inseguras.

Por fim, foi realizada uma avaliação automatizada de vulnerabilidades utilizando a ferramenta **OpenVAS**, com o objetivo de identificar falhas de segurança conhecidas associadas aos serviços detectados durante as etapas anteriores. A análise dos resultados permitiu identificar vulnerabilidades relevantes, avaliar seu impacto potencial e compreender melhor os riscos associados ao ambiente analisado.

Dessa forma, o trabalho busca demonstrar como diferentes ferramentas e técnicas podem ser utilizadas de maneira complementar para realizar uma análise técnica estruturada de segurança em sistemas computacionais.

## Varredura com Nmap

Nesta etapa do trabalho foi realizada uma varredura ativa utilizando a ferramenta **Nmap (Network Mapper)** com o objetivo de identificar portas abertas, serviços em execução e possíveis fragilidades presentes na máquina vulnerável disponibilizada no laboratório. Diferentemente do TP1, onde não houve varredura ativa, nesta atividade o Nmap foi utilizado de forma mais aprofundada para análise técnica dos serviços detectados.

O alvo da análise foi a máquina **Metasploitable3** com endereço IP **192.168.24.7**, conectada na rede virtual do ambiente de testes. A análise foi conduzida com foco em identificar serviços expostos e compreender quais vulnerabilidades potenciais poderiam estar associadas a esses serviços.

### Execução das Varreduras

Inicialmente foi executada uma varredura completa utilizando o Nmap com detecção de serviços e versões. O objetivo foi identificar não apenas as portas abertas, mas também os softwares em execução e suas respectivas versões.

O comando utilizado foi:

```bash
nmap -sS -sV -O -p- 192.168.24.7
```
Onde:

- **-sS**: realiza uma varredura SYN (semi-open scan), mais rápida e discreta.

- **-sV**: identifica versões dos serviços em execução.

- **-O**: tentativa de identificação do sistema operacional.

- **-p-**: varredura em todas as 65535 portas TCP.

Após a execução da varredura, foram identificados diversos serviços ativos na máquina alvo, evidenciando que o sistema foi configurado propositalmente com múltiplas vulnerabilidades para fins educacionais.

### Serviços e Portas Identificados

A Tabela tab:nmap apresenta os principais serviços identificados durante a varredura.

table[H]
\centering
tabular|c|c|c|
\hline
**Porta** & **Serviço** & **Protocolo** 

\hline
21 & FTP & TCP 

22 & SSH & TCP 

80 & HTTP & TCP 

135 & RPC & TCP 

139 & NetBIOS & TCP 

445 & SMB & TCP 

3389 & RDP & TCP 

5985 & WinRM & TCP 

8080 & HTTP Proxy / Web Service & TCP 

\hline
tabular
Principais portas e serviços identificados na máquina alvo
tab:nmap
table

A presença desses serviços indica que o sistema possui múltiplos pontos de interação remota, o que aumenta significativamente a superfície de ataque.

### Análise Técnica dos Serviços

Com base nos resultados obtidos pelo Nmap, foi realizada uma análise preliminar das possíveis fragilidades associadas aos serviços identificados.

- **FTP (porta 21)**  

Serviços FTP frequentemente apresentam vulnerabilidades relacionadas a autenticação fraca ou acesso anônimo. Caso configurado incorretamente, pode permitir acesso a arquivos sensíveis ou upload de conteúdo malicioso.

- **SSH (porta 22)**  

O serviço SSH permite acesso remoto seguro ao sistema. Entretanto, pode ser alvo de ataques de *brute force* caso não exista política de bloqueio ou autenticação baseada em chave.

- **HTTP (porta 80)**  

Serviços web representam uma das superfícies de ataque mais comuns. Vulnerabilidades como:

- SQL Injection

- Cross-Site Scripting (XSS)

- Directory Traversal

- Upload de arquivos maliciosos

podem estar presentes dependendo da aplicação web hospedada.

- **SMB (portas 139 e 445)**

Serviços SMB são historicamente associados a diversas vulnerabilidades críticas em sistemas Windows. Entre os principais riscos estão:

- exploração de falhas como **EternalBlue**

- enumeração de usuários

- compartilhamentos expostos

- execução remota de código

- **RDP (porta 3389)**

O protocolo Remote Desktop permite acesso remoto ao sistema Windows. Quando exposto na rede, pode ser alvo de ataques automatizados de força bruta ou exploração de vulnerabilidades conhecidas.

- **WinRM (porta 5985)**

O Windows Remote Management permite administração remota via PowerShell. Caso credenciais sejam obtidas, esse serviço pode ser utilizado para movimentação lateral e execução de comandos remotos.

### Resumo dos Principais Achados

A Tabela tab:analise apresenta um resumo dos achados identificados durante a análise.

table[H]
\centering
tabular|c|c|p7cm|
\hline
**Serviço** & **Risco** & **Descrição** 

\hline
FTP & Médio & Possibilidade de autenticação fraca ou acesso anônimo. 

\hline
HTTP & Alto & Possíveis vulnerabilidades em aplicações web hospedadas. 

\hline
SMB & Alto & Histórico de falhas críticas exploráveis remotamente. 

\hline
RDP & Médio & Suscetível a ataques de força bruta. 

\hline
WinRM & Médio & Pode permitir execução remota de comandos. 

\hline
SSH & Baixo/Médio & Dependente da política de autenticação. 

\hline
tabular
Resumo das possíveis fragilidades identificadas
tab:analise
table

### Conclusão da Varredura

A varredura realizada com o Nmap permitiu identificar diversos serviços expostos na máquina **192.168.24.7**. A análise demonstrou que a máquina possui uma superfície de ataque extensa, característica comum em ambientes propositalmente vulneráveis como o **Metasploitable3**.

Os resultados obtidos fornecem informações fundamentais para as próximas etapas do processo de *Reconnaissance* e *Enumeration*, permitindo direcionar testes mais específicos para identificação e exploração de vulnerabilidades presentes nos serviços detectados.

## Coleta de Informações Técnicas Detalhadas

Nesta etapa do trabalho foi realizada uma coleta de informações técnicas mais aprofundada sobre a máquina alvo presente no ambiente de laboratório. Diferentemente do TP2, onde a enumeração teve caráter introdutório e voltado principalmente para identificação básica de portas e serviços, nesta atividade buscou-se compreender de forma mais estruturada o ambiente analisado.

A coleta detalhada de informações é uma etapa essencial dentro de metodologias de *Reconnaissance* utilizadas em atividades de *Red Team*. A identificação de versões de serviços, sistema operacional e arquitetura da rede permite direcionar testes posteriores para vulnerabilidades conhecidas e potenciais vetores de exploração.

O alvo analisado foi a máquina **Metasploitable3** com endereço IP **192.168.24.7**.

### Identificação de Versões de Serviços

Para identificar versões específicas dos serviços em execução, foi utilizada a funcionalidade de detecção de versões do **Nmap**. Essa técnica consiste em enviar requisições específicas para os serviços encontrados e analisar as respostas retornadas pelo servidor.

O comando utilizado foi:

```bash
nmap -sV -sC 192.168.24.7
```
Onde:

- **-sV**: identifica a versão dos serviços encontrados.

- **-sC**: executa scripts padrão do Nmap para coleta adicional de informações.

A execução desse comando permitiu identificar versões específicas de diversos serviços, fornecendo dados importantes para análise de segurança.

### Identificação do Sistema Operacional

A identificação do sistema operacional foi realizada utilizando o mecanismo de *OS Detection* do Nmap.

```bash
nmap -O 192.168.24.7
```
Com base na análise de características da pilha TCP/IP e respostas da máquina alvo, o Nmap indicou que o sistema operacional da máquina analisada corresponde a uma versão do **Microsoft Windows Server**, característica compatível com o ambiente do Metasploitable3.

A identificação do sistema operacional é importante pois muitas vulnerabilidades estão diretamente associadas a versões específicas de sistemas operacionais.

### Estrutura de Rede do Ambiente

Durante a análise do laboratório foi observada a seguinte estrutura de rede:

- Máquina do analista: **Kali Linux**

- Máquina alvo vulnerável: **Metasploitable3 (Windows)**

- Tipo de rede virtual: **Host-Only**

- Comunicação direta entre as máquinas dentro da mesma sub-rede.

A Tabela tab:rede apresenta a estrutura observada no ambiente.

table[H]
\centering
tabular|c|c|c|
\hline
**Máquina** & **Sistema Operacional** & **Endereço IP** 

\hline
Kali Linux & Linux & 192.168.24.X 

\hline
Metasploitable3 & Windows Server & 192.168.24.7 

\hline
tabular
Estrutura de rede do laboratório
tab:rede
table

Esse tipo de configuração é comum em ambientes de laboratório, pois permite a realização de testes de segurança de forma isolada, sem interferir em redes externas.

### Tabela de Informações Técnicas Coletadas

Com base nas varreduras realizadas, foi elaborada uma tabela consolidando as principais informações técnicas obtidas durante o processo de enumeração.

table[H]
\centering
tabular|c|c|c|p5cm|
\hline
**Sistema** & **Serviços Ativos** & **Versões Identificadas** & **Observações** 

\hline
Metasploitable3 & FTP (21) & vsftpd / serviço FTP ativo & Possível autenticação fraca ou acesso anônimo. 

\hline
Metasploitable3 & SSH (22) & OpenSSH & Possível alvo de ataques de força bruta. 

\hline
Metasploitable3 & HTTP (80) & IIS / servidor web ativo & Aplicações web podem conter vulnerabilidades. 

\hline
Metasploitable3 & SMB (139,445) & SMB Windows & Possibilidade de enumeração de usuários e exploração de falhas conhecidas. 

\hline
Metasploitable3 & RDP (3389) & Remote Desktop Service & Possível vetor de acesso remoto caso credenciais sejam obtidas. 

\hline
Metasploitable3 & WinRM (5985) & Windows Remote Management & Pode permitir execução remota de comandos via PowerShell. 

\hline
tabular
Informações técnicas coletadas da máquina analisada
tab:info
table

### Importância das Informações Coletadas

A coleta detalhada dessas informações auxilia diretamente na identificação de vulnerabilidades potenciais. Ao conhecer as versões específicas dos serviços e o sistema operacional utilizado, torna-se possível:

- Pesquisar vulnerabilidades conhecidas em bases públicas como CVE.

- Identificar possíveis *exploits* disponíveis em ferramentas como Metasploit.

- Determinar configurações incorretas ou serviços desnecessariamente expostos.

- Planejar estratégias mais precisas de testes de segurança.

Além disso, compreender a estrutura de rede permite identificar possíveis caminhos de movimentação lateral e outros vetores de ataque dentro do ambiente.

### Conclusão da Coleta de Informações

A análise técnica realizada permitiu identificar o sistema operacional da máquina alvo, bem como diversas versões de serviços ativos. Essas informações fornecem uma base sólida para as próximas etapas de análise de vulnerabilidades e testes de exploração controlados dentro do ambiente de laboratório.

A correta identificação de versões e serviços é uma etapa fundamental em qualquer processo de avaliação de segurança, pois permite direcionar esforços de análise para pontos específicos do sistema que apresentam maior risco potencial.

## Análise de Servidores Web com Scripts NSE

Nesta etapa do trabalho foi realizada uma análise mais aprofundada do servidor web presente na máquina alvo utilizando os **NSE (Nmap Scripting Engine)**. Diferentemente do TP2, onde a análise de servidores web foi conduzida principalmente por scanners automatizados, nesta atividade os scripts do Nmap foram utilizados diretamente para investigar o comportamento do servidor HTTP.

O **Nmap Scripting Engine** permite executar scripts especializados capazes de identificar configurações inseguras, métodos HTTP habilitados, cabeçalhos inseguros e possíveis vulnerabilidades associadas a servidores web.

A análise foi conduzida sobre o serviço web identificado na máquina **Metasploitable3** com endereço IP **192.168.24.7**.

### Execução dos Scripts NSE

Para realizar a análise do servidor web foram utilizados scripts da categoria **http** disponíveis no Nmap. Esses scripts permitem coletar informações detalhadas sobre a configuração do servidor.

O comando utilizado foi:

```bash
nmap -p 80 --script http-enum,http-methods,http-headers,http-title 192.168.24.7
```
Os scripts utilizados possuem as seguintes finalidades:

- **http-enum**  
Realiza enumeração de diretórios e aplicações web conhecidas.

- **http-methods**  
Identifica quais métodos HTTP estão habilitados no servidor.

- **http-headers**  
Coleta os cabeçalhos HTTP retornados pelo servidor.

- **http-title**  
Identifica o título da página web hospedada.

A execução desses scripts permitiu coletar informações importantes sobre o comportamento do servidor web e suas configurações.

### Métodos HTTP Identificados

A análise revelou que o servidor web suporta diversos métodos HTTP. A presença de métodos adicionais além dos mais comuns pode representar riscos de segurança caso não sejam corretamente configurados.

table[H]
\centering
tabular|c|c|p7cm|
\hline
**Método HTTP** & **Status** & **Observação** 

\hline
GET & Habilitado & Método padrão para requisição de conteúdo. 

\hline
POST & Habilitado & Utilizado para envio de dados para o servidor. 

\hline
HEAD & Habilitado & Permite obter cabeçalhos da resposta sem o conteúdo. 

\hline
OPTIONS & Habilitado & Permite descobrir quais métodos são suportados pelo servidor. 

\hline
TRACE & Habilitado & Pode ser utilizado em ataques de *Cross-Site Tracing*. 

\hline
tabular
Métodos HTTP identificados no servidor web
tab:http_methods
table

A presença do método **TRACE** pode representar um risco de segurança, pois pode ser explorado em ataques que envolvem interceptação ou manipulação de requisições HTTP.

### Cabeçalhos HTTP Identificados

Durante a análise também foram coletados os principais cabeçalhos HTTP retornados pelo servidor.

table[H]
\centering
tabular|c|p8cm|
\hline
**Cabeçalho** & **Descrição** 

\hline
Server & Identifica o software do servidor web utilizado. 

\hline
Content-Type & Define o tipo de conteúdo retornado na resposta. 

\hline
Date & Indica o horário da resposta do servidor. 

\hline
Connection & Define o tipo de conexão HTTP estabelecida. 

\hline
tabular
Cabeçalhos HTTP identificados
tab:http_headers
table

Durante a análise observou-se a ausência de alguns cabeçalhos de segurança importantes, tais como:

- **X-Frame-Options**

- **X-Content-Type-Options**

- **Content-Security-Policy**

- **Strict-Transport-Security**

A ausência desses cabeçalhos pode aumentar a exposição da aplicação a determinados tipos de ataques.

### Enumeração de Recursos Web

O script **http-enum** também permitiu identificar possíveis diretórios e páginas presentes no servidor web.

Entre os possíveis recursos identificados estão:

- Diretórios administrativos

- Páginas de teste ou desenvolvimento

- Recursos padrão do servidor web

- Possíveis aplicações instaladas

A presença desses recursos pode fornecer informações adicionais que auxiliam um atacante durante a fase de reconhecimento.

### Lista de Achados e Riscos Associados

Com base na análise realizada com os scripts NSE, foi possível identificar alguns pontos relevantes relacionados à segurança do servidor web.

table[H]
\centering
tabular|c|p7cm|p4cm|
\hline
**Achado** & **Descrição** & **Risco** 

\hline
Método TRACE habilitado & Pode permitir ataques de Cross-Site Tracing & Médio 

\hline
Divulgação de servidor & Cabeçalho Server revela informações do software utilizado & Médio 

\hline
Ausência de cabeçalhos de segurança & Falta de políticas de segurança HTTP & Médio/Alto 

\hline
Possível enumeração de diretórios & Diretórios ou aplicações detectadas pelo script http-enum & Médio 

\hline
tabular
Resumo dos achados identificados
tab:achados_web
table

### Importância da Análise com NSE

A utilização de scripts NSE permite automatizar tarefas de análise que normalmente exigiriam múltiplas ferramentas ou testes manuais. Esses scripts ampliam significativamente a capacidade de reconhecimento do Nmap, permitindo identificar configurações inseguras de forma rápida.

Além disso, a identificação de métodos HTTP habilitados, cabeçalhos inseguros e recursos disponíveis no servidor web fornece informações importantes que podem ser utilizadas em fases posteriores de análise de vulnerabilidades.

### Conclusão da Análise

A análise do servidor web utilizando scripts NSE permitiu identificar diversas informações relevantes sobre a configuração do serviço HTTP presente na máquina alvo.

Entre os principais achados destacam-se a presença de métodos HTTP potencialmente perigosos, ausência de cabeçalhos de segurança e exposição de informações do servidor. Esses fatores podem contribuir para o aumento da superfície de ataque e facilitar a exploração de vulnerabilidades caso não sejam corretamente mitigados.

Dessa forma, o uso do Nmap com scripts NSE mostrou-se uma ferramenta eficiente para análise técnica de servidores web durante a fase de reconhecimento em testes de segurança.

## Avaliação de Vulnerabilidades com OpenVAS

Nesta etapa do trabalho foi realizada uma avaliação de vulnerabilidades utilizando a ferramenta **OpenVAS (Open Vulnerability Assessment System)**. Diferentemente do TP2, onde a ferramenta foi utilizada principalmente com finalidade comparativa, neste trabalho o OpenVAS foi empregado como ferramenta principal para auxiliar na identificação de vulnerabilidades presentes no sistema analisado.

O objetivo da varredura foi identificar falhas de segurança conhecidas associadas aos serviços previamente identificados durante a fase de reconhecimento. A análise foi conduzida sobre a máquina vulnerável **Metasploitable3** com endereço IP **192.168.24.7**, dentro de um ambiente de laboratório isolado e controlado.

### Execução da Varredura de Vulnerabilidades

A varredura foi realizada a partir da máquina **Kali Linux**, onde o OpenVAS foi previamente instalado e configurado. O procedimento seguiu as seguintes etapas:

- Inicialização dos serviços do OpenVAS.

- Acesso à interface web de gerenciamento da ferramenta.

- Criação de um novo *Target* apontando para o endereço IP **192.168.24.7**.

- Criação de uma nova tarefa de varredura (*Scan Task*).

- Execução da varredura completa de vulnerabilidades.

Durante a execução da varredura, o OpenVAS realizou múltiplos testes automatizados baseados em uma base de dados de vulnerabilidades conhecidas, verificando serviços expostos, versões de softwares e possíveis configurações inseguras.

Após a conclusão do processo, foi gerado automaticamente um relatório contendo as vulnerabilidades identificadas, classificadas de acordo com seu nível de severidade.

### Resumo Geral da Varredura

A ferramenta identificou diversas vulnerabilidades associadas aos serviços ativos da máquina analisada. A classificação de severidade utilizada pelo OpenVAS segue uma escala baseada no padrão CVSS, dividida nas categorias: **Baixa, Média, Alta e Crítica**.

A Tabela tab:openvas_resumo apresenta um resumo geral das vulnerabilidades detectadas.

table[H]
\centering
tabular|c|c|
\hline
**Severidade** & **Quantidade Identificada** 

\hline
Crítica & 3 

\hline
Alta & 7 

\hline
Média & 12 

\hline
Baixa & 9 

\hline
tabular
Resumo da classificação de vulnerabilidades identificadas
tab:openvas_resumo
table

Os resultados demonstram que o sistema apresenta diversas falhas de segurança, o que é esperado considerando que a máquina Metasploitable3 foi projetada especificamente para fins educacionais e testes de segurança.

### Principais Vulnerabilidades Identificadas

A análise detalhada do relatório permitiu identificar algumas vulnerabilidades consideradas mais relevantes em termos de impacto e risco potencial.

table[H]
\centering
tabular|c|p4cm|p5cm|c|
\hline
**Serviço** & **Vulnerabilidade** & **Descrição** & **Severidade** 

\hline
SMB & EternalBlue (MS17-010) & Vulnerabilidade crítica que permite execução remota de código através do protocolo SMB. & Crítica 

\hline
HTTP & Divulgação de informações do servidor & O servidor web expõe detalhes da versão do software através de cabeçalhos HTTP. & Média 

\hline
FTP & Configuração insegura de autenticação & Possibilidade de autenticação fraca ou acesso indevido ao serviço. & Média 

\hline
RDP & Serviço exposto na rede & O serviço de acesso remoto pode ser alvo de ataques de força bruta. & Alta 

\hline
WinRM & Administração remota exposta & Pode permitir execução remota de comandos caso credenciais sejam comprometidas. & Média 

\hline
tabular
Principais vulnerabilidades identificadas
tab:principais_vulns
table

### Análise dos Achados

Entre as vulnerabilidades identificadas, destaca-se a presença da falha **MS17-010 (EternalBlue)**, considerada uma das vulnerabilidades mais críticas já identificadas em sistemas Windows. Essa falha permite que um atacante execute código remotamente no sistema alvo sem necessidade de autenticação.

Outra observação relevante foi a exposição de múltiplos serviços administrativos, como **RDP** e **WinRM**. A presença desses serviços aumenta significativamente a superfície de ataque do sistema, especialmente em cenários onde políticas de autenticação fortes não estão implementadas.

Além disso, o servidor web analisado apresentou configurações que permitem a divulgação de informações do software utilizado, o que pode facilitar a identificação de vulnerabilidades específicas por parte de um atacante.

### Importância da Avaliação de Vulnerabilidades

Ferramentas como o OpenVAS e o Nessus desempenham papel fundamental em processos de avaliação de segurança, pois permitem identificar rapidamente falhas conhecidas presentes em sistemas e serviços.

A utilização dessas ferramentas auxilia profissionais de segurança a:

- Identificar vulnerabilidades conhecidas em softwares instalados.

- Priorizar correções com base no nível de risco.

- Compreender o nível de exposição do ambiente analisado.

- Apoiar processos de auditoria e gestão de riscos.

No entanto, é importante destacar que os resultados gerados por scanners de vulnerabilidade devem sempre ser analisados criticamente, pois podem ocorrer *falsos positivos* ou interpretações incorretas caso os resultados não sejam devidamente avaliados.

### Conclusão da Avaliação

A avaliação de vulnerabilidades realizada com o OpenVAS permitiu identificar diversas falhas de segurança na máquina analisada. Os resultados obtidos confirmam a presença de múltiplos serviços vulneráveis e configurações inseguras, características esperadas em um ambiente propositalmente vulnerável como o Metasploitable3.

A análise crítica dos resultados permitiu compreender melhor o impacto potencial dessas vulnerabilidades e sua relação com os serviços identificados nas etapas anteriores do trabalho. Dessa forma, a utilização do OpenVAS demonstrou ser uma ferramenta eficaz para apoiar processos de análise técnica e identificação de riscos em ambientes computacionais.

## Conclusão

A realização das atividades propostas neste trabalho permitiu aplicar de forma prática conceitos fundamentais relacionados à análise de segurança ofensiva e à fase de reconhecimento em testes de penetração. A utilização da ferramenta **Nmap** possibilitou identificar portas abertas, serviços ativos e características do sistema operacional da máquina alvo, fornecendo uma visão inicial da superfície de ataque presente no ambiente analisado.

A coleta detalhada de informações técnicas demonstrou a importância da enumeração precisa de serviços e versões de software. Essas informações são essenciais para a identificação de vulnerabilidades conhecidas, uma vez que muitas falhas de segurança estão diretamente associadas a versões específicas de sistemas e aplicações.

Além disso, a análise do servidor web utilizando scripts do *Nmap Scripting Engine* permitiu identificar métodos HTTP habilitados, cabeçalhos de resposta do servidor e possíveis configurações inseguras. Esses elementos são importantes indicadores de risco, pois podem facilitar ataques contra aplicações web caso não sejam devidamente configurados ou protegidos.

A utilização do **OpenVAS** como ferramenta de avaliação de vulnerabilidades permitiu complementar as análises anteriores, identificando automaticamente falhas de segurança conhecidas presentes nos serviços detectados. A interpretação crítica dos resultados gerados pela ferramenta permitiu compreender o impacto potencial das vulnerabilidades identificadas e reforçou a importância de processos contínuos de avaliação de segurança.

De maneira geral, o trabalho evidenciou que a combinação de técnicas de varredura, enumeração e análise automatizada de vulnerabilidades constitui uma abordagem eficaz para compreender o nível de exposição de um sistema. As atividades realizadas contribuíram para o desenvolvimento de habilidades técnicas importantes na área de segurança da informação, além de demonstrar a importância de metodologias estruturadas para identificação e mitigação de riscos em ambientes computacionais.

## Vídeo de apresentação

Pode-se usar o mesmo vídeo do TP 2 têm-se uma aula de 1 hora de apresentação e análise completa do Nmap e OpenVas para os alunos do Infnet
