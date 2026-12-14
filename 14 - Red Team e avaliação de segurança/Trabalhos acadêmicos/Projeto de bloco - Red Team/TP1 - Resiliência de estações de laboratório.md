---
tipo: trabalho-academico
titulo_original: Projeto de Bloco — Segurança Ofensiva com Red Team —  TP1
arquivo_origem: 99 - Anexos/Projeto_de_Bloco__Segurança_Ofensiva_com_Red_Team___TP1.zip
sha256_origem: 2dec4312a10301e34c41858ce7bc8b5be11d9b710e3c9d8740c0cd886d68c6f8
estado_documento: material-importado
quantidade_arquivos: 1
areas_relacionadas:
- area/sistemas-e-endpoints
- area/continuidade-e-resiliencia
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/trabalho-academico
- origem/anexo
- tecnologia/kali-linux
- estudo/trabalho
- tema/validacao-de-controles
cobertura_conteudo: completa
responsavel: gds_area_14
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
id_pratica: gds-14-d20f21442c
titulo_pratica: Resiliência de estações de laboratório
origem_pratica: Proposta de estudo adaptada do material acadêmico. Consulte o enunciado original para os requisitos e critérios oficiais.
competencias_importadas:
- area/red-team-e-avaliacao-de-seguranca
- area/forense-digital
- tema/avaliacoes-e-escopo
competencias:
- Verificar restauração
- Documentar isolamento
pre_requisitos:
- Máquinas virtuais
- Controle de versões
entrega_esperada: Roteiro de recuperação de uma estação com cópia de segurança e política de rede.
criterios_avaliacao:
- Identifica quais dados e configurações devem ser recuperados.
- Define evidências de integridade e funcionamento após a restauração.
papel_estudo: trabalho
disciplina: Projeto de bloco - Red Team
etapa: TP1
temas_anteriores:
- tema/avaliacoes-e-escopo
areas_importadas:
- area/red-team-e-avaliacao-de-seguranca
- area/forense-digital
- area/red-team
areas_de_origem:
- 03 - Sistemas e endpoints
- 23 - Continuidade e resiliência
area_principal: 14 - Red Team e avaliação de segurança
ordem_etapa: 10
---
# Projeto de bloco - Red Team · TP1 - Resiliência de estações de laboratório

[[00 - Início e mapas/Faculdade/Disciplina - Projeto de bloco - Red Team|Projeto de bloco - Red Team]]  ·  [[14 - Red Team e avaliação de segurança/Trabalhos acadêmicos/Projeto de bloco - Red Team/Mapas/Mapa mental - TP1 - Resiliência de estações de laboratório|Mapa mental]]

Pacote original: [[99 - Anexos/Projeto_de_Bloco__Segurança_Ofensiva_com_Red_Team___TP1.zip]]. Arquivos internos: 1. SHA-256: 2dec4312a10301e34c41858ce7bc8b5be11d9b710e3c9d8740c0cd886d68c6f8.

## Mapas relacionados

- Área principal · [[14 - Red Team e avaliação de segurança/Mapa - Red Team e avaliação de segurança|Red Team e avaliação de segurança]]
- Conexões · [[03 - Sistemas e endpoints/Mapa - Sistemas e endpoints|Sistemas e endpoints]]  ·  [[23 - Continuidade e resiliência/Mapa - Continuidade e resiliência|Continuidade e resiliência]]

Os originais extraídos estão sob 99 - Anexos/Extraídos/Projeto_de_Bloco__Segurança_Ofensiva_com_Red_Team___TP1. Binários não foram executados.

## Arquivos

- main.tex → 99 - Anexos/Extraídos/Projeto_de_Bloco__Segurança_Ofensiva_com_Red_Team___TP1/main.tex (36001 bytes, SHA-256 d0067dcddd4dc2ab3c369e0b79dcf035f0b5de6b3d405934a692a8eb7ec5edf4)

## main.tex

\titleGM

## Introdução

A preparação adequada de um ambiente de laboratório é um passo fundamental para a realização de atividades práticas em segurança da informação, especialmente em contextos de segurança ofensiva e testes controlados. A utilização de ambientes isolados permite que experimentos técnicos sejam conduzidos de forma segura, evitando impactos em redes externas e garantindo que todas as atividades ocorram dentro de um escopo autorizado.

Neste trabalho foi realizada a instalação, configuração e preparação de um ambiente baseado no sistema operacional **Kali Linux**, amplamente utilizado em pesquisas, auditorias e práticas educacionais relacionadas à segurança cibernética. O processo incluiu desde a instalação inicial do sistema até a implementação de mecanismos de controle, automação, monitoramento e organização do ambiente de laboratório.

