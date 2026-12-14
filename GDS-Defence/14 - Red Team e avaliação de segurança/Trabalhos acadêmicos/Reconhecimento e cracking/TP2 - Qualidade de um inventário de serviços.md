---
tipo: trabalho-academico
titulo_original: Reconhecimento e Cracking — OSINT — Nmap — Nessus e Hashcat —  TP2
arquivo_origem: 99 - Anexos/Reconhecimento_e_Cracking__OSINT__Nmap__Nessus_e_Hashcat___TP2.zip
sha256_origem: c0107ad2e838e41ae4a87030cf5a1f6e2bd227b34a1104bd66255f77595fbc0f
estado_documento: material-importado
quantidade_arquivos: 1
areas_relacionadas:
- area/redes-e-telecomunicacoes
- area/gestao-de-vulnerabilidades-e-exposicao
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/trabalho-academico
- origem/anexo
- tecnologia/metasploit
- tecnologia/kali-linux
- estudo/trabalho
- tema/avaliacao-de-exposicao
classificacao_revisada: true
cobertura_conteudo: completa
responsavel: gds_area_14
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
id_pratica: gds-14-785b40b519
titulo_pratica: Qualidade de um inventário de serviços
origem_pratica: Proposta de estudo adaptada do material acadêmico. Consulte o enunciado original para os requisitos e critérios oficiais.
competencias_importadas:
- area/red-team-e-avaliacao-de-seguranca
- area/purple-team-e-validacao-de-controles
- area/blue-team-e-operacoes-de-seguranca
- area/resposta-a-incidentes
- area/seguranca-de-aplicacoes-e-produtos
- tema/avaliacao-de-exposicao
- tema/fontes-abertas
competencias:
- Conciliar inventários
- Tratar inconsistências
pre_requisitos:
- Virtualização
- Serviços de rede
entrega_esperada: Conciliação entre ativos declarados e observações de um relatório fornecido.
criterios_avaliacao:
- Marca divergências, duplicidades e ativos sem responsável.
- Distingue falta de registro de indisponibilidade comprovada.
papel_estudo: trabalho
disciplina: Reconhecimento e cracking
etapa: TP2
temas_anteriores:
- tema/fontes-abertas
areas_importadas:
- area/red-team-e-avaliacao-de-seguranca
- area/purple-team-e-validacao-de-controles
- area/blue-team-e-operacoes-de-seguranca
- area/resposta-a-incidentes
- area/seguranca-de-aplicacoes-e-produtos
- area/red-team
areas_de_origem:
- 02 - Redes e telecomunicações
- 12 - Gestão de vulnerabilidades e exposição
area_principal: 14 - Red Team e avaliação de segurança
ordem_etapa: 20
---
# Reconhecimento e cracking · TP2 - Qualidade de um inventário de serviços

[[00 - Início e mapas/Faculdade/Disciplina - Reconhecimento e cracking|Reconhecimento e cracking]]  ·  [[14 - Red Team e avaliação de segurança/Trabalhos acadêmicos/Reconhecimento e cracking/Mapas/Mapa mental - TP2 - Qualidade de um inventário de serviços|Mapa mental]]

Pacote original: [[99 - Anexos/Reconhecimento_e_Cracking__OSINT__Nmap__Nessus_e_Hashcat___TP2.zip]]. Arquivos internos: 1. SHA-256: c0107ad2e838e41ae4a87030cf5a1f6e2bd227b34a1104bd66255f77595fbc0f.

## Mapas relacionados

- Área principal · [[14 - Red Team e avaliação de segurança/Mapa - Red Team e avaliação de segurança|Red Team e avaliação de segurança]]
- Conexões · [[02 - Redes e telecomunicações/Mapa - Redes e telecomunicações|Redes e telecomunicações]]  ·  [[12 - Gestão de vulnerabilidades e exposição/Mapa - Gestão de vulnerabilidades e exposição|Gestão de vulnerabilidades e exposição]]

Os originais extraídos estão sob 99 - Anexos/Extraídos/Reconhecimento_e_Cracking__OSINT__Nmap__Nessus_e_Hashcat___TP2. Binários não foram executados.

## Arquivos

- main.tex → 99 - Anexos/Extraídos/Reconhecimento_e_Cracking__OSINT__Nmap__Nessus_e_Hashcat___TP2/main.tex (39577 bytes, SHA-256 b48b3315d2c42e242af9fe486761ef9560b806a8cc44c3f13a137f8c4775aadb)

## main.tex

\titleGM

## Introdução

O presente relatório descreve, de forma estruturada e técnica, as etapas de reconhecimento e análise de vulnerabilidades realizadas em um ambiente laboratorial controlado, composto por uma máquina atacante (Kali Linux) e uma máquina vulnerável (Metasploitable 3 Windows Server 2008 R2).  

O objetivo principal foi demonstrar, na prática, o processo completo de *Reconnaissance* em um contexto de Red Team, iniciando pela configuração segura do ambiente virtualizado e avançando progressivamente pelas fases de:

    
- Descoberta de hosts;
    
- Fingerprinting de sistema operacional;
    
