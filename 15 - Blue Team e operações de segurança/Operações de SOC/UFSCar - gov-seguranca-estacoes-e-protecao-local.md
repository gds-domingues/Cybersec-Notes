---
tipo: referencia-importada
titulo_original: Segurança — estações e proteção local
origem_vault: Base_Conhecimento_Suporte_Ufscar
origem_arquivo: 03-Recursos/Governanca/GOV - Seguranca - Estacoes e protecao local.md
status_origem: rascunho
revisao_sensibilidade: higienizada
data_importacao: '2026-12-10'
tags:
- area/blue-team-e-operacoes-de-seguranca
- tipo/referencia-importada
- origem/ufscar
- higienizacao/revisada
- tema/operacoes-de-soc
cobertura_conteudo: a_revisar
responsavel: gds_area_15
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Confirmar proveniência, versão da referência e caráter de proposta; validar tecnicamente antes de adotar em procedimento local.
---
# Segurança — estações e proteção local

> Cópia higienizada para a base de Segurança da Informação. Foram removidos metadados pessoais, referências locais não copiadas e identificadores operacionais; o vault UFSCar de origem permanece inalterado. Status de origem: rascunho. Não tratar proposta ou rascunho como política validada.

# Segurança — estações e proteção local

## Finalidade

Proposta de critérios para entrega, manutenção e uso de computadores institucionais. Configuração concreta depende da baseline da edição Windows ou distribuição Linux, do uso e das políticas reais. Não aplicar pacote genérico de hardening, GPO ou script sem teste, autorização e recuperação.

## Verificações propostas

| Proteção | O que conferir | Interromper/encaminhar quando |
|---|---|---|
| Conta de uso diário | Privilégio compatível com a função | Administração permanente sem justificativa aprovada |
| Bloqueio de sessão | Mecanismo disponível e comportamento conforme regra local | Exceção necessária para experimento ou equipamento compartilhado |
| Proteção de endpoint e firewall | Agente/serviço aprovado ativo, estado e atualização verificáveis | Alerta, proteção ausente ou solicitação de desativação |
| Cifragem de armazenamento | Aplicabilidade, estado e custódia da recuperação | Chave indisponível, alteração de boot ou risco aos dados |
| Inicialização e firmware | Configuração documentada para o modelo | Mudança pode acionar recuperação ou interromper serviço |
| Sistema, navegador e aplicativos | Suporte, atualização e extensões autorizadas | Produto sem suporte ou extensão desconhecida |
| Arquivos e compartilhamento | Permissões mínimas e destino institucional | Dados em conta pessoal ou permissão ampla indevida |
| Mídias removíveis | Procedência, necessidade e regra de uso | Mídia encontrada ou desconhecida |
| Acesso de rede | Rede e autenticação aprovadas, validação de certificado preservada | Pedido para ignorar alerta ou abrir serviço remoto |

Baseline, duração de bloqueio, cifragem, custódia de chaves e exceções: {{PREENCHER: documentos e responsáveis institucionais}}. Não criar valores universais nesta nota.

## Alterações sensíveis

Antes de cifrar, modificar firmware, TPM, Secure Boot ou configuração de inicialização, conferir compatibilidade, dados protegidos, autorização e recuperação de acesso. Não publicar chaves no vault, chamado ou imagem. Tela pedindo chave de recuperação não comprova ataque e deve seguir fluxo de identidade/custódia aprovado.

Em Windows, verificar edição, gerenciamento institucional e procedimento correspondente. Em Linux, verificar distribuição, versão, esquema de cifragem e autenticação realmente usados. Não supor que o mesmo recurso, nome de configuração ou agente esteja disponível em todos os equipamentos.

## Segurança física e uso

Manter equipamento sob custódia responsável, bloquear a sessão ao se afastar, evitar exposição de telas/documentos e registrar transporte/manutenção pelo fluxo aplicável. Perda ou furto exige comunicação ao canal competente e avaliação de segurança, sem presumir que a cifragem elimina todo risco. Não investigar pessoas ou rastrear dispositivo fora da atribuição.

## Validação de entrega ou manutenção

Confirmar operação original, conta correta, proteções esperadas, atualização e acesso autorizado aos dados. Registrar desvios e encaminhá-los com responsável. O usuário não deve receber privilégio extra para compensar erro de configuração sem avaliação.

## Fontes e conexões

Aplicação autoral dos temas de controles da [ISO/IEC 27002](https://www.iso.org/standard/75652.html), [NIST SP 800-128](https://csrc.nist.gov/pubs/sp/800/128/upd1/final) e [NIST SP 800-53, catálogo oficial](https://csrc.nist.gov/projects/cprt/catalog), consultados em 2026-11-16. Não substitui documentação de fabricante nem representa baseline validada.

- [[15 - Blue Team e operações de segurança/Mapa - Blue Team e operações de segurança|Mapa da área]]
- [[15 - Blue Team e operações de segurança/Mapa - Blue Team e operações de segurança|Mapa da área]]
- [[12 - Gestão de vulnerabilidades e exposição/Correção e prioridade/UFSCar - gov-seguranca-configuracao-e-vulnerabilidades]]
- [[23 - Continuidade e resiliência/Continuidade e resiliência/UFSCar - gov-seguranca-backup-e-ciclo-de-vida]]
- [[19 - Resposta a incidentes/Resposta a incidentes/UFSCar - gov-escalonamento]]


## Navegação

- [[15 - Blue Team e operações de segurança/Mapa - Blue Team e operações de segurança|Mapa da área]]
- [[90 - Manutenção/Fontes UFSCar de segurança higienizadas]]
