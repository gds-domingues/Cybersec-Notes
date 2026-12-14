---
tipo: relatório
cobertura_conteudo: completa
responsavel: gds_orquestrador
estado_pendencia: em_revisao
revisao_tecnica: pendente
pendencias:
- Concluir revisão técnica das notas promovidas e resolver casos ambíguos por fonte e finalidade.
tags:
- area/manutencao
- tipo/relatorio
areas_relacionadas:
- area/red-team
- area/dados-e-privacidade
- area/engenharia-de-deteccao
---
# Triagem de cobertura — áreas 11, 14 e 16

Os agentes revisaram individualmente as notas anteriormente classificadas como parciais. A revisão separa cobertura do conteúdo, lacuna real e decisão ainda dependente de fonte ou finalidade. A reclassificação alterou apenas frontmatter e preservou texto, títulos, caminhos, links e tags.

## Resultado

| Área | Notas parciais revistas | Cobertura completa | Parcial confirmada | A revisar |
|---|---:|---:|---:|---:|
| 11 — Segurança de dados e privacidade | 43 | 13 | 14 | 16 |
| 14 — Red Team e avaliação de segurança | 254 | 135 | 47 | 72 |
| 16 — Engenharia de detecção e threat hunting | 22 | 7 | 5 | 10 |
| **Total** | **319** | **155** | **66** | **98** |

Notas completas continuam em revisão técnica, com pendência explícita de validação de precisão e fonte. As notas ambíguas usam `a_revisar` e `em_revisao`. As lacunas confirmadas permanecem `parcial` e `aberta`.

## Exemplos de melhoria da classificação

- Em 14, a regra antiga confundiu `TODO` (a palavra inglesa para “todos”) com marcador de preenchimento. A regra agora só sinaliza marcadores explícitos para revisão; notas como [[14 - Red Team e avaliação de segurança/Cursos/HTB - Penetration Tester/Penetration Testing Process/Academy Modules Layout|Academy Modules Layout]] e [[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/Command Injections/Advanced Command Obfuscation|Advanced Command Obfuscation]] deixaram de ser tratadas como incompletas só por isso.
- Em 11, artigos substanciais da LGPD foram separados dos casos com lacunas estruturais. A revisão manteve duplicatas e IDs de origem intactos; consolidação ficou registrada como pendência quando aplicável.
- Em 16, fichas de ferramentas foram classificadas como ambíguas quando dependem de decidir se a finalidade é catálogo ou material didático. [[16 - Engenharia de detecção e threat hunting/Cursos/Google Cybersecurity/06 - Detecção e resposta/Módulo III/Suspicious file hash - Exemplar|Activity Exemplar Investigate a suspicious file hash]] tem título e corpo incompatíveis; [[16 - Engenharia de detecção e threat hunting/Telemetria e logs/Log Analysis]] contém funções e código incompletos.

## Links e sintaxe Obsidian

Os agentes não confirmaram links quebrados nas áreas 11, 14 e 16. No restante do vault, o novo verificador analisa wikilinks, embeds e links Markdown, distingue arquivos de notas e remove blocos de código. Os destinos que ainda ficam sem resolução automática são candidatos para revisão manual: exports do Notion, códigos e caminhos percent-encoded ainda podem gerar falsos positivos. Consulte [[Auditoria de links Obsidian]] antes de corrigir destinos.

## Continuação

A próxima rodada deve usar o mesmo método em ordem de volume, sem decidir cobertura por tamanho. Depois de fechar cada nota, registrar data da revisão técnica, autor e critério aplicado. Consulte [[Protocolo de revisão de cobertura e integridade]].