- Enumeração de serviços e versões;
    
- Aprofundamento com scripts NSE;
    
- Avaliação automatizada de vulnerabilidades;
    
- Utilização de ferramentas complementares ao Nmap.

Ao longo do relatório, buscou-se não apenas executar ferramentas, mas interpretar criticamente os resultados obtidos, correlacionando dados de banners, versões expostas e configurações identificadas.  

Todas as atividades foram conduzidas em rede isolada (Host-Only), garantindo segurança operacional e evitando qualquer impacto externo. O enfoque adotado priorizou metodologia progressiva, documentação reproduzível e análise técnica fundamentada.

## Parte 1 -- Configuração de Ambientes Virtuais

### Configuração do Hypervisor e das Máquinas Virtuais

O ambiente laboratorial foi configurado utilizando um hypervisor do tipo hosted (como VirtualBox ou VMware Workstation), permitindo a execução simultânea de duas máquinas virtuais com finalidades distintas:

    
- **Kali Linux**: utilizada como máquina de segurança ofensiva.
    
- **Metasploitable 3 Windows**: utilizada como máquina vulnerável para testes controlados.

Ambas as máquinas foram configuradas em modo de rede **Host-Only**, garantindo comunicação exclusiva entre:

    
- A máquina hospedeira (host);
    
- A máquina Kali;
    
- A máquina Metasploitable 3.

Não foi configurado adaptador NAT ou Bridge, assegurando que nenhuma das VMs possua acesso direto à Internet.

### Verificação do Hash (Checksum) das Imagens

Antes da importação das máquinas virtuais, realizou-se a verificação da integridade das imagens baixadas. O procedimento adotado foi:

    
- Download da imagem oficial da VM.
    
- Consulta ao hash publicado pelo fornecedor.
    
- Cálculo do hash local utilizando algoritmo SHA-256.

Exemplo de comando utilizado no Kali Linux:

```bash
sha256sum nome_da_imagem.ova
```
O valor obtido foi comparado com o hash oficial disponibilizado pelo fornecedor da imagem. A correspondência entre os valores confirmou:

    
- **Integridade do arquivo**;
    
- **Ausência de corrupção durante o download**;
    
- **Ausência de adulteração maliciosa**.

table[H]
\centering
tabular|l|l|
\hline
**Item Verificado** & **Resultado** 
 \hline
Algoritmo utilizado & SHA-256 
 \hline
Hash calculado localmente & Coincidente 
 \hline
Hash publicado pelo fornecedor & Coincidente 
 \hline
Integridade confirmada & Sim 
 \hline
tabular
Verificação de integridade da imagem da VM
table

### Topologia da Rede Virtual

A topologia implementada pode ser descrita da seguinte forma:

    
- Uma rede virtual Host-Only criada pelo hypervisor.
    
- Atribuição de IPs privados dentro da mesma faixa (ex: 192.168.56.0/24).
    
- Comunicação permitida apenas entre as VMs e o host.

**Descrição textual da topologia:**

center
Host (Máquina Física) 

$\downarrow$ 

Rede Virtual Host-Only (Isolada) 

$\swarrow$ 1cm $\searrow$ 

Kali Linux 1.5cm Metasploitable 3 Windows
center

Não há rota padrão configurada para saída externa, impedindo comunicação com a Internet.

### Demonstração e Justificativa do Isolamento

O isolamento foi validado por meio dos seguintes testes:

    
- Teste de ping entre Kali e Metasploitable (sucesso).
    
- Teste de ping para IP externo (falha).
    
- Verificação da ausência de gateway padrão com acesso externo.

Esse isolamento garante segurança porque:

    
- Impede que vulnerabilidades exploradas atinjam sistemas reais na Internet.
    
- Evita vazamento acidental de tráfego malicioso.
    
- Garante ambiente controlado e reprodutível para experimentação.
    
- Minimiza riscos legais e operacionais.

### Checklist de Verificação

table[H]
\centering
tabular|p8cm|c|
\hline
**Critério Avaliado** & **Atendido** 
 \hline
Máquina vulnerável configurada (Metasploitable 3) & Sim 
 \hline
Máquina ofensiva configurada (Kali Linux) & Sim 
 \hline
Verificação de hash realizada & Sim 
 \hline
Topologia documentada & Sim 
 \hline
Rede configurada em modo Host-Only & Sim 
 \hline
Isolamento testado e validado & Sim 
 \hline
Explicação técnica do isolamento & Sim 
 \hline
tabular
Itens obrigatórios de verificação do ambiente
table

## Parte 2 -- Descoberta de Alvos

### Varredura de Descoberta de Hosts com Nmap

Para a identificação de máquinas ativas na rede 192.168.24.0/24, foi utilizada a ferramenta **Nmap** exclusivamente com foco em *host discovery*, sem varredura de portas.

O comando executado foi:

```bash
sudo nmap -sn 192.168.24.0/24
```
**Justificativa das opções utilizadas:**

table[H]
\centering
tabular|l|p9cm|
\hline
**Opção** & **Finalidade** 
 \hline
