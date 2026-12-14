---
tipo: trabalho-academico
titulo_original: Reconhecimento e Cracking — OSINT — Nmap — Nessus e Hashcat — TP1
arquivo_origem: 99 - Anexos/Reconhecimento_e_Cracking__OSINT__Nmap__Nessus_e_Hashcat__TP1.zip
sha256_origem: bd058811cc81fe25191070e5c1f8d3c843bdf2834c4040fb6c37c29ff1fa6eab
estado_documento: material-importado
quantidade_arquivos: 1
areas_relacionadas:
- area/seguranca-de-dados-e-privacidade
- area/inteligencia-de-ameacas-e-osint
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/trabalho-academico
- origem/anexo
- tecnologia/kali-linux
- estudo/trabalho
- tema/fontes-abertas
- tema/privacidade
classificacao_revisada: true
cobertura_conteudo: completa
responsavel: gds_area_14
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
id_pratica: gds-14-fb7eb7ae7c
titulo_pratica: Exposição pública e privacidade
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
- Avaliar exposição
- Redigir recomendações
pre_requisitos:
- Privacidade
- Confiabilidade de fontes
entrega_esperada: Parecer sobre dados fictícios publicados em um perfil institucional.
criterios_avaliacao:
- Distingue informação explícita de inferência sem confirmação.
- Propõe reduzir a exposição preservando a finalidade da publicação.
papel_estudo: trabalho
disciplina: Reconhecimento e cracking
etapa: TP1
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
ordem_etapa: 10
---
# Reconhecimento e cracking · TP1 - Exposição pública e privacidade

[[00 - Início e mapas/Faculdade/Disciplina - Reconhecimento e cracking|Reconhecimento e cracking]]  ·  [[14 - Red Team e avaliação de segurança/Trabalhos acadêmicos/Reconhecimento e cracking/Mapas/Mapa mental - TP1 - Exposição pública e privacidade|Mapa mental]]

Pacote original: [[99 - Anexos/Reconhecimento_e_Cracking__OSINT__Nmap__Nessus_e_Hashcat__TP1.zip]]. Arquivos internos: 1. SHA-256: bd058811cc81fe25191070e5c1f8d3c843bdf2834c4040fb6c37c29ff1fa6eab.

## Mapas relacionados

- Área principal · [[14 - Red Team e avaliação de segurança/Mapa - Red Team e avaliação de segurança|Red Team e avaliação de segurança]]
- Conexões · [[11 - Segurança de dados e privacidade/Mapa - Segurança de dados e privacidade|Segurança de dados e privacidade]]  ·  [[18 - Inteligência de ameaças e OSINT/Mapa - Inteligência de ameaças e OSINT|Inteligência de ameaças e OSINT]]

Os originais extraídos estão sob 99 - Anexos/Extraídos/Reconhecimento_e_Cracking__OSINT__Nmap__Nessus_e_Hashcat__TP1. Binários não foram executados.

## Arquivos

- main.tex → 99 - Anexos/Extraídos/Reconhecimento_e_Cracking__OSINT__Nmap__Nessus_e_Hashcat__TP1/main.tex (8019 bytes, SHA-256 55087e8e001590e96a3713086fbc3485479c52c62d46ee8dc9e117d50ef8022f)

## main.tex

\titleGM

## Introdução

O reconhecimento constitui a primeira fase de qualquer metodologia estruturada de testes de segurança. Antes da execução de qualquer interação ativa com um alvo, torna-se fundamental compreender quais informações já se encontram publicamente disponíveis. Esse processo reduz ruído, aumenta a precisão das análises e orienta decisões estratégicas posteriores.

O presente relatório apresenta os fundamentos do reconhecimento passivo, a construção de um laboratório seguro para investigação e a aplicação prática de técnicas de OSINT na sala OhSINT da plataforma TryHackMe. Além disso, desenvolve-se uma análise crítica sobre como dados públicos podem revelar fragilidades relevantes em cenários reais de segurança.

## Parte 1 – Fundamentos do Reconhecimento

### O que é Reconhecimento Passivo

Reconhecimento passivo é o processo de coleta de informações sobre um alvo sem interação direta com seus sistemas. Não há envio de pacotes, varreduras ou tentativas de conexão ativa. As informações são obtidas por meio de fontes públicas, como:

- Motores de busca

- Redes sociais

- Registros WHOIS

- Vazamentos públicos

- Metadados de arquivos

Essa abordagem reduz a probabilidade de detecção e permite mapear o cenário inicial com discrição.

### Por que explorar dados públicos primeiro

A exploração inicial de dados públicos oferece diversas vantagens estratégicas:

