---
tipo: mapa
tags:
- area/ot-ics-e-sistemas-ciberfisicos
- tipo/mapa
- estudo/area
- grafo/entrada
cobertura_conteudo: completa
responsavel: gds_area_26
estado_pendencia: sem_pendencias_identificadas
pendencias: []
visao_grafo: entrada
papel_estudo: area
---
# Mapa - OT, ICS e sistemas ciberfísicos

<!-- navegacao-visual -->
**Explorar a área** · [[26 - OT, ICS e sistemas ciberfísicos/Mapa mental - 26 - OT, ICS e sistemas ciberfísicos|Mapa mental]] · [[26 - OT, ICS e sistemas ciberfísicos/Catálogo - 26 - OT, ICS e sistemas ciberfísicos.base|Base de notas]]
<!-- fim-navegacao-visual -->


Como proteger operações mantendo a segurança física?

## Percurso sugerido

Pré-requisito: [[Mapa - Fundamentos de segurança]].

1. Automação industrial
2. SCADA
3. Redes industriais
4. Segurança operacional
5. Infraestrutura crítica
6. Ambientes automotivos e médicos

## Material de estudo

Comece pela simulação de mesa no fim deste mapa. As duas fichas anteriores sobre anomalias foram removidas na limpeza e não são necessárias para a atividade.

## Conexões

- [[Mapa - Redes e telecomunicações]] — Como o tráfego chega ao destino e onde aplicar controles?
- [[Mapa - Continuidade e resiliência]] — Como recuperar um serviço dentro de seus objetivos?

## Pergunta prática e exercício

**Como avaliar uma anomalia sem interferir na operação?**

Exercício de mesa fictício reconstruído em 11 de dezembro de 2026. Use somente as observações a seguir. Todos os horários são do mesmo turno e do mesmo fuso.

Uma linha de embalagem informa a quantidade produzida por minuto. O painel central recebe uma amostra por minuto. O contador local e o registro de qualidade são independentes do painel.

| Hora | Evidência disponível |
|---|---|
| 14h00 | Painel e contador local registram 120 unidades no último minuto. |
| 14h01 | O painel registra zero. A última amostra identificada tem horário de 14h00. |
| 14h02 | O operador registra contagens locais de 118 e 121 nos dois minutos anteriores. O controle de qualidade informa produção contínua. |
| 14h03 | A equipe de supervisão confirma atraso de três minutos na fila de telemetria. Não há confirmação independente de parada. |

### Sua decisão

1. Separe a última medida válida de um campo possivelmente desatualizado.
2. Compare as hipóteses de interrupção da produção e atraso na coleta. Relacione cada hipótese a duas evidências.
3. Registre a prioridade, a área responsável pela confirmação e a condição em que você revisaria a hipótese.
4. Descreva como comprovar que o painel voltou a refletir a atividade local.

**Entrega sugerida** — uma linha do tempo com fonte, horário, conclusão provisória, incerteza e próxima verificação. A atividade termina no registro da decisão simulada.

> [!example]- Referência para autocorreção
> O horário antigo da amostra, a contagem local e a observação da qualidade favorecem atraso de telemetria. O zero exibido isoladamente não demonstra parada. Registre a perda de visibilidade e encaminhe a divergência à supervisão e à operação. Se o contador local também indicar interrupção ou a equipe comunicar risco, escale para o responsável operacional. Confirme a recuperação comparando horários e contagens independentes em janelas equivalentes, sem lacunas ou duplicação de amostras.

**Critério de conclusão** — a resposta identifica a origem de cada evidência, distingue falta de informação de valor zero, define um gatilho de escalonamento e explicita como confirmar a recuperação.

[[00 - Início e mapas/Trilhas de estudo|Voltar aos percursos]] · [[HOME]]
