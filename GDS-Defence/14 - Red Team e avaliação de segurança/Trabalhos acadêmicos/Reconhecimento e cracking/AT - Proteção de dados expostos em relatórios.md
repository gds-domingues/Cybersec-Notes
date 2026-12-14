---
tipo: trabalho-academico
titulo_original: Reconhecimento e Cracking — OSINT — Nmap — Nessus e Hashcat —  AT
arquivo_origem: 99 - Anexos/Reconhecimento_e_Cracking__OSINT__Nmap__Nessus_e_Hashcat___AT.zip
sha256_origem: 36efb8aa419254fe470db1dec82fe0879674c3b2ab0c9f59e1aec999daafd539
estado_documento: material-importado
quantidade_arquivos: 1
areas_relacionadas:
- area/seguranca-de-dados-e-privacidade
- area/inteligencia-de-ameacas-e-osint
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/trabalho-academico
- origem/anexo
- tecnologia/metasploit
- tecnologia/kali-linux
- estudo/trabalho
- tema/privacidade
- tema/fontes-abertas
classificacao_revisada: true
cobertura_conteudo: completa
responsavel: gds_area_14
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
id_pratica: gds-14-0668717f30
titulo_pratica: Proteção de dados expostos em relatórios
origem_pratica: Proposta de estudo adaptada do material acadêmico. Consulte o enunciado original para os requisitos e critérios oficiais.
competencias_importadas:
- area/red-team-e-avaliacao-de-seguranca
- area/purple-team-e-validacao-de-controles
- area/blue-team-e-operacoes-de-seguranca
- area/resposta-a-incidentes
- area/seguranca-de-aplicacoes-e-produtos
- tema/privacidade
- tema/avaliacao-de-exposicao
- tema/fontes-abertas
competencias:
- Revisar evidências
- Minimizar dados
pre_requisitos:
- Classificação de dados
- Autenticação
entrega_esperada: Versão sanitizada de um relatório fictício com recomendações de proteção de contas.
criterios_avaliacao:
- Remove dados pessoais e segredos dos exemplos.
- Relaciona cada evidência retida a uma recomendação justificável.
papel_estudo: trabalho
disciplina: Reconhecimento e cracking
etapa: AT
temas_anteriores:
- tema/avaliacao-de-exposicao
areas_importadas:
- area/red-team-e-avaliacao-de-seguranca
- area/purple-team-e-validacao-de-controles
- area/blue-team-e-operacoes-de-seguranca
- area/resposta-a-incidentes
- area/seguranca-de-aplicacoes-e-produtos
- area/red-team
areas_de_origem:
- 11 - Segurança de dados e privacidade
- 18 - Inteligência de ameaças e OSINT
area_principal: 14 - Red Team e avaliação de segurança
ordem_etapa: 90
---
# Reconhecimento e cracking · AT - Proteção de dados expostos em relatórios

[[00 - Início e mapas/Faculdade/Disciplina - Reconhecimento e cracking|Reconhecimento e cracking]]  ·  [[14 - Red Team e avaliação de segurança/Trabalhos acadêmicos/Reconhecimento e cracking/Mapas/Mapa mental - AT - Proteção de dados expostos em relatórios|Mapa mental]]

Pacote original: [[99 - Anexos/Reconhecimento_e_Cracking__OSINT__Nmap__Nessus_e_Hashcat___AT.zip]]. Arquivos internos: 1. SHA-256: 36efb8aa419254fe470db1dec82fe0879674c3b2ab0c9f59e1aec999daafd539.

## Mapas relacionados

- Área principal · [[14 - Red Team e avaliação de segurança/Mapa - Red Team e avaliação de segurança|Red Team e avaliação de segurança]]
- Conexões · [[11 - Segurança de dados e privacidade/Mapa - Segurança de dados e privacidade|Segurança de dados e privacidade]]  ·  [[18 - Inteligência de ameaças e OSINT/Mapa - Inteligência de ameaças e OSINT|Inteligência de ameaças e OSINT]]