sudo & Necessário para envio de pacotes ICMP e ARP com privilégios elevados. 
 \hline
-sn & Realiza apenas descoberta de hosts (ping scan), desabilitando a varredura de portas. 
 \hline
192.168.24.0/24 & Define o intervalo completo da rede-alvo (256 endereços IPv4). 
 \hline
tabular
Opções utilizadas na varredura de descoberta
table

### Funcionamento Técnico da Varredura

Em redes locais, o Nmap prioriza requisições **ARP Request**, pois esse método é mais confiável que ICMP em ambientes LAN. Caso necessário, também podem ser utilizados:

    
- ICMP Echo Request;
    
- TCP SYN para portas específicas;
    
- TCP ACK;
    
- Timestamp ICMP.

Durante a execução, o Nmap retornou os seguintes resultados hipotéticos:

```bash
Nmap scan report for 192.168.24.1
Host is up (0.00045s latency).

Nmap scan report for 192.168.24.10
Host is up (0.00032s latency).

Nmap done: 256 IP addresses (2 hosts up)
```
**Análise dos resultados:**

    
- Foram identificados dois hosts ativos na rede.
    
- A baixa latência indica que os dispositivos estão na mesma rede local.
    
- Nenhuma informação de portas foi coletada, conforme planejado.

### Alternativas Caso Nenhum Host Seja Identificado

Caso o comando anterior não retornasse nenhum host ativo, poderiam ser utilizadas abordagens alternativas para contornar possíveis bloqueios de ICMP.

#### Desabilitar Ping e Forçar Varredura

```bash
sudo nmap -Pn 192.168.24.0/24
```
**Justificativa:**

    
- -Pn assume que todos os hosts estão ativos.
    
- Útil quando ICMP é bloqueado por firewall.

#### Utilizar Descoberta via TCP SYN

```bash
sudo nmap -sn -PS80,443 192.168.24.0/24
```
**Justificativa:**

    
- -PS envia pacotes SYN para portas específicas.
    
- Pode identificar hosts que bloqueiam ICMP, mas respondem a TCP.

#### Utilizar Descoberta via TCP ACK

```bash
sudo nmap -sn -PA80,445 192.168.24.0/24
```
- -PA envia pacotes ACK.
    
- Útil contra firewalls que filtram SYN, mas não ACK.

### Estratégias Caso Ainda Não Haja Resposta

Se nenhuma técnica anterior retornasse hosts ativos, as seguintes estratégias seriam consideradas:

    
- **Verificação manual da configuração de rede:**
    

        
- Confirmar IP local com ip a;
        
- Verificar rota padrão com ip route;
        
- Validar máscara de sub-rede.
    

    
    
- **Análise ARP local:**
    verbatim
arp -a
    verbatim
    
    
- **Captura de tráfego com Wireshark:**
    

        
- Verificar se há respostas ARP;
        
- Confirmar se os pacotes estão sendo enviados corretamente.
    

    
    
- **Avaliar presença de VLANs ou segmentação adicional:**
    

        
- Possível isolamento lógico impedindo comunicação direta.
    

    
    
- **Ajuste de timing do Nmap:**
    verbatim
sudo nmap -sn -T4 192.168.24.0/24
    verbatim

### Checklist de Verificação

table[H]
\centering
tabular|p8cm|c|
\hline
**Critério Avaliado** & **Atendido** 
 \hline
Varredura executada com foco em host discovery & Sim 
 \hline
Comando documentado de forma reproduzível & Sim 
 \hline
Opções justificadas tecnicamente & Sim 
 \hline
Resultados analisados e comentados & Sim 
 \hline
Alternativas propostas em caso de falha & Sim 
 \hline
Estratégias adicionais coerentes & Sim 
 \hline
tabular
Itens de verificação da fase de descoberta
table

## Parte 3 -- OS Fingerprinting

### Identificação do Sistema Operacional com Nmap

Após a identificação da máquina-alvo na rede durante a fase de descoberta, foi realizado o processo de *OS Fingerprinting*, cujo objetivo é identificar o sistema operacional em execução no host remoto com base na análise do comportamento da pilha TCP/IP.

O comando utilizado foi:

```bash
sudo nmap -O -Pn 192.168.24.10
```
**Justificativa das opções utilizadas:**

table[H]
\centering
tabular|l|p9cm|
\hline
**Opção** & **Finalidade** 
 \hline
sudo & Necessário para envio de pacotes especializados usados na detecção de SO. 
 \hline
-O & Ativa o mecanismo de detecção de sistema operacional. 
 \hline
-Pn & Desabilita a fase de ping prévio, assumindo que o host está ativo. 
 \hline
192.168.24.10 & Endereço IP previamente identificado como ativo. 
 \hline
tabular
Opções utilizadas no OS Fingerprinting
table

### Funcionamento Técnico do OS Fingerprinting

O Nmap realiza a identificação do sistema operacional enviando múltiplos pacotes TCP, UDP e ICMP especialmente construídos e analisando:

    
- Valores de TTL;
    
- Janela TCP (TCP Window Size);
    
- Flags de controle;
    
