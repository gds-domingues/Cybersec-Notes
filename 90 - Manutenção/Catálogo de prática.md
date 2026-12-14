---
tipo: índice
tags:
- area/manutencao
- tipo/indice
- tema/pratica
cobertura_conteudo: completa
responsavel: gds_area_90
estado_pendencia: em_revisao
pendencias:
- Conferir as propostas de estudo com os enunciados e revisar os dados a cada incorporação ao catálogo do portal.
---
# Catálogo de prática — o que posso praticar?

Há **70 propostas de estudo em 13 áreas** na primeira edição. Cada proposta adapta um trabalho acadêmico para praticar uma competência e produzir uma entrega que você consiga avaliar. Para uma atividade da faculdade, siga os requisitos, os limites e os critérios do enunciado original.

## Praticar no portal privado

1. Abra a [biblioteca](https://gds-defence-labs.booships.chatgpt.site/#biblioteca) para filtrar fichas ou escolha uma [investigação](https://gds-defence-labs.booships.chatgpt.site/). Use apenas dados fictícios.
2. Ao terminar uma investigação, abra o [portfólio](https://gds-defence-labs.booships.chatgpt.site/#portfolio) e baixe o relatório individual. Para um exercício da biblioteca, baixe a resposta antes de sair da ficha. A exportação em lote serve para leitura.
3. Salve o Markdown no vault, na área do tema. Preserve o bloco de propriedades. Consulte [[00 - Início e mapas/Portfólio GDS.base|Portfólio GDS]] para ver as tentativas, as decisões a revisar e as respostas aos exercícios. O vault recebe somente os arquivos que você colocar nele.
4. Para retomar uma atividade sugerida, use o título da ficha indicado no relatório. O campo `praticas_para_revisar` guarda os mesmos IDs da propriedade `id_pratica` dos trabalhos. A pontuação do portal representa as escolhas feitas na simulação. As justificativas ficam disponíveis para revisão humana.

A [sala de crise](https://gds-defence-labs.booships.chatgpt.site/#equipe) oferece revezamento em um dispositivo. O código de sala online exige acesso prévio ao portal. O [tutor](https://gds-defence-labs.booships.chatgpt.site/#tutor) pesquisa o catálogo local e sugere entrevistas. A avaliação por termos serve como roteiro de estudo.

## Escolha uma prática

1. Abra **O que posso praticar?** na [[00 - Início e mapas/Base de segurança da informação.base|Base geral]] ou no catálogo da área. A Base geral reúne os trabalhos pelo tipo da nota, inclusive os de **Formação e atividades**. Os catálogos locais mantêm o recorte da pasta.
2. Filtre **Competências** pela habilidade desejada. Para a [[HOME#Trilha de investigação de alertas|trilha de alertas]], experimente `Reconstruir eventos`. Confira **Pré-requisitos** e escolha a **Entrega esperada** que deseja produzir.
3. Abra a **Nota** para ler o enunciado. Confira tabelas e figuras no documento de origem pelo [[90 - Manutenção/Catálogo de PDFs convertidos|catálogo de PDFs]] ou pelas colunas **Fonte / pacote** e **Fonte / enunciado**.
4. Produza a entrega e confira cada item de **Critérios de avaliação**. Anote o que a evidência demonstra, o que ficou incerto e qual conceito revisar. Guarde apenas exemplos fictícios ou anonimizados em um portfólio.

Por exemplo, **Redes híbridas e conexões Bluetooth** propõe uma linha do tempo. Identifique onde e em qual fuso cada evento foi registrado. Explique por que dois registros parecem relacionados e quando o horário, sozinho, deixa a dúvida em aberto.

## Como fazer a curadoria

| Visualização | O que conferir |
| --- | --- |
| Trabalhos acadêmicos | Todos os trabalhos locais, inclusive propostas em preparação. |
| O que posso praticar? | Propostas com os campos de estudo preenchidos, fora de rascunho. Use os filtros por competência, pré-requisito e entrega. |
| Práticas a completar | Rascunhos e registros sem ID, título, competências ou contexto da proposta. |
| Pré-requisitos a detalhar | Pré-requisitos ausentes ou lista vazia. Se o estudo for introdutório, explicite o conhecimento de entrada. |
| Entrega e avaliação a validar | Falta a entrega ou a lista de critérios. Especifique o produto e como demonstrar que ficou adequado. |
| Validar conteúdo técnico | Fila de revisão do conteúdo das notas. Uma proposta preenchida pode continuar nessa fila. |

As três filas de campos faltantes podem se sobrepor. Quando estiverem vazias, confira também a revisão técnica e a fonte. O preenchimento dos campos por si só não comprova a correspondência com o enunciado.

## Como incluir um trabalho

Crie ou atualize o cabeçalho YAML de uma nota com `tipo: trabalho-academico` na área principal, de 01 a 28. Preserve os dados de origem e os campos já existentes. Use `rascunho_pratica: true` enquanto estiver editando. Edite cada chave uma única vez e use listas YAML para os campos indicados.

| Campo local | Como preencher | Campo no JSON de revisão |
| --- | --- | --- |
| `id_pratica` | ID estável `gds-AA-xxxxxxxxxx` com a área de dois dígitos e dez caracteres hexadecimais minúsculos exclusivos. Não recalcule ao renomear a nota. | `id` |
| Pasta de área | O exportador verifica a área do ID contra a pasta. Se mover a nota entre áreas, revise a correspondência e os vínculos da prática. | `area` |
| `titulo_pratica` | Título curto que descreva a atividade. | `titulo` |
| `competencias` | Lista de ações observáveis, como `Reconstruir eventos`. | `competencias` |
| `pre_requisitos` | Lista dos conhecimentos necessários para começar. | `requisitos` |
| `entrega_esperada` | Texto que descreve o que produzir. | `entrega` |
| `criterios_avaliacao` | Lista de verificações objetivas da entrega. | `criterios` |
| `origem_pratica` | Explique a adaptação didática e a relação com o enunciado original. | Apenas local |
| `competencias_importadas`, `areas_relacionadas` | Preserve os marcadores importados e as relações entre áreas. | Apenas local |

Depois da revisão editorial, altere `rascunho_pratica` para `false`. Registros marcados como `rascunho` em `estado_documento` ou `status_documento`, ou com a tag `estado/rascunho`, também ficam de fora.

## Gerar uma cópia para revisão local

Na raiz do vault, execute no PowerShell com Python 3.10 ou superior e PyYAML disponível. O utilitário também reconhece a instalação local de PyYAML do MCP deste computador.

```powershell
python ".\90 - Manutenção\catalogo_pratica.py" --destino "$env:LOCALAPPDATA\GDS-Revisao"
```

Escolha uma pasta local privada fora do vault e do site. O comando cria um novo `catalogo-revisao-*.json` e informa as quantidades exportadas e ignoradas. Se encontrar ID duplicado, campo obrigatório ausente, chave YAML repetida ou indício de dado privado nos campos selecionados, corrija o registro ou marque a proposta como rascunho antes de repetir.

O arquivo contém somente os sete campos da tabela destinados ao JSON. Corpo da nota, anexos, referências de origem, critérios oficiais copiados no texto, tags e responsáveis permanecem no vault. O filtro automático de texto é limitado. Revise os campos educativos em busca de dados pessoais, informações institucionais, segredos e trechos sem permissão de uso.

## Propor um laboratório a partir de uma prática

Antes de incorporar o JSON ao portal, compare os IDs com o catálogo local. Na raiz do vault, confira a revisão mais recente e o caminho do projeto.

```powershell
$revisao = Get-ChildItem -LiteralPath "$env:LOCALAPPDATA\GDS-Revisao" -Filter 'catalogo-revisao-*.json' -File | Sort-Object LastWriteTime -Descending | Select-Object -First 1
$catalogo = "$env:USERPROFILE\Documents\ChatGPT\Trabalhos da Faculdade Segurança da Informação\gds-defence\app\catalogo.json"
$revisao.FullName
python -B ".\90 - Manutenção\propor_desafios.py" --revisao $revisao.FullName --catalogo $catalogo
```

O utilitário indica quantas práticas são novas, mudaram ou ficaram de fora da revisão. Para cada ID novo, grava um rascunho individual em `%LOCALAPPDATA%\GDS-Revisao\desafios-*`. Se os catálogos coincidirem, a pasta não será criada. Para adaptar uma única prática, inclusive uma já cadastrada, use o ID da Base. Este exemplo seleciona **Do alerta ao encerramento de um caso**.

```powershell
python -B ".\90 - Manutenção\propor_desafios.py" --revisao $revisao.FullName --catalogo $catalogo --id gds-15-02aac5642e
```

O rascunho preserva os objetivos, os pré-requisitos, a entrega e a rubrica de estudo. Em `laboratorio`, o título e as primeiras competências já aparecem preenchidos. Os campos `null` aguardam edição humana. Mantenha esse arquivo fora do site.

1. Escreva um cenário defensivo fictício. Defina área, nível, duração e um ID único para o laboratório. Crie registros simulados com hora, fonte e texto suficientes para justificar as escolhas.
2. Em `steps`, associe cada uma das três decisões a uma habilidade e uma prática de revisão. Justifique a pontuação de cada alternativa. A incorreta vale 0, a parcial vale 1 e a completa vale 2. A soma máxima é 6.
3. Em `twist`, altere um fato do desfecho e substitua apenas a terceira decisão. Confira a coerência das duas primeiras decisões nos dois percursos.
4. Registre a autoria da revisão e confira a lista em `revisao`. Após a validação editorial e técnica, integre manualmente o objeto `laboratorio` preenchido a uma cópia local de `app/labs.json`. Revise a arte e os vínculos com as práticas em `app/model.ts`. Confira os dois desfechos e o relatório na prévia antes de considerar a publicação.

O utilitário só lê os dois catálogos. A criação do laboratório, a edição do site e a publicação dependem de ações separadas.

## Incorporar ao portal após a revisão

1. Compare o JSON local com `gds-defence/app/catalogo.json` pelo `id`. Confira inclusões, diferenças e itens ausentes. Um rascunho omitido não autoriza a remoção de uma prática já existente.
2. Guarde uma cópia da versão anterior fora do projeto. No editor, incorpore ao arquivo `gds-defence/app/catalogo.json` somente os objetos aprovados. Preserve a lista JSON e os IDs existentes. Só substitua a lista inteira se tiver conferido também todos os registros ausentes.
3. Valide o JSON e confira as práticas na prévia local do projeto. O utilitário não altera o site nem publica material. Qualquer publicação é uma etapa independente.

O gerador `atualizar_mapas.py` compartilha a configuração das quatro vistas de prática com o utilitário. Para exportar o catálogo, basta o comando acima. Não é preciso regenerar mapas ou Bases.

[[90 - Manutenção/Catálogo de trabalhos extraídos|Índice dos trabalhos extraídos]] · [[00 - Início e mapas/Atlas de mapas mentais|Mapas dos trabalhos e áreas]]
