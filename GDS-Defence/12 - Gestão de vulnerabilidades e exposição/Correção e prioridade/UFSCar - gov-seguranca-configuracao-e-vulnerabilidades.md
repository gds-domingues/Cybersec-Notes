---
tipo: referencia-importada
titulo_original: Segurança — configuração e vulnerabilidades
origem_vault: Base_Conhecimento_Suporte_Ufscar
origem_arquivo: 03-Recursos/Governanca/GOV - Seguranca - Configuracao e vulnerabilidades.md
status_origem: rascunho
revisao_sensibilidade: higienizada
data_importacao: '2026-12-10'
tags:
- area/gestao-de-vulnerabilidades-e-exposicao
- tipo/referencia-importada
- origem/ufscar
- higienizacao/revisada
- tema/correcao-e-prioridade
cobertura_conteudo: a_revisar
responsavel: gds_area_12
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Confirmar proveniência, versão da referência e caráter de proposta antes de adotar a orientação em procedimento local.
---
# Segurança — configuração e vulnerabilidades

> Cópia higienizada para a base de Segurança da Informação. Foram removidos metadados pessoais, referências locais não copiadas e identificadores operacionais; o vault UFSCar de origem permanece inalterado. Status de origem: rascunho. Não tratar proposta ou rascunho como política validada.

# Segurança — configuração e vulnerabilidades

## Finalidade

Proposta para manter software e configuração conhecidos, aprovados e recuperáveis. Não é autorização para varredura, exploração, alteração em massa ou implantação de uma baseline genérica em produção.

## Antes de alterar

1. Identificar ativo, proprietário, produto, versão, suporte do fabricante e dependências.
2. Conferir configuração aprovada e registrar a divergência observada; não chamar configuração desconhecida de vulnerabilidade confirmada.
3. Verificar aplicabilidade do aviso oficial à versão e ao componente instalado.
4. Obter autorização, janela, teste, recuperação e responsável por validar o serviço.
5. Adquirir pacote somente por canal oficial/homologado e verificar assinatura/integridade pelo procedimento do produto.

Baseline, ferramentas de inventário/atualização, modelo de mudança e fontes de alerta: {{PREENCHER: referências institucionais}}.

## Priorização proposta

Considerar exploração conhecida, exposição, privilégio, criticidade do serviço, dados envolvidos e compensações existentes, além da gravidade técnica. Ausência de acesso direto à Internet não elimina risco. Prazos e critérios pertencem à gestão institucional; esta nota não cria obrigação de corrigir em um número fixo de horas.

| Situação | Decisão |
|---|---|
| Atualização aplicável e fluxo aprovado | Testar em escopo representativo, implantar no escopo autorizado e verificar |
| Produto sem suporte ou atualização incompatível | Encaminhar risco e alternativas de isolamento/substituição ao responsável |
| Mudança ameaça aplicação de pesquisa | Avaliar com o proprietário; não adiar indefinidamente sem decisão de risco |
| Proteção impede instalação | Verificar origem, política e compatibilidade; não desativar antivírus, EDR ou assinatura por tentativa |
| Certificado inválido ou conexão insegura | Parar e investigar com o responsável; não contornar validação |

## Validar e recuperar

Confirmar versão efetivamente instalada, reinício pendente, estado da proteção e operação do serviço. “Instalador terminou” não comprova aplicação do patch. Se falhar, registrar erro e efeito; usar reversão aprovada quando segura. Reverter patch pode reabrir exposição e requer decisão registrada, compensação e prazo de reavaliação.

## Limites por plataforma

Windows: usar os canais de gerenciamento e pacotes homologados para a edição instalada. Linux: usar repositório e mecanismo aprovados para a distribuição/versão. Dispositivos embarcados: validar modelo e firmware com responsável/contrato. Não fornecer comando universal sem ambiente testado.

## Registro mínimo

Ativo, versão anterior/posterior, fonte do pacote/aviso, mudança autorizadora, escopo, executor, horário, teste, recuperação e pendências. Configuração sensível e inventário detalhado ficam no sistema autorizado.

## Fontes e conexões

Consulta em 2026-11-16: [NIST 800-40 Rev. 4](https://csrc.nist.gov/pubs/sp/800/40/r4/final), [800-128](https://csrc.nist.gov/pubs/sp/800/128/upd1/final). Checklist autoral de aplicação; validação local pendente.

- [[12 - Gestão de vulnerabilidades e exposição/Mapa - Gestão de vulnerabilidades e exposição|Mapa da área]]
- CMP-03 - AUX-01 - Conferir origem e autorizacao de software
- [[22 - Governança, riscos e conformidade/Auditoria e conformidade/UFSCar - nor-iso-27005-riscos-de-seguranca]]
- [[22 - Governança, riscos e conformidade/Risco e governança/UFSCar - gov-seguranca-gestao-do-atendimento]]
- [[19 - Resposta a incidentes/Resposta a incidentes/UFSCar - gov-escalonamento]]


## Navegação

- [[12 - Gestão de vulnerabilidades e exposição/Mapa - Gestão de vulnerabilidades e exposição|Mapa da área]]
- [[90 - Manutenção/Fontes UFSCar de segurança higienizadas]]
