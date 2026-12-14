---
tipo: relatório
cobertura_conteudo: completa
responsavel: gds_area_90
tags:
- area/manutencao
- tipo/relatorio
estado_pendencia: sem_pendencias_identificadas
pendencias: []
---
# Relatório de cobertura do vault

> [!info] Registro histórico
> Este retrato antecede a reorganização de 13/12/2026. Consulte [[00 - Início e mapas/Faculdade|Faculdade]], [[00 - Início e mapas/Acervo de estudo.base|Acervo de estudo]] e [[90 - Manutenção/Guia de organização|Guia de organização]] para navegar na estrutura atual.

## Escopo e padrão aplicado

A revisão editorial foi aplicada a todas as áreas didáticas 00–28 e à manutenção 90, além das notas da raiz. Dumps brutos do Notion e arquivos extraídos em `99 - Anexos` ficaram fora da classificação; o índice de anexos foi revisado separadamente. O inventário soma 2.362 notas Markdown curadas em 31 grupos de pasta.

Cada nota usa `cobertura_conteudo` (`completa`, `parcial`, `a_revisar` ou `nao_aplicavel`), `responsavel`, `estado_pendencia` (`aberta`, `em_revisao` ou `sem_pendencias_identificadas`) e `pendencias`. O estado acompanha o tipo de cobertura; lacunas e dúvidas registram a ação necessária. Mapas gerados também recebem estado e lista de pendências uniformes. O [[Protocolo de revisão de cobertura e integridade]] documenta os critérios.

## Resultado consolidado

- **1.949** notas com cobertura completa.
- **221** notas parciais, com lacuna específica e pendência aberta.
- **190** notas a revisar por finalidade, fonte, escopo ou validação de conteúdo.
- **2** notas não aplicáveis à cobertura didática.
- **0** notas sem estado de pendência ou responsável no escopo do relatório.
- **0** notas parciais sem campo `pendencias`; não restam justificativas automáticas antigas.

A distribuição detalhada está em [[Cobertura por área]], com contagens para cada área e filtros por Bases. As revisões por lote prioritárias estão documentadas em [[Triagem de cobertura - áreas 11, 14 e 16]].

## Integridade e limites

A classificação indica a cobertura local em relação à finalidade da nota; não equivale a certificação técnica de exatidão. `a_revisar` sinaliza dúvidas que requerem julgamento de uma pessoa especialista. A lista de links não resolvidos em [[Auditoria de links Obsidian]] contém candidatos que precisam ser distinguidos de sintaxe em código, referências a mídia e nomes com pontuação; nas revisões por área não foi confirmado link quebrado de nota.

As Bases mostram cobertura, responsável, estado da pendência e revisão técnica. O [[Inventário de mapas]] separa mapas de pasta, trabalho e conteúdo. O índice de anexos relaciona os pacotes de origem aos trabalhos convertidos; os arquivos de origem e hashes são preservados no catálogo.
