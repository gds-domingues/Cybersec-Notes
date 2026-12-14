---
tipo: referencia-importada
titulo_original: NIST — referências para o suporte
origem_vault: Base_Conhecimento_Suporte_Ufscar
origem_arquivo: 03-Recursos/Politicas-e-Normas/NOR - NIST - Referencias para o suporte.md
status_origem: rascunho
revisao_sensibilidade: higienizada
data_importacao: '2026-12-10'
tags:
- area/governanca-riscos-e-conformidade
- tipo/referencia-importada
- origem/ufscar
- higienizacao/revisada
- tema/auditoria-e-conformidade
cobertura_conteudo: a_revisar
responsavel: gds_area_22
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Confirmar proveniência, versão da referência e caráter de proposta; validar tecnicamente antes de adotar em procedimento local.
---
# NIST — referências para o suporte

> Cópia higienizada para a base de Segurança da Informação. Foram removidos metadados pessoais, referências locais não copiadas e identificadores operacionais; o vault UFSCar de origem permanece inalterado. Status de origem: rascunho. Não tratar proposta ou rascunho como política validada.

# NIST — referências para o suporte

## O que cada publicação resolve

NIST é uma instituição com numerosas publicações; não existe uma única norma chamada “NIST”. A seleção abaixo atende ao suporte e não pretende cobrir toda a produção do instituto. Foram consultadas fontes oficiais em 2026-11-16. Requisitos federais norte-americanos não passam a ser obrigação da instituição por serem citados nesta base.

| Publicação e versão consultada | Uso nesta base | Fonte oficial |
|---|---|---|
| CSF 2.0 / CSWP 29, 2024 | Organizar resultados de segurança e lacunas | [CSF](https://csrc.nist.gov/pubs/cswp/29/the-nist-cybersecurity-framework-csf-20/final) |
| SP 800-53 Rev. 5, release 5.2.0, 2025 | Catálogo de controles; distinguir revisão e release | [Atualização](https://csrc.nist.gov/News/2025/nist-releases-revision-to-sp-800-53-controls) |
| SP 800-61 Rev. 3, 2025 | Resposta integrada à gestão de riscos; substitui Rev. 2 | [800-61](https://csrc.nist.gov/pubs/sp/800/61/r3/final) |
| SP 800-63-4 e SP 800-63B-4, 2025 | Identidade, autenticação e recuperação | [800-63](https://csrc.nist.gov/pubs/sp/800/63/4/final), [63B](https://pages.nist.gov/800-63-4/sp800-63b.html) |
| SP 800-40 Rev. 4, 2022 | Planejamento de atualização corporativa | [800-40](https://csrc.nist.gov/pubs/sp/800/40/r4/final) |
| SP 800-128, atualização 2019 | Gestão de configuração com foco em segurança | [800-128](https://csrc.nist.gov/pubs/sp/800/128/upd1/final) |
| SP 800-46 Rev. 2, 2016 | Acesso remoto e dispositivos de trabalho | [800-46](https://csrc.nist.gov/pubs/sp/800/46/r2/final) |
| SP 800-88 Rev. 2, 2025 | Programa de sanitização de mídias; substitui Rev. 1 | [800-88](https://csrc.nist.gov/pubs/sp/800/88/r2/final) |
| SP 800-86, 2006 | Contexto forense; não é runbook completo nem orientação jurídica | [800-86](https://csrc.nist.gov/pubs/sp/800/86/final) |

A página da 800-46 também aponta uma Rev. 3 em rascunho; conferir seu estado antes de adoção. Data recente de consulta não transforma publicação antiga em nova edição.

## CSF 2.0 aplicado ao suporte

As seis funções são **Govern, Identify, Protect, Detect, Respond e Recover**. O CSF descreve resultados, sem prescrever uma implementação única. Perfis atual e alvo ajudam a comparar situação e objetivo; Tiers caracterizam o rigor da gestão e governança de riscos, sem servirem como certificação ou nota automática da equipe. [Guia oficial de visão geral](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.1299.pdf), [CSF 2.0](https://csrc.nist.gov/pubs/cswp/29/the-nist-cybersecurity-framework-csf-20/final).

| Função | Exemplo de contribuição proposto para o suporte |
|---|---|
| Govern | Confirmar quem autoriza e quem recebe o escalonamento |
| Identify | Identificar serviço, equipamento e dependências |
| Protect | Aplicar configuração aprovada e mínimo privilégio |
| Detect | Registrar alertas e desvios observados |
| Respond | Escalar e executar contenção quando atribuída |
| Recover | Validar restauração e registrar pendências |

As funções se relacionam continuamente; a tabela não é uma sequência rígida de atendimento. A 800-61 Rev. 3 conecta a resposta ao conjunto do CSF; não apresentar o ciclo da Rev. 2 como se fosse o modelo atual. [800-61 Rev. 3](https://csrc.nist.gov/pubs/sp/800/61/r3/final).

## Cuidados ao citar controles

Uma referência como AC-2, AC-6, IA-2, AU-6, CM-2, SI-2, IR-4 ou CP-9 pertence ao catálogo 800-53, não ao CSF. Usar o [CPRT oficial](https://csrc.nist.gov/projects/cprt/catalog) para confirmar controle, atualização e avaliação. Selecionar controles e parâmetros exige contexto; não impor uma baseline federal estrangeira ao suporte sem decisão institucional.

## Conexões e revisão

- [[22 - Governança, riscos e conformidade/Mapa - Governança, riscos e conformidade|Mapa da área]]
- [[22 - Governança, riscos e conformidade/Auditoria e conformidade/UFSCar - nor-seguranca-matriz-de-aplicacao-e-evidencias]]
- [[06 - Identidade e acesso/Autenticação/UFSCar - gov-seguranca-identidades-e-acessos]]
- [[12 - Gestão de vulnerabilidades e exposição/Correção e prioridade/UFSCar - gov-seguranca-configuracao-e-vulnerabilidades]]
- [[23 - Continuidade e resiliência/Continuidade e resiliência/UFSCar - gov-seguranca-backup-e-ciclo-de-vida]]

Validar edição, aplicabilidade e processo local antes de marcar como revisado. Este material é síntese e proposta de uso, sem alegação de conformidade.


## Navegação

- [[22 - Governança, riscos e conformidade/Mapa - Governança, riscos e conformidade|Mapa da área]]
- [[90 - Manutenção/Fontes UFSCar de segurança higienizadas]]
