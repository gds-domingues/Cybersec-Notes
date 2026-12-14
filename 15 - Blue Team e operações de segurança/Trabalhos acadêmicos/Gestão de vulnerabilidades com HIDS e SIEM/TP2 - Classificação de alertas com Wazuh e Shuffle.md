---
tipo: trabalho-academico
titulo_original: SIEM TP2
arquivo_origem: 99 - Anexos/SIEM_TP2.zip
sha256_origem: c6bcf8d2dab33f86ada50d7ca7e6ac6c1d8fa92fde754444c6b354c8f67591c7
estado_documento: material-importado
quantidade_arquivos: 1
areas_relacionadas:
- area/engenharia-de-deteccao-e-threat-hunting
tags:
- area/blue-team-e-operacoes-de-seguranca
- tipo/trabalho-academico
- origem/anexo
- tecnologia/siem
- tecnologia/wazuh
- estudo/trabalho
- tema/investigacao-de-alertas
- tema/triagem
classificacao_revisada: true
revisao_tecnica: pendente
revisado_em: null
pendencias: []
cobertura_conteudo: completa
responsavel: gds_area_15
estado_pendencia: em_revisao
id_pratica: gds-15-5450e46d24
titulo_pratica: Classificação de alertas com Wazuh e Shuffle
origem_pratica: Proposta de estudo adaptada do material acadêmico. Consulte o enunciado original para os requisitos e critérios oficiais.
competencias_importadas:
- area/blue-team-e-operacoes-de-seguranca
- area/engenharia-de-deteccao-e-threat-hunting
- area/purple-team-e-validacao-de-controles
- area/resposta-a-incidentes
- area/inteligencia-de-ameacas-e-osint
- tema/siem
- tema/telemetria
- tema/operacoes-de-soc
competencias:
- Investigar alertas
- Classificar prioridade
pre_requisitos:
- Eventos JSON
- Fundamentos de SIEM
entrega_esperada: Diagrama de triagem com uma decisão para cada exemplo e justificativa baseada no registro.
criterios_avaliacao:
- Identifica os campos que sustentam a prioridade atribuída.
- Prevê encaminhamento manual para registros incompletos ou conflitantes.
papel_estudo: trabalho
disciplina: Gestão de vulnerabilidades com HIDS e SIEM
etapa: TP2
temas_anteriores:
- tema/telemetria
- tema/operacoes-de-soc
areas_importadas:
- area/blue-team-e-operacoes-de-seguranca
- area/engenharia-de-deteccao-e-threat-hunting
- area/purple-team-e-validacao-de-controles
- area/resposta-a-incidentes
- area/inteligencia-de-ameacas-e-osint
- area/blue-team
areas_de_origem:
- 16 - Engenharia de detecção e threat hunting
area_principal: 15 - Blue Team e operações de segurança
ordem_etapa: 20
---
# Gestão de vulnerabilidades com HIDS e SIEM · TP2 - Classificação de alertas com Wazuh e Shuffle

[[00 - Início e mapas/Faculdade/Disciplina - Gestão de vulnerabilidades com HIDS e SIEM|Gestão de vulnerabilidades com HIDS e SIEM]]  ·  [[15 - Blue Team e operações de segurança/Trabalhos acadêmicos/Gestão de vulnerabilidades com HIDS e SIEM/Mapas/Mapa mental - TP2 - Classificação de alertas com Wazuh e Shuffle|Mapa mental]]

Pacote original: [[99 - Anexos/SIEM_TP2.zip]]. Arquivos internos: 1. SHA-256: c6bcf8d2dab33f86ada50d7ca7e6ac6c1d8fa92fde754444c6b354c8f67591c7.

## Mapas relacionados

- Área principal · [[15 - Blue Team e operações de segurança/Mapa - Blue Team e operações de segurança|Blue Team e operações de segurança]]
- Conexões · [[16 - Engenharia de detecção e threat hunting/Mapa - Engenharia de detecção e threat hunting|Engenharia de detecção e threat hunting]]

Os originais extraídos estão sob 99 - Anexos/Extraídos/SIEM_TP2. Binários não foram executados.

## Arquivos

- main.tex → 99 - Anexos/Extraídos/SIEM_TP2/main.tex (4285 bytes, SHA-256 bcce2066ff4b12883b74e59efbfcb386a8692f1c9947f377642178331137792c)

## main.tex

\titleGM % Título gerado pelo comando personalizado
 % Geração automática do índice

## Resumo
Este relatório mostra a configuração de envio de alertas do Wazuh para o Shuffle e a lógica básica de classificação automática (Alto, Médio, Baixo).

## Configuração
No Wazuh (ossec.conf), adicionou-se integração via webhook:

lstlisting[language=XML]
<integration>
  <name>shuffle-webhook</name>
  <hook_url>https://shuffle.example.com/webhook/id</hook_url>
  <level>3</level>
  <template>json</template>
  <command>curl -X POST -H "Content-Type: application/json" -d '@-' https://shuffle.example.com/webhook/id</command>
</integration>
lstlisting

## Workflow no Shuffle

  
- **Webhook** — recebe JSON do Wazuh.
  
- **Extract Fields** — pega rule.id, agent, severity.
  
- **Decision Node** — aplica regras de classificação.
  
- **Store/Dashboard** — salva e exibe os alertas.

## Classificação

  
- Alto: severity >= 8 ou regra crítica.
  
- Médio: 5--7.
  
- Baixo: <= 4.

## Exemplos
longtable@lllll@
\toprule
**rule.id** & **descrição** & **agente** & **severity** & **classificação** 

\midrule
100100 & Login inválido múltiplo & host-finance-01 & 6 & Médio 

55100 & Alteração sshd\_config & webserver-2 & 7 & Médio/Alto 

70050 & Script suspeito /tmp/run.sh & db-node-01 & 9 & Alto 

\bottomrule
longtable

## Diagrama
center
tikzpicture[node distance=1cm and 2.2cm, >=Stealth]
  block = [rectangle, draw, rounded corners, align=center, minimum width=3.5cm]
  \node[block] (webhook) Webhook;
  \node[block, below=of webhook] (extract) Extract Fields;
  \node[block, below=of extract] (decision) Decision Node;
  \node[block, below=of decision] (store) Store/Dashboard;
  \draw[->] (webhook) -- (extract);
  \draw[->] (extract) -- (decision);
  \draw[->] (decision) -- (store);
tikzpicture
center

## Conclusão
O fluxo permite automatizar a triagem inicial de alertas Wazuh, reduzindo esforço manual e priorizando eventos críticos (esse é apenas um breve resumo do que foi feito pois não deu tempo de fazer o vídeo).

## Conexões com a trilha de investigação de alertas

- [[16 - Engenharia de detecção e threat hunting/Cursos/Google Cybersecurity/06 - Detecção e resposta/Módulo I/Overview of SIEM technology|Base conceitual SIEM]]
- [[16 - Engenharia de detecção e threat hunting/Telemetria e logs/Log Analysis|Análise de logs]]
