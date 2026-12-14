---
tipo: índice
tags:
- area/manutencao
- tipo/indice
cobertura_conteudo: completa
responsavel: gds_area_90
estado_pendencia: sem_pendencias_identificadas
pendencias: []
---
# Diretório de agentes

Perfis executáveis em `.codex/agents/`. As instruções `AGENTS.md` em cada área dão contexto local de classificação, preservação e manutenção. O orquestrador coordena mudanças entre áreas; o agente de tags mantém o vocabulário e o mapa transversal.

[[90 - Manutenção/Grupos de curadoria por área|Grupos operacionais de todas as pastas]] · [[90 - Manutenção/Revisão dos 48 destinos candidatos|Revisão dos destinos candidatos]]

As instruções da raiz e das áreas 01 a 20 foram reconstruídas em 11 de dezembro de 2026 a partir dos perfis temáticos.

## Coordenação

- [Agente principal e instruções do vault](<../AGENTS.md>) — governança da curadoria e consolidação.
- [Perfil TOML do orquestrador](<../.codex/agents/gds_orquestrador.toml>)
- [Perfil TOML de tags](<../.codex/agents/gds_tags.toml>)
- [Perfil TOML do auditor de duplicatas](<../.codex/agents/gds_duplicatas.toml>) — compara conteúdo, preserva fontes e atualiza referências após consolidações.
- [Perfil TOML do agente de remoção de páginas curtas](<../.codex/agents/gds_remocao_paginas_curta.toml>) — o perfil existente pode apagar arquivos em lote. Consulte o [[90 - Manutenção/Relatório de remoção de páginas curtas|histórico]] antes de uma nova revisão.
- [Índice técnico dos perfis](<../.codex/agents/README.md>)

## Agentes especializados por área