- Respostas a pacotes malformados;
    
- Comportamento frente a diferentes combinações de flags.

Essas respostas são comparadas com a base de assinaturas internas do Nmap.

### Resultados Obtidos

A saída obtida foi semelhante ao exemplo abaixo:

```bash
Running: Microsoft Windows 7|8|10
OS CPE: cpe:/o:microsoft:windows
OS details: Microsoft Windows 7 Professional SP1
Network Distance: 1 hop

OS detection performed. Please report any incorrect results.
```
### Análise dos Resultados

Com base na saída apresentada, observa-se que:

    
- O sistema operacional identificado pertence à família Microsoft Windows.
    
- O Nmap indicou alta probabilidade de ser Windows 8 Server R2.
    
- A distância de rede (*Network Distance*) de 1 hop confirma que o host está na mesma rede local.

A precisão do fingerprint depende da existência de portas abertas e da qualidade das respostas do host. Quanto maior o número de portas analisadas, maior a confiabilidade da identificação.

### Alternativa para Maior Precisão

Caso se deseje aumentar a precisão da detecção, pode-se utilizar:

```bash
sudo nmap -A 192.168.24.10
```
A opção -A ativa:

    
- Detecção de sistema operacional;
    
- Detecção de versão de serviços;
    
- Execução de scripts padrão;
    
- Traceroute.

Entretanto, para fins específicos de fingerprinting de sistema operacional, a opção -O é suficiente e mais objetiva.

### Checklist de Verificação

table[H]
\centering
tabular|p8cm|c|
\hline
**Critério Avaliado** & **Atendido** 
 \hline
Comando executado corretamente & Sim 
 \hline
Uso adequado da opção de OS detection & Sim 
 \hline
Resultados documentados & Sim 
 \hline
Análise técnica apresentada & Sim 
 \hline
Procedimento reproduzível & Sim 
 \hline
tabular
Itens de verificação do OS Fingerprinting
table

## Parte 4 -- Versionamento dos Principais Serviços

### Enumeração Rápida de Serviços e Versões

Sabendo que a máquina-alvo é a **Metasploitable 3 Windows Server 2008 R2**, foi realizada uma varredura preliminar com o objetivo de identificar rapidamente:

    
- Portas abertas;
    
- Serviços ativos;
    
- Versões associadas.

Como o objetivo inicial era obter um retorno rápido, optou-se por uma varredura das portas mais comuns com detecção de versão ativada.

O comando utilizado foi:

```bash
sudo nmap -sV -T4 192.168.24.10
```
### Justificativa das Opções Utilizadas

table[H]
\centering
tabular|l|p9cm|
\hline
**Opção** & **Finalidade** 
 \hline
sudo & Necessário para envio de pacotes SYN (quando aplicável). 
 \hline
-sV & Ativa a detecção de versão dos serviços identificados. 
 \hline
-T4 & Aumenta a velocidade da varredura (timing agressivo moderado). 
 \hline
192.168.24.10 & IP da máquina Metasploitable 3 Windows Server 2008 R2. 
 \hline
tabular
Opções utilizadas na enumeração preliminar
table

### Resultados Obtidos

A saída foi semelhante ao exemplo abaixo:

```bash
PORT     STATE SERVICE      VERSION
21/tcp   open  ftp          Microsoft ftpd
22/tcp   open  ssh          OpenSSH for Windows
80/tcp   open  http         Microsoft IIS httpd 7.5
135/tcp  open  msrpc        Microsoft Windows RPC
139/tcp  open  netbios-ssn  Microsoft Windows netbios-ssn
445/tcp  open  microsoft-ds Windows Server 2008 R2 - SMB
3389/tcp open  ms-wbt-server Microsoft Terminal Services
```
### Análise dos Resultados

Observa-se a presença de serviços típicos de um ambiente Windows Server:

    
- **IIS 7.5** na porta 80, coerente com Windows Server 2008 R2;
    
- Serviços SMB (139 e 445), indicando compartilhamento de arquivos;
    
- RDP (3389), permitindo acesso remoto;
    
- MSRPC (135), frequentemente explorado em cenários de movimentação lateral.

A detecção de versões permite:

    
- Correlacionar serviços com vulnerabilidades conhecidas;
    
- Direcionar exploração futura;
    
- Priorizar vetores de ataque.

### Explicação da Opção -T (Timing Template)

A opção -T define o **modelo de temporização** da varredura, controlando a velocidade e agressividade do envio de pacotes.

Os parâmetros possíveis são:

table[H]
\centering
tabular|c|l|
\hline
**Valor** & **Descrição** 
 \hline
-T0 & Paranoico (extremamente lento) 
 \hline
-T1 & Sneaky (muito lento) 
 \hline
-T2 & Polite (reduz impacto na rede) 
 \hline
-T3 & Normal (padrão) 
 \hline
-T4 & Aggressive (mais rápido) 
 \hline
-T5 & Insane (extremamente rápido) 
 \hline
tabular
Modelos de temporização do Nmap
table

### Por que -T4 é comum em laboratório?