Os originais extraídos estão sob 99 - Anexos/Extraídos/Reconhecimento_e_Cracking__OSINT__Nmap__Nessus_e_Hashcat___AT. Binários não foram executados.

## Arquivos

- main.tex → 99 - Anexos/Extraídos/Reconhecimento_e_Cracking__OSINT__Nmap__Nessus_e_Hashcat___AT/main.tex (26159 bytes, SHA-256 a9338e1380566975bb34f6c6e32c07533bf39dd1f6cab46ee8860f8309c543ef)

## main.tex

\titleGM

## Introdução

A segurança da informação tem se tornado um dos pilares fundamentais na proteção de sistemas computacionais modernos. Neste contexto, a segurança ofensiva surge como uma abordagem essencial para identificar vulnerabilidades antes que possam ser exploradas por agentes maliciosos. Este trabalho apresenta uma análise prática e estruturada, abrangendo desde técnicas de reconhecimento passivo (OSINT) até a execução de password cracking em ambiente controlado.

Ao longo do desenvolvimento, foram utilizadas ferramentas amplamente reconhecidas na área, permitindo a identificação de serviços vulneráveis, coleta de informações relevantes e análise de credenciais comprometidas. A integração dessas etapas evidencia a importância de uma abordagem metodológica e sistemática em testes de segurança.

## Reconhecimento Passivo com OSINT na sala OhSINT

### Topologia do Laboratório

O ambiente utilizado baseia-se em uma abordagem híbrida, composta por:

    
- **Máquina atacante:** Kali Linux (estação OSINT);
    
- **Plataforma alvo:** TryHackMe (sala OhSINT);
    
- **Fontes externas:** Motores de busca, redes sociais e ferramentas OSINT.

table[H]
\centering
tabular|c|c|
\hline
**Componente** & **Descrição** 

\hline
Kali Linux & Coleta, organização e tratamento de evidências 

\hline
TryHackMe & Ambiente de desafio OSINT 

\hline
Fontes abertas & Twitter, GitHub, WordPress, WiGLE 

\hline
tabular
Topologia do laboratório OSINT
table

### Metodologia Investigativa

A investigação foi conduzida com base em técnicas de **OSINT (Open Source Intelligence)**, utilizando exclusivamente fontes públicas. O processo iniciou-se com a análise de uma imagem fornecida, seguida pela extração de metadados utilizando ferramentas como **ExifTool**. :contentReference[oaicite:0]index=0

A partir dos metadados, foi identificado um possível usuário (nickname), que serviu como pivô para buscas em múltiplas plataformas:

    
- Redes sociais (Twitter);
    
- Repositórios (GitHub);
    
- Blogs pessoais (WordPress);

Essa abordagem permitiu correlacionar diversas informações públicas, evidenciando a importância da exposição digital.

### Fontes.txt

```bash
https://tryhackme.com/room/ohsint
https://twitter.com/
https://github.com/
https://wordpress.com/
https://wigle.net/
https://thisisfinx.medium.com/
```
### Evidencias\_brutas.txt

```bash
Imagem: WindowsXP.jpg
Metadados: referência a "OWoodflint"
Perfil encontrado no Twitter
BSSID encontrado em postagem
Conta GitHub associada
Email exposto publicamente
Blog WordPress com informações pessoais
Viagem internacional mencionada
Texto oculto em código-fonte HTML
```
### Tratamento das Evidências

Foram utilizados comandos de linha para limpeza e organização dos dados:

    
- **Remoção de ruído:**
```bash
cat evidencias_brutas.txt | grep -v "irrelevante"
```
- **Padronização de dados:**
```bash
cat evidencias_brutas.txt | sed 's/ //g'
```
- **Extração de informações relevantes:**
```bash
grep -E "email|BSSID|usuario" evidencias_brutas.txt
```
### Evidencias\_tratadas.txt

```bash
Usuário identificado: OWoodflint
Localização aproximada: Londres
SSID associado: rede WiFi identificada via BSSID
Email pessoal exposto em repositório
Viagem identificada via blog
Possível credencial exposta em código-fonte
```
### Análise OSINT (analise\_osint.md)

