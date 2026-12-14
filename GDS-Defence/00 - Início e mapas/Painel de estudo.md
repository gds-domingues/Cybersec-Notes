---
tipo: painel
tags:
- area/inicio-e-mapas
- tipo/painel
cobertura_conteudo: completa
responsavel: gds_area_00
estado_pendencia: sem_pendencias_identificadas
pendencias: []
---
# Painel de estudo

[[HOME|Início]] · [[00 - Início e mapas/Trilhas de estudo|Trilhas]] · [[00 - Início e mapas/Acervo de estudo.base|Acervo de estudo]] · [[00 - Início e mapas/Faculdade|Faculdade]]

## Retomar os estudos

Abra uma data no Calendar para criar ou consultar a sessão correspondente. O diário fica em **00 - Início e mapas → Diário de estudo**. Registre a fonte e uma conclusão que você consegue explicar.

```dataview
TABLE WITHOUT ID file.link AS "Sessão", file.mtime AS "Última edição"
FROM "00 - Início e mapas/Diário de estudo"
SORT file.name DESC
LIMIT 12
```

## Revisões de estudo

```tasks
not done
tags include #revisao-estudo
path does not include Modelos de estudo
path does not include 99 - Anexos
group by filename
```

## Criar uma ficha

Na área onde deseja guardar um conceito, use o comando de criação de nota por modelo do Templater e selecione **Ficha temática**. Inclua o mapa da área, o conceito necessário para entender o assunto e uma aplicação. Confira os [[90 - Manutenção/Modelos de estudo/Ficha temática|campos da ficha]] e o [[90 - Manutenção/Modelos de estudo/Sessão de estudo|modelo do diário]].

## Notas para complementar

```dataview
TABLE WITHOUT ID file.link AS "Nota", tipo AS "Tipo", pendencias AS "A verificar"
WHERE !startswith(file.path, "99 - Anexos/") AND !startswith(file.path, "90 - Manutenção/") AND (estado_importacao = "parcial" OR cobertura_conteudo = "parcial")
SORT file.mtime DESC
LIMIT 25
```

## Acervo por pasta principal

```dataview
TABLE WITHOUT ID key AS "Pasta", length(rows) AS "Notas de estudo"
WHERE !startswith(file.path, "99 - Anexos/") AND !startswith(file.path, "90 - Manutenção/") AND tipo AND tipo != "agente" AND tipo != "mapa-mental"
GROUP BY split(file.path, "/")[0]
SORT key ASC
```