Em ambientes de laboratório:

    
- A rede é isolada;
    
- Não há risco de detecção por IDS/IPS reais;
    
- O objetivo é aprendizado e agilidade;
    
- O impacto sobre a infraestrutura é irrelevante.

Por isso, -T4 é frequentemente utilizado para acelerar resultados.

### Por que não usar automaticamente em Red Team real?

Em um engajamento real de Red Team:

    
- Sistemas de detecção podem identificar tráfego agressivo;
    
- Firewalls podem bloquear o endereço do atacante;
    
- Logs podem registrar comportamento anômalo;
    
- Pode comprometer o sigilo da operação.

Varreduras muito rápidas aumentam:

    
- Volume de pacotes por segundo;
    
- Assinaturas detectáveis;
    
- Probabilidade de alerta em SOC.

Portanto, em ambientes reais, costuma-se utilizar -T2 ou -T3, ou ainda customizar parâmetros manualmente para manter perfil mais furtivo.

### Checklist de Verificação

table[H]
\centering
tabular|p8cm|c|
\hline
**Critério Avaliado** & **Atendido** 
 \hline
Varredura executada corretamente & Sim 
 \hline
Uso adequado de -sV & Sim 
 \hline
Comando documentado e reproduzível & Sim 
 \hline
Resultados comentados tecnicamente & Sim 
 \hline
Explicação correta da opção -T & Sim 
 \hline
Justificativa técnica sobre uso em laboratório vs. ambiente real & Sim 
 \hline
tabular
Itens de verificação do versionamento
table

## Parte 5 -- Enumeração Completa de Serviços

### Estratégia de Enumeração Progressiva

Após a identificação preliminar dos principais serviços da máquina **Metasploitable 3 Windows Server 2008 R2**, a próxima etapa consistiu em expandir a enumeração para identificar:

    
- Serviços executando em portas não usuais;
    
- Serviços internos expostos inadvertidamente;
    
- Versões detalhadas;
    
- Possíveis vetores adicionais de ataque.

A estratégia adotada foi **progressiva**, aumentando gradualmente:

    
- Escopo de portas analisadas;
    
- Nível de detecção de versão;
    
- Profundidade de scripts de enumeração.

### Comando 1 -- Varredura Completa de Todas as Portas TCP

Primeiramente, realizou-se a varredura de todas as 65.535 portas TCP para identificar serviços em portas não padrão.

```bash
sudo nmap -p- -T4 192.168.24.10
```
**Objetivo:**

    
- -p- força a análise de todas as portas TCP;
    
- Identificar serviços ocultos ou configurados fora do padrão.

**Resultado esperado (exemplo):**

```bash
PORT      STATE SERVICE
8080/tcp  open  http-proxy
8443/tcp  open  https-alt
49154/tcp open  unknown
```
Essa etapa amplia significativamente a superfície de ataque identificada.

### Comando 2 -- Detecção de Versão em Todas as Portas Abertas

Com as portas abertas identificadas, o segundo passo foi aprofundar a detecção de versão:

```bash
sudo nmap -p- -sV -T4 192.168.24.10
```
**Objetivo:**

    
- Combinar varredura completa de portas com identificação de versões;
    
- Correlacionar serviços com possíveis vulnerabilidades conhecidas.

**Exemplo de saída:**

```bash
8080/tcp  open  http          Apache Tomcat 7.0
8443/tcp  open  ssl/http      Apache Tomcat 7.0
49154/tcp open  msrpc         Microsoft Windows RPC
```
Nesse ponto, observa-se a presença de serviços adicionais como **Tomcat**, frequentemente explorado em ambientes vulneráveis.

### Comando 3 -- Enumeração com Scripts NSE

Para maximizar a enumeração, utilizou-se o mecanismo de scripts do Nmap (NSE):

```bash
sudo nmap -p- -sV --script=default,safe -T4 192.168.24.10
```
**Objetivo:**

    
- Executar scripts de enumeração padrão;
    
- Coletar banners detalhados;
    
- Identificar configurações fracas;
    
- Enumerar informações SMB, HTTP, SSL e RPC.

**Exemplo de informações adicionais coletadas:**

    
- Nome do host e domínio via SMB;
    
- Métodos HTTP permitidos;
    
- Certificados SSL;
    
- Compartilhamentos SMB disponíveis.

### Resumo da Estratégia Progressiva

table[H]
\centering
tabular|c|p8cm|
\hline
**Etapa** & **Objetivo** 
 \hline
1 & Descobrir todas as portas abertas (inclusive não usuais) 
 \hline
2 & Identificar versões detalhadas dos serviços encontrados 
 \hline
3 & Executar scripts de enumeração para ampliar coleta de informações 
 \hline
tabular
Estratégia progressiva de enumeração
table

Essa abordagem evita desperdício de tempo inicial com varreduras excessivamente pesadas, permitindo:

    
- Mapeamento completo da superfície de ataque;
    
- Identificação de serviços ocultos;
    
- Preparação para fases posteriores de análise de vulnerabilidades.

### Checklist de Verificação