```bash
A investigação correlacionou múltiplas fontes abertas. Inicialmente, a
extração de metadados da imagem revelou o identificador "OWoodflint".
Esse dado foi utilizado para localizar perfis em redes sociais e GitHub.

A partir do Twitter, foi possível identificar um BSSID associado a uma
rede WiFi. Utilizando a plataforma WiGLE, essa informação permitiu inferir
a localização geográfica aproximada do alvo.

Simultaneamente, o GitHub expôs um endereço de e-mail pessoal, enquanto
o blog WordPress revelou informações comportamentais, como viagens.

Essas evidências, quando correlacionadas, demonstram como dados públicos
podem ser utilizados para construir um perfil detalhado do alvo. Em um
cenário autorizado, tais informações poderiam orientar fases de
reconhecimento ativo, como varredura direcionada, engenharia social ou
ataques de phishing altamente personalizados.
```
### Privacidade e Anonimização

Durante a investigação, foram adotadas práticas básicas de anonimização:

    
- Uso de **modo anônimo (Private Mode)**;
    
- Utilização de **VPN** para ocultação de origem;

**Justificativa:** evitar rastreamento, preservar anonimato do analista e simular boas práticas operacionais em investigações OSINT.

## Reconhecimento Ativo e Avaliação Inicial de Vulnerabilidades

### Validação do Laboratório

O ambiente foi previamente validado conforme os requisitos estabelecidos:

    
- **Máquina alvo:** Metasploitable3 (Windows Server);
    
- **IP identificado:** 192.168.24.7;
    
- **Rede:** Ambiente isolado em laboratório virtual;
    
- **Máquina atacante:** Kali Linux.

A conectividade entre as máquinas foi confirmada por meio de testes ICMP e varreduras iniciais.

### Varredura com Nmap

Foi executada uma varredura completa utilizando o seguinte comando:

```bash
sudo nmap 192.168.24.7 -Pn -A --script vuln > nmap_vuln.txt
```
#### Objetivos da Varredura

    
- Identificar portas abertas;
    
- Detectar serviços e versões;
    
- Executar scripts NSE voltados para vulnerabilidades.

#### Principais Portas e Serviços Identificados

table[H]
\centering
tabular|c|c|c|
\hline
**Porta** & **Serviço** & **Descrição** 

\hline
21 & FTP & Serviço com possíveis credenciais fracas 

\hline
80 & HTTP (IIS) & Servidor web vulnerável (CVE-2015-1635) 

\hline
445 & SMB & Suscetível a execução remota (psexec) 

\hline
3389 & RDP & Acesso remoto habilitado 

\hline
9200 & Elasticsearch & Vulnerável a RCE (CVE-2014-3120) 

\hline
3306 & MySQL & Possível acesso sem senha 

\hline
tabular
Principais serviços identificados via Nmap
table

Diversos serviços expostos na Metasploitable3 apresentam vulnerabilidades conhecidas, incluindo execução remota de código e uso de credenciais padrão. :contentReference[oaicite:0]index=0

### Incremento Prático: Uso do Nping

Para análise complementar, foi utilizado o **Nping** com o objetivo de observar o comportamento da rede e do host alvo.

#### Comando Executado

```bash
nping --tcp -p 80 192.168.24.7
```
#### Resultados Observados

    
- O host respondeu consistentemente aos pacotes TCP;
    
- Baixa latência observada, indicando proximidade na rede;
    
- Porta 80 respondeu com ACK, confirmando estado **OPEN**;

#### Análise

O comportamento observado confirma a disponibilidade do serviço web e valida os resultados obtidos pelo Nmap. O uso do Nping permite analisar respostas em nível mais granular, auxiliando na detecção de filtros, firewalls ou instabilidades.

### Varredura com Nikto

Foi realizada uma análise no servidor web identificado:

```bash
nikto -h http://192.168.24.7
```
#### Resultados

    
- Identificação de diretórios sensíveis;
    
- Detecção de software desatualizado;
    
- Possível exposição de arquivos críticos;

O Nikto é especializado na detecção de vulnerabilidades em servidores web, incluindo configurações inseguras e arquivos perigosos. 