Ao longo do projeto, foram aplicadas boas práticas de administração de sistemas e engenharia de ambientes experimentais, incluindo atualização do sistema, configuração de rede isolada, criação de usuários e grupos apropriados, instalação de ferramentas essenciais e implementação de scripts de automação. Além disso, foram utilizados mecanismos de controle de versão, backup e verificação de integridade, garantindo que o ambiente possa ser reproduzido e restaurado de maneira confiável.

Outro aspecto importante abordado foi a implementação de controles básicos de segurança, como a utilização de firewall local, desativação de serviços desnecessários e criação de procedimentos de auditoria e monitoramento. Essas medidas contribuem para reduzir a superfície de ataque do sistema e aumentar a visibilidade sobre o funcionamento do ambiente.

Por fim, também foram preparados utilitários de observabilidade e coleta de informações operacionais, permitindo acompanhar o estado do sistema e registrar evidências relevantes durante a execução das atividades. Todos os procedimentos realizados foram devidamente documentados por meio de arquivos de configuração, logs e registros técnicos, assegurando rastreabilidade e organização do laboratório.

Dessa forma, o ambiente preparado neste trabalho estabelece uma base sólida e confiável para a realização das próximas atividades práticas de segurança ofensiva, garantindo que os experimentos sejam conduzidos de maneira estruturada, reproduzível e dentro de um contexto controlado.

##  Instalação e Preparação do Sistema Kali Linux

### Objetivo da Atividade

O objetivo desta atividade consiste em realizar a instalação, atualização e preparação inicial do sistema operacional Kali Linux, estabelecendo uma base confiável e segura para a execução das atividades práticas de segurança ofensiva ao longo do projeto.  

Durante o processo, buscou-se documentar todas as etapas relevantes da configuração do sistema, garantindo rastreabilidade, organização e reprodutibilidade do ambiente de laboratório.  

Além da instalação, foram realizadas tarefas essenciais de administração de sistemas, incluindo atualização de pacotes, configuração de rede, definição de parâmetros do sistema, criação de usuários, instalação de ferramentas de segurança e automação de processos por meio de scripts Bash.

### Instalação do Kali Linux

O Kali Linux foi instalado em uma máquina virtual conforme as orientações fornecidas pelo professor. A virtualização permite a criação de ambientes isolados, reduzindo riscos ao sistema principal e possibilitando a execução controlada de experimentos de segurança.

Após a conclusão da instalação, foram registradas informações relevantes sobre o sistema no arquivo **sistema\_info.txt**.

table[H]
\centering
tabular|l|l|
\hline
**Informação** & **Descrição** 
 \hline
Sistema Operacional & Kali Linux 
 \hline
Versão & Kali Linux Rolling (última versão disponível) 
 \hline
Ambiente & Máquina Virtual 
 \hline
Data de Instalação & Registrada no arquivo sistema\_info.txt 
 \hline
tabular
Informações básicas do sistema
table

O comando utilizado para registrar as informações foi:

```bash
uname -a > sistema_info.txt
cat /etc/os-release >> sistema_info.txt
date >> sistema_info.txt
```
### Atualização de Repositórios e Pacotes

Após a instalação inicial do sistema, foi realizada a atualização completa dos repositórios e pacotes, garantindo que todas as ferramentas e dependências estivessem atualizadas.

A atualização foi realizada utilizando os comandos padrão do gerenciador de pacotes **APT**.

```bash
sudo apt update
sudo apt full-upgrade -y
```
As saídas relevantes desse processo foram registradas no arquivo:

```bash
update_log.txt
```
Para registrar o processo, utilizou-se:

```bash
sudo apt update | tee update_log.txt
sudo apt full-upgrade -y | tee -a update_log.txt
```
A atualização regular do sistema é uma prática fundamental em ambientes de segurança, pois corrige vulnerabilidades e mantém o ambiente alinhado com as versões mais recentes das ferramentas.

### Verificação de Rede e Conectividade

Em seguida, foram verificadas as configurações de rede do sistema, incluindo endereço IP, interfaces de rede, conectividade externa e resolução DNS.

As informações foram registradas no arquivo:

```bash
network_info.txt
```
Os comandos utilizados foram:

```bash
ip a > network_info.txt
ip route >> network_info.txt
ping -c 4 google.com >> network_info.txt
cat /etc/resolv.conf >> network_info.txt
```
table[H]
\centering
tabular|l|l|
\hline
**Comando** & **Finalidade** 
 \hline