| Área | Instrução local | Perfil |
|---|---|---|
| [[01 - Fundamentos de segurança/Mapa - Fundamentos de segurança\|Fundamentos de segurança]] | [[01 - Fundamentos de segurança/AGENTS\|AGENTS.md]] | `gds_area_01` |
| [[02 - Redes e telecomunicações/Mapa - Redes e telecomunicações\|Redes e telecomunicações]] | [[02 - Redes e telecomunicações/AGENTS\|AGENTS.md]] | `gds_area_02` |
| [[03 - Sistemas e endpoints/Mapa - Sistemas e endpoints\|Sistemas e endpoints]] | [[03 - Sistemas e endpoints/AGENTS\|AGENTS.md]] | `gds_area_03` |
| [[04 - Programação e automação/Mapa - Programação e automação\|Programação e automação]] | [[04 - Programação e automação/AGENTS\|AGENTS.md]] | `gds_area_04` |
| [[05 - Arquitetura e engenharia de segurança/Mapa - Arquitetura e engenharia de segurança\|Arquitetura e engenharia de segurança]] | [[05 - Arquitetura e engenharia de segurança/AGENTS\|AGENTS.md]] | `gds_area_05` |
| [[06 - Identidade e acesso/Mapa - Identidade e acesso\|Identidade e acesso]] | [[06 - Identidade e acesso/AGENTS\|AGENTS.md]] | `gds_area_06` |
| [[07 - Criptografia e confiança digital/Mapa - Criptografia e confiança digital\|Criptografia e confiança digital]] | [[07 - Criptografia e confiança digital/AGENTS\|AGENTS.md]] | `gds_area_07` |
| [[08 - Segurança de aplicações e produtos/Mapa - Segurança de aplicações e produtos\|Segurança de aplicações e produtos]] | [[08 - Segurança de aplicações e produtos/AGENTS\|AGENTS.md]] | `gds_area_08` |
| [[09 - Nuvem e plataformas/Mapa - Nuvem e plataformas\|Nuvem e plataformas]] | [[09 - Nuvem e plataformas/AGENTS\|AGENTS.md]] | `gds_area_09` |
| [[10 - DevSecOps e cadeia de software/Mapa - DevSecOps e cadeia de software\|DevSecOps e cadeia de software]] | [[10 - DevSecOps e cadeia de software/AGENTS\|AGENTS.md]] | `gds_area_10` |
| [[11 - Segurança de dados e privacidade/Mapa - Segurança de dados e privacidade\|Segurança de dados e privacidade]] | [[11 - Segurança de dados e privacidade/AGENTS\|AGENTS.md]] | `gds_area_11` |
| [[12 - Gestão de vulnerabilidades e exposição/Mapa - Gestão de vulnerabilidades e exposição\|Gestão de vulnerabilidades e exposição]] | [[12 - Gestão de vulnerabilidades e exposição/AGENTS\|AGENTS.md]] | `gds_area_12` |
| [[13 - Inteligência de vulnerabilidades/Mapa - Inteligência de vulnerabilidades\|Inteligência de vulnerabilidades]] | [[13 - Inteligência de vulnerabilidades/AGENTS\|AGENTS.md]] | `gds_area_13` |
| [[14 - Red Team e avaliação de segurança/Mapa - Red Team e avaliação de segurança\|Red Team e avaliação de segurança]] | [[14 - Red Team e avaliação de segurança/AGENTS\|AGENTS.md]] | `gds_area_14` |
| [[15 - Blue Team e operações de segurança/Mapa - Blue Team e operações de segurança\|Blue Team e operações de segurança]] | [[15 - Blue Team e operações de segurança/AGENTS\|AGENTS.md]] | `gds_area_15` |
| [[16 - Engenharia de detecção e threat hunting/Mapa - Engenharia de detecção e threat hunting\|Engenharia de detecção e threat hunting]] | [[16 - Engenharia de detecção e threat hunting/AGENTS\|AGENTS.md]] | `gds_area_16` |
| [[17 - Purple Team e validação de controles/Mapa - Purple Team e validação de controles\|Purple Team e validação de controles]] | [[17 - Purple Team e validação de controles/AGENTS\|AGENTS.md]] | `gds_area_17` |
| [[18 - Inteligência de ameaças e OSINT/Mapa - Inteligência de ameaças e OSINT\|Inteligência de ameaças e OSINT]] | [[18 - Inteligência de ameaças e OSINT/AGENTS\|AGENTS.md]] | `gds_area_18` |
| [[19 - Resposta a incidentes/Mapa - Resposta a incidentes\|Resposta a incidentes]] | [[19 - Resposta a incidentes/AGENTS\|AGENTS.md]] | `gds_area_19` |
| [[20 - Forense digital/Mapa - Forense digital\|Forense digital]] | [[20 - Forense digital/AGENTS\|AGENTS.md]] | `gds_area_20` |
| [[21 - Análise de malware e engenharia reversa/Mapa - Análise de malware e engenharia reversa\|Análise de malware e engenharia reversa]] | [[21 - Análise de malware e engenharia reversa/AGENTS\|AGENTS.md]] | `gds_area_21` |
| [[22 - Governança, riscos e conformidade/Mapa - Governança, riscos e conformidade\|Governança, riscos e conformidade]] | [[22 - Governança, riscos e conformidade/AGENTS\|AGENTS.md]] | `gds_area_22` |
| [[23 - Continuidade e resiliência/Mapa - Continuidade e resiliência\|Continuidade e resiliência]] | [[23 - Continuidade e resiliência/AGENTS\|AGENTS.md]] | `gds_area_23` |
| [[24 - Fatores humanos, fraude e abuso/Mapa - Fatores humanos, fraude e abuso\|Fatores humanos, fraude e abuso]] | [[24 - Fatores humanos, fraude e abuso/AGENTS\|AGENTS.md]] | `gds_area_24` |
| [[25 - Hardware, firmware e sistemas embarcados/Mapa - Hardware, firmware e sistemas embarcados\|Hardware, firmware e sistemas embarcados]] | [[25 - Hardware, firmware e sistemas embarcados/AGENTS\|AGENTS.md]] | `gds_area_25` |
| [[26 - OT, ICS e sistemas ciberfísicos/Mapa - OT, ICS e sistemas ciberfísicos\|OT, ICS e sistemas ciberfísicos]] | [[26 - OT, ICS e sistemas ciberfísicos/AGENTS\|AGENTS.md]] | `gds_area_26` |
| [[27 - Segurança de IA e aprendizado de máquina/Mapa - Segurança de IA e aprendizado de máquina\|Segurança de IA e aprendizado de máquina]] | [[27 - Segurança de IA e aprendizado de máquina/AGENTS\|AGENTS.md]] | `gds_area_27` |
| [[28 - Segurança física e ambiental/Mapa - Segurança física e ambiental\|Segurança física e ambiental]] | [[28 - Segurança física e ambiental/AGENTS\|AGENTS.md]] | `gds_area_28` |

## Manutenção e anexos

- `gds_area_00` — [[00 - Início e mapas/AGENTS|mapas e navegação global]].
- `gds_area_90` — [[90 - Manutenção/AGENTS|manutenção e automações]].
- `gds_area_99` — [[99 - Anexos/AGENTS|anexos e materiais de origem]].
