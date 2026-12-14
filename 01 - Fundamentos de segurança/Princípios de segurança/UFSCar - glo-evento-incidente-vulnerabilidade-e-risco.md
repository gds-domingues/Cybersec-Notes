---
tipo: referencia-importada
titulo_original: Evento, incidente, vulnerabilidade e risco
origem_vault: Base_Conhecimento_Suporte_Ufscar
origem_arquivo: 03-Recursos/Glossario/GLO - Evento incidente vulnerabilidade e risco.md
status_origem: rascunho
trilha: investigacao-de-alertas
cobertura_conteudo: a_revisar
responsavel: gds_area_01
revisao_tecnica: pendente
revisado_em: null
pendencias:
- Validar a origem e a extensão da redação sanitizada/redigida, mantendo a remoção de qualquer dado sensível.
revisao_sensibilidade: higienizada
data_importacao: '2026-12-10'
tags:
- area/fundamentos-de-seguranca
- tipo/referencia-importada
- origem/ufscar
- higienizacao/revisada
- tema/principios-de-seguranca
estado_pendencia: em_revisao
---
# Evento, incidente, vulnerabilidade e risco

> Cópia higienizada para a base de Segurança da Informação. Foram removidos metadados pessoais, referências locais não copiadas e identificadores operacionais; o vault UFSCar de origem permanece inalterado. Status de origem: rascunho. Não tratar proposta ou rascunho como política validada.

# Evento, incidente, vulnerabilidade e risco

## Distinção para o atendimento

Definições de trabalho em linguagem própria, sem transcrição de definições normativas. A classificação institucional deve prevalecer.

| Termo | Uso nesta base | Exemplo fictício |
|---|---|---|
| Evento | Ocorrência observável | Tentativa de login registrada |
| Alerta | Sinal emitido para análise | Agente informa comportamento suspeito |
| Incidente de segurança | Ocorrência avaliada no fluxo de segurança por comprometimento ou ameaça à proteção da informação | Uso não autorizado de uma conta confirmado pela equipe competente |
| Incidente de serviço | Interrupção ou degradação que exige atendimento | Impressora indisponível por falha mecânica |
| Vulnerabilidade | Fraqueza que pode ser explorada | Versão afetada por falha aplicável e verificada |
| Ameaça | Condição ou agente capaz de causar dano | Fraude tentando obter credencial |
| Risco | Possibilidade de consequências indesejadas no contexto de incerteza | Perda de pesquisa por comprometimento e recuperação insuficiente |
| Controle | Medida que modifica risco | Restrição de privilégio com operação verificada |
| Contenção | Limitação do alcance ou continuidade do dano | Isolamento autorizado de estação |
| Erradicação | Tratamento das causas e componentes do comprometimento | Reconstrução coordenada e retirada de persistência |
| Recuperação | Retorno controlado ao funcionamento esperado | Restauração validada e liberação do serviço |
| Contorno | Medida temporária com limites e risco documentados | Serviço alternativo aprovado até correção |

Alerta não é prova de incidente. Ausência de alerta não prova segurança. Risco pode existir sem incidente. Incidente de segurança pode não interromper serviço. “Resolvido para o usuário” não prova erradicação.

## Uso prático

No registro, separar relato, observação e hipótese. Descrever “usuário relata login desconhecido” antes de escrever “conta invadida”. Encaminhar a suspeita sem exigir confirmação pelo N1.

## Fontes e conexões

Síntese didática apoiada em [NIST CSF 2.0](https://csrc.nist.gov/pubs/cswp/29/the-nist-cybersecurity-framework-csf-20/final), [NIST 800-61r3](https://csrc.nist.gov/pubs/sp/800/61/r3/final) e nas descrições de [[22 - Governança, riscos e conformidade/Auditoria e conformidade/UFSCar - nor-itil-seguranca-e-gestao-de-servicos]], consultadas em 2026-11-16. Terminologia normativa exata exige consulta ao documento aplicável.

- [[01 - Fundamentos de segurança/Mapa - Fundamentos de segurança|Mapa da área]]
- [[22 - Governança, riscos e conformidade/Auditoria e conformidade/UFSCar - nor-iso-27005-riscos-de-seguranca]]
- [[19 - Resposta a incidentes/Resposta a incidentes/UFSCar - gov-seguranca-triagem-de-incidentes]]


## Navegação

- [[01 - Fundamentos de segurança/Mapa - Fundamentos de segurança|Mapa da área]]
- [[90 - Manutenção/Fontes UFSCar de segurança higienizadas]]