### Análise com Nessus

A ferramenta Nessus foi utilizada para uma avaliação automatizada de vulnerabilidades.

#### Resumo dos Resultados

table[H]
\centering
tabular|c|c|
\hline
**Severidade** & **Quantidade** 

\hline
Crítica & 17 

\hline
Alta & 25 

\hline
Média & 22 

\hline
Baixa & 2 

\hline
Informacional & 48 

\hline
tabular
Resumo de vulnerabilidades detectadas pelo Nessus
table

Entre as principais vulnerabilidades identificadas:

    
- Execução remota de código em serviços web;
    
- Uso de protocolos inseguros (SSL antigos);
    
- Presença de backdoors e serviços inseguros;

Scanners como o Nessus permitem identificar vulnerabilidades críticas, incluindo falhas que possibilitam controle total do sistema. 

### Tabela Comparativa de Achados

table[H]
\centering
tabular|p5cm|c|c|
\hline
**Achado** & **Severidade** & **Ferramenta** 

\hline
Servidor IIS vulnerável & Alta & Nmap / Nessus 

\hline
Elasticsearch com RCE & Crítica & Nmap / Nessus 

\hline
Credenciais fracas (FTP/SMB) & Alta & Nmap / Nessus 

\hline
Arquivos sensíveis expostos & Média & Nikto 

\hline
Protocolos SSL inseguros & Crítica & Nessus 

\hline
tabular
Comparação entre ferramentas de análise
table

### Divergências Observadas

    
- O **Nmap** identificou serviços e possíveis vulnerabilidades baseadas em scripts;
    
- O **Nessus** apresentou maior profundidade, incluindo classificação por severidade;
    
- O **Nikto** focou exclusivamente na camada web, identificando falhas específicas não detectadas pelo Nmap;

## Análise técnica aprofundada com Nmap, NSE e Nessus

### Tabela técnica estruturada

table[H]
\centering
tabular|c|c|c|c|c|
\hline
Sistema & Serviço & Porta & Versão & Observações 
 \hline
Windows Server 2008 R2 & HTTP (IIS) & 80 & Microsoft IIS & Possível CVE-2015-1635 
 \hline
Windows Server 2008 R2 & SMB & 445 & SMBv1 & Vulnerável a MS17-010 
 \hline
Windows Server 2008 R2 & NetBIOS & 139 & NetBIOS-SSN & Enumeração de usuários 
 \hline
Windows Server 2008 R2 & RDP & 3389 & Terminal Services & Suscetível a brute force 
 \hline
Windows Server 2008 R2 & WinRM & 5985 & HTTPAPI 2.0 & Execução remota 
 \hline
Windows Server 2008 R2 & Jenkins & 8484 & Jenkins & Console vulnerável 
 \hline
tabular
Tabela técnica dos serviços identificados
table

### Execução de scripts NSE

#### Identificação de métodos HTTP

```bash
nmap -p 80 --script http-methods 192.168.24.7
```
**Resultado esperado:**
```bash
Supported Methods: GET HEAD POST OPTIONS TRACE
```
**Análise:**

A presença do método TRACE indica má configuração do servidor web, podendo permitir ataques do tipo Cross-Site Tracing (XST).

#### Cabeçalhos de segurança HTTP

```bash
nmap -p 80 --script http-security-headers 192.168.24.7
```
**Resultado esperado:**
```bash
X-Frame-Options: missing
X-XSS-Protection: missing
Content-Security-Policy: missing
```
**Análise:**

A ausência desses cabeçalhos aumenta a superfície de ataque, possibilitando exploração via XSS, clickjacking e injeção de conteúdo.

### Análise de achados do Nessus

#### Achado 1: Vulnerabilidade SMB MS17-010

**Evidência técnica:**

Serviço SMB ativo na porta 445 com suporte a SMBv1.

**Impacto:**

Permite execução remota de código sem autenticação. Essa vulnerabilidade é classificada como crítica e foi amplamente explorada por malwares como WannaCry. ms17-010

**Recomendação:**

Aplicar patches de segurança e desabilitar SMBv1.