ip a & Listar interfaces e endereços IP 
 \hline
ip route & Verificar rotas da rede 
 \hline
ping & Testar conectividade externa 
 \hline
resolv.conf & Verificar configuração DNS 
 \hline
tabular
Comandos de diagnóstico de rede
table

A verificação de conectividade garante que o sistema possa acessar repositórios, atualizar ferramentas e interagir com alvos de laboratório quando necessário.

### Configuração de Hostname e Timezone

Para padronizar o ambiente, foram configurados o **hostname** do sistema e o **timezone**. Essas configurações são importantes para organização de logs e identificação da máquina em ambientes de rede.

O processo foi documentado no arquivo:

```bash
config_system.txt
```
Os comandos utilizados foram:

```bash
sudo hostnamectl set-hostname kali-lab
timedatectl set-timezone America/Sao_Paulo
hostnamectl >> config_system.txt
timedatectl >> config_system.txt
```
### Criação de Usuário Não Privilegiado e Grupo de Trabalho

Para manter boas práticas de segurança operacional, foi criado um usuário não privilegiado destinado à execução de experimentos e testes.

Também foi criado um grupo de trabalho para organização de permissões.

As informações foram registradas no arquivo:

```bash
users_groups.txt
```
Comandos utilizados:

```bash
sudo groupadd labteam
sudo useradd -m -G labteam labuser
sudo passwd labuser
id labuser > users_groups.txt
getent group labteam >> users_groups.txt
```
table[H]
\centering
tabular|l|l|
\hline
**Elemento** & **Finalidade** 
 \hline
labuser & Usuário para execução de experimentos 
 \hline
labteam & Grupo para organização de permissões 
 \hline
tabular
Usuários e grupos criados no sistema
table

### Instalação de Ferramentas Básicas de Laboratório

Foram instaladas ferramentas essenciais para atividades de análise de rede, segurança ofensiva e administração de sistemas.

```bash
sudo apt install -y git curl wget net-tools htop tmux nmap wireshark tcpdump \
build-essential python3 python3-pip seclists
```
A lista das ferramentas instaladas foi registrada em:

```bash
tools_installed.txt
```
```bash
dpkg -l | grep -E "nmap|wireshark|tcpdump|git|curl|wget" > tools_installed.txt
```
### Criação da Estrutura de Diretórios do Laboratório

Para organizar os experimentos e ferramentas utilizadas no projeto, foi criada uma estrutura de diretórios dedicada ao laboratório.

**Diretórios criados:**

- /opt/labtools

-  /lab-workspace

-  /lab-workspace/logs

-  /lab-workspace/scripts

-  /lab-workspace/results

Comandos utilizados:

```bash
sudo mkdir -p /opt/labtools
mkdir -p  /lab_workspace/logs,scripts,results
sudo chmod 755 /opt/labtools
```
Essa organização facilita o gerenciamento dos experimentos e a separação entre ferramentas, scripts e resultados.

### Script de Automação setup\_kali.sh

Para automatizar etapas repetitivas da configuração do ambiente, foi desenvolvido um script Bash denominado:

```bash
setup_kali.sh
```
O script executa tarefas como:

- Atualização do sistema

- Criação de diretórios

- Instalação de ferramentas

- Coleta de informações do sistema

- Geração de arquivos de log

Exemplo simplificado da estrutura do script:

```bash
#!/bin/bash

LOGFILE="setup_log.txt"

echo "[`date`] Iniciando configuração do Kali" | tee -a $LOGFILE

sudo apt update
sudo apt full-upgrade -y

mkdir -p  /lab_workspace/logs,scripts,results

echo "[`date`] Configuração finalizada" | tee -a $LOGFILE
```
### Registro de Log de Execução

Durante a execução do script de automação, foi gerado um arquivo de log contendo registros com **timestamps** para auditoria das atividades.

Arquivo gerado:

```bash
setup_log.txt
```
Exemplo de entrada de log:

```bash
[2026-03-08 14:02:11] Iniciando configuração do Kali
[2026-03-08 14:02:35] Atualização de pacotes concluída
[2026-03-08 14:03:02] Diretórios do laboratório criados
[2026-03-08 14:03:20] Instalação finalizada
```
A manutenção de logs detalhados é uma prática importante em ambientes de segurança, pois permite auditoria e análise posterior das ações realizadas no sistema.

### Criação do Arquivo de Flag do Sistema

Por fim, foi criado o arquivo solicitado para validação da atividade:

