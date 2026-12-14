---
tipo: referencia-importada
titulo_original: Segurança — triagem de incidentes
origem_vault: Base_Conhecimento_Suporte_Ufscar
origem_arquivo: 03-Recursos/Governanca/GOV - Seguranca - Triagem de incidentes.md
status_origem: rascunho
trilha: investigacao-de-alertas
cobertura_conteudo: a_revisar
responsavel: gds_area_19
revisao_sensibilidade: higienizada
pendencias:
- Validar fonte e versão, definir autoridade/canais locais e aprovar o fluxo antes de tratá-lo como procedimento operacional.
data_importacao: '2026-12-10'
tags:
- area/resposta-a-incidentes
- tipo/referencia-importada
- origem/ufscar
- higienizacao/revisada
- tema/triagem
- tema/resposta-a-incidentes
revisao_tecnica: pendente
revisado_em: null
estado_pendencia: em_revisao
---
# Segurança — triagem de incidentes

> Cópia higienizada para a base de Segurança da Informação. Foram removidos metadados pessoais, referências locais não copiadas e identificadores operacionais; o vault UFSCar de origem permanece inalterado. Status de origem: rascunho. Não tratar proposta ou rascunho como política validada.

# Segurança — triagem de incidentes

## Finalidade e condição de uso

Proposta transversal para reconhecer e encaminhar suspeitas. Não autoriza investigação, bloqueios globais ou mudanças fora da atribuição. Antes da adoção, preencher canal principal e alternativo, autoridade para contenção e critérios de severidade em [[22 - Governança, riscos e conformidade/Risco e governança/UFSCar - gov-seguranca-papeis-e-implantacao]]. Não esperar certeza de ataque para acionar o responsável.

## Perguntas mínimas

1. Qual comportamento foi observado e por quem? Há alerta verificável?
2. Quando ocorreu, com qual fuso e qual foi a última situação normal conhecida?
3. Qual equipamento, serviço e conta foram afetados? Há outros casos conhecidos?
4. Houve clique, arquivo executado, credencial informada, aprovação de MFA ou acesso remoto?
5. Há impacto em dados, serviços compartilhados, pesquisa ou segurança física?
6. O que já foi feito e o que mudou após cada ação?

Não abrir conteúdo suspeito para completar a triagem. Colete apenas informação a que tenha acesso autorizado.

## Decisão inicial proposta

| Observação | Encaminhamento |
|---|---|
| Cifragem em andamento, extorsão, alerta de comprometimento ou divulgação indevida | Interromper diagnóstico comum e acionar segurança pelo canal de incidente |
| Mensagem suspeita sem interação conhecida | Seguir [[24 - Fatores humanos, fraude e abuso/Conscientização/UFSCar - gov-seguranca-phishing-e-engenharia-social]]; preservar o relato |
| Uso de conta ou MFA não reconhecido | Acionar identidade/segurança; evitar ações a partir do dispositivo suspeito |
| Indisponibilidade sem sinal de segurança | Seguir procedimento da Área, atento a novos indícios |
| Risco elétrico, incêndio ou perigo às pessoas | Acionar fluxo de segurança física competente; prioridade à vida |
| Escopo ou destino desconhecido | Acionar a função de decisão prevista em [[19 - Resposta a incidentes/Resposta a incidentes/UFSCar - gov-escalonamento]] |

Sinais são suficientes para suspeita, sem serem prova de causa. A prioridade final usa a matriz institucional de impacto e urgência; não se estabelece SLA nesta nota.

## Contenção e preservação

1. Parar a ação do atendimento que possa aumentar dano ou alterar evidência.
2. Comunicar pelo canal aprovado, preferindo alternativa confiável quando conta/dispositivo puder estar comprometido.
3. Executar isolamento, revogação ou bloqueio apenas conforme plano e atribuição aplicáveis; registrar autorização, horário e efeito.
4. Não formatar, limpar logs, remover arquivos, reinstalar agente nem restaurar backup por tentativa.
5. A decisão de desligar ou manter ligado considera propagação e evidência volátil; ransomware tem orientação específica em [[15 - Blue Team e operações de segurança/Operações de SOC/UFSCar - gov-seguranca-malware-e-ransomware]].

## Entrega à equipe responsável

Registrar no sistema oficial: ID, relato, observação, ativo, serviço, horários/fuso, impacto conhecido, ações e resultados, suspeita explícita, referência das evidências restritas e próximo responsável. Registrar quem recebeu e como acompanhar; se não houve aceite, indicar encaminhamento ainda pendente.

## Retorno ao atendimento

Retomar após orientação da coordenação e condições de recuperação verificadas. Validar função original e proteções esperadas. Registrar limitações, monitoramento e responsável pela decisão de encerramento. A confirmação do usuário sobre funcionamento não equivale a liberação de segurança.

## Fontes e validação

Adaptação operacional proposta a partir de [NIST SP 800-61 Rev. 3](https://csrc.nist.gov/pubs/sp/800/61/r3/final), consultada em 2026-11-16. Referências adicionais: [[20 - Forense digital/Perícia digital/UFSCar - nor-iso-27035-e-27037-incidentes-e-evidencias]]. Fluxo institucional e exercício de mesa ainda não validados.


## Navegação

- [[19 - Resposta a incidentes/Mapa - Resposta a incidentes|Mapa da área]]
- [[90 - Manutenção/Fontes UFSCar de segurança higienizadas]]

## Conexões com a trilha de investigação de alertas

- [[19 - Resposta a incidentes/Resposta a incidentes/UFSCar - gov-escalonamento|Próxima etapa de resposta]]
