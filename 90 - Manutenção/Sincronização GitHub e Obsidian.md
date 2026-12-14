---
tipo: auditoria
tags:
- area/manutencao
- tipo/auditoria
- github/sincronizacao
responsavel: gds_area_90
cobertura_conteudo: completa
estado_pendencia: sem_pendencias_identificadas
pendencias: []
---
# Sincronização GitHub e Obsidian

[[00 - Início e mapas/Projetos|Mapa dos projetos]] · [[00 - Início e mapas/Projetos do GitHub.base|Base dos repositórios]] · [[HOME]]

## Como funciona

O GitHub é a origem e o Obsidian é o destino. A tarefa local do Codex consulta os repositórios públicos de gds-domingues às 9h no horário de Brasília. O computador precisa estar disponível, com o Codex em funcionamento e o conector GitHub autorizado. Nenhum conteúdo do vault volta para o GitHub ou para o portal.

- A comparação usa o identificador estável do repositório, o commit do ramo padrão e o identificador de cada arquivo. Uma mudança só de documentação não exige duplicar o código.
- A sincronização usa trechos Markdown identificados e preserva o corpo das notas, fontes do Notion e pendências técnicas. Edições locais em blocos gerenciados, origens indisponíveis, renomeações ambíguas e arquivos removidos exigem conferência.
- A cópia de segurança e o manifesto de cada lote ficam em `%LOCALAPPDATA%\GDS-Defence\Sincronizacao`. Nenhum projeto importado é executado.
- O escopo de código automático é o dos arquivos públicos e revisados no catálogo. Novos caminhos passam por classificação antes da inclusão. Coleções usam referências. Forks permanecem atribuídos aos projetos de origem.
- Amostras, dados de credenciais, fluxos ofensivos, comandos de exploração, binários, capturas de rede e segredos não fazem parte dos blocos importados. A revisão é de correspondência documental e não testa o comportamento de programas.

## Primeira carga de 13/12/2026

- **59 fontes distintas** no conjunto principal. Foram inseridos 55 arquivos integrais e um com dados pessoais removidos. Três blocos equivalentes foram mantidos no lugar. A comparação dos arquivos integrais normaliza finais de linha para Markdown.
- **CS50P** · 52 arquivos em 42 exercícios. Dois arquivos idênticos aos de EncryptDecryptText são incorporados pela referência do bloco na nota de criptografia.
- **Coleções** · 65 entradas em Cybersec-Notes e 71 em Cybersec-Tools correspondem a identificadores já existentes em repositórios individuais. Essa verificação também inclui referências que permaneceram fora da cópia.
- **Material anterior** · O código histórico repetido do projeto final e o trecho repetido de Vanity Plates foram substituídos por incorporações. Implementações diferentes, anexos e recortes explicativos permanecem no acervo.
- **Outros casos** · Um bloco anterior do projeto de redes coincide por hash e as funções estáticas de forense já estão na nota. Ambos ficam fora da contagem de 59.

## As 12 associações revistas

| Projeto | Resultado | Evidência |
|---|---|---|
| [[04 - Programação e automação/Python/Exercises Harvard CS50P\|CS50P-Solutions]] | Índice mapeado | 52 arquivos em 42 exercícios. O projeto final e seus testes têm os mesmos identificadores Git dos dois arquivos de EncryptDecryptText. As duas notas compartilham o código. |
| [[07 - Criptografia e confiança digital/Criptografia aplicada/Cryptography - Encrypt Decrypt Text Project\|EncryptDecryptText]] | Versões distintas | O programa e os testes do GitHub coincidem com o projeto final do CS50P. Os dois anexos do Notion e a implementação anterior são versões diferentes. O teste importa o módulo project, nome usado no curso. |
| [[16 - Engenharia de detecção e threat hunting/Projetos/File Integrity Monitor\|File_Integrity_Verifier]] | Versões distintas | O monitor local acompanha alterações em diretório. A implementação do GitHub gera e compara referências de integridade. As duas abordagens foram preservadas nesta ficha. |
| [[16 - Engenharia de detecção e threat hunting/Detecção e hunting/SSH Honeypot\|GDS-Honeypot]] | Correspondência parcial | A documentação descreve o mesmo tema. Os seis blocos didáticos não reproduzem o arquivo integral pelo hash. A parte que registra credenciais ficou fora da sincronização. |
| [[16 - Engenharia de detecção e threat hunting/Telemetria e logs/Log Analysis\|Log-Analyzer]] | Versões distintas | A versão do GitHub contém as três funções da análise. Os oito fragmentos anteriores servem de material didático. O roteiro parcial do Notion mantém a pendência de revisão técnica. |
| [[21 - Análise de malware e engenharia reversa/Análise de malware/Malware Analysis Tool\|Malware-Analysis]] | Correspondência parcial | As duas funções de metadados e cálculo de resumos coincidem na comparação estrutural. Elas já estão na nota. Nenhuma amostra ou rotina de execução foi importada. |
| [[27 - Segurança de IA e aprendizado de máquina/Aprendizado de máquina/Machine Learning to detect Malicious URLs\|ML-URL]] | Versões distintas | O primeiro bloco anterior omite importações e uma atribuição presentes no GitHub. A versão importada usa um caminho relativo e exemplos fictícios. |
| [[02 - Redes e telecomunicações/Projetos/Network Scanner\|Network-Scanner]] | Mesmo código | Um bloco preexistente coincide com o identificador de conteúdo do arquivo no GitHub após normalizar as quebras de linha. Não foi preciso inserir uma segunda cópia. |
| [[14 - Red Team e avaliação de segurança/Projetos/Password Cracker\|Password-Cracker]] | Correspondência parcial | O título e a finalidade coincidem. Nenhum dos nove blocos tem o mesmo identificador do arquivo completo. O conteúdo de ataque a credenciais ficou fora da importação. |
| [[27 - Segurança de IA e aprendizado de máquina/Aprendizado de máquina/Machine Learning based Password Strength Classification\|Password-Strength]] | Implementação equivalente | O primeiro bloco já contém as mesmas linhas de implementação. Apenas a ordem das seis importações, comentários e formatação diferem. A cópia local foi mantida. |
| [[04 - Programação e automação/Python/Python Password Generator\|Password_Generator]] | Implementação equivalente | A árvore sintática do bloco existente coincide com a versão do repositório sem considerar comentários e documentação. O bloco foi reaproveitado. |
| [[24 - Fatores humanos, fraude e abuso/Fraude e abuso/Phishing Domain Detection\|Phishing_Domain_Detector]] | Mesmo código | O código completo já aparece na nota e coincide com o arquivo do repositório. O marcador de exemplo no restante da documentação não é a origem do projeto. |