```bash
/etc/flag_kali.txt
```
Comando utilizado:

```bash
echo "Kali Linux pronto para atividades de laboratório autorizado" | \
sudo tee /etc/flag_kali.txt
```
Esse arquivo serve como evidência de que o sistema foi preparado corretamente para as atividades de laboratório e está pronto para ser utilizado nos exercícios de segurança ofensiva.

## Fluxo de Trabalho com Scripts e Versionamento

### Objetivo da Atividade

Esta etapa teve como objetivo estabelecer um fluxo de trabalho organizado para o gerenciamento de scripts, automação de tarefas e controle de versões dentro do ambiente de laboratório.  

A utilização de scripts e sistemas de versionamento permite garantir **reprodutibilidade**, **rastreabilidade** e **controle das modificações realizadas no ambiente**. Dessa forma, todas as mudanças realizadas no sistema podem ser registradas, auditadas e restauradas quando necessário.

### Organização dos Scripts do Laboratório

Todos os scripts utilizados no laboratório foram organizados dentro do diretório dedicado:

```bash
 /lab_workspace/scripts
```
Após a criação ou movimentação dos scripts para esse diretório, foram aplicadas permissões de execução.

Comando utilizado:

```bash
chmod +x  /lab_workspace/scripts/*.sh
```
Essa organização facilita a manutenção do ambiente e permite a execução padronizada das ferramentas desenvolvidas ao longo do projeto.

table[H]
\centering
tabular|l|l|
\hline
**Diretório** & **Finalidade** 
 \hline
 /lab\_workspace/scripts & Armazenamento de scripts de automação 
 \hline
 /lab\_workspace/logs & Armazenamento de logs gerados 
 \hline
 /lab\_workspace/results & Armazenamento de resultados de testes 
 \hline
tabular
Estrutura do ambiente de laboratório
table

### Inicialização do Repositório Git

Para permitir o controle de versões do ambiente, foi inicializado um repositório Git local dentro do diretório principal do laboratório.

Diretório utilizado:

```bash
 /lab_workspace
```
Comandos executados:

```bash
cd  /lab_workspace
git init
git add .
git commit -m "Inicialização do ambiente de laboratório e scripts base"
```
O controle de versões permite acompanhar todas as alterações realizadas nos scripts e configurações do laboratório ao longo do desenvolvimento das atividades.

### Criação do Arquivo README.md

Foi criado um arquivo **README.md** com instruções para reprodução do ambiente. Esse arquivo serve como documentação principal para outros usuários ou para futura reinstalação do laboratório.

Conteúdo resumido do arquivo:

```bash
# Ambiente de Laboratório Kali

Este projeto contém scripts e configurações para preparação de
um ambiente de laboratório de segurança ofensiva.

## Requisitos

- Kali Linux atualizado
- Permissões administrativas

## Instalação

Executar o script:

./scripts/setup_kali.sh

O script irá:

- Atualizar o sistema
- Criar diretórios do laboratório
- Instalar ferramentas essenciais
- Gerar logs de configuração
```
Esse documento permite que o ambiente seja recriado de maneira padronizada.

### Registro de Hashes dos Commits

Para registrar o histórico inicial do projeto, foi criado o arquivo:

```bash
commit_log.txt
```
O arquivo contém os hashes dos primeiros commits realizados no repositório.

Comando utilizado:

```bash
git log --oneline > commit_log.txt
```
Exemplo de saída registrada:

```bash
a13d5c2 Inicialização do ambiente de laboratório
c71b9f4 Adição do script setup_kali.sh
```
Esse registro auxilia na auditoria das alterações realizadas no ambiente.

### Verificação de Diretório no Script setup\_kali.sh

Para evitar execução indevida do script fora do ambiente de laboratório, foi implementada uma verificação simples no início do script **setup\_kali.sh**.

Trecho de código implementado:

```bash
#!/bin/bash

AUTHORIZED_DIR="$HOME/lab_workspace"

if [[ "$PWD" != "$AUTHORIZED_DIR"* ]]; then
    echo "Erro: script deve ser executado dentro de  /lab_workspace"
    exit 1
fi
```
Essa verificação evita execução acidental em diretórios incorretos e contribui para a segurança operacional do laboratório.

### Script de Backup do Ambiente

Foi desenvolvido um script denominado:

```bash
backup_config.sh
```
Esse script cria um backup compactado do ambiente de laboratório e armazena o arquivo no diretório de backups.

Estrutura do script:

