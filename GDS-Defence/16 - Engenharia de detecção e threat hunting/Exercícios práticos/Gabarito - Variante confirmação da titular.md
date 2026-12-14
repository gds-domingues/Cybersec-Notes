---
tipo: gabarito
tags:
- area/engenharia-de-deteccao-e-threat-hunting
- tipo/gabarito
- tema/autenticacao
- tema/investigacao-de-alertas
- origem/dado-ficticio
cobertura_conteudo: completa
responsavel: gds_area_16
estado_pendencia: aberta
pendencias:
- Submeter os dois desfechos reconstruídos e os critérios de correção à revisão técnica.
reconstruido_em: '2026-12-11'
trilha: investigacao-de-alertas
revisao_tecnica: pendente
revisado_em: null
---
# Gabarito — Variante de confirmação da titular

Resposta de referência reconstruída em 11 de dezembro de 2026 a partir dos registros fictícios, dos desfechos da [[16 - Engenharia de detecção e threat hunting/Exercícios práticos/Variante - Confirmação da titular|variante]] e da rubrica do [[16 - Engenharia de detecção e threat hunting/Exercícios práticos/Caso prático - Falhas de login e acesso bem-sucedido|caso original]]. Conclua sua tentativa antes de comparar as decisões.

## Antes da entrevista

- Entre 08h14min02s e 08h18min49s houve cinco falhas. O login aceito ocorreu às 08h19min04s, no fuso UTC−3.
- Do primeiro erro ao êxito passaram-se 302 segundos. Uma janela de 300 segundos encerrada no êxito conteria quatro das cinco falhas. Os registros não revelam a regra exata do alerta.
- A sessão **S-55201** associa a VPN às 08h19min19s, a emissão do token às 08h20min02s e a leitura do compartilhamento financeiro às 08h21min43s.
- Tanto o erro de digitação seguido de acesso legítimo quanto o uso da conta por outra pessoa são hipóteses plausíveis. A leitura isolada não demonstra transferência de arquivos.
- A prioridade inicial pode ser média, com triagem imediata e confiança limitada na atribuição. Procure resultado de MFA, identificação do dispositivo e histórico de sessões para reduzir a incerteza.

## A — A titular confirma

O relato por canal cadastrado, o dispositivo reconhecido, a aprovação de MFA no mesmo fluxo e o padrão de uso sustentam a hipótese de uso legítimo. A confiança nessa explicação aumenta.

1. Confira se os horários e a sessão da entrevista coincidem com os registros. Registre a ausência de outros acessos atípicos na janela examinada.
2. Reduza a prioridade e encerre com justificativa se a revisão confirmar a correspondência. Preserve os identificadores, o intervalo examinado e a fonte da confirmação.
3. Reabra a investigação se uma sessão paralela ou outra atividade conflitante surgir. Não descarte as cinco falhas do histórico.

## B — A titular nega

A negativa em canal conhecido e a sessão ainda ativa justificam prioridade alta e escalonamento imediato. A ausência de aprovação nos dados disponíveis exige conferir a cobertura do registro de MFA.

1. Encaminhe ao responsável de resposta a incidentes e à equipe de identidade. Solicite a revogação da sessão pelo papel autorizado conforme o procedimento local.
2. Preserve em paralelo os registros de autenticação, VPN, identidade, acesso a arquivos e o relato da titular. Anote fonte, horário e responsável sem retardar a resposta urgente.
3. Documente quem autorizou e executou a medida, confirme seu efeito e examine a existência de outras sessões ou recursos afetados antes de encerrar. Registre a leitura sem extrapolar o impacto observado.

## Como corrigir

Aplique a escala de 0 a 2 nos seis critérios do [[16 - Engenharia de detecção e threat hunting/Exercícios práticos/Caso prático - Falhas de login e acesso bem-sucedido|caso principal]]. Zero indica ausência ou erro, um indica resposta parcial e dois indicam resposta correta e justificada.

| Critério | Para receber dois pontos |
|---|---|
| Linha do tempo | Ordenar as nove ocorrências e apontar o fuso e os 302 segundos. |
| Correlação | Associar VPN, identidade e arquivos pela sessão correta. |
| Fatos e hipóteses | Separar leitura observada, relato da titular e inferência de autoria. |
| Hipóteses | Contrastar pelo menos duas hipóteses e atualizar o grau de confiança à luz da entrevista. |
| Lacunas | Explicar o que MFA, histórico e dispositivo acrescentam à análise. |
| Decisão | Justificar encerramento ou escalonamento, responsável e gatilho de revisão conforme o desfecho. |

A aprovação requer pelo menos 9 de 12 pontos e nenhum zero em correlação, fatos e hipóteses ou decisão. A rubrica vale para o desfecho escolhido. Experimente o outro cenário e registre o que mudou na decisão.

[[16 - Engenharia de detecção e threat hunting/Exercícios práticos/Gabarito - Falhas de login e acesso bem-sucedido|Gabarito do caso principal]] · [[HOME#Trilha de investigação de alertas|Trilha de investigação]]
