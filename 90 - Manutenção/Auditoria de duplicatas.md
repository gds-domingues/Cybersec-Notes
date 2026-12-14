---
tipo: auditoria
tags:
- area/manutencao
- tipo/auditoria
cobertura_conteudo: completa
responsavel: gds_duplicatas
estado_pendencia: em_revisao
pendencias:
- Revisar cópias com conteúdo idêntico em fontes distintas e os casos ambíguos listados abaixo.
---
# Auditoria de duplicatas

> [!info] Registro histórico
> Este retrato antecede a reorganização de 13/12/2026. Consulte [[00 - Início e mapas/Faculdade|Faculdade]], [[00 - Início e mapas/Acervo de estudo.base|Acervo de estudo]] e [[90 - Manutenção/Guia de organização|Guia de organização]] para navegar na estrutura atual.

Auditoria executada em 10/12/2026 pelo protocolo [[.codex/agents/gds_duplicatas.toml|gds_duplicatas]]. Foram comparados títulos normalizados, conteúdo útil depois de retirar frontmatter/propriedades do Notion, tipo, caminho de origem e referências. O escopo de remoção foi a área curada do vault. Os arquivos originais de [[99 - Anexos/Mapa mental - 99 - Anexos|99 - Anexos]] foram preservados como fonte de procedência.

**Resultado:** 130 grupos de títulos repetidos foram comparados e 13 grupos exigiram revisão de conteúdo/contexto. Em 10 grupos consolidei notas equivalentes, removi 11 notas sem conteúdo útil e renomeei 4 notas com conteúdo; referências internas foram atualizadas em 20 arquivos. IDs, URLs e caminhos de exportação das páginas consolidadas foram registrados no frontmatter da nota retida.

## Notas consolidadas
- [[27 - Segurança de IA e aprendizado de máquina/Livros/Inteligência Artificial para Cibersegurança/03 - Análise de Dados em Cibersegurança|Análise de Dados em Cibersegurança]] — IDs preservados: `1c3b843c69aa8199b798d8e89cb25ed2`, `1c3b843c69aa81c38aa0e5f40a651a70`
- [[27 - Segurança de IA e aprendizado de máquina/Livros/Inteligência Artificial para Cibersegurança/02 - Automação em Cibersegurança|Automação em Cibersegurança]] — IDs preservados: `1c3b843c69aa81d480caf52a568ee9cf`, `1c3b843c69aa81fb9c5ec24cdad6de59`
- [[27 - Segurança de IA e aprendizado de máquina/Livros/Inteligência Artificial para Cibersegurança/01 - Big Data em Cibersegurança|Big Data em Cibersegurança]] — IDs preservados: `1c3b843c69aa81d5a7a5f3f89e451a47`, `1c3b843c69aa8153a33dc3e50ec26da0`
- [[27 - Segurança de IA e aprendizado de máquina/Livros/Inteligência Artificial para Cibersegurança/05 - Problemas e Métodos de IA|Problemas e Métodos de IA]] — IDs preservados: `1c3b843c69aa81d1a61fc0ee45dd4d73`, `1c3b843c69aa8115b4b6eaf3a4e09ab4`
- [[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/Introduction to Web Applications/Cross-Site Request Forgery (CSRF)|Cross-Site Request Forgery (CSRF)]] — IDs preservados: `1c3b843c69aa81dbb389c05c30221fe3`, `1c3b843c69aa81f7b2b8c8e0d6c4c5cc`
- [[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/Introduction to Web Applications/Cross-Site Scripting (XSS)|Cross-Site Scripting (XSS)]] — IDs preservados: `1c3b843c69aa81a1a2dbe201f6d37f65`, `1c3b843c69aa810490dfd3b119a1bfa6`, `1c3b843c69aa8191bbdbee050c3be921`
- [[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/Nmap Enumeration/Enumeration|Enumeration]] — IDs preservados: `1c3b843c69aa817aaaf9e58554d6b432`, `1c3b843c69aa813fad54e1aa2571938c`
- [[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/Login Brute Forcing/Password Attacks|Password Attacks]] — IDs preservados: `1c3b843c69aa813cba8dc940c1053a11`, `1c3b843c69aa8194a51bf7c633590f89`
- [[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/Cross-Site Scripting (XSS)/Phishing|Phishing]] — IDs preservados: `1c3b843c69aa813db76bc602f6faecf0`, `1c3b843c69aa818c9c3de1831e81fba7`
- [[14 - Red Team e avaliação de segurança/Livros/Hacking for Dummies/11 - Windows|Windows]] — IDs preservados: `1c3b843c69aa8123b373e6b07783083a`, `1c3b843c69aa81c9a8d9ecd78370a4c0`

