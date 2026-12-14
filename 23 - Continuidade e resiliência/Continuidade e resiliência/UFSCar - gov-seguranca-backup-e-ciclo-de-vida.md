---
tipo: referencia-importada
titulo_original: Segurança — backup e ciclo de vida
origem_vault: Base_Conhecimento_Suporte_Ufscar
origem_arquivo: 03-Recursos/Governanca/GOV - Seguranca - Backup e ciclo de vida.md
status_origem: rascunho
revisao_sensibilidade: higienizada
data_importacao: '2026-12-10'
tags:
- area/continuidade-e-resiliencia
- tipo/referencia-importada
- origem/ufscar
- higienizacao/revisada
- tema/continuidade
cobertura_conteudo: completa
responsavel: gds_area_23
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- A nota está explicitamente identificada como proposta/rascunho; validar fonte, atualidade e autoridade antes de tratá-la como orientação institucional.
---
# Segurança — backup e ciclo de vida

> Cópia higienizada para a base de Segurança da Informação. Foram removidos metadados pessoais, referências locais não copiadas e identificadores operacionais; o vault UFSCar de origem permanece inalterado. Status de origem: rascunho. Não tratar proposta ou rascunho como política validada.

# Segurança — backup e ciclo de vida

## Recuperação planejada

Definir dados protegidos, responsável, frequência, retenção, dependências, proteção do backup e teste de restauração. Objetivos de perda de dados tolerável (RPO) e tempo de recuperação (RTO) são acordados para o serviço; não são promessas improvisadas pelo técnico. Referência de continuidade: ISO/IEC 27031:2025 em [[22 - Governança, riscos e conformidade/Auditoria e conformidade/UFSCar - nor-iso-27000-panorama-da-familia]].

## Decisões propostas antes de restaurar

| Condição | Próximo passo |
|---|---|
| Exclusão acidental sem indício de ataque | Confirmar autorização, ponto de restauração e destino que preserve dados atuais |
| Suspeita de comprometimento | Coordenar com segurança antes de reconectar backup ou restaurar |
| Backup não testado ou origem incerta | Informar incerteza; não prometer recuperação |
| Dados de vários responsáveis | Obter escopo e autorização antes de acessar ou sobrescrever |
| Restauração causará perda de estado atual | Aprovar impacto e preservar o que for necessário conforme plano |

## Validar restauração

Testar recuperação em destino autorizado, preferindo ambiente isolado quando houver suspeita de ataque. Conferir conjunto de dados, integridade disponível, funcionamento, permissões e aceite do responsável. Registrar ponto restaurado, perda conhecida, duração real e limitações. Backup concluído sem erro não demonstra restaurabilidade; sincronização que replica exclusão/cifragem não equivale, sozinha, a backup independente.

## Custódia, reparo e descarte

1. Identificar equipamento e mídia, dono dos dados e destino previsto: reparo, remanejamento, devolução ou descarte.
2. Conferir retenção e necessidade de preservação de evidência antes de apagar.
3. Definir tratamento de dados e responsabilidade contratual antes de entregar a terceiro, incluindo impressoras com armazenamento.
4. Sanitização deve seguir método adequado ao tipo de mídia e à sensibilidade, com autorização e verificação.
5. Registrar cadeia de entrega e resultado; se não for possível comprovar tratamento, manter pendência e escalar.

Excluir arquivos, formatação rápida e restauração de fábrica não demonstram sanitização suficiente. SSDs, armazenamento lógico e nuvem exigem avaliação específica. Não fornecer comandos destrutivos genéricos nem prometer que apagar uma chave sempre resolve.

## Referência de sanitização

A NIST SP 800-88 Rev. 2, publicada em 2025, trata de programa de sanitização e métodos clear, purge e destroy. A escolha depende do cenário e da garantia necessária; ferramenta ou certificado de execução, isoladamente, não substitui a verificação aplicável. [Publicação](https://csrc.nist.gov/pubs/sp/800/88/r2/final), [FAQ oficial de 2026](https://csrc.nist.gov/files/pubs/sp/800/88/r2/final/docs/sp800-88r2-faq.pdf). Consulta em 2026-11-16.

## Pendências institucionais

{{PREENCHER: política de backup, RPO/RTO por serviço, ambiente de teste, método de sanitização aprovado, autoridade e retenção}}. O suporte não decide descarte de evidência ou dados retidos.

## Conexões

- [[23 - Continuidade e resiliência/Mapa - Continuidade e resiliência|Mapa da área]]
- [[15 - Blue Team e operações de segurança/Operações de SOC/UFSCar - gov-seguranca-malware-e-ransomware]]
- [[20 - Forense digital/Conceitos/UFSCar - gov-seguranca-dados-e-evidencias]]
- [[25 - Hardware, firmware e sistemas embarcados/Hardware e firmware/UFSCar - gov-seguranca-equipamentos-conectados]]
- [[19 - Resposta a incidentes/Resposta a incidentes/UFSCar - gov-escalonamento]]


## Navegação

- [[23 - Continuidade e resiliência/Mapa - Continuidade e resiliência|Mapa da área]]
- [[90 - Manutenção/Fontes UFSCar de segurança higienizadas]]
