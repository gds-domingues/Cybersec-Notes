---
tipo: referencia-importada
titulo_original: Segurança — matriz de aplicação e evidências
origem_vault: Base_Conhecimento_Suporte_Ufscar
origem_arquivo: 03-Recursos/Politicas-e-Normas/NOR - Seguranca - Matriz de aplicacao e evidencias.md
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
# Segurança — matriz de aplicação e evidências

> Cópia higienizada para a base de Segurança da Informação. Foram removidos metadados pessoais, referências locais não copiadas e identificadores operacionais; o vault UFSCar de origem permanece inalterado. Status de origem: rascunho. Não tratar proposta ou rascunho como política validada.

# Segurança — matriz de aplicação e evidências

## Como interpretar

**Correspondência temática proposta pelo autor**, sem equivalência oficial entre ISO, NIST, ATT&CK e ITIL. Um comportamento ATT&CK não é um controle; um controle pode apoiar vários resultados e vários comportamentos. A ausência de ID ATT&CK não indica ausência de risco. Coluna ISO usa temas, sem alegar mapeamento de cláusulas não examinadas.

| Prática no suporte | Tema ISO da pesquisa | NIST de apoio | ATT&CK relacionado, quando pertinente | Prática ITIL | Evidência proposta |
|---|---|---|---|---|---|
| Identidade e acesso | SGSI/controles | CSF Protect; 800-63-4; 800-53 AC-2/AC-6/IA-2 | T1078, T1098 | Service Request; Information Security | Autorização, resultado da verificação e escopo, sem segredos |
| Reporte de phishing | Incidentes | CSF Detect/Respond; 800-61r3 | T1566, T1204 | Service Desk; Incident | Interação relatada, horário e encaminhamento |
| Suspeita de ransomware | Incidentes e continuidade | CSF Respond/Recover; 800-61r3 | T1486 | Incident | Decisão de contenção e liberação |
| Atendimento remoto | Fornecedores e controles | 800-46r2; CSF Protect | T1219 em contexto de abuso | Supplier; Service Desk | Pessoa, chamado, janela e encerramento |
| Atualização e baseline | Controles e riscos | 800-40r4; 800-128; SI-2/CM-2 | Depende do comportamento; sem ID único | Change Enablement; Configuration | Versão, mudança, teste e recuperação |
| Logs e evidência | 27035/27037 | 800-86; 800-53 AU-6/IR-4 | Depende da evidência; sem inferência automática | Incident | Origem, acesso e histórico de manuseio |
| Backup e restauração | Continuidade e armazenamento | CSF Recover; 800-53 CP-9 | T1486 é um cenário, não toda a finalidade | Continual Improvement; Incident | Teste real e resultado verificável |
| Sanitização e devolução | Armazenamento/fornecedores | 800-88r2 | Não há correspondência necessária | IT Asset; Supplier | Autorização, método e verificação |
| Melhoria após ocorrência | Medição, risco e governança | CSF Govern/Identify | Mapeamento pode orientar hipóteses | Problem; Continual Improvement | Ação, responsável e prazo |

IDs NIST 800-53 devem ser confirmados no [CPRT oficial](https://csrc.nist.gov/projects/cprt/catalog); referências consultadas em 2026-11-16. A tabela não seleciona baseline, parâmetros institucionais ou conjunto completo de controles.

## Exemplo fictício de uso

Usuário relata que informou senha em página recebida por e-mail. A equipe registra relato e horário, encaminha identidade/segurança e usa o fluxo autorizado de recuperação. T1566 pode ser sugerida conforme evidência; T1078 exige contexto de uso de conta e não é confirmada só porque a senha foi informada. A conclusão sobre incidente e resposta não depende de preencher IDs. Evidência fica no sistema restrito; a base recebe apenas aprendizado anonimizado.

## Da recomendação à demonstração

Não marcar um controle como implementado porque existe uma nota. Conferir autorização, execução, resultado e avaliação no ambiente. Não marcar uma proteção como eficaz porque uma única tentativa não gerou alerta. Lacunas devem gerar ação rastreável com responsável.

## Fontes e conexões

- [[22 - Governança, riscos e conformidade/Auditoria e conformidade/UFSCar - nor-iso-27000-panorama-da-familia]] — catálogo e limites.
- [[22 - Governança, riscos e conformidade/Auditoria e conformidade/UFSCar - nor-nist-referencias-para-o-suporte]] — versões e publicações.
- [[18 - Inteligência de ameaças e OSINT/Inteligência de ameaças/UFSCar - nor-mitre-attack-uso-defensivo-no-suporte]] — IDs, versão e interpretação.
- [[22 - Governança, riscos e conformidade/Auditoria e conformidade/UFSCar - nor-itil-seguranca-e-gestao-de-servicos]] — práticas e fontes oficiais.
- [[22 - Governança, riscos e conformidade/Mapa - Governança, riscos e conformidade|Mapa da área]] — aplicação operacional.


## Navegação

- [[22 - Governança, riscos e conformidade/Mapa - Governança, riscos e conformidade|Mapa da área]]
- [[90 - Manutenção/Fontes UFSCar de segurança higienizadas]]