## Demais repositórios

| Projeto | Cobertura |
|---|---|
| [[04 - Programação e automação/Projetos/Estudos, Anotações e Ferramentas de Cibersegurança\|cyber-notes]] | A árvore consultada contém anotações e material de estudo. Nenhum arquivo de código independente identificado. |
| [[00 - Início e mapas/Projetos/Notas da Faculdade de Segurança da Informação\|Cybersec-Notes]] | As 65 entradas de código da coleção coincidem por identificador Git com arquivos de repositórios individuais. Os links da tabela levam às notas principais. |
| [[00 - Início e mapas/Projetos/Ferramentas de Cibersegurança\|Cybersec-Tools]] | As 71 entradas de código da coleção coincidem por identificador Git com arquivos de repositórios individuais. Os links da tabela levam às notas principais. |
| [[00 - Início e mapas/Projetos/Cybersecurity Career Path\|cybersecurity-career-path]] | Referência de terceiros com autoria de origem preservada. |
| [[04 - Programação e automação/Projetos/ESAA Security\|ESAA-Security]] | Referência de terceiros com autoria de origem preservada. |
| [[25 - Hardware, firmware e sistemas embarcados/Hardware e firmware/ESP32 Telegram Bot\|ESP32-Telegram-BOT]] | A revisão contém apenas um README sem bloco de código cercado. Não há um arquivo de implementação para importar. |
| [[01 - Fundamentos de segurança/Projetos/h4cker\|h4cker]] | Referência de terceiros com autoria de origem preservada. |
| [[27 - Segurança de IA e aprendizado de máquina/Aprendizado de máquina/Detecção de Vulnerabilidades em Código com Machine Learning\|MachineLearning-CodeAnalysis]] | Importado o utilitário de organização de exemplos. As amostras vulneráveis e a automação de descoberta de vulnerabilidades ficaram fora da cópia. |
| [[14 - Red Team e avaliação de segurança/Projetos/Multi-Agent Pentesting Tool\|PentestIA]] | A sincronização mantém apenas a ficha de escopo e governança. A automação de ações ofensivas ficou fora da cópia. |
| [[27 - Segurança de IA e aprendizado de máquina/Projetos/Compartilhamento de Prompts\|prompts]] | Referência de terceiros com autoria de origem preservada. |
| [[08 - Segurança de aplicações e produtos/Projetos/Roadmap de AppSec Brasil\|roadmap-appsecbr]] | Referência de terceiros com autoria de origem preservada. |
| [[25 - Hardware, firmware e sistemas embarcados/Projetos/TentacleOS\|TentacleOS]] | Referência de terceiros com autoria de origem preservada. |
| [[13 - Inteligência de vulnerabilidades/Boletins e identificadores/Análise da Backdoor XZ (CVE-2024-3094)\|xzbot]] | Referência de terceiros com autoria de origem preservada. |

## Atualizações posteriores

<!-- gds-historico -->

A primeira carga é a referência inicial. Os próximos lotes com mudanças ou conflitos serão registrados nesta seção.
