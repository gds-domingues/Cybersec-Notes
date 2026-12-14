---
tipo: referencia-importada
titulo_original: Segurança — phishing e engenharia social
origem_vault: Base_Conhecimento_Suporte_Ufscar
origem_arquivo: 03-Recursos/Governanca/GOV - Seguranca - Phishing e engenharia social.md
status_origem: rascunho
revisao_sensibilidade: higienizada
data_importacao: '2026-12-10'
tags:
- area/fatores-humanos-fraude-e-abuso
- tipo/referencia-importada
- origem/ufscar
- higienizacao/revisada
- tema/conscientizacao
- tema/fraude-e-abuso
cobertura_conteudo: completa
responsavel: gds_area_24
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- A nota declara ser cópia sanitizada de rascunho; validar fonte e atualidade, preservar a ressalva de que não é política oficial e conferir referências.
---
# Segurança — phishing e engenharia social

> Cópia higienizada para a base de Segurança da Informação. Foram removidos metadados pessoais, referências locais não copiadas e identificadores operacionais; o vault UFSCar de origem permanece inalterado. Status de origem: rascunho. Não tratar proposta ou rascunho como política validada.

# Segurança — phishing e engenharia social

## Finalidade

Orientar triagem de mensagens, ligações, QR codes e pedidos que induzem ação. Aplicável ao contato com o usuário e à própria equipe de suporte. A aparência institucional, urgência ou autoridade alegada não substitui confirmação por canal conhecido.

## Perguntas que mudam a decisão

- A pessoa apenas recebeu a mensagem ou abriu link/anexo?
- Informou senha, token, código de recuperação ou aprovou MFA?
- Executou comando, instalou ferramenta, concedeu permissão a aplicativo ou aceitou sessão remota?
- O dispositivo mostra comportamento novo ou arquivos inacessíveis?

Perguntar o que ocorreu, sem pedir que o usuário reproduza o clique ou envie segredos.

## Decisões propostas

| Situação | Orientação ao suporte |
|---|---|
| Sem interação | Orientar a não interagir e reportar pelo mecanismo aprovado |
| Clique, sem ação adicional conhecida | Registrar horário e contexto; encaminhar conforme triagem, sem declarar ambiente seguro |
| Credencial, MFA ou autorização concedida | Acionar identidade/segurança; recuperação a partir de ambiente confiável |
| Arquivo ou comando executado | Acionar resposta a incidentes; evitar novas execuções |
| Acesso remoto desconhecido em curso | Interromper a interação com o suposto suporte e acionar o canal institucional confiável |

## Boas práticas propostas

1. Confirmar pedido financeiro, troca de acesso ou instalação em canal obtido de diretório institucional, sem usar o número fornecido na própria mensagem suspeita.
2. Não testar o link em navegador pessoal, não escanear QR code suspeito e não habilitar macro para “ver o problema”.
3. Utilizar função de reporte ou envio de original/cabeçalhos somente pelo procedimento autorizado. Encaminhamento comum pode perder metadados e espalhar conteúdo perigoso.
4. Preservar a mensagem conforme orientação antes de remover; não anexar original suspeito ao vault.
5. Não enviar mensagem, arquivo, URL com token ou documento interno a serviço público de análise sem autorização.

Canal de reporte e coleta de mensagens: {{PREENCHER: mecanismo institucional}}. Sem ferramenta homologada, limitar-se à triagem e ao encaminhamento; não improvisar laboratório de análise.

## Conta possivelmente comprometida

Trocar senha pode ser necessário, mas não garante encerramento de sessões, revogação de tokens, retirada de delegações ou de fatores adicionados. Essas verificações cabem ao responsável pela identidade e ao plano de resposta. Não orientar o usuário a alterar senha na página suspeita. Consultar [[06 - Identidade e acesso/Autenticação/UFSCar - gov-seguranca-identidades-e-acessos]].

## Critério de entrega

Relato, grau de interação, horário, serviço e destino registrados; usuário orientado sobre o próximo passo. Não encerrar como falso positivo apenas porque o antivírus não alertou.

## Fontes e conexões

Síntese defensiva e proposta local: [MITRE T1566](https://attack.mitre.org/techniques/T1566/), [MITRE T1204](https://attack.mitre.org/techniques/T1204/), consulta em 2026-11-16.

- [[24 - Fatores humanos, fraude e abuso/Mapa - Fatores humanos, fraude e abuso|Mapa da área]]
- [[19 - Resposta a incidentes/Resposta a incidentes/UFSCar - gov-seguranca-triagem-de-incidentes]]
- [[24 - Fatores humanos, fraude e abuso/Conscientização/UFSCar - faq-cmp-04-recebi-uma-mensagem-suspeita]]
- [[19 - Resposta a incidentes/Resposta a incidentes/UFSCar - gov-escalonamento]]


## Navegação

- [[24 - Fatores humanos, fraude e abuso/Mapa - Fatores humanos, fraude e abuso|Mapa da área]]
- [[90 - Manutenção/Fontes UFSCar de segurança higienizadas]]