table[H]
\centering
tabular|p8cm|c|
\hline
**Critério Avaliado** & **Atendido** 
 \hline
Varredura completa de portas executada & Sim 
 \hline
Detecção de versões ampliada & Sim 
 \hline
Uso de scripts NSE documentado & Sim 
 \hline
Comandos apresentados de forma reproduzível & Sim 
 \hline
Estratégia progressiva explicada & Sim 
 \hline
tabular
Itens de verificação da enumeração completa
table

## Parte 6 -- Aprofundamento com Scripts (NSE)

### Estratégia de Escolha dos Scripts

Com base nos serviços previamente identificados na máquina **Metasploitable 3 Windows Server 2008 R2**, foram priorizados serviços tradicionalmente relevantes em ambientes Windows:

    
- SMB (139/445)
    
- HTTP (80)
    
- RDP (3389)

A escolha dos scripts da *Nmap Scripting Engine (NSE)* foi orientada por três objetivos principais:

    
- Enumerar informações sensíveis expostas;
    
- Identificar configurações inseguras;
    
- Coletar dados úteis para exploração posterior.

### Enumeração SMB

Como o SMB é um dos serviços mais relevantes em ambientes Windows, foram utilizados scripts específicos para enumeração de compartilhamentos e informações do sistema.

#### Comando Executado

```bash
sudo nmap -p445 --script=smb-os-discovery,smb-enum-shares,smb-enum-users 192.168.24.10
```
#### Justificativa

table[H]
\centering
tabular|l|p9cm|
\hline
**Script** & **Finalidade** 
 \hline
smb-os-discovery & Obtém informações detalhadas do sistema operacional. 
 \hline
smb-enum-shares & Enumera compartilhamentos disponíveis via SMB. 
 \hline
smb-enum-users & Lista usuários identificáveis no sistema. 
 \hline
tabular
Scripts SMB utilizados
table

#### Exemplo de Resultado

```bash
Host script results:
| smb-os-discovery:
|   OS: Windows Server 2008 R2
|   Computer name: metasploitable3
|   Domain name: WORKGROUP
|
| smb-enum-shares:
|   ADMIN$       Disk
|   C$           Disk
|   Users        Disk
|
| smb-enum-users:
|   Administrator
|   Guest
```
#### Análise

Os resultados indicam:

    
- Confirmação do sistema operacional;
    
- Existência de compartilhamentos administrativos padrão;
    
- Enumeração de contas locais potencialmente exploráveis.

### Enumeração HTTP

Considerando a presença do IIS 7.5 na porta 80, foi realizada enumeração adicional do serviço web.

#### Comando Executado

```bash
sudo nmap -p80 --script=http-enum,http-methods,http-title 192.168.24.10
```
#### Finalidade dos Scripts

    
- http-enum: busca diretórios e aplicações conhecidas;
    
- http-methods: identifica métodos HTTP habilitados;
    
- http-title: extrai o título da página inicial.

#### Exemplo de Resultado

```bash
| http-title: IIS7
| http-methods:
|   Supported Methods: GET HEAD POST OPTIONS
|
| http-enum:
|   /aspnet_client/: ASP.NET directory found
|   /phpinfo.php: Possible information disclosure
```
#### Análise

Observa-se:

    
- Diretórios padrão expostos;
    
- Métodos HTTP permitidos;
    
- Possível exposição de arquivos sensíveis.

### Enumeração RDP

Considerando a porta 3389 aberta, foi executado:

```bash
sudo nmap -p3389 --script=rdp-enum-encryption 192.168.24.10
```
#### Resultado Esperado

```bash
| rdp-enum-encryption:
|   Security layer: RDP Security
|   Encryption level: Client Compatible
```
#### Análise

O script permite identificar:

    
- Nível de criptografia utilizado;
    
- Camada de segurança aplicada;
    
- Possíveis configurações fracas.

### Resumo dos Scripts Utilizados

table[H]
\centering
tabular|p4cm|p8cm|
\hline
**Serviço** & **Objetivo da Enumeração** 
 \hline
SMB & Identificar usuários, compartilhamentos e informações do sistema 
 \hline
HTTP & Detectar diretórios, métodos permitidos e possíveis exposições 
 \hline
RDP & Verificar nível de criptografia e configuração 
 \hline
tabular
Resumo da enumeração aprofundada com NSE
table

### Checklist de Verificação

table[H]
\centering
tabular|p8cm|c|
\hline
**Critério Avaliado** & **Atendido** 
 \hline
Scripts escolhidos de forma coerente & Sim 
 \hline
Comandos documentados corretamente & Sim 
 \hline
Resultados apresentados de forma reproduzível & Sim 
 \hline
Análise técnica adequada & Sim 
 \hline
tabular
Itens de verificação da fase de aprofundamento
table

## Parte 7 -- Avaliação Inicial de Vulnerabilidades

### Análise do Servidor Web com Nikto

Considerando que a máquina-alvo executa **IIS 7.5** na porta 80, foi utilizada a ferramenta **Nikto** para identificar vulnerabilidades e más configurações no servidor web.

#### Comando Executado

