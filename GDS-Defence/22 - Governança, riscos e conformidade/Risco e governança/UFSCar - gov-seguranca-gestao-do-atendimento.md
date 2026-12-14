---
tipo: referencia-importada
titulo_original: Segurança — gestão do atendimento
origem_vault: Base_Conhecimento_Suporte_Ufscar
origem_arquivo: 03-Recursos/Governanca/GOV - Seguranca - Gestao do atendimento.md
status_origem: rascunho
revisao_sensibilidade: higienizada
data_importacao: '2026-12-10'
tags:
- area/governanca-riscos-e-conformidade
- tipo/referencia-importada
- origem/ufscar
- higienizacao/revisada
- tema/risco-e-governanca
cobertura_conteudo: a_revisar
responsavel: gds_area_22
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Confirmar proveniência, versão da referência e caráter de proposta; validar tecnicamente antes de adotar em procedimento local.
---
# Segurança — gestão do atendimento

> Cópia higienizada para a base de Segurança da Informação. Foram removidos metadados pessoais, referências locais não copiadas e identificadores operacionais; o vault UFSCar de origem permanece inalterado. Status de origem: rascunho. Não tratar proposta ou rascunho como política validada.

# Segurança — gestão do atendimento

## Classificar e relacionar

1. Registrar no sistema oficial e conservar o código da solicitação aplicável.
2. Distinguir incidente de serviço, solicitação, suspeita de segurança, investigação de problema e mudança necessária.
3. Relacionar os registros sem duplicar evidência sensível ou perder responsabilidade.
4. Informar impacto conhecido e urgência para avaliação pela matriz institucional.
5. Acompanhar o encaminhamento e deixar claro quem executa a próxima ação.

A matriz de prioridade, SLAs, regras de espera e autoridade de incidente maior são {{PREENCHER: processo institucional}}. A presença de uma técnica ATT&CK sugerida não define severidade automaticamente.

## Mudança segura — proposta de registro

| Antes | Durante | Depois |
|---|---|---|
| Motivo, ativo, escopo e risco | Executor e horários reais | Resultado técnico e impacto |
| Aprovação e janela | Passos executados e divergências | Validação do serviço e do controle |
| Teste e critério de sucesso | Ponto de interrupção | Recuperação, se necessária |
| Plano de recuperação | Decisão de continuar/parar | Responsável e pendências |

Atendimento urgente segue a autoridade de emergência prevista. O suporte não declara uma alteração “padrão” só por executá-la frequentemente. Um contorno deve ter escopo, risco, responsável e condição de expiração.

## Comunicação

Informar ao usuário o efeito conhecido e o próximo passo, sem atribuir autoria de ataque ou prometer prazo não confirmado. Mensagens externas, avisos de incidente e comunicação envolvendo dados pessoais seguem responsáveis designados. Usar canal alternativo confiável quando houver suspeita sobre a conta habitual.

## Aprender com evidência

Aplicar GOV - Fluxo CODE: três casos independentes em 90 dias com contexto comparável e mesma causa confirmada ou solução validada geram tarefa de consolidação. Risco relevante ou erro de orientação pode exigir ação desde a primeira ocorrência. Segurança não depende de esperar três incidentes.

## Indicadores propostos

| Indicador | Como apurar | Cuidado de interpretação |
|---|---|---|
| Encaminhamentos completos | Amostra com motivo, destino, evidência e próximo responsável / amostra avaliada | Não medir apenas quantidade de tickets |
| Mudanças com validação registrada | Mudanças verificadas com critérios / mudanças avaliadas | Registro não garante eficácia; amostrar resultado |
| Testes de restauração bem-sucedidos | Testes com resultado e aceite / testes realizados | Incluir escopo, falhas e pendências |
| Tempo até encaminhamento de suspeita | Horário de recebimento até entrega registrada | Fonte oficial, fuso e indisponibilidade do canal |
| Ações corretivas vencidas | Ações vencidas / ações abertas na data | Expor responsável e dependência, sem ranking punitivo |

Metas e periodicidade precisam de aprovação; nenhuma medição foi realizada nesta versão. Não contar técnicas ATT&CK ou notas criadas como prova de segurança. Volumes e tempos vêm do sistema oficial, não de uma base possivelmente incompleta.

## Fontes e conexões

Adaptação das práticas descritas em [[22 - Governança, riscos e conformidade/Auditoria e conformidade/UFSCar - nor-itil-seguranca-e-gestao-de-servicos]] e da gestão por resultados em [[22 - Governança, riscos e conformidade/Auditoria e conformidade/UFSCar - nor-nist-referencias-para-o-suporte]], fontes consultadas em 2026-11-16. Validar processo local antes da adoção.

- [[22 - Governança, riscos e conformidade/Mapa - Governança, riscos e conformidade|Mapa da área]]
- [[22 - Governança, riscos e conformidade/Risco e governança/UFSCar - gov-seguranca-papeis-e-implantacao]]
- [[19 - Resposta a incidentes/Resposta a incidentes/UFSCar - gov-escalonamento]]


## Navegação

- [[22 - Governança, riscos e conformidade/Mapa - Governança, riscos e conformidade|Mapa da área]]
- [[90 - Manutenção/Fontes UFSCar de segurança higienizadas]]
