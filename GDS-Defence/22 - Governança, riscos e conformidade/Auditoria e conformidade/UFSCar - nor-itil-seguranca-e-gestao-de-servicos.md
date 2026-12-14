---
tipo: referencia-importada
titulo_original: ITIL — segurança e gestão de serviços
origem_vault: Base_Conhecimento_Suporte_Ufscar
origem_arquivo: 03-Recursos/Politicas-e-Normas/NOR - ITIL - Seguranca e gestao de servicos.md
status_origem: rascunho
revisao_sensibilidade: higienizada
data_importacao: '2026-12-10'
tags:
- area/governanca-riscos-e-conformidade
- tipo/referencia-importada
- origem/ufscar
- higienizacao/revisada
- tema/auditoria-e-conformidade
cobertura_conteudo: a_revisar
responsavel: gds_area_22
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Confirmar proveniência, versão da referência e caráter de proposta; validar tecnicamente antes de adotar em procedimento local.
---
# ITIL — segurança e gestão de serviços

> Cópia higienizada para a base de Segurança da Informação. Foram removidos metadados pessoais, referências locais não copiadas e identificadores operacionais; o vault UFSCar de origem permanece inalterado. Status de origem: rascunho. Não tratar proposta ou rascunho como política validada.

# ITIL — segurança e gestão de serviços

## Versões e fontes

Em 2026-11-16, a PeopleCert apresenta **ITIL (Version 5)** e explica a transição a partir do ITIL 4. As práticas de Service Desk, Incident Management, Problem Management, Service Request Management, Change Enablement e Information Security Management aparecem na estrutura oficial atual. [Estrutura](https://www.peoplecert.org/Frameworks-Professionals/ITIL-framework), [FAQ](https://www.peoplecert.org/help-and-support/faq-itil).

Esta síntese combina a estrutura pública atual com descrições públicas de práticas do ITIL 4, identificadas nas fontes abaixo. Não presume que o texto de um guia ITIL 4 seja idêntico ao da Version 5. Os guias comerciais completos não foram consultados; não é material oficial de certificação nem reprodução de publicação licenciada.

## Integração proposta ao suporte

| Prática | Papel proposto na segurança do atendimento |
|---|---|
| Service Desk | Receber, comunicar e manter rastreabilidade e encaminhamento |
| Incident Management | Coordenar recuperação do serviço, respeitando contenção e preservação |
| Service Request Management | Executar solicitações previstas com identidade e autorização verificadas |
| Problem Management | Investigar causas e reduzir recorrência, ligado aos incidentes de origem |
| Change Enablement | Avaliar risco, autorização, janela e recuperação das alterações |
| Monitoring and Event Management | Entregar sinais contextualizados a quem analisa |
| Service Configuration Management e IT Asset Management | Conhecer configuração, responsável e ciclo de vida |
| Information Security Management | Integrar proteção da informação ao serviço |
| Supplier Management | Vincular contrato, acesso de terceiros e responsabilidades |
| Service Level Management e Continual Improvement | Pactuar expectativas e acompanhar melhoria com evidências |

As linhas são adaptação local; não transcrevem definições oficiais. O processo real e os níveis de serviço devem ser fornecidos pela instituição.

## Decisões que não se confundem

- **Solicitação:** pedido previsto, como acesso; precisa de autorização própria.
- **Incidente de serviço:** interrupção ou degradação; pode ter origem não maliciosa.
- **Incidente de segurança:** envolve segurança da informação e coordenação específica; pode existir sem indisponibilidade.
- **Problema:** investigação da causa de um ou mais incidentes; não se fecha apenas porque o serviço voltou.
- **Mudança:** alteração controlada; um chamado urgente não autoriza qualquer intervenção.

Uma ocorrência pode gerar registros relacionados. Manter incidente, problema e mudança vinculados no sistema oficial, preservando responsáveis e próximos passos. A causa desconhecida permanece desconhecida; contorno temporário deve informar limite e expiração.

## Mudanças — proposta para validação

Rotina previamente autorizada só é tratada como mudança padrão quando existir modelo aprovado e condições atendidas. Mudanças normais seguem a autoridade e avaliação aplicáveis. Emergências usam autoridade e registro de emergência definidos; não dispensam responsabilização e revisão posterior. Categorias e autoridades locais: {{PREENCHER: processo institucional de mudanças}}.

## Fontes complementares

- [PeopleCert — segurança da informação, ITIL 4](https://www.peoplecert.org/browse-certifications/it-governance-and-service-management/ITIL-1/itil-4-practitioner-information-security-management-3873).
- [PeopleCert — problemas, ITIL 4](https://www.peoplecert.org/browse-certifications/it-governance-and-service-management/ITIL-1/itil4-practices-problem-management-3688).
- [PeopleCert — integração da gestão de incidentes](https://atv.peoplecert.org/itsm-software-for-incident-management/).
- [ISO/IEC 27013:2021](https://www.iso.org/standard/78752.html) — referência de integração de SGSI e gestão de serviços, sem presumir equivalência com ITIL.

## Conexões

- [[22 - Governança, riscos e conformidade/Mapa - Governança, riscos e conformidade|Mapa da área]]
- [[22 - Governança, riscos e conformidade/Risco e governança/UFSCar - gov-seguranca-gestao-do-atendimento]]
- GOV - Fluxo CODE
- [[22 - Governança, riscos e conformidade/Auditoria e conformidade/UFSCar - nor-seguranca-matriz-de-aplicacao-e-evidencias]]


## Navegação

- [[22 - Governança, riscos e conformidade/Mapa - Governança, riscos e conformidade|Mapa da área]]
- [[90 - Manutenção/Fontes UFSCar de segurança higienizadas]]
