---
tipo: trabalho-academico
titulo_original: Automação e Exploração em Segurança Ofensiva com Kali Linux —  TP1
arquivo_origem: 99 - Anexos/Automação_e_Exploração_em_Segurança_Ofensiva_com_Kali_Linux___TP1.zip
sha256_origem: 3a478c30a6c89c2ad32a1653adb7335ad00c74f714eb460117c31bde115474c2
estado_documento: material-importado
quantidade_arquivos: 1
areas_relacionadas:
- area/sistemas-e-endpoints
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/trabalho-academico
- origem/anexo
- tecnologia/kali-linux
- tecnologia/docker
- tecnologia/linux
- estudo/trabalho
- tema/avaliacao-de-exposicao
classificacao_revisada: true
cobertura_conteudo: completa
responsavel: gds_area_14
estado_pendencia: sem_pendencias_identificadas
pendencias: []
id_pratica: gds-14-5fc671e16c
titulo_pratica: Inventário de um ambiente isolado
origem_pratica: Proposta de estudo adaptada do material acadêmico. Consulte o enunciado original para os requisitos e critérios oficiais.
competencias_importadas:
- area/red-team-e-avaliacao-de-seguranca
- area/purple-team-e-validacao-de-controles
- area/blue-team-e-operacoes-de-seguranca
- area/resposta-a-incidentes
- area/seguranca-de-aplicacoes-e-produtos
- tema/seguranca-web
- tema/linux
competencias:
- Inventariar componentes
- Documentar configuração
pre_requisitos:
- Sistema operacional
- Noções de rede
entrega_esperada: Ficha de configuração do laboratório com topologia, versões e fontes de log.
criterios_avaliacao:
- Separa os recursos de teste dos recursos de uso cotidiano.
- Identifica uma evidência de isolamento e uma de manutenção.
papel_estudo: trabalho
disciplina: Automação com Kali Linux
etapa: TP1
temas_anteriores:
- tema/seguranca-web
areas_importadas:
- area/red-team-e-avaliacao-de-seguranca
- area/purple-team-e-validacao-de-controles
- area/blue-team-e-operacoes-de-seguranca
- area/resposta-a-incidentes
- area/seguranca-de-aplicacoes-e-produtos
- area/red-team
areas_de_origem:
- 03 - Sistemas e endpoints
area_principal: 14 - Red Team e avaliação de segurança
ordem_etapa: 10
---
# Automação com Kali Linux · TP1 - Inventário de um ambiente isolado

[[00 - Início e mapas/Faculdade/Disciplina - Automação com Kali Linux|Automação com Kali Linux]]  ·  [[14 - Red Team e avaliação de segurança/Trabalhos acadêmicos/Automação com Kali Linux/Mapas/Mapa mental - TP1 - Inventário de um ambiente isolado|Mapa mental]]

Pacote original: [[99 - Anexos/Automação_e_Exploração_em_Segurança_Ofensiva_com_Kali_Linux___TP1.zip]]. Arquivos internos: 1. SHA-256: 3a478c30a6c89c2ad32a1653adb7335ad00c74f714eb460117c31bde115474c2.

## Mapas relacionados

- Área principal · [[14 - Red Team e avaliação de segurança/Mapa - Red Team e avaliação de segurança|Red Team e avaliação de segurança]]
- Conexões · [[03 - Sistemas e endpoints/Mapa - Sistemas e endpoints|Sistemas e endpoints]]

Os originais extraídos estão sob 99 - Anexos/Extraídos/Automação_e_Exploração_em_Segurança_Ofensiva_com_Kali_Linux___TP1. Binários não foram executados.

## Arquivos

- main.tex → 99 - Anexos/Extraídos/Automação_e_Exploração_em_Segurança_Ofensiva_com_Kali_Linux___TP1/main.tex (7151 bytes, SHA-256 f818cc7ba61af4ff348638f9321a115db27ffb9d3c1cd5909d03458d3f947a49)

## main.tex

\titleGM % Título gerado pelo comando personalizado
 % Geração automática do índice

## Introdução

A segurança ofensiva constitui uma das áreas mais relevantes da cibersegurança moderna, pois permite identificar vulnerabilidades antes que agentes maliciosos as explorem. O uso de ambientes controlados, ferramentas especializadas e técnicas automatizadas é fundamental para garantir que os testes sejam conduzidos de maneira ética, estruturada e segura.

