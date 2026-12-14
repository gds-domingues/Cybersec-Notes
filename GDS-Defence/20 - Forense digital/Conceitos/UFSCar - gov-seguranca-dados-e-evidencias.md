---
tipo: referencia-importada
titulo_original: Segurança — dados e evidências
origem_vault: Base_Conhecimento_Suporte_Ufscar
origem_arquivo: 03-Recursos/Governanca/GOV - Seguranca - Dados e evidencias.md
status_origem: rascunho
revisao_sensibilidade: higienizada
data_importacao: '2026-12-10'
tags:
- area/forense-digital
- tipo/referencia-importada
- origem/ufscar
- higienizacao/revisada
- tema/forense
cobertura_conteudo: a_revisar
responsavel: gds_area_20
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Confirmar proveniência, versão da referência e caráter de proposta; validar tecnicamente antes de adotar em procedimento local.
---
# Segurança — dados e evidências

> Cópia higienizada para a base de Segurança da Informação. Foram removidos metadados pessoais, referências locais não copiadas e identificadores operacionais; o vault UFSCar de origem permanece inalterado. Status de origem: rascunho. Não tratar proposta ou rascunho como política validada.

# Segurança — dados e evidências

## Destino correto

O chamado oficial registra atendimento. A base guarda conhecimento reutilizável e minimizado. Evidência restrita permanece no repositório institucional autorizado; o vault contém apenas a referência permitida. Repositório Git privado ainda replica conteúdo em clones, histórico e backups: não é cofre de segredos ou depósito de evidência.

Classificação, repositório restrito, acessos e retenção: {{PREENCHER: regras institucionais}}. Não coletar ou exportar logs além da atribuição sob justificativa genérica de suporte.

## Registro proposto

| Informação | Como registrar |
|---|---|
| Relato | Quem informou e descrição, com o mínimo de identificação necessário |
| Observação | O que o técnico viu, horário/fuso e origem |
| Hipótese | Interpretação ainda não confirmada |
| Ação | Executor, autorização, horário, ferramenta e efeito |
| Evidência | Identificador, local autorizado e permissões para o destinatário |
| Transferência | Origem, destino, responsável, horário e motivo |

Diferença de relógio entre fontes deve ser documentada. Não “corrigir” horários de logs originais; registrar a normalização na análise.

## Preservar sem transformar N1 em perícia

1. Evitar ações que apaguem ou modifiquem o que precisa ser analisado.
2. Acionar equipe designada para coleta de memória, imagem de disco, amostras e tráfego.
3. Registrar manuseio realizado e limitações, inclusive se o usuário já reiniciou ou apagou mensagem.
4. Em cópia autorizada, verificar integridade pelo método aprovado e manter original protegido.
5. Transferir por canal institucional com acesso restrito; conferir que o destinatário consegue acessar.

Hash é um apoio à integridade; não comprova sozinho cadeia de custódia ou autenticidade. Coleta forense depende de método e pessoal adequados. [NIST 800-86](https://csrc.nist.gov/pubs/sp/800/86/final), [ISO 27037 — escopo](https://www.iso.org/standard/44381.html).

## Preparar síntese para a base

- Usar exemplo fictício explicitamente identificado ou remover identificadores desnecessários.
- Conferir texto visível, OCR, metadados, camadas, comentários, histórico de edição e nomes de arquivos.
- Não cobrir dados apenas com retângulo editável; verificar o artefato final compartilhado.
- Não incluir senha, token, código de sessão, cookie, chave privada, amostra maliciosa ou dados pessoais sem necessidade.
- Revisar também tabelas de rede, caminhos internos e detalhes que ampliem exposição indevida.

## Se um segredo entrar no Git

Interromper novas divulgações e acionar o responsável para revogar/rotacionar o segredo. Remover da versão atual não apaga commits anteriores. Limpeza de histórico, coordenação de clones e revisão de acesso são ações específicas a planejar; não usar force push ou exclusão improvisada como único tratamento. Não colar novamente o valor no chamado para demonstrar o problema.

## Suspeita de divulgação

Registrar extensão conhecida, destino e horário, sem disseminar o material. Acionar segurança e função de privacidade. Prazos legais, comunicação a terceiros e decisão de notificação cabem aos responsáveis competentes, conforme regras aplicáveis.

## Fontes e conexões

Consulta em 2026-11-16 às fontes acima; proposta local sujeita a revisão. [[20 - Forense digital/Perícia digital/UFSCar - nor-iso-27035-e-27037-incidentes-e-evidencias]], [[11 - Segurança de dados e privacidade/Privacidade/UFSCar - nor-iso-27017-e-27701-nuvem-fornecedores-e-privacidade]], [[20 - Forense digital/Mapa - Forense digital|Mapa da área]] e [[19 - Resposta a incidentes/Resposta a incidentes/UFSCar - gov-escalonamento]].


## Navegação

- [[20 - Forense digital/Mapa - Forense digital|Mapa da área]]
- [[90 - Manutenção/Fontes UFSCar de segurança higienizadas]]