```bash
#!/bin/bash

BACKUP_DIR="$HOME/lab_backups"
mkdir -p $BACKUP_DIR

DATE=$(date +"%Y-%m-%d_%H-%M")

tar -czf $BACKUP_DIR/backup_TP1.tar.gz  /lab_workspace

echo "Backup realizado em: $DATE"
```
Diretório de armazenamento dos backups:

```bash
 /lab_backups
```
### Documentação do Processo de Restauração

Foi criado o arquivo:

```bash
restore_instructions.txt
```
Esse documento descreve o procedimento necessário para restaurar o ambiente a partir do backup.

Conteúdo resumido:

```bash
1. Copiar o arquivo backup_TP1.tar.gz para o sistema.

2. Executar o comando:

tar -xzf backup_TP1.tar.gz -C  

3. Verificar a estrutura restaurada:

ls  /lab_workspace
```
Essa documentação permite que o ambiente seja recuperado rapidamente em caso de falhas ou perda de dados.

### Verificação de Integridade do Backup

Para garantir que o backup não foi corrompido, foi calculado o hash SHA-256 do arquivo gerado.

Arquivo de registro:

```bash
backup_hash.txt
```
Comando utilizado:

```bash
sha256sum  /lab_backups/backup_TP1.tar.gz > backup_hash.txt
```
table[H]
\centering
tabular|l|l|
\hline
**Arquivo** & **Função** 
 \hline
backup\_TP1.tar.gz & Arquivo compactado do laboratório 
 \hline
backup\_hash.txt & Hash SHA256 para verificação de integridade 
 \hline
tabular
Arquivos relacionados ao backup
table

### Teste de Restauração em Máquina Virtual Clonada

Para validar a confiabilidade do processo de backup, foi realizado um teste de restauração em uma máquina virtual clonada.

O procedimento seguiu as etapas documentadas em **restore\_instructions.txt**. Após a extração do backup, verificou-se que:

- A estrutura de diretórios foi restaurada corretamente.

- Os scripts mantiveram suas permissões de execução.

- Os arquivos de log e documentação estavam íntegros.

O resultado do teste foi registrado no arquivo:

```bash
restore_test.txt
```
Exemplo de registro:

```bash
Teste realizado em VM clonada.
Backup restaurado com sucesso.
Estrutura de diretórios validada.
Scripts executáveis preservados.
```
### Criação do Arquivo de Validação

Por fim, foi criado o arquivo solicitado para validação da atividade:

```bash
flag_versioning.txt
```
Comando utilizado:

```bash
echo "Controle de versão e backup finalizado" > flag_versioning.txt
```
Esse arquivo serve como evidência de que o fluxo de versionamento e backup foi implementado corretamente no ambiente de laboratório.

## Segurança Básica e Isolamento do Laboratório

### Objetivo da Atividade

O objetivo desta etapa foi garantir que o ambiente de laboratório baseado em Kali Linux estivesse devidamente isolado da rede externa e configurado de forma segura.  

O isolamento de ambientes de teste é uma prática essencial em atividades de **segurança ofensiva**, pois evita que experimentos ou ferramentas utilizadas no laboratório possam impactar sistemas externos ou redes de produção.

Além disso, medidas básicas de segurança foram implementadas para reduzir a superfície de ataque do sistema e melhorar a rastreabilidade das atividades realizadas na máquina virtual.

### Configuração da Rede da Máquina Virtual

A máquina virtual foi configurada utilizando um modo de rede isolado, conforme orientação do professor. Esse modo impede que a máquina virtual interaja diretamente com redes externas ou com a internet pública.

A configuração foi registrada no arquivo:

```bash
network_setup.txt
```
table[H]
\centering
tabular|l|l|
\hline
**Parâmetro** & **Configuração** 
 \hline
Tipo de rede & Host-Only ou NAT interno 
 \hline
Nome da rede virtual & Registrado em network\_setup.txt 
 \hline
Acesso à internet & Restrito 
 \hline
Comunicação entre VMs & Permitida apenas dentro da rede virtual 
 \hline
tabular
Configuração da rede do laboratório
table

O registro da configuração foi realizado com:

```bash
ip a > network_setup.txt
ip route >> network_setup.txt
```
Essa configuração garante que os testes realizados no laboratório permaneçam confinados ao ambiente virtual.

### Criação de Snapshots do Sistema

Antes de realizar alterações críticas no sistema, foram criados **snapshots** (ou checkpoints) da máquina virtual.  

Snapshots permitem restaurar rapidamente o sistema para um estado anterior em caso de falhas ou configurações incorretas.