- Redução da superfície de erro em fases ativas

- Identificação de tecnologias utilizadas

- Descoberta de e-mails e padrões organizacionais

- Mapeamento preliminar da infraestrutura

Ao iniciar pelo reconhecimento passivo, o profissional orienta ataques autorizados com base em evidências concretas, aumentando eficiência e precisão.

### OSINT e Metodologias do EC-Council

O OSINT (Open Source Intelligence) está alinhado com metodologias estruturadas como as apresentadas pelo EC-Council no CEH. Nessas abordagens, a fase de footprinting antecede qualquer exploração ativa.

tabularx\textwidth|X|X|
\hline
**Etapa Metodológica** & **Relação com OSINT** 

\hline
Footprinting & Coleta passiva de informações públicas 

Enumeração & Transição para técnicas semi-ativas 

Exploração & Uso estratégico dos dados coletados 

\hline
tabularx

## Parte 2 – Criação do Laboratório Seguro

### Configuração da Máquina Kali

Foi configurada uma máquina Kali Linux em ambiente virtual utilizando VirtualBox ou VMware.

Configurações aplicadas:

- Rede em modo Host-Only

- Alternativamente, NAT isolado

- Sem bridge direta com rede externa

Essa configuração garante isolamento durante investigações.

### Topologia do Ambiente

figure[H]
\centering
\parbox[c][6cm][c]10cmInserir diagrama da topologia Host-Only/NAT
Topologia da estação de investigação
figure

### Validação da Rede

```bash
ip addr
route -n
```
tabular|c|c|
\hline
**Elemento** & **Função** 

\hline
Kali Linux & Estação de investigação 

Host-Only Adapter & Rede isolada local 

\hline
tabular

## Parte 3 – Técnicas de OSINT na Sala OhSINT

### Acesso à Plataforma

Foi criada conta gratuita na plataforma TryHackMe e acessada a sala OhSINT.

### Processo Investigativo

O processo investigativo foi conduzido sem exposição das respostas finais, focando na metodologia aplicada.

#### Ferramentas Utilizadas

- Motores de busca avançada

- Pesquisa reversa de imagens

- Análise de metadados

- Whois lookup

- Ferramentas de enumeração passiva

#### Lógica de Raciocínio

A investigação seguiu as seguintes etapas:

- Identificação inicial de artefatos disponíveis.

- Extração de metadados.

- Correlação com redes sociais.

- Verificação cruzada de domínios.

- Consolidação das evidências.

### Anonimização

Quando necessário, foram utilizados:

- VPN

- Navegação privada

- Tor Browser

figure[H]
\centering
\parbox[c][6cm][c]10cmInserir evidências da investigação sem revelar respostas
Registro do processo investigativo
figure

## Parte 4 – Análise e Conexão dos Achados

### Principais Descobertas

Os dados coletados revelaram:

- Informações pessoais associadas a perfis públicos

- Metadados contendo localizações

- Infraestrutura digital correlacionada

- Possíveis exposições involuntárias

### Correlação das Informações

tabularx\textwidth|X|X|
\hline
**Fonte** & **Impacto Potencial** 

\hline
Metadados & Vazamento de localização 

Redes sociais & Engenharia social direcionada 

Domínios públicos & Mapeamento de infraestrutura 

\hline
tabularx

### Riscos em Cenário Real

Em um cenário real, tais exposições poderiam permitir:

- Ataques de engenharia social

- Phishing direcionado

- Enumeração de credenciais

- Escalonamento para ataques ativos autorizados

### Possível Evolução para Fase Ativa

Caso autorizado, um atacante poderia:

- Realizar varredura direcionada aos domínios identificados.

- Explorar serviços expostos.

- Testar credenciais baseadas em padrões encontrados.

- Realizar spear phishing personalizado.

### Questão Central

As informações públicas revelam que pequenas exposições, quando correlacionadas, podem gerar um mapa detalhado da superfície de ataque. O reconhecimento passivo demonstra que fragilidades muitas vezes não estão em falhas técnicas complexas, mas na exposição excessiva de dados aparentemente inofensivos.

## Itens de Verificação

- Articulação lógica das evidências.

- Correlação entre dados públicos e riscos futuros.

- Análise crítica.

- Reflexão ética sobre uso das informações.

## Conclusão

Conclui-se que o reconhecimento passivo representa uma etapa estratégica essencial na segurança ofensiva ética. A prática realizada na sala OhSINT evidencia como dados abertos podem ser correlacionados para revelar fragilidades significativas. O uso responsável dessas técnicas reforça a importância da ética profissional e da autorização formal antes de qualquer evolução para fases ativas.