## Notas vazias removidas
- `27 - Segurança de IA e aprendizado de máquina/Análise de Dados em Cibersegurança - f40a651a70.md` — ID preservado: `1c3b843c69aa81c38aa0e5f40a651a70`.
- `27 - Segurança de IA e aprendizado de máquina/Automação em Cibersegurança - 4cdad6de59.md` — ID preservado: `1c3b843c69aa81fb9c5ec24cdad6de59`.
- `27 - Segurança de IA e aprendizado de máquina/Big Data em Cibersegurança - e50ec26da0.md` — ID preservado: `1c3b843c69aa8153a33dc3e50ec26da0`.
- `27 - Segurança de IA e aprendizado de máquina/Problemas e Métodos de IA - f3a4e09ab4.md` — ID preservado: `1c3b843c69aa8115b4b6eaf3a4e09ab4`.
- `08 - Segurança de aplicações e produtos/Segurança Web/Cross-Site Request Forgery (CSRF or XSRF).md` — ID preservado: `1c3b843c69aa81f7b2b8c8e0d6c4c5cc`.
- `08 - Segurança de aplicações e produtos/Segurança Web/Cross-Site Scripting (XSS) - 050c3be921.md` — ID preservado: `1c3b843c69aa8191bbdbee050c3be921`.
- `08 - Segurança de aplicações e produtos/Segurança Web/Cross-Site Scripting (XSS).md` — ID preservado: `1c3b843c69aa810490dfd3b119a1bfa6`.
- `14 - Red Team e avaliação de segurança/Enumeration.md` — ID preservado: `1c3b843c69aa813fad54e1aa2571938c`.
- `06 - Identidade e acesso/Autenticação/Password Attacks.md` — ID preservado: `1c3b843c69aa8194a51bf7c633590f89`.
- `24 - Fatores humanos, fraude e abuso/Fraude e abuso/Phishing.md` — ID preservado: `1c3b843c69aa818c9c3de1831e81fba7`.
- `03 - Sistemas e endpoints/Windows/windows - d78370a4c0.md` — ID preservado: `1c3b843c69aa81c9a8d9ecd78370a4c0`.

## Casos mantidos por não serem duplicatas vazias inequívocas

- CSRF `(GET-based)` e `(POST-based)` continuam separados porque representam métodos distintos.
- Notas de certificação com o mesmo nome de um conceito ou curso foram mantidas quando o tipo e a finalidade diferem, como CompTIA Security+, Open Source Intelligence e Penetration Tester.
- Três notas `Penetration Tester` com conteúdo completo e IDs distintos foram mantidas. Embora o corpo seja igual, são versões de cursos/fontes diferentes; esta auditoria não removeu cópias completas.
- Os arquivos brutos de Notion em `99 - Anexos` permanecem intactos para rastreabilidade.

## Critério para próximas auditorias

Remover somente quando uma nota não tiver conteúdo didático próprio, existir uma nota equivalente com conteúdo útil, e todos os IDs, fontes e links da removida puderem ser preservados. Se a origem ou o objetivo diferir, registrar como variante ou pendência em vez de apagar.