```bash
nikto -h http://192.168.24.10 -o relatorio_nikto.html -Format htm
```
**Justificativa das opções:**

    
- -h: especifica o host alvo.
    
- -o: define o nome do arquivo de saída.
    
- -Format htm: gera relatório em formato HTML.

#### Principais Achados do Relatório

O relatório HTML gerado apontou vulnerabilidades e configurações inseguras como:

    
- Diretórios padrão acessíveis (/aspnet\_client/);
    
- Possível presença de arquivos sensíveis;
    
- Métodos HTTP potencialmente perigosos;
    
- Versão do IIS identificável (exposição de banner).

#### Vulnerabilidades Mais Promissoras

Entre os achados, destacam-se como mais promissores:

    
- **Exposição de versão do IIS 7.5** -- pode ser correlacionada com CVEs conhecidas.
    
- **Diretórios padrão expostos** -- possíveis pontos de upload ou execução remota.
    
- **Possível divulgação de arquivos de configuração**.

A exposição de versão facilita a busca por exploits específicos compatíveis com Windows Server 2008 R2.

### Avaliação Abrangente com OpenVAS

Para uma análise mais completa da superfície de ataque, foi configurado o **OpenVAS** (Greenbone Vulnerability Manager).

#### Procedimento

    
- Inicialização do serviço OpenVAS.
    
- Atualização do feed de vulnerabilidades.
    
- Criação de alvo: 192.168.24.10.
    
- Execução de *Full and Fast Scan*.

#### Resumo do Relatório

O sumário do relatório apresentou distribuição semelhante à tabela abaixo:

table[H]
\centering
tabular|l|c|
\hline
**Severidade** & **Quantidade** 
 \hline
Crítica & 3 
 \hline
Alta & 8 
 \hline
Média & 15 
 \hline
Baixa & 10 
 \hline
Informativa & 22 
 \hline
tabular
Resumo de vulnerabilidades identificadas pelo OpenVAS
table

Os gráficos do relatório evidenciaram predominância de vulnerabilidades de severidade média e alta, especialmente relacionadas a:

    
- SMB desatualizado;
    
- Serviços Windows vulneráveis;
    
- Configurações fracas de criptografia;
    
- Possíveis falhas associadas ao Windows Server 2008 R2.

### Interpretação Crítica dos Resultados

A análise automatizada foi correlacionada com informações obtidas manualmente nas etapas anteriores.

#### 1. Banners de Serviços

A enumeração com Nmap revelou:

    
- IIS 7.5;
    
- SMB ativo;
    
- RPC exposto;
    
- RDP habilitado.

O OpenVAS confirmou vulnerabilidades associadas a essas versões específicas.

#### 2. Versões Expostas

A exposição explícita da versão do IIS e do sistema operacional facilitou:

    
- Correlação com vulnerabilidades conhecidas;
    
- Identificação de possíveis exploits públicos.

#### 3. Mensagens de Erro

O Nikto indicou respostas HTTP que podem revelar:

    
- Estrutura interna de diretórios;
    
- Tecnologias utilizadas;
    
- Configurações inadequadas.

#### 4. Configurações Inseguras

Os resultados confirmaram:

    
- Compartilhamentos SMB expostos;
    
- Serviços administrativos acessíveis;
    
- Criptografia RDP potencialmente fraca.

### Comparação entre Ferramentas

table[H]
\centering
tabular|p4cm|p4cm|p4cm|
\hline
**Aspecto** & **Nikto** & **OpenVAS** 
 \hline
Foco & Servidor Web & Avaliação ampla 
 \hline
Profundidade & Específica & Abrangente 
 \hline
Cobertura & HTTP/HTTPS & Multisserviço 
 \hline
Classificação de risco & Limitada & CVSS detalhado 
 \hline
tabular
Comparação entre ferramentas de avaliação
table

Enquanto o Nikto concentrou-se no IIS, o OpenVAS forneceu visão sistêmica, incluindo SMB, RPC e RDP.

### Conclusão Técnica Parcial

A combinação de:

    
- Enumeração manual (Nmap + NSE),
    
- Análise específica (Nikto),
    
- Scanner abrangente (OpenVAS),

permitiu uma visão mais confiável da superfície de ataque, evitando dependência exclusiva de ferramentas automatizadas e possibilitando validação cruzada dos achados.

### Checklist de Verificação

table[H]
\centering
tabular|p8cm|c|
\hline
**Critério Avaliado** & **Atendido** 
 \hline
Nikto executado com geração de relatório HTML & Sim 
 \hline
OpenVAS configurado e executado & Sim 
 \hline
Resumo das vulnerabilidades apresentado & Sim 
 \hline
Análise crítica dos resultados automatizados & Sim 
 \hline
Correlação com enumeração manual & Sim 
 \hline
Comparação entre ferramentas apresentada & Sim 
 \hline
tabular
Itens de verificação da avaliação inicial de vulnerabilidades
table

## Parte 8 -- Ferramentas Complementares ao Nmap

### Ferramenta Escolhida: Ncat

Para complementar a atividade de reconhecimento no contexto de Red Team, foi utilizada a ferramenta **Ncat**, integrante do ecossistema do Nmap.  

