---
tipo: auditoria
tags:
- area/manutencao
- tipo/auditoria
- tema/integridade-de-links
cobertura_conteudo: completa
responsavel: gds_orquestrador
estado_pendencia: sem_pendencias_identificadas
pendencias: []
---
# Revisão dos 48 destinos candidatos

## Resultado

Os 48 destinos originalmente listados na [[Auditoria de links Obsidian]] foram revisados em lotes pelos grupos especializados de área. Não restaram links ou anexos sem destino confirmado na varredura final.

| Lote | Quantidade inicial | Resultado |
|---|---:|---|
| Áreas 06, 07 e 08 | 23 | Referências ajustadas para notas curadas por `notion_id` ou para a página-fonte preservada quando não havia cópia curada. Um link cruzado residual de 08 para a nota canônica de 06 foi corrigido após a reauditoria. |
| Áreas 17 e 20 | 25 | Falsos positivos: expressões Bash `[[ ... ]]` capturadas como wikilinks; o parser agora as filtra sem esconder links Markdown reais. |
| **Total** | **48** | **Todos os candidatos revisados e classificados.** |

## Ambiguidades e anexos fora dos 48

- Os 3 alvos ambíguos chamados `AGENTS` apontavam para as instruções do orquestrador na raiz. Foram desambiguados com links relativos explícitos, e o gerador de tags foi ajustado para preservar esses links.
- O único anexo inicialmente sinalizado existe no caminho de origem sob `99 - Anexos/GDS Defence`. O parser foi corrigido para verificar caminhos longos do Windows; não há anexos ausentes na execução atual.

## Verificação final

A auditoria após as correções analisou 2.366 arquivos Markdown e 18.612 links/embeds; o resultado foi **0 destinos internos ausentes, 0 anexos ausentes e 0 nomes ambíguos**. A expressão shell foi excluída da contagem como sintaxe de código, não removida das notas.

Os dados e a lista operacional da nova execução estão em [[Auditoria de links Obsidian]]. Os grupos e responsáveis por pasta estão em [[Grupos de curadoria por área]].
