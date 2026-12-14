---
tipo: curso
notion_id: 1c3b843c69aa81ff988ef9b676f0e1eb
fonte_url: https://app.notion.com/p/1c3b843c69aa81ff988ef9b676f0e1eb
titulo_original: Security Logging and Monitoring Failures
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
- OWASP
- Tópicos
tags_originais: []
ultima_edicao_origem: '2025-03-27T17:39:22.930Z'
tags:
- area/seguranca-de-aplicacoes-e-produtos
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/analise-de-logs
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/OWASP/Tópicos/Security Logging and Monitoring Failures 1c3b843c69aa81ff988ef9b676f0e1eb.md
cobertura_conteudo: completa
responsavel: gds_area_08
estado_pendencia: sem_pendencias_identificadas
pendencias: []
notion_ids_associados:
- 1c3b843c69aa81e59428f842918a4d24
- 1c3b843c69aa8185a53ad17f80283fbc
fontes_associadas:
- https://app.notion.com/p/1c3b843c69aa81e59428f842918a4d24
- https://app.notion.com/p/1c3b843c69aa8185a53ad17f80283fbc
caminhos_notion_associados:
- GDS Defence / Conteúdo / Cursos / Cursos / Uma Semana de CyberSec / Dias / Básico de Pentest Web / OWASP Top 10
- GDS Defence / Cursos / 30 Dias de CyberSec / OWASP Top 10
areas_de_origem:
- 16 - Engenharia de detecção e threat hunting
cursos_associados:
- 30 Dias de CyberSec
- Uma Semana de CyberSec
papel_estudo: aula
curso: OWASP
modulo: Aulas e materiais
areas_relacionadas:
- area/engenharia-de-deteccao-e-threat-hunting
---
# Security Logging and Monitoring Failures

[[08 - Segurança de aplicações e produtos/Cursos/OWASP/00 - Curso - OWASP#Aulas e materiais|OWASP]]  ·  [[16 - Engenharia de detecção e threat hunting/Mapa - Engenharia de detecção e threat hunting|Engenharia de detecção e threat hunting]]

Também em [[01 - Fundamentos de segurança/Cursos/30 Dias de CyberSec/00 - Curso - 30 Dias de CyberSec|30 Dias de CyberSec]] · [[01 - Fundamentos de segurança/Cursos/Uma Semana de CyberSec/00 - Curso - Uma Semana de CyberSec|Uma Semana de CyberSec]]

Assunto: Security Logging & Monitoring Failures
Aula: 19
Status: Done
Tipo: Teórico

[[99 - Anexos/GDS Defence/attachments/e942fab8-f342-4b6c-8721-3964ceae5dfe/login-logs_1595366583422.txt|Task Files]]

# Importância do Registro de Logs em Aplicações Web

Quando as aplicações web são configuradas, todas as ações realizadas pelos usuários devem ser registradas em logs. O **registro de logs** é crucial porque, no caso de um incidente, as atividades dos atacantes podem ser rastreadas. Uma vez que as ações são rastreadas, é possível determinar os riscos e os impactos do ataque. Sem os logs, não haveria como saber quais ações foram realizadas por um atacante caso ele ganhe acesso a aplicações web. Os impactos mais significativos dessa falta de registro incluem:

1. **Danos regulatórios**: Se um atacante tiver acesso a informações pessoais identificáveis e não houver registro disso, os usuários finais são prejudicados, e os donos da aplicação podem ser sujeitos a multas ou ações mais severas, dependendo das regulamentações.
2. **Risco de ataques futuros**: Sem o registro de logs, a presença de um atacante pode passar despercebida, permitindo que ele lance novos ataques contra os donos da aplicação, roubando credenciais, atacando a infraestrutura, entre outros.

## Informações Importantes a Serem Armazenadas nos Logs

Os logs devem armazenar as seguintes informações:

- **Códigos de status HTTP**
- **Carimbos de data e hora** (timestamps)
- **Nomes de usuários**
- **Endpoints de API** ou localizações de páginas
- **Endereços IP**

Como esses logs podem conter informações sensíveis, é fundamental garantir que eles sejam armazenados de maneira segura e que cópias múltiplas sejam mantidas em diferentes locais.

## Monitoramento e Detecção de Atividades Suspeitas

Embora o registro de logs seja mais relevante após uma violação ou incidente, o ideal é ter um sistema de **monitoramento** em vigor para detectar atividades suspeitas antes que causem maiores danos. O objetivo da detecção dessas atividades é interromper o atacante completamente ou reduzir o impacto de suas ações, caso sua presença seja detectada tardiamente.

## Exemplos Comuns de Atividades Suspeitas

- **Múltiplas tentativas não autorizadas** de realizar uma ação específica (geralmente tentativas de autenticação ou acesso a recursos não autorizados, como páginas de administração).
- **Requisições de endereços IP ou locais anômalos**: embora isso possa indicar que outra pessoa está tentando acessar a conta de um usuário, também pode gerar falsos positivos.
- **Uso de ferramentas automatizadas**: algumas ferramentas automatizadas podem ser facilmente identificadas, por exemplo, pelo valor dos cabeçalhos **User-Agent** ou pela velocidade das requisições. Isso pode indicar que um atacante está utilizando ferramentas automatizadas.
- **Uso de payloads conhecidos**: em aplicações web, é comum que os atacantes utilizem payloads já conhecidos. Detectar o uso desses payloads pode indicar a presença de alguém realizando testes não autorizados ou maliciosos nas aplicações.

## Atribuição de Prioridade a Atividades Suspeitas

Somente detectar atividades suspeitas não é suficiente. Essas atividades precisam ser classificadas de acordo com o nível de impacto. Por exemplo, certas ações terão um impacto maior do que outras, e essas ações de maior impacto precisam ser respondidas mais rapidamente, acionando alarmes para chamar a atenção das partes relevantes.

## Prática com Análise de Arquivos de Logs

Agora que você compreende a importância dos logs, é hora de aplicar esse conhecimento na prática. Analise o arquivo de logs de amostra fornecido. Você pode baixá-lo clicando no botão "Download Task Files" no topo da tarefa.

---

Essa explicação destaca a importância de registrar as atividades em logs nas aplicações web, tanto para identificar ações maliciosas quanto para responder rapidamente a possíveis incidentes, além de garantir que os dados sejam armazenados com segurança e protegidos contra modificações maliciosas.

## Responda as perguntas abaixo

### Qual endereço IP o atacante está usando?

Abrindo o arquivo, nos deparamos com tentativas de login, também podemos ver tentativas não autorizadas de login de um mesmo ip:

![[99 - Anexos/GDS Defence/attachments/319664cc-58d6-4fcc-b462-97d584fda3a7/image.png]]

### Qual tipo de ataque está tentando ser realizado?

Tratando-se de nomes genéricos para tentativas de login, possivelmente estamos falando de uma tentativa de **brute force** no serviço de login
