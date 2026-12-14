---
tipo: documentação
tags:
- area/manutencao
- tipo/documentacao
cobertura_conteudo: completa
responsavel: gds_area_90
estado_pendencia: sem_pendencias_identificadas
pendencias: []
---
# Convenções da base

[[90 - Manutenção/Guia de organização|Organização vigente]] · [[00 - Início e mapas/Mapa de tags|Vocabulário de tags]]

O ponto de entrada é [[HOME]]. Cada página de origem tem um arquivo principal identificado por `notion_id`. Para incluir o material em mais de uma trilha, crie links nos índices. Se dois autores usarem o mesmo título, cite a obra ou o assunto no rótulo do link.

## Como estudar

1. Escolha uma pergunta no [[Mapa geral]].
2. Leia o índice da área. A sequência numerada é uma proposta editorial, e a seção de material disponível aponta para o acervo.
3. Volte ao Notion pelo link no fim da ficha para consultar a autoria, anexos pendentes ou a versão atual.
4. Use o [[Catálogo por tipo]] para ver certificações, projetos e artigos de diferentes áreas.

## Como manter

Para uma nota própria, copie o Modelo de nota didática. Use a Ferramenta de tags para revisar sugestões. O [[Relatório de importação]] registra a cobertura e a Auditoria de navegação identifica destinos ausentes ou ambíguos. O arquivo `estado-importacao.json` relaciona a URL de origem ao caminho e ao hash da última gravação gerenciada. Um hash diferente indica uma edição local que requer conciliação.

## Integração

No Codex, o servidor MCP local `gds-obsidian` usa o transporte stdio e o servidor de arquivos do Model Context Protocol, com acesso à pasta deste vault. O Obsidian lê esses mesmos arquivos Markdown. A integração está configurada para uso sob demanda. Para conferir o registro, execute `codex mcp get gds-obsidian`. Em outro computador, configure novamente o caminho do vault e instale PyYAML para usar a ferramenta de tags.
