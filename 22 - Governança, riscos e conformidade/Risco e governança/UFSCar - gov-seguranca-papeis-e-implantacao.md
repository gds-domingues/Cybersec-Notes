---
tipo: referencia-importada
titulo_original: Segurança — papéis e implantação
origem_vault: Base_Conhecimento_Suporte_Ufscar
origem_arquivo: 03-Recursos/Governanca/GOV - Seguranca - Papeis e implantacao.md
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
# Segurança — papéis e implantação

> Cópia higienizada para a base de Segurança da Informação. Foram removidos metadados pessoais, referências locais não copiadas e identificadores operacionais; o vault UFSCar de origem permanece inalterado. Status de origem: rascunho. Não tratar proposta ou rascunho como política validada.

# Segurança — papéis e implantação

## Finalidade

Proposta de atribuições e critérios para transformar a pesquisa em orientação adotável. Não presume existência de SOC, CSIRT, ferramentas, escala de plantão ou cargos específicos na instituição. Designações podem corresponder a equipes ou funções já existentes.

## Matriz de responsabilidade proposta

| Atividade | Papel proposto | Definição necessária |
|---|---|---|
| Receber, registrar e reconhecer suspeita | Suporte dentro da atribuição | {{PREENCHER: equipe e escopo N1/N2/N3}} |
| Coordenar incidente e decidir contenção/liberação | Responsável por resposta a incidentes | {{PREENCHER: titular, substituto e autoridade}} |
| Administrar identidade e sessões | Responsável pelo serviço de identidade | {{PREENCHER: equipe e permissões}} |
| Aprovar mudança | Autoridade de mudança do serviço | {{PREENCHER: fluxo normal e emergencial}} |
| Aceitar risco ou exceção | Proprietário/autoridade de risco | {{PREENCHER: matriz de decisão}} |
| Tratar privacidade e comunicação externa | Funções competentes designadas | {{PREENCHER: função e canal}} |
| Autorizar retorno funcional | Responsável pelo serviço, coordenado com segurança | {{PREENCHER: critérios de retorno}} |
| Manter e revisar notas | Curador e revisor técnico | {{PREENCHER: responsáveis por tema}} |

## Campos impeditivos de adoção operacional

| Item | O que precisa existir |
|---|---|
| Canal de incidente | {{PREENCHER: canal principal e alternativo, cobertura e regra fora do expediente}} |
| Contenção | {{PREENCHER: quem pode isolar, bloquear, revogar e desligar em cada cenário}} |
| Identidade | {{PREENCHER: comprovação aprovada e mecanismos de recuperação}} |
| Evidência | {{PREENCHER: armazenamento restrito, autorização de coleta e retenção}} |
| Mudança e risco | {{PREENCHER: aprovadores, critérios e exceções}} |
| Ferramentas | {{PREENCHER: acesso remoto, proteção, inventário e canais de atualização homologados}} |
| Recuperação | {{PREENCHER: backup, RPO/RTO, testes e sanitização}} |
| Fontes normativas | {{PREENCHER: acesso licenciado e edições aplicáveis para validação de requisitos}} |

Enquanto faltarem esses dados, o conteúdo continua em rascunho. As notas não criam permissões, contratos, política de segurança ou obrigação legal. Campos impeditivos devem ter responsável e próxima ação no processo de implantação.

## Sequência de implantação proposta

1. Revisar o enquadramento transversal, os limites e as fontes com responsáveis de suporte, segurança e serviços.
2. Preencher canais, atribuições e referências reais; eliminar instruções incompatíveis com o ambiente.
3. Validar auxiliares em contexto controlado, sem dados reais desnecessários.
4. Fazer exercício de mesa de phishing com credencial informada, ransomware em estação de pesquisa e pedido urgente de reset por terceiro.
5. Para cada exercício, verificar: quem decide, quem executa, qual canal funciona, qual evidência fica e quem autoriza retorno.
6. Registrar resultado, falhas e correções em revisão; só então atualizar status, tag e data das notas efetivamente revisadas.
7. Treinar a equipe e disponibilizar FAQs pelo canal aprovado após revisão.

## Acompanhamento

Aplicar cadência da base: avaliação semanal de pendências, mensal de saúde documental e trimestral de cobertura/utilidade, além de revisão após mudança ou incidente relevante. Seis meses sem revisão gera avaliação, sem tornar nota automaticamente obsoleta. Atualização de link ou correção editorial não equivale a revisão técnica.

## Critério de conclusão

Canais testados, autoridades identificadas, ferramentas homologadas, decisões exercitadas, critérios de recuperação definidos e evidência de revisão por nota. Não usar a existência deste checklist como declaração de conformidade.

## Fontes e conexões

Proposta autoral fundamentada em [[22 - Governança, riscos e conformidade/Auditoria e conformidade/UFSCar - nor-iso-27001-e-27002-sgsi-e-controles]], [[22 - Governança, riscos e conformidade/Auditoria e conformidade/UFSCar - nor-iso-27005-riscos-de-seguranca]], [[22 - Governança, riscos e conformidade/Auditoria e conformidade/UFSCar - nor-nist-referencias-para-o-suporte]] e [[22 - Governança, riscos e conformidade/Auditoria e conformidade/UFSCar - nor-itil-seguranca-e-gestao-de-servicos]], fontes consultadas em 2026-11-16.

- [[22 - Governança, riscos e conformidade/Mapa - Governança, riscos e conformidade|Mapa da área]]
- GOV - Padroes da base
- [[19 - Resposta a incidentes/Resposta a incidentes/UFSCar - gov-escalonamento]]
- REV - 2026-11-16 - Mensal


## Navegação

- [[22 - Governança, riscos e conformidade/Mapa - Governança, riscos e conformidade|Mapa da área]]
- [[90 - Manutenção/Fontes UFSCar de segurança higienizadas]]