Este relatório apresenta a configuração inicial de um ambiente baseado em Kali Linux, a manipulação de arquivos de log utilizando ferramentas nativas do sistema, a montagem de um laboratório vulnerável com Docker e a instalação de ferramentas adicionais de reconhecimento e varredura. Todas as etapas foram documentadas de forma didática, com validações técnicas e registros de verificação.

O objetivo principal é demonstrar a preparação adequada de um ambiente de testes ofensivos, garantindo isolamento, organização e rastreabilidade das atividades executadas.

## Parte 1 - Configuração Inicial do Kali Linux

### Atualização do Sistema

Inicialmente, realizou-se a atualização completa do sistema operacional utilizando os seguintes comandos:

```bash
sudo apt update && sudo apt full-upgrade -y
lsb_release -a
```
Essa etapa garante que o ambiente esteja com os pacotes atualizados, reduzindo vulnerabilidades conhecidas.

figure[H]
\centering
\parbox[c][5cm][c]10cmInserir captura da atualização do sistema
Atualização do sistema Kali Linux
figure

### Criação de Usuário Ofensivo

Foi criado um usuário específico para práticas ofensivas:

```bash
sudo adduser ofensivo
sudo usermod -aG sudo ofensivo
```
Esse procedimento separa atividades administrativas das atividades de teste.

### Diretório de Trabalho Isolado

Foi criado um diretório isolado:

```bash
mkdir /home/ofensivo/lab_ofensivo
chmod 700 /home/ofensivo/lab_ofensivo
```
### Itens de Verificação

tabularx\textwidth|X|c|
\hline
**Critério** & **Status** 

\hline
Sistema atualizado & OK 

Usuário criado e funcional & OK 

Diretório isolado configurado & OK 

\hline
tabularx

## Parte 2 - Manipulação de Arquivos com grep e sed

### Criação de Log Simulado

Foi criado um arquivo log\_simulado.txt contendo registros de login.

```bash
echo "Failed password for root from 192.168.1.10" >> log_simulado.txt
```
### Uso do grep

Para localizar tentativas de login falho:

```bash
grep "Failed password" log_simulado.txt > falhas.txt
```
### Uso do sed

Para extrair apenas os IPs:

```bash
sed -E 's/.*from ([0-9.]+)/\1/' falhas.txt > ips.txt
```
### Itens de Verificação

- **grep** retorna corretamente as linhas com falhas.

- **sed** extrai os IPs corretamente.

- Arquivos derivados foram criados.

figure[H]
\centering
\parbox[c][5cm][c]10cmInserir captura da execução do grep e sed
Manipulação de logs
figure

## Parte 3 - Montagem do Laboratório com Docker

### Clonagem do Repositório

```bash
git clone https://github.com/blackhatbash/blackhatbash.git
cd blackhatbash
make deploy
```
### Validação dos Containers

```bash
docker ps
ip addr
```
### Containers Identificados

tabular|c|c|
\hline
**Container** & **Função** 

\hline
p-web-01 & Servidor Web Público 

c-db-01 & Banco de Dados Corporativo 

\hline
tabular

### Topologia do Ambiente

O ambiente é composto por duas redes principais:

- **br\_public** – ambiente exposto.

- **br\_corporate** – rede interna corporativa.

figure[H]
\centering
\parbox[c][6cm][c]10cmInserir diagrama da topologia do laboratório
Topologia do laboratório Black Hat Bash
figure

### Itens de Verificação

- Containers ativos.

- Interfaces configuradas.

- Topologia documentada.

## Parte 4 - Instalação e Teste de Ferramentas

### Instalação do WhatWeb

```bash
sudo apt install whatweb -y
whatweb -h
```
**Função:** Identificação de tecnologias utilizadas em aplicações web.

### Execução do RustScan

```bash
docker run rustscan/rustscan:latest --help
```
**Função:** Scanner de portas extremamente rápido.

### Registro das Ferramentas

tabular|c|c|c|
\hline
**Ferramenta** & **Objetivo** & **Status** 

\hline
WhatWeb & Fingerprinting Web & Operacional 

RustScan & Port Scanning & Operacional 

\hline
tabular

figure[H]
\centering
\parbox[c][5cm][c]10cmInserir captura dos testes das ferramentas
Testes das ferramentas adicionais
figure

## Conclusão

Conclui-se que o ambiente foi corretamente configurado, isolado e preparado para práticas ofensivas controladas. As ferramentas testadas encontram-se operacionais e o laboratório Docker encontra-se funcional, permitindo a continuidade das atividades práticas de segurança ofensiva.
