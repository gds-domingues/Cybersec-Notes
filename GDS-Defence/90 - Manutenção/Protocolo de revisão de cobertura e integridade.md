---
tipo: documentação
cobertura_conteudo: completa
responsavel: gds_orquestrador
estado_pendencia: sem_pendencias_identificadas
tags:
- area/manutencao
- tipo/documentacao
- tema/links-obsidian
pendencias: []
---
# Protocolo de revisão de cobertura e integridade

Este protocolo substitui a classificação automática baseada em tamanho e palavras isoladas. A revisão considera o objetivo da nota, sua categoria, a fonte e os critérios de qualidade esperados.

## Estados padronizados

- `cobertura_conteudo`: `completa`, `parcial`, `a_revisar` ou `nao_aplicavel`.
- `estado_pendencia`: `aberta`, `em_revisao` ou `sem_pendencias_identificadas`.
- `pendencias`: lacuna específica e verificável; use `[]` quando não houver.
- `revisao_tecnica`: `pendente` ou `concluida`; `revisado_em` só recebe data após revisão real.

Notas ainda não avaliadas por uma pessoa recebem `a_revisar`, com estado `em_revisao`. Não marque uma nota como parcial apenas por ter menos de determinado número de palavras ou por mencionar “placeholder” em contexto explicativo. Marcadores explícitos de preenchimento são sinal para revisão, não veredito automático.

## Critérios por tipo de nota

| Tipo | Cobertura completa quando | Parcial quando |
|---|---|---|
| Conceito | Define o tema, delimita escopo e apresenta aplicação, exemplo ou limite pertinente | Há seção essencial ausente, afirmação sem contexto ou texto de origem truncado |
| Ferramenta ou referência | Identifica finalidade, fonte/URL e contexto de uso; uma ficha concisa pode ser suficiente | Só há título/propriedades, URL sem descrição ou dados essenciais ausentes |
| Guia ou procedimento | Apresenta sequência utilizável, pré-requisitos, validações e limites | Etapas ou critérios de decisão estão faltando |
| Trabalho acadêmico importado | Documento e anexos estão associados, origem e integridade registradas e o estado do material está claro | Extração incompleta, anexos não associados ou estado de enunciado/execução indefinido |
| Exercício e gabarito | Objetivo, evidências, critérios e solução esperada estão explícitos | Falta dado para executar ou critério para avaliar |
| Índice, mapa ou agente | Navega para os destinos previstos e descreve escopo, tipo e responsabilidade | Destinos importantes ou instruções de manutenção estão ausentes |

Duplicatas devem ser identificadas pela origem e hash. A mesma classificação só pode ser compartilhada depois de confirmar que o conteúdo também é idêntico.

## Revisão por lotes

A primeira fila de revisão cobre as áreas 14, 11 e 16, seguida pelas demais. Cada lote registra nota, parecer (completa/parcial/ambígua), justificativa concreta, responsável e data. Casos ambíguos permanecem em revisão; não são promovidos por heurística.

## Integridade de links Obsidian

O verificador deve reconhecer wikilinks e embeds (`[[alvo#seção|alias]]`, `![[arquivo.png]]`), links Markdown, caminhos relativos, nomes de nota sem extensão, arquivos `.base`, imagens e outros anexos. Deve ignorar links em blocos e trechos de código. Um alvo só é quebrado depois de tentar resolvê-lo como nota, arquivo ou anexo. Ambiguidade de nome é reportada separadamente de ausência.

## Tipos e inventário de mapas

Use `tipo_mapa: pasta`, `trabalho` ou `conteudo`. O [[Inventário de mapas]] separa esses tipos e liga cada mapa à pasta, trabalho e área. Mapas de trabalhos contam como mapas do trabalho, enquanto o mapa da pasta “Trabalhos acadêmicos” continua sendo mapa de pasta.

## Associação de anexos

Notas derivadas de arquivo preservam `arquivo_origem`, `sha256_origem`, `quantidade_arquivos` e o caminho da extração. O índice de anexos aponta ao catálogo que liga pacote fonte, nota, mapa e arquivos extraídos. Mantenha hashes e origem para reconciliar ZIPs, PDFs e duplicatas.