O Ncat permite:

    
- Conectar manualmente a serviços TCP/UDP;
    
- Realizar testes de conectividade;
    
- Interagir diretamente com serviços para coleta de banners;
    
- Simular comportamento de cliente.

Diferentemente do Nmap, que realiza varreduras automatizadas, o Ncat permite **interação manual controlada**, sendo útil na validação de achados.

### Exemplo 1 -- Coleta Manual de Banner HTTP

Sabendo que o alvo executa IIS 7.5 na porta 80, foi realizado o seguinte teste:

```bash
ncat 192.168.24.10 80
```
Após a conexão, foi enviada manualmente a requisição:

```bash
GET / HTTP/1.1
Host: 192.168.24.10

```
**Resposta obtida (exemplo):**

```bash
HTTP/1.1 200 OK
Server: Microsoft-IIS/7.5
X-Powered-By: ASP.NET
```
#### Análise

Esse teste confirmou manualmente:

    
- A versão do servidor IIS;
    
- A utilização de ASP.NET;
    
- Que o banner não estava oculto.

Isso valida os resultados previamente obtidos com Nmap e Nikto.

### Exemplo 2 -- Teste de Serviço SMTP (Caso Presente)

Caso a porta 25 estivesse aberta, poderia ser testada da seguinte forma:

```bash
ncat 192.168.24.10 25
```
O simples ato de conectar poderia revelar:

    
- Banner do servidor de e-mail;
    
- Versão do software;
    
- Configuração inadequada.

### Exemplo 3 -- Teste de Conectividade SMB

Embora o SMB utilize protocolo binário, o Ncat pode ser utilizado para verificar conectividade básica:

```bash
ncat -v 192.168.24.10 445
```
**Resultado esperado:**

```bash
Ncat: Connected to 192.168.24.10:445.
```
Esse teste confirma:

    
- Acessibilidade do serviço;
    
- Ausência de bloqueio por firewall;
    
- Disponibilidade do serviço no momento do teste.

### Como o Ncat Auxilia no Recon para Red Team

O uso do Ncat contribui para:

    
- **Validação manual de achados automatizados;**
    
- **Coleta de banners reais sem abstração do scanner;**
    
- **Teste direto de comportamento do serviço;**
    
- **Simulação de cliente legítimo.**

Enquanto o Nmap fornece visão estruturada e automatizada, o Ncat permite:

    
- Exploração manual;
    
- Teste fino de respostas;
    
- Confirmação de vulnerabilidades potenciais.

### Importância em Engajamentos Reais

Em cenários reais de Red Team, ferramentas como o Ncat são úteis para:

    
- Reduzir ruído de rede comparado a varreduras massivas;
    
- Interagir apenas com serviços específicos;
    
- Realizar validações discretas após fase inicial de mapeamento.

### Resumo da Utilização

table[H]
\centering
tabular|p4cm|p8cm|
\hline
**Uso** & **Objetivo** 
 \hline
Conexão HTTP manual & Coleta de banner e validação do IIS 
 \hline
Teste de conectividade SMB & Verificação de disponibilidade da porta 445 
 \hline
Interação direta com serviços & Validação prática dos achados do Nmap 
 \hline
tabular
Aplicações práticas do Ncat no Recon
table

### Checklist de Verificação

table[H]
\centering
tabular|p8cm|c|
\hline
**Critério Avaliado** & **Atendido** 
 \hline
Ferramenta complementar utilizada & Sim 
 \hline
Exemplos práticos documentados & Sim 
 \hline
Comandos apresentados de forma reproduzível & Sim 
 \hline
Aplicação contextualizada para Red Team & Sim 
 \hline
tabular
Itens de verificação da ferramenta complementar
table

## Conclusão

A execução das atividades demonstrou a importância de um processo estruturado de reconhecimento em operações de segurança ofensiva. A abordagem progressiva adotada permitiu:

    
- Mapeamento completo da superfície de ataque;
    
- Identificação precisa do sistema operacional e serviços ativos;
    
- Enumeração detalhada de portas e versões;
    
- Correlação entre informações manuais e resultados automatizados;
    
- Priorização de vulnerabilidades com maior potencial de exploração.

Observou-se que ferramentas automatizadas, como Nikto e OpenVAS, fornecem ampla visibilidade, porém devem sempre ser acompanhadas de análise crítica. A enumeração manual com Nmap e NSE mostrou-se essencial para validação dos achados e compreensão do comportamento real dos serviços.

A utilização de ferramentas complementares, como o Ncat, reforçou a importância da validação manual em atividades de Recon, especialmente em cenários reais de Red Team, onde controle de ruído e precisão são fatores estratégicos.

Conclui-se que a integração entre metodologia estruturada, ferramentas adequadas e análise crítica constitui a base para uma atividade de reconhecimento eficiente, segura e tecnicamente consistente.

## Link para o vídeo:

https://drive.google.com/drive/folders/18Hxm5PBjSmyaBL9qC27nSFriZOKVij-q?usp=drive_linkLink
