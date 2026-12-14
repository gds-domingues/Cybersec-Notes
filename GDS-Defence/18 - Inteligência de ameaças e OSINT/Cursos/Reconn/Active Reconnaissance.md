---
tipo: curso
notion_id: 1c3b843c69aa8198980ed903dc89a0ed
fonte_url: https://app.notion.com/p/1c3b843c69aa8198980ed903dc89a0ed
titulo_original: Active Reconnaissance
caminho_original:
- GDS Defence
- Cursos
- Reconn
- Nova base de dados
tags_originais:
- Reconnaissance
ultima_edicao_origem: '2025-03-27T17:39:22.969Z'
tags:
- area/inteligencia-de-ameacas-e-osint
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/avaliacao-de-exposicao
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Reconn/Untitled/Active Reconnaissance 1c3b843c69aa8198980ed903dc89a0ed.md
cobertura_conteudo: completa
responsavel: gds_area_18
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
areas_de_origem:
- 14 - Red Team e avaliação de segurança
papel_estudo: aula
curso: Reconn
modulo: Aulas e materiais
areas_relacionadas:
- area/red-team-e-avaliacao-de-seguranca
---
# Active Reconnaissance

[[18 - Inteligência de ameaças e OSINT/Cursos/Reconn/00 - Curso - Reconn#Aulas e materiais|Reconn]]  ·  [[14 - Red Team e avaliação de segurança/Mapa - Red Team e avaliação de segurança|Red Team e avaliação de segurança]]

Tags: Reconnaissance

É fácil combinar algumas delas através de um **script shell** para construir um scanner simples de rede e sistema. Você pode usar **traceroute** para mapear o caminho até o alvo, **ping** para verificar se o sistema alvo responde a pacotes ICMP Echo, e **telnet** para checar quais portas estão abertas e acessíveis, tentando se conectar a elas. Scanners disponíveis fazem isso de forma muito mais avançada e sofisticada, como veremos nas próximas quatro salas com o **nmap**.

### Comandos e Exemplos:

- **ping**:
    - Exemplo no Linux ou macOS: `ping -c 10 MACHINE_IP`
    - Exemplo no MS Windows: `ping -n 10 MACHINE_IP`
- **traceroute**:
    - Exemplo no Linux ou macOS: `traceroute MACHINE_IP`
    - Exemplo no MS Windows: `tracert MACHINE_IP`
- **telnet**:
    - Exemplo: `telnet MACHINE_IP PORT_NUMBER`
- **netcat como cliente**:
    - Exemplo: `nc MACHINE_IP PORT_NUMBER`
- **netcat como servidor**:
    - Exemplo: `nc -lvnp PORT_NUMBER`

Apesar dessas ferramentas serem fundamentais, elas estão disponíveis na maioria dos sistemas. Em particular, um **navegador web** está instalado em praticamente todos os computadores e smartphones, podendo ser uma ferramenta essencial no seu arsenal para conduzir reconhecimento sem levantar suspeitas. Se você quiser se aprofundar no uso das **Ferramentas de Desenvolvedor** (Developer Tools), recomendamos participar do curso **Explorando Uma Aplicação**.

### Atalhos para Ferramentas de Desenvolvedor por Sistema Operacional:

- **Linux ou MS Windows**: Ctrl+Shift+I
- **macOS**: Option + Command + I
