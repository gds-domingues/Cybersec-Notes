---
tipo: documentação
tags:
- area/manutencao
- tipo/documentacao
cobertura_conteudo: completa
responsavel: gds_tags
estado_pendencia: sem_pendencias_identificadas
pendencias: []
reconstruido_em: '2026-12-11'
---
# Ferramenta de tags

[[00 - Início e mapas/Mapa de tags|Vocabulário e frequências]] · [[90 - Manutenção/Guia de organização|Guia de organização]]

Cada nota ativa recebe uma área física e um tipo. Prefira uma informação por campo e selecione os temas de acordo com a pergunta que o texto responde.

| Dimensão | Uso |
|---|---|
| AREA | A pasta numerada define a área principal. Outras áreas ficam em areas_de_origem. |
| TIPO | A propriedade tipo define uma classificação documental única. |
| ESTUDO | papel_estudo identifica índices, aulas, capítulos, exercícios, trabalhos, mapas e PDFs. |
| TEMA e TECNOLOGIA | Use assuntos específicos e ferramentas relevantes. Reserve tecnologia para produtos e linguagens. |
| GRAFO | visao_grafo com valor entrada inclui um índice no panorama inicial. |
| ORIGEM | Conserve a procedência e os IDs das fontes, inclusive quando uma nota atende a dois cursos. |

## Rotina

1. Defina as propriedades da nota. Consulte o vocabulário antes de criar um sinônimo.
2. Na pasta 90, execute `python -B tags.py` para conferir a quantidade de alterações propostas.
3. Use `python -B tags.py --aplicar` para normalizar e renovar o mapa de frequências. Repita a prévia e confira se houve alterações.
4. Use `python -B atualizar_mapas.py` para conferir mapas e `python -B atualizar_mapas.py --aplicar` para atualizar os gerados, o Atlas e o Inventário. Revise os índices editoriais ao acrescentar capítulos ou entregas.
