---
tipo: referencia-importada
titulo_original: Redes — troca de switches e controle de mudança
origem_vault: Base_Conhecimento_Suporte_Ufscar
origem_arquivo: 03-Recursos/Governanca/GOV - Redes - Troca de switches e controle de mudanca.md
status_origem: rascunho
revisao_sensibilidade: higienizada
data_importacao: '2026-12-10'
tags:
- area/redes-e-telecomunicacoes
- tipo/referencia-importada
- origem/ufscar
- higienizacao/revisada
- tema/redes
- tema/segmentacao-e-roteamento
cobertura_conteudo: a_revisar
responsavel: gds_area_02
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Validar a origem e a extensão da redação sanitizada/redigida, mantendo a remoção de qualquer dado sensível.
---
# Redes — troca de switches e controle de mudança

> Cópia higienizada para a base de Segurança da Informação. Foram removidos metadados pessoais, referências locais não copiadas e identificadores operacionais; o vault UFSCar de origem permanece inalterado. Status de origem: rascunho. Não tratar proposta ou rascunho como política validada.

# Redes — troca de switches e controle de mudança

## Papéis e escopo

Responsável documental: [nome pessoal removido]. A equipe de redes deve validar a configuração, equivalência e integração. O executor da troca precisa ter atribuição para o local e o impacto. Nível N2/N3 não concede permissão administrativa. Não estender o fluxo local de atendimento a impressoras à troca de switches.

| Atividade | Definição necessária |
|---|---|
| Liberar planilha e projeto | Equipe de redes, versão e escopo confirmados |
| Preparar VLAN, uplink, LAG, STP e segurança | Administrador designado por redes |
| Troca física | Executor autorizado e conferente, conforme janela |
| Validar retorno do serviço | Redes e responsáveis pelos serviços/usuários afetados |
| Decidir rollback | Autoridade e critério registrados antes da interrupção |

Nenhuma designação nominal ou SLA foi inventado. Definir contatos e canal alternativo antes de começar.

## Condições para iniciar

- Mapeamento de cada porta, uplink e eventual LAG validado, sem ambiguidade física ou de VLAN.
- Substituto compatível e preparado isoladamente, com persistência confirmada por quem tem atribuição.
- Impacto em telefonia, APs, câmeras, laboratórios, gerência e outros serviços compreendido.
- Backup/estado anterior preservado fora do vault, equipamento anterior identificável e plano de retorno executável.
- Janela, energia, fixação, ventilação, suporte e aceites definidos. Sem remoção de aterramento, reparo de fonte ou ligação elétrica improvisada.

## Interromper e escalar

Modelo/revisão incerto, numeração combo divergente, planilha desatualizada, cabo sem etiqueta, firmware não compatível, falta de porta/PoE, risco elétrico, perda de gerência, loop, ausência de canal de retorno ou serviço não previsto exigem pausa. Não resetar, atualizar firmware, tirar STP ou abrir todas as VLANs para terminar a tarefa.

## Troca equivalente e mudança de projeto

Preservar a intenção aprovada não significa copiar cegamente um backup para outro SKU. Nova velocidade de uplink, PoE, número de portas, VLAN nativa, roteamento, prioridade STP, LAG, AAA e ACL podem tornar a ação uma mudança de projeto. Redes precisa validar a tradução entre interfaces e a compatibilidade do arquivo de configuração.

## Conclusão

Documentar o que foi executado, antes/depois, versões, cabos, testes e pendências no chamado oficial. Encerramento depende do aceite no escopo previsto; fotografia de LEDs não comprova VLAN correta ou isolamento. Validar configuração persistente sem reiniciar produção só para testar. Retorno e atualização da fonte seguem identificador local removido - AUX-05 - Validar troca e executar retorno planejado e GOV - Redes - Planilhas de portas e VLANs no Drive.


## Navegação

- [[02 - Redes e telecomunicações/Mapa - Redes e telecomunicações|Mapa da área]]
- [[90 - Manutenção/Fontes UFSCar de segurança higienizadas]]