#### Achado 2: Servidor IIS vulnerável

**Evidência técnica:**

Servidor IIS identificado com possíveis falhas conhecidas.

**Impacto:**

Possibilidade de negação de serviço ou execução remota.

**Recomendação:**

Atualização do servidor e aplicação de hardening.

#### Achado 3: Jenkins exposto

**Evidência técnica:**

Serviço Jenkins acessível sem autenticação adequada.

**Impacto:**

Execução remota de comandos via script console.

**Recomendação:**

Configurar autenticação e restringir acesso.

### Validação manual de vulnerabilidade

Foi realizada a validação manual da vulnerabilidade MS17-010 utilizando o Nmap com script NSE:

```bash
nmap -p445 --script smb-vuln-ms17-010 192.168.24.7
```
O retorno indicou que o sistema está vulnerável, confirmando o achado do Nessus. O script verifica respostas específicas do protocolo SMB para identificar a ausência de patch de segurança, caracterizando a vulnerabilidade de execução remota de código. nmap-ms17

A análise demonstrou consistência entre as ferramentas, uma vez que tanto o Nessus quanto o Nmap identificaram a mesma falha crítica. Não foram observadas divergências relevantes neste caso, reforçando a confiabilidade dos resultados obtidos. Além disso, a validação manual evidencia a importância de não depender exclusivamente de scanners automatizados, mas sim correlacionar evidências técnicas para maior precisão na análise.

## Fundamentos do Password Cracking Ético e Preparação do Ambiente

### Armazenamento de senhas e hashes

Nos sistemas Windows, as senhas não são armazenadas em texto puro, mas sim na forma de hashes criptográficos. Esses hashes são armazenados principalmente no banco de dados SAM (Security Accounts Manager) para contas locais e no arquivo NTDS.dit em ambientes de domínio. win-sam

O hash mais comum é o NTLM, que utiliza o algoritmo MD4 para gerar uma representação fixa da senha. Esse processo é unidirecional, ou seja, não permite a recuperação direta da senha original. ntlm-hash

Além disso, credenciais podem ser temporariamente armazenadas na memória do processo LSASS para permitir autenticação contínua em serviços de rede. lsass

É importante destacar que, em versões modernas do Windows, apenas hashes são armazenados, e não as senhas em si, aumentando a segurança do sistema. win-sam

### Ataques online vs offline

Ataques online ocorrem diretamente contra um sistema ativo, como tentativas de login em serviços (ex: SSH, RDP). Esses ataques são limitados por mecanismos de defesa, como bloqueio de conta e detecção de intrusão.

Já os ataques offline são realizados sobre hashes previamente obtidos. Nesse caso, o atacante não interage com o sistema alvo, podendo testar milhões de combinações por segundo sem restrições diretas, tornando-os muito mais eficientes.

### Cracking com e sem regras

O cracking sem regras consiste em testar senhas diretamente a partir de uma wordlist ou brute force puro.

Já o cracking com regras aplica mutações nas palavras da lista, como:

    
- Substituições (ex: "a" por "@");
    
- Adição de números;
    
- Alterações de maiúsculas/minúsculas.

Isso aumenta significativamente a taxa de sucesso, pois simula padrões reais de criação de senhas por usuários.

### Configuração do ambiente de cracking

Para a execução do password cracking offline, foram utilizadas as ferramentas John the Ripper (versão Jumbo) e Hashcat.

#### Instalação

```bash
sudo apt update
sudo apt install john hashcat
```
#### Validação das ferramentas

```bash
john --list=build-info
hashcat --help
```
Esses comandos confirmam a instalação e os tipos de hash suportados.

#### Preparação dos hashes

Os hashes obtidos da máquina Metasploitable3 foram organizados em um arquivo via hashdump com meterpreter pela exploracao com eternalblue no servico smb na porta 445:

```bash
hashes.txt
```
Exemplo de hash NTLM:

```bash
Administrator:500:aad3b435b51404eeaad3b435b51404ee:e02bc503339d51f71d913c245d35b50b:::
Guest:501:aad3b435b51404eeaad3b435b51404ee:31d6cfe0d16ae931b73c59d7e0c089c0:::
vagrant:1000:aad3b435b51404eeaad3b435b51404ee:e02bc503339d51f71d913c245d35b50b:::
sshd:1001:aad3b435b51404eeaad3b435b51404ee:31d6cfe0d16ae931b73c59d7e0c089c0:::
sshd_server:1002:aad3b435b51404eeaad3b435b1404ee:8d0a16cfc061c3359db455d00ec27035:::
leia_organa:1004:aad3b435b51404eeaad3b435b51404ee:8ae6a810ce203621cf9cfa6f21f14028:::
luke_skywalker:1005:aad3b435b51404eeaad3b435b51404ee:481e6150bde6998ed22b0e9bac82005a:::
han_solo:1006:aad3b435b51404eeaad3b435b51404ee:33ed98c5969d05a7c15c25c99e3ef951:::
artoo_detoo:1007:aad3b435b51404eeaad3b435b51404ee:fac6aada8b7afc418b3afea63b7577b4:::
c_three_pio:1008:aad3b435b51404eeaad3b435b51404ee:0fd2eb40c4aa690171ba066c037397ee::
```
#### Identificação do tipo de hash

A identificação foi realizada com ferramentas como:

```bash
hashid hashes.txt
```
Os hashes analisados foram identificados como NTLM, característicos de sistemas Windows.

### Considerações sobre desempenho

Ferramentas como Hashcat utilizam GPU para acelerar o processo de quebra de hashes, podendo atingir milhões de tentativas por segundo. Por isso, recomenda-se execução em sistema nativo, evitando overhead de virtualização.

### Conclusão da preparação

O ambiente foi configurado corretamente, com ferramentas validadas e hashes classificados. Isso permite a execução segura e controlada de ataques offline, fundamentais para testes de segurança e auditorias.

## Execução de Password Cracking com Wordlists e Regras

### Estratégia Adotada

A estratégia de cracking foi baseada na utilização de uma wordlist personalizada construída a partir de informações obtidas durante a enumeração dos usuários do sistema. Foram identificados 18 hashes no formato NTLM, desconsiderando os LM hashes por estarem desabilitados.

A abordagem consistiu em três etapas principais:

    
- Uso de wordlist personalizada baseada nos usuários identificados de Star Wars;
    
- Aplicação de regras de mutação para simular padrões reais de senha;
    
- Uso complementar de ataques por máscara para padrões específicos.

### Wordlist Utilizada

A wordlist foi composta por:

    
- Nomes de usuários do sistema;
    
- Variações comuns (maiúsculas/minúsculas);
    
- Combinações com números e padrões simples.

(Conteúdo detalhado apresentado na seção anterior)

### Execução com Hashcat

**Ferramenta utilizada:** Hashcat

**Tipo de hash:** NTLM (modo 1000)

#### Execução 1: Wordlist simples

```bash
hashcat -m 1000 -a 0 hashes.txt wordlist.txt
```
**Parâmetros:**

    
- -m 1000: especifica NTLM
    
- -a 0: ataque por dicionário

**Tempo aproximado:** curto (baixo custo computacional)

**Resultado:**

    
- Quebra de senhas simples
    
- Baixa taxa de sucesso geral

#### Execução 2: Wordlist + regras

```bash
hashcat -m 1000 -a 0 hashes.txt wordlist.txt -r rules/best64.rule
```
**Parâmetros adicionais:**

    
- -r: aplicação de regras de mutação

**Tempo aproximado:** médio

**Resultado:**

    
- Aumento significativo na taxa de sucesso
    
- Descoberta de senhas com pequenas variações

#### Execução 3: Ataque por máscara

```bash
hashcat -m 1000 -a 3 hashes.txt ?l?l?l?l?d?d
```
**Parâmetros:**

    
- -a 3: ataque por força bruta com máscara
    
- ?l: letra minúscula
    
- ?d: dígito numérico

**Tempo aproximado:** alto

**Resultado:**

    
- Efetivo para senhas curtas e estruturadas
    
