---
tipo: curso
tags:
- area/engenharia-de-deteccao-e-threat-hunting
- tipo/curso
- origem/gds-defence
- tema/operacoes-de-soc
- tecnologia/siem
- tecnologia/soar
- estudo/aula
cobertura_conteudo: completa
responsavel: gds_area_16
estado_pendencia: aberta
pendencias:
- Revisar o exemplo de automação com o contexto do caso de VPN e os critérios de autorização.
reconstruido_em: '2026-12-11'
revisao_tecnica: pendente
revisado_em: null
notion_id: 1c3b843c69aa811cb151d085c176e005
fonte_url: https://app.notion.com/p/1c3b843c69aa811cb151d085c176e005
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Google Cybersecurity Certificate/Play It Safe Manage Security Risks II/Module IV/Playbooks, SIEM tools, and SOAR tools 1c3b843c69aa811cb151d085c176e005.md
titulo_original: Playbooks, SIEM tools, and SOAR tools
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
- Google Cybersecurity Certificate
- Play It Safe Manage Security Risks II
- Module IV
trilha: investigacao-de-alertas
estado_importacao: integral
areas_de_origem:
- 15 - Blue Team e operações de segurança
papel_estudo: aula
curso: Google Cybersecurity Certificate
modulo: 02 - Gestão de riscos · Módulo IV
areas_relacionadas:
- area/blue-team-e-operacoes-de-seguranca
---
# Playbooks, SIEM tools, and SOAR tools

[[16 - Engenharia de detecção e threat hunting/Cursos/Google Cybersecurity/00 - Curso - Google Cybersecurity Certificate#02 - Gestão de riscos · Módulo IV|Google Cybersecurity Certificate]]  ·  [[15 - Blue Team e operações de segurança/Mapa - Blue Team e operações de segurança|Blue Team e operações de segurança]]

Nota reconstruída em 11 de dezembro de 2026. A leitura original foi recuperada da exportação local identificada no campo fonte_exportacao. A atividade a seguir é uma adaptação editorial para a trilha.

## Da detecção à decisão

No [[16 - Engenharia de detecção e threat hunting/Exercícios práticos/Caso prático - Falhas de login e acesso bem-sucedido|caso da VPN]], o SIEM agrupa eventos de autenticação e de sessão. O playbook descreve como examinar o alerta, registrar dados ausentes e escolher uma ação. O SOAR pode coletar os dados já autorizados e abrir um registro para a equipe.

1. **Coleta** — associe os horários, o identificador da sessão e o evento de leitura. Mantenha os registros de origem.
2. **Validação** — confronte o resultado do MFA com o relato da titular por um canal conhecido.
3. **Autorização** — identifique quem pode autorizar uma medida que interrompa o uso. O bloqueio citado no material original é um exemplo de política que exige contexto.
4. **Revisão** — registre a decisão, a pessoa responsável e o sinal que levaria a rever a prioridade. Compare os dois desfechos da [[16 - Engenharia de detecção e threat hunting/Exercícios práticos/Variante - Confirmação da titular|entrevista]].

**Entrega sugerida** — faça uma tabela com condição, evidência, ação, responsável e critério de encerramento. Diferencie as consultas automáticas das decisões que exigem autorização.

[[16 - Engenharia de detecção e threat hunting/Cursos/Google Cybersecurity/06 - Detecção e resposta/Módulo I/Overview of SIEM technology|Visão geral do SIEM]] · [[19 - Resposta a incidentes/Resposta a incidentes/UFSCar - gov-escalonamento|Escalonamento]] · [[HOME#Trilha de investigação de alertas|Retornar à trilha]]

## Leitura recuperada da exportação do curso

Anteriormente, você aprendeu que equipes de segurança encontram ameaças, riscos, vulnerabilidades e incidentes regularmente e que elas seguem os playbooks para lidar com questões relacionadas à segurança. Nesta leitura, você aprenderá mais sobre os playbooks, incluindo como eles são usados na gestão de informações e eventos de segurança (SIEM) e na orquestração, automação e resposta de segurança (SOAR).

Playbooks e ferramentas SIEM
Os playbooks são usados por equipes de cibersegurança no caso de um incidente. Os playbooks ajudam as equipes de segurança a responder a incidentes, garantindo que uma lista consistente de ações seja seguida de uma maneira prescrita, independentemente de quem está trabalhando no caso. Os playbooks podem ser muito detalhados e podem incluir fluxogramas e tabelas para esclarecer quais ações tomar e em que ordem. Os playbooks também são usados para procedimentos de recuperação no caso de um ataque de ransomware. Diferentes tipos de incidentes de segurança têm seus próprios playbooks que detalham quem deve tomar que ação e quando.

Geralmente, os playbooks são usados em conjunto com ferramentas SIEM. Se, por exemplo, o comportamento incomum do usuário for sinalizado por uma ferramenta SIEM, um playbook fornece aos analistas instruções sobre como lidar com o problema.

Playbooks e ferramentas SOAR
Os playbooks também são usados com ferramentas SOAR. As ferramentas SOAR são semelhantes às ferramentas SIEM no sentido de que são usadas para monitorar ameaças. SOAR é um software usado para automatizar tarefas repetitivas geradas por ferramentas como um SIEM ou resposta de detecção gerenciada (MDR). Por exemplo, se um usuário tentar fazer login em seu computador muitas vezes com a senha errada, um SOAR bloquearia automaticamente sua conta para interromper uma possível intrusão. Em seguida, os analistas se refeririam a um playbook para tomar medidas para resolver o problema.

Principais pontos a serem lembrados
O mais importante a saber é que os playbooks, às vezes também referidos como runbooks, fornecem ações detalhadas para as equipes de segurança tomarem no caso de um incidente. Saber exatamente quem precisa fazer o quê e quando pode ajudar a reduzir o impacto de um incidente e reduzir o risco de danos aos ativos críticos de uma organização.