Os snapshots criados foram registrados no arquivo:

```bash
snapshots.txt
```
Exemplo de registro:

```bash
Snapshot: Kali_Base_Install
Timestamp: 2026-03-08 14:20

Snapshot: Kali_Lab_Configured
Timestamp: 2026-03-08 14:45
```
### Configuração de Firewall Local

Para aumentar a segurança do sistema, foi habilitado um firewall local utilizando a ferramenta **UFW (Uncomplicated Firewall)**.

Primeiramente, o firewall foi ativado:

```bash
sudo apt install ufw -y
sudo ufw enable
```
Em seguida, foram configuradas regras mínimas permitindo apenas comunicações necessárias dentro do laboratório.

```bash
sudo ufw default deny incoming
sudo ufw default allow outgoing
sudo ufw allow ssh
```
As regras aplicadas foram registradas no arquivo:

```bash
ufw_rules.txt
```
Comando utilizado para registro:

```bash
sudo ufw status verbose > ufw_rules.txt
```
table[H]
\centering
tabular|l|l|
\hline
**Regra** & **Descrição** 
 \hline
deny incoming & Bloqueia conexões externas não autorizadas 
 \hline
allow outgoing & Permite conexões iniciadas pela máquina 
 \hline
allow ssh & Permite acesso administrativo quando necessário 
 \hline
tabular
Regras básicas do firewall
table

### Desativação de Serviços Desnecessários

Serviços que não são essenciais para o funcionamento do laboratório foram desativados para reduzir a superfície de ataque do sistema.

O levantamento dos serviços ativos foi realizado com:

```bash
systemctl list-unit-files --type=service
```
Serviços desnecessários foram desabilitados utilizando:

```bash
sudo systemctl disable <servico>
```
A lista de serviços essenciais permitidos foi registrada no arquivo:

```bash
services_allowed.txt
```
Exemplo de serviços mantidos:

- networking

- ssh

- systemd-journald

- cron

### Criação de Conta de Auditoria

Foi criada uma conta específica destinada à auditoria do sistema, com privilégios restritos apenas para leitura e verificação de logs.

Comandos utilizados:

```bash
sudo useradd -m auditor
sudo passwd auditor
```
As atividades de auditoria realizadas foram registradas no arquivo:

```bash
audit_log.txt
```
Exemplo de registro:

```bash
Auditoria iniciada pelo usuário auditor
Verificação de logs do sistema
Consulta ao status do firewall
```
Essa abordagem permite acompanhar atividades administrativas sem utilizar contas privilegiadas.

### Configuração de Limites de Recursos

Quando aplicável, foram definidos limites de recursos para a máquina virtual com o objetivo de evitar consumo excessivo de recursos do sistema hospedeiro.

As configurações foram documentadas no arquivo:

```bash
resource_limits.txt
```
table[H]
\centering
tabular|l|l|
\hline
**Recurso** & **Configuração** 
 \hline
Memória RAM & 4 GB 
 \hline
CPU & 2 vCPUs 
 \hline
Armazenamento & 40 GB 
 \hline
tabular
Limites de recursos da máquina virtual
table

### Desativação de Compartilhamento com o Host

Por padrão, recursos de compartilhamento entre o sistema hospedeiro e a máquina virtual foram desabilitados.

Entre os recursos desativados estão:

- Pastas compartilhadas

- Área de transferência bidirecional

- Arrastar e soltar arquivos

Caso seja necessário habilitar temporariamente algum desses recursos, a exceção deve ser documentada.

Essa configuração foi registrada juntamente com observações no ambiente de virtualização utilizado.

### Instruções de Restauração do Estado Seguro

Foi criado um documento contendo instruções para restaurar o sistema ao estado considerado seguro.

Arquivo criado:

```bash
safe_state_instructions.txt
```
Conteúdo resumido:

```bash
1. Restaurar snapshot "Kali_Lab_Configured"

2. Verificar estado do firewall:
sudo ufw status

3. Confirmar serviços ativos:
systemctl list-units --type=service

4. Validar estrutura do laboratório:
ls  /lab_workspace
```
Esse procedimento permite recuperar rapidamente o ambiente seguro em caso de incidentes.

### Teste de Isolamento da Rede

Para validar o isolamento do laboratório, foi realizado um teste simples tentando alcançar um host externo não autorizado.

Comando executado:

```bash
ping -c 4 8.8.8.8
```
O resultado do teste foi registrado no arquivo:

```bash
isolation_test.txt
```
Exemplo de resultado registrado:

