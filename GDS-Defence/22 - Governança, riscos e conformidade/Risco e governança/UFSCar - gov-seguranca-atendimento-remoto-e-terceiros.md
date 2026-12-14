---
tipo: referencia-importada
titulo_original: Segurança — atendimento remoto e terceiros
origem_vault: Base_Conhecimento_Suporte_Ufscar
origem_arquivo: 03-Recursos/Governanca/GOV - Seguranca - Atendimento remoto e terceiros.md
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
# Segurança — atendimento remoto e terceiros

> Cópia higienizada para a base de Segurança da Informação. Foram removidos metadados pessoais, referências locais não copiadas e identificadores operacionais; o vault UFSCar de origem permanece inalterado. Status de origem: rascunho. Não tratar proposta ou rascunho como política validada.

# Segurança — atendimento remoto e terceiros

## Preparar antes de conectar

Confirmar chamado, identidade do técnico/fornecedor, usuário e equipamento. Usar ferramenta homologada, canal conhecido e escopo aprovado. Consentimento do usuário para uma sessão assistida não substitui autorização administrativa nem resolve sozinho o tratamento de dados pessoais.

Ferramenta, autenticação, acesso não assistido, gravação e retenção: {{PREENCHER: regras institucionais de acesso remoto}}. Sem definição, não instalar ferramenta ou habilitar persistência por conveniência.

## Checklist proposto

1. Informar objetivo, ações previstas, impacto e como encerrar a sessão.
2. Pedir que o usuário feche conteúdo alheio ao atendimento; limitar janela/tela compartilhada quando a ferramenta permitir.
3. Confirmar que o destino da conexão é o dispositivo correto.
4. Usar conta individual e elevação autorizada; pausar compartilhamento durante entrada de segredo.
5. Limitar transferência de arquivos, área de transferência e gravação à necessidade e à política.
6. Antes de mudar rede/autenticação, ter plano de reconexão aprovado ou adiar para atendimento adequado.

## Terceiros

Vincular acesso ao contrato e à pessoa autorizada, não apenas ao nome da empresa. Definir janela, recursos acessíveis, supervisor e encerramento. Confirmar o contato a partir de registro confiável. Não liberar ferramenta de administração permanente, conta compartilhada ou exceção de firewall apenas porque o fornecedor solicitou.

## Durante e depois

- Executar somente o escopo aprovado; nova necessidade gera avaliação antes da ação.
- Sessão inesperada, pedido de desativar proteção ou instalação não prevista: interromper e verificar; se houver suspeita, [[19 - Resposta a incidentes/Resposta a incidentes/UFSCar - gov-seguranca-triagem-de-incidentes]].
- Encerrar a sessão, conferir ausência de novo acesso persistente não autorizado e solicitar revogação do acesso temporário ao responsável.
- Validar a operação original com o usuário; registrar ferramenta, executor, horários, ações, resultado e pendências, sem copiar códigos de sessão.

## Critério de saída

Sessão encerrada e resultado confirmado, ou atendimento encaminhado com próximo responsável. Mudança com efeito indesejado segue recuperação aprovada. Não reverter isolamento de segurança para recuperar uma conexão remota.

## Fontes e conexões

Proposta de aplicação baseada em [NIST 800-46 Rev. 2](https://csrc.nist.gov/pubs/sp/800/46/r2/final) e no contexto de abuso de [MITRE T1219](https://attack.mitre.org/techniques/T1219/), consultados em 2026-11-16. A existência da ferramenta não comprova ataque; confirmar autorização e contexto.

- [[22 - Governança, riscos e conformidade/Mapa - Governança, riscos e conformidade|Mapa da área]]
- [[11 - Segurança de dados e privacidade/Privacidade/UFSCar - nor-iso-27017-e-27701-nuvem-fornecedores-e-privacidade]]
- CMP-04 - AUX-02 - Preparar atendimento remoto seguro
- [[22 - Governança, riscos e conformidade/Mapa - Governança, riscos e conformidade|Mapa da área]]
- [[19 - Resposta a incidentes/Resposta a incidentes/UFSCar - gov-escalonamento]]


## Navegação

- [[22 - Governança, riscos e conformidade/Mapa - Governança, riscos e conformidade|Mapa da área]]
- [[90 - Manutenção/Fontes UFSCar de segurança higienizadas]]
