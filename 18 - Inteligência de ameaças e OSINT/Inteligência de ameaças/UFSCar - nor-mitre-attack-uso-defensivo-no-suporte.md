---
tipo: referencia-importada
titulo_original: MITRE ATT&CK — uso defensivo no suporte
origem_vault: Base_Conhecimento_Suporte_Ufscar
origem_arquivo: 03-Recursos/Politicas-e-Normas/NOR - MITRE ATTACK - Uso defensivo no suporte.md
status_origem: rascunho
revisao_sensibilidade: higienizada
data_importacao: '2026-12-10'
tags:
- area/inteligencia-de-ameacas-e-osint
- tipo/referencia-importada
- origem/ufscar
- higienizacao/revisada
- tema/inteligencia-de-ameacas
cobertura_conteudo: a_revisar
responsavel: gds_area_18
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Confirmar proveniência, versão da referência e caráter de proposta; validar tecnicamente antes de adotar em procedimento local.
---
# MITRE ATT&CK — uso defensivo no suporte

> Cópia higienizada para a base de Segurança da Informação. Foram removidos metadados pessoais, referências locais não copiadas e identificadores operacionais; o vault UFSCar de origem permanece inalterado. Status de origem: rascunho. Não tratar proposta ou rascunho como política validada.

# MITRE ATT&CK — uso defensivo no suporte

## Finalidade e versão

ATT&CK é uma base de conhecimento sobre comportamentos adversários observados. Tática expressa objetivo; técnica descreve uma forma de alcançá-lo; subtécnica detalha um comportamento. É complementar à gestão de controles, sem constituir política, classificação de severidade ou prova de invasão. [FAQ oficial](https://attack.mitre.org/resources/faq/).

Consulta em **2026-11-16**, versão do site **20.1**, indicada como atual desde 2026-10-13 no [histórico oficial](https://attack.mitre.org/resources/versions/). A versão de cada objeto é distinta da versão do catálogo. Confirmar IDs e nomes após novas releases; usar permalink da versão em análises que precisem de reprodutibilidade.

## Cobertura

A MITRE mantém domínios Enterprise, Mobile e ICS. Esta nota seleciona Enterprise para computadores e serviços corporativos; não presume que telefonia, projetores e dispositivos prediais tenham a mesma cobertura. [Recursos oficiais](https://attack.mitre.org/resources/).

A página atual de [táticas Enterprise](https://attack.mitre.org/tactics/) lista 15 objetivos, incluindo Reconnaissance, Resource Development, Initial Access, Execution, Persistence, Privilege Escalation, Stealth, Defense Impairment, Credential Access, Discovery, Lateral Movement, Collection, Command and Control, Exfiltration e Impact. Materiais antigos com 14 táticas e o rótulo Defense Evasion devem ser lidos com sua versão. Não presumir passagem sequencial por todas as táticas.

## Seleção prática, sem diagnóstico automático

| Técnica | Indício a descrever, sem concluir ataque só pelo sinal | Ação proposta ao suporte |
|---|---|---|
| [T1566 — Phishing](https://attack.mitre.org/techniques/T1566/) | Mensagem induzindo ação ou credencial | Registrar interação e seguir [[24 - Fatores humanos, fraude e abuso/Conscientização/UFSCar - gov-seguranca-phishing-e-engenharia-social]] |
| [T1204 — User Execution](https://attack.mitre.org/techniques/T1204/) | Usuário abriu arquivo ou executou instrução recebida | Preservar relato e contexto, sem repetir execução |
| [T1078 — Valid Accounts](https://attack.mitre.org/techniques/T1078/) | Uso de conta fora do contexto esperado | Encaminhar identidade e horário; autenticação válida pode ser abusada |
| [T1110 — Brute Force](https://attack.mitre.org/techniques/T1110/) | Tentativas de autenticação repetidas | Correlacionar contexto; senha antiga em aplicativo também pode causar falhas |
| [T1098 — Account Manipulation](https://attack.mitre.org/techniques/T1098/) | Mudança de vínculo, papel ou credencial não reconhecida | Escalar ao responsável por identidade |
| [T1219 — Remote Access Tools](https://attack.mitre.org/techniques/T1219/) | Ferramenta remota fora do atendimento conhecido | Confirmar autorização antes de inferir abuso |
| [T1486 — Data Encrypted for Impact](https://attack.mitre.org/techniques/T1486/) | Cifragem em massa ou perda de acesso com extorsão | Acionar [[15 - Blue Team e operações de segurança/Operações de SOC/UFSCar - gov-seguranca-malware-e-ransomware]] |

Estas relações são hipóteses de enquadramento defensivo, não detecções validadas nem identificação de grupo criminoso. Software remoto legítimo, login fora do campus ou erro de acesso isolado não comprovam essas técnicas.

## Como registrar um mapeamento

1. Descrever comportamento observado, fonte e horário/fuso; separar do relato e da hipótese.
2. Verificar escopo e definição do objeto na versão usada.
3. Sugerir ID somente quando houver correspondência explicável; sem evidência suficiente, manter “não mapeado”.
4. Registrar justificativa, confiança e o que falta confirmar em área restrita do chamado.
5. Submeter a validação à equipe competente; não exigir mapeamento para iniciar resposta.

Modelo de anotação: `comportamento | fonte restrita | horário/fuso | ID sugerido | justificativa | confiança/limites | versão | validador`. Não preencher com dados inventados ou copiar telemetria sensível ao vault.

## Limites

Contar técnicas não mede risco, maturidade ou eficácia. Uma mitigação indicada pela MITRE não garante bloqueio; depende de configuração e validação no ambiente. Não executar ferramentas ofensivas, reproduzir malware ou simular ataques em produção com base nesta nota.

## Conexões

- [[18 - Inteligência de ameaças e OSINT/Mapa - Inteligência de ameaças e OSINT|Mapa da área]]
- [[19 - Resposta a incidentes/Resposta a incidentes/UFSCar - gov-seguranca-triagem-de-incidentes]]
- [[22 - Governança, riscos e conformidade/Auditoria e conformidade/UFSCar - nor-seguranca-matriz-de-aplicacao-e-evidencias]]


## Navegação

- [[18 - Inteligência de ameaças e OSINT/Mapa - Inteligência de ameaças e OSINT|Mapa da área]]
- [[90 - Manutenção/Fontes UFSCar de segurança higienizadas]]