```bash
Teste de isolamento realizado.
Tentativa de ping para host externo bloqueada.
Rede isolada funcionando corretamente.
```
Esse teste confirma que o ambiente está devidamente isolado da rede externa.

### Criação do Arquivo de Validação

Por fim, foi criado o arquivo solicitado para validação da atividade:

```bash
flag_lab_ready.txt
```
Comando utilizado:

```bash
echo "Laboratório virtual pronto para atividades autorizadas" \
> flag_lab_ready.txt
```
Esse arquivo confirma que o ambiente foi preparado com as configurações de segurança necessárias para a realização das atividades práticas de segurança ofensiva.

## Ferramentas de Apoio e Observabilidade

### Objetivo da Atividade

Esta etapa teve como objetivo preparar um conjunto de utilitários básicos de diagnóstico e observabilidade que serão utilizados nas fases posteriores do projeto.  

A preparação dessas ferramentas permite realizar **triagem de sistemas**, **coleta de informações operacionais** e **monitoramento do ambiente de laboratório**, sem incluir qualquer tipo de instrução ofensiva ou exploração de vulnerabilidades.

Além disso, foram configurados mecanismos de geração de logs, armazenamento de evidências e sincronização segura de dados para garantir organização e rastreabilidade das atividades realizadas.

### Instalação de Utilitários de Diagnóstico

Foram instaladas ferramentas essenciais para diagnóstico de rede, automação e manipulação de dados no sistema Kali Linux.

Comando utilizado para instalação:

```bash
sudo apt install -y nmap net-tools curl openssh-client tar git jq rsync
```
Após a instalação, as versões das ferramentas foram registradas no arquivo:

```bash
tools_installed.txt
```
Comandos utilizados para registrar as versões:

```bash
nmap --version > tools_installed.txt
curl --version >> tools_installed.txt
ssh -V 2>> tools_installed.txt
git --version >> tools_installed.txt
jq --version >> tools_installed.txt
rsync --version >> tools_installed.txt
```
table[H]
\centering
tabular|l|l|
\hline
**Ferramenta** & **Finalidade** 
 \hline
nmap & Diagnóstico e análise de rede 
 \hline
net-tools & Utilitários clássicos de rede 
 \hline
curl & Teste de conectividade e requisições HTTP 
 \hline
ssh & Acesso remoto seguro 
 \hline
tar & Compactação e arquivamento de dados 
 \hline
git & Controle de versão 
 \hline
jq & Processamento de dados em JSON 
 \hline
rsync & Sincronização segura de arquivos 
 \hline
tabular
Ferramentas instaladas no ambiente
table

### Configuração do Cliente SSH

Foi instalado e configurado um cliente SSH para permitir conexões seguras quando necessário dentro do laboratório.

Primeiramente foi gerado um par de chaves SSH:

```bash
ssh-keygen -t ed25519 -C "lab_kali"
```
A fingerprint da chave pública foi registrada no arquivo:

```bash
ssh_keys.txt
```
Comando utilizado:

```bash
ssh-keygen -lf  /.ssh/id_ed25519.pub > ssh_keys.txt
```
Essa prática permite verificar a autenticidade da chave utilizada nas conexões seguras.

### Script de Monitoramento Sentinela

Foi criado um script simples de monitoramento denominado:

```bash
sentinela_base.sh
```
Esse script coleta informações básicas do sistema e grava os resultados em arquivos de log para posterior análise.

O script coleta informações sobre:

- Processos ativos

- Conexões de rede

- Status de serviços

Estrutura do script:

```bash
#!/bin/bash

TIMESTAMP=$(date +"%Y%m%d_%H%M%S")
LOGDIR="$HOME/lab_workspace/logs"
LOGFILE="$LOGDIR/sentinela_$TIMESTAMP.txt"

mkdir -p $LOGDIR

echo "Relatório Sentinela - $TIMESTAMP" > $LOGFILE

echo "=== Processos Ativos ===" >> $LOGFILE
ps aux >> $LOGFILE

echo "=== Conexões de Rede ===" >> $LOGFILE
ss -tuln >> $LOGFILE

echo "=== Serviços Ativos ===" >> $LOGFILE
systemctl list-units --type=service >> $LOGFILE
```
Os logs gerados seguem o padrão:

```bash
logs/sentinela_TIMESTAMP.txt
```
Esse script permite coletar rapidamente um snapshot do estado operacional do sistema.

### Configuração de Rotação de Logs

Para evitar crescimento excessivo dos arquivos de log, foi configurado um mecanismo simples de rotação de logs.