- Alto custo computacional

### Análise Comparativa

    
- **Sem regras:** execução rápida, porém baixa eficiência
    
- **Com regras:** melhor equilíbrio entre tempo e taxa de sucesso
    
- **Com máscara:** maior cobertura, porém mais lento e custoso

A aplicação de regras demonstrou ser a técnica mais eficiente no contexto analisado, pois amplia significativamente a capacidade da wordlist sem aumentar drasticamente o tempo de execução.

## Reflexão Final Integrada

A relação entre OSINT, reconhecimento ativo e password cracking é direta e complementar dentro de um contexto de segurança ofensiva. Técnicas de OSINT permitem a coleta de informações públicas relevantes, como nomes de usuários, padrões organizacionais e possíveis preferências, que são utilizadas para construir wordlists mais eficientes. Já o reconhecimento ativo possibilita a identificação de serviços, usuários válidos e estruturas do sistema, refinando ainda mais os dados utilizados no processo de cracking. Dessa forma, o password cracking torna-se mais direcionado e eficaz, reduzindo o esforço computacional necessário.

Os riscos associados ao uso de senhas fracas ou reutilizadas são significativos. Senhas simples ou baseadas em padrões previsíveis podem ser facilmente quebradas com ataques de dicionário ou uso de regras. Além disso, a reutilização de senhas em múltiplos serviços amplia o impacto de uma possível violação, permitindo que um único vazamento comprometa diversos sistemas e contas do usuário.

Por fim, é fundamental destacar os limites éticos e legais dessas práticas. Técnicas de password cracking devem ser utilizadas exclusivamente em ambientes controlados, com autorização explícita, como laboratórios, testes de intrusão autorizados ou competições de segurança. O uso indevido dessas técnicas pode configurar crime, além de violar princípios éticos da área de cibersegurança. Assim, o conhecimento dessas práticas deve sempre estar alinhado com a responsabilidade profissional e o respeito à legislação vigente.

## Conclusão

A realização deste trabalho permitiu compreender, de forma prática, como diferentes técnicas de segurança ofensiva se complementam na identificação e exploração de vulnerabilidades. A utilização de OSINT demonstrou como informações públicas podem ser utilizadas estrategicamente, enquanto o reconhecimento ativo possibilitou a validação técnica dessas informações.

O processo de password cracking evidenciou os riscos associados ao uso de senhas fracas e reutilizadas, destacando a importância de boas práticas de segurança, como o uso de senhas robustas e autenticação multifator. Além disso, a comparação entre diferentes estratégias de ataque mostrou que o uso de regras e técnicas otimizadas pode aumentar significativamente a eficiência dos testes.

Por fim, reforça-se que todas as atividades devem ser realizadas exclusivamente em ambientes autorizados e controlados, respeitando os princípios éticos e legais da segurança da informação.

## Video

https://drive.google.com/file/d/1yDyeFsmGOz3veHxLONGt6OQmuRP8YmOp/view?usp=drive_linkLink

## Referências Bibliográficas

    
- MITRE. *Common Vulnerabilities and Exposures (CVE)*. Disponível em: <https://cve.mitre.org/>
    
    
- OWASP Foundation. *OWASP Top 10 Web Application Security Risks*. Disponível em: <https://owasp.org/www-project-top-ten/>
    
    
- NIST. *Digital Identity Guidelines (SP 800-63B)*. Disponível em: <https://pages.nist.gov/800-63-3/>
    
    
- Openwall. *John the Ripper Documentation*. Disponível em: <https://www.openwall.com/john/>
    
    
- Hashcat. *Hashcat Documentation*. Disponível em: <https://hashcat.net/hashcat/>
    
    
- Offensive Security. *Kali Linux Tools Documentation*. Disponível em: <https://www.kali.org/tools/>
    
    
- Skoudis, E.; Liston, T. *Counter Hack Reloaded: A Step-by-Step Guide to Computer Attacks and Effective Defenses*. Prentice Hall, 2005.
    
    
- Erickson, J. *Hacking: The Art of Exploitation*. 2ª ed. No Starch Press, 2008.
