---
tipo: referencia-importada
titulo_original: Segurança — identidades e acessos
origem_vault: Base_Conhecimento_Suporte_Ufscar
origem_arquivo: 03-Recursos/Governanca/GOV - Seguranca - Identidades e acessos.md
status_origem: rascunho
revisao_sensibilidade: higienizada
data_importacao: '2026-12-10'
tags:
- area/identidade-e-acesso
- tipo/referencia-importada
- origem/ufscar
- higienizacao/revisada
- tema/autenticacao
cobertura_conteudo: a_revisar
responsavel: gds_area_06
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Resumo higienizado com referências removidas/localizadas; validar cobertura e fontes públicas sem reintroduzir dados sensíveis.
---
# Segurança — identidades e acessos

> Cópia higienizada para a base de Segurança da Informação. Foram removidos metadados pessoais, referências locais não copiadas e identificadores operacionais; o vault UFSCar de origem permanece inalterado. Status de origem: rascunho. Não tratar proposta ou rascunho como política validada.

# Segurança — identidades e acessos

## Finalidade e limites

Separar identidade de quem solicita, autorização para o recurso e autenticação no sistema. Reconhecer uma pessoa não demonstra que ela pode receber determinado privilégio. O suporte só opera recuperação, concessão ou revogação quando houver atribuição e procedimento aprovados.

## Práticas propostas

| Situação | Controle proposto |
|---|---|
| Novo acesso ou alteração de função | Aprovação do responsável pelo recurso, escopo mínimo e prazo quando temporário |
| Esquecimento de senha ou perda de fator | Verificação pelo fluxo de recuperação; não usar dados públicos como única prova |
| Desligamento ou fim de vínculo | Encaminhar retirada de acessos conforme gatilho oficial; preservar dados sob retenção |
| Administração | Conta individual e privilégio mínimo; elevação apenas quando necessária |
| Conta técnica ou compartilhada necessária | Exceção governada, responsável e rastreabilidade; não compartilhar segredo no chamado |
| MFA inesperado ou fator não reconhecido | Suspeita de incidente, sem aprovar a notificação para interrompê-la |

## Senhas e fatores

O NIST SP 800-63B-4 orienta não impor troca periódica arbitrária e prevê troca quando há evidência de comprometimento. A recuperação considera a garantia da identidade e gera notificação ao titular. Esses pontos precisam ser avaliados pela gestão de identidade; não autorizam o técnico a alterar a política do domínio. [Seções de senha e recuperação](https://pages.nist.gov/800-63-4/sp800-63b.html).

Como proposta operacional, não solicitar nem registrar senha atual, OTP, chave privada ou código de recuperação em chamado ou vault. O usuário insere seus segredos na interface oficial. Preferir mecanismos resistentes a phishing quando ofertados e aprovados; não presumir que todo MFA tenha a mesma resistência. O atendimento deve permitir pausar compartilhamento de tela durante a autenticação.

## Recuperação e suspeita

1. Confirmar o serviço correto e o canal oficial de recuperação.
2. Aplicar o mecanismo de comprovação aprovado; nome, matrícula conhecida, identificador de chamada ou foto enviada isoladamente não bastam por conveniência.
3. Sem comprovação ou com pressão para exceção: encaminhar sem liberar acesso.
4. Se houver comprometimento, usar ambiente confiável e acionar identidade/segurança para avaliar sessões, tokens, fatores, autorizações e acessos relacionados.
5. Registrar apenas resultado e referência do fluxo, sem cópia desnecessária de documento de identidade.

Método de verificação, administradores autorizados, mecanismos aprovados e retenção: {{PREENCHER: procedimento institucional de identidade}}.

## Validação

Confirmar que o usuário acessa o recurso autorizado e que o escopo concedido corresponde à aprovação. Encaminhar retirada de elevações temporárias e registrar pendências. Recuperação de acesso funcional não encerra automaticamente um incidente de segurança.

## Fontes e conexões

Aplicação local ao domínio: GOV - AD - Identidades senhas e privilegios e [[06 - Identidade e acesso/Mapa - Identidade e acesso|Mapa da área]]. Dados observados não substituem a aprovação de política ou mudança.

Consulta em 2026-11-16: [NIST 800-63-4](https://csrc.nist.gov/pubs/sp/800/63/4/final), [MITRE T1078](https://attack.mitre.org/techniques/T1078/) e [T1098](https://attack.mitre.org/techniques/T1098/). Adaptação proposta, sem validação do ambiente.

- [[06 - Identidade e acesso/Mapa - Identidade e acesso|Mapa da área]]
- CMP-04 - AUX-01 - Triar solicitacao de recuperacao de acesso
- [[06 - Identidade e acesso/Autenticação/UFSCar - faq-cmp-04-o-suporte-pode-pedir-minha-senha]]
- [[19 - Resposta a incidentes/Resposta a incidentes/UFSCar - gov-escalonamento]]


## Navegação

- [[06 - Identidade e acesso/Mapa - Identidade e acesso|Mapa da área]]
- [[90 - Manutenção/Fontes UFSCar de segurança higienizadas]]
