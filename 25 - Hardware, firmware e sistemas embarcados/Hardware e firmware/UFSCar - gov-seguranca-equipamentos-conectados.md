---
tipo: referencia-importada
titulo_original: Segurança — equipamentos conectados
origem_vault: Base_Conhecimento_Suporte_Ufscar
origem_arquivo: 03-Recursos/Governanca/GOV - Seguranca - Equipamentos conectados.md
status_origem: rascunho
revisao_sensibilidade: higienizada
data_importacao: '2026-12-10'
tags:
- area/hardware-firmware-e-sistemas-embarcados
- tipo/referencia-importada
- origem/ufscar
- higienizacao/revisada
- tema/hardware-e-firmware
cobertura_conteudo: completa
responsavel: gds_area_25
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- A nota declara ser proposta/rascunho sanitizado; validar origem e atualidade antes de usar como orientação institucional.
---
# Segurança — equipamentos conectados

> Cópia higienizada para a base de Segurança da Informação. Foram removidos metadados pessoais, referências locais não copiadas e identificadores operacionais; o vault UFSCar de origem permanece inalterado. Status de origem: rascunho. Não tratar proposta ou rascunho como política validada.

# Segurança — equipamentos conectados

## Finalidade

Proposta de cuidados para ativos que também podem ter contas, rede, firmware, armazenamento ou serviços de administração. Aplicar somente recursos realmente existentes no modelo. Não presumir sistema operacional, protocolo, senha padrão ou procedimento de reset.

## Verificações por contexto

| Contexto | O que conferir | Limite |
|---|---|---|
| Impressora/multifuncional | Contrato, firmware, administração, filas, digitalização e armazenamento | Rede e manutenção seguem contrato e responsáveis |
| Projetor conectado | Modelo, firmware, rede e recursos sem fio | Não instalar firmware de modelo semelhante |
| Telefone/PABX | Plataforma, provisionamento e função administrativa | Não presumir SIP nem executar códigos genéricos |
| Periférico/mídia USB | Procedência e necessidade de conexão | Dispositivo desconhecido não deve ser conectado para identificação casual |
| Outro equipamento | Responsável, finalidade e integração | identificador local removido não substitui classificação existente |

## Controles propostos

1. Manter inventário autorizado com proprietário e versão; o vault guarda apenas referência ou orientação genérica permitida.
2. Encaminhar credenciais padrão ou administração exposta ao responsável, sem publicar o segredo ou testar listas de senha.
3. Restringir gestão e serviços desnecessários por configuração aprovada; segmentação e firewall cabem à infraestrutura.
4. Atualizar com pacote e procedimento do fabricante para modelo exato, janela e plano de recuperação.
5. Antes de reparo, remanejamento ou devolução, avaliar dados e mídia interna conforme [[23 - Continuidade e resiliência/Continuidade e resiliência/UFSCar - gov-seguranca-backup-e-ciclo-de-vida]].

Não varrer a rede, auditar senhas ou explorar dispositivos para preencher inventário sem autorização específica.

## Fluxos locais preservados

Impressora deve estar em contrato e conectada à rede. Para instalação Wi-Fi, encaminhar IP e contexto ao **[nome removido]**, que articula com firewall; não criar exceção direta. Telefonia considera PABX moderno como premissa a confirmar, sem comandos de provisionamento presumidos.

## Suspeita de incidente

Alterações administrativas não reconhecidas, configuração que reaparece ou tráfego/alerta suspeito devem ser encaminhados com identificação e horário. Não fazer reset de fábrica para eliminar o sintoma antes de avaliação de preservação. Falha técnica isolada não comprova comprometimento.

## Fontes e validação

Aplicação autoral dos temas de rede, armazenamento e telecomunicações levantados em [[22 - Governança, riscos e conformidade/Auditoria e conformidade/UFSCar - nor-iso-27000-panorama-da-familia]], e de configuração em [NIST 800-128](https://csrc.nist.gov/pubs/sp/800/128/upd1/final), consultada em 2026-11-16. Parâmetros concretos exigem fonte oficial do fabricante e validação do ambiente.

## Troca de switches e VLANs

[[25 - Hardware, firmware e sistemas embarcados/Mapa - Hardware, firmware e sistemas embarcados|Mapa da área]], [[02 - Redes e telecomunicações/Segmentação e roteamento/UFSCar - gov-redes-troca-de-switches-e-controle-de-mudanca]] e GOV - Redes - Planilhas de portas e VLANs no Drive descrevem referências e conferências. A fonte liberada por redes precisa ser validada antes de qualquer mudança de porta ou política.

## Conexões

- [[25 - Hardware, firmware e sistemas embarcados/Mapa - Hardware, firmware e sistemas embarcados|Mapa da área]]
- [[25 - Hardware, firmware e sistemas embarcados/Mapa - Hardware, firmware e sistemas embarcados|Mapa da área]]
- [[25 - Hardware, firmware e sistemas embarcados/Mapa - Hardware, firmware e sistemas embarcados|Mapa da área]]
- [[25 - Hardware, firmware e sistemas embarcados/Mapa - Hardware, firmware e sistemas embarcados|Mapa da área]]
- [[25 - Hardware, firmware e sistemas embarcados/Mapa - Hardware, firmware e sistemas embarcados|Mapa da área]]
- [[25 - Hardware, firmware e sistemas embarcados/Mapa - Hardware, firmware e sistemas embarcados|Mapa da área]]
- IMP-04 - Instalar impressora no computador
- [[19 - Resposta a incidentes/Resposta a incidentes/UFSCar - gov-escalonamento]]


## Navegação

- [[25 - Hardware, firmware e sistemas embarcados/Mapa - Hardware, firmware e sistemas embarcados|Mapa da área]]
- [[90 - Manutenção/Fontes UFSCar de segurança higienizadas]]