O procedimento foi registrado no arquivo:

```bash
logrotate_setup.txt
```
Exemplo de configuração:

```bash
/home/kali/lab_workspace/logs/*.txt 
    weekly
    rotate 4
    compress
    missingok

```
Essa configuração mantém apenas os quatro arquivos mais recentes, compactando os mais antigos.

### Criação do Diretório de Evidências

Foi criado um diretório específico para armazenamento de evidências coletadas durante experimentos ou análises.

Diretório criado:

```bash
 /lab_workspace/evidence
```
Permissões aplicadas:

```bash
mkdir -p  /lab_workspace/evidence
chmod 700  /lab_workspace/evidence
```
Essas permissões garantem que apenas o usuário proprietário possa acessar os arquivos armazenados.

### Sincronização Segura de Evidências

Para garantir redundância das evidências coletadas, foi configurado um processo de sincronização utilizando a ferramenta **rsync**.

O procedimento foi documentado no arquivo:

```bash
evidence_sync.txt
```
Exemplo de comando utilizado:

```bash
rsync -av  /lab_workspace/evidence  /lab_backups/evidence_backup
```
Essa sincronização permite manter cópias locais das evidências em caso de perda ou corrupção de dados.

### Validação de Restrição de Acesso à Rede Externa

Foi verificado que as ferramentas instaladas não possuem acesso irrestrito a redes externas, devido às configurações previamente aplicadas no isolamento do laboratório e nas regras do firewall.

Os controles aplicados incluem:

- Isolamento de rede da máquina virtual

- Regras restritivas de firewall

- Execução de ferramentas apenas dentro do ambiente de laboratório

Essas medidas garantem que as ferramentas sejam utilizadas apenas para fins educacionais dentro do ambiente controlado.

### Registro de Dependências do Ambiente

Qualquer dependência adicional necessária para execução das ferramentas ou scripts foi registrada no arquivo:

```bash
dependencies.txt
```
Exemplo de conteúdo:

```bash
bash
systemd
openssh-client
coreutils
```
O registro dessas dependências facilita a reprodução do ambiente em novas instalações.

### Criação do Arquivo de Validação

Por fim, foi criado o arquivo solicitado para validação da atividade:

```bash
flag_tools_ready.txt
```
Comando utilizado:

```bash
echo "Ferramentas e observabilidade configuradas" > flag_tools_ready.txt
```
Esse arquivo confirma que as ferramentas de apoio e os mecanismos de observabilidade foram corretamente configurados no ambiente de laboratório.

## Conclusão

A realização deste projeto permitiu estabelecer um ambiente de laboratório completo e devidamente preparado para a execução de atividades práticas relacionadas à segurança da informação. A instalação e configuração do Kali Linux serviram como ponto de partida para a construção de uma infraestrutura controlada, organizada e adequada para experimentos técnicos.

Durante o desenvolvimento das atividades, foram aplicadas diversas práticas fundamentais para a gestão segura de sistemas, incluindo atualização do sistema operacional, configuração de rede isolada, controle de usuários e grupos, e implementação de mecanismos básicos de proteção, como firewall local e desativação de serviços desnecessários. Essas medidas contribuíram para reduzir riscos e garantir que o ambiente permaneça seguro durante sua utilização.

Além disso, a organização do laboratório foi fortalecida por meio da criação de estruturas de diretórios padronizadas, scripts de automação e utilização de controle de versão com Git. Esses elementos permitem manter rastreabilidade das alterações realizadas, facilitar a manutenção do ambiente e garantir que sua configuração possa ser reproduzida em outros sistemas.

Outro ponto relevante foi a implementação de estratégias de backup, verificação de integridade e procedimentos de restauração, assegurando que o ambiente possa ser recuperado em caso de falhas ou incidentes. A inclusão de mecanismos de observabilidade e coleta de informações operacionais também contribui para monitorar o comportamento do sistema e registrar evidências durante as atividades práticas.

De modo geral, o trabalho demonstrou a importância de preparar cuidadosamente o ambiente antes da execução de testes e experimentos de segurança. Um laboratório bem estruturado não apenas facilita o desenvolvimento das atividades técnicas, mas também garante que essas atividades sejam conduzidas de forma responsável e dentro de limites autorizados.

Com a infraestrutura devidamente configurada e documentada, o ambiente encontra-se pronto para suportar as próximas etapas do projeto, permitindo a realização de análises, experimentos e exercícios práticos de segurança ofensiva de forma segura, organizada e controlada.
