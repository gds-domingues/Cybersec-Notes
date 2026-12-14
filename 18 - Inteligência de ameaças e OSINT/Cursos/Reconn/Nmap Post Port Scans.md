---
tipo: curso
notion_id: 1c3b843c69aa8187872ff1deb8753ebd
fonte_url: https://app.notion.com/p/1c3b843c69aa8187872ff1deb8753ebd
titulo_original: Nmap Post Port Scans
caminho_original:
- GDS Defence
- Cursos
- Reconn
- Nova base de dados
tags_originais:
- Nmap
ultima_edicao_origem: '2025-03-27T17:39:22.968Z'
tags:
- area/inteligencia-de-ameacas-e-osint
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/avaliacao-de-exposicao
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Reconn/Untitled/Nmap Post Port Scans 1c3b843c69aa8187872ff1deb8753ebd.md
cobertura_conteudo: completa
responsavel: gds_area_18
estado_pendencia: sem_pendencias_identificadas
pendencias: []
areas_de_origem:
- 14 - Red Team e avaliação de segurança
papel_estudo: aula
curso: Reconn
modulo: Aulas e materiais
areas_relacionadas:
- area/red-team-e-avaliacao-de-seguranca
---
# Nmap Post Port Scans

[[18 - Inteligência de ameaças e OSINT/Cursos/Reconn/00 - Curso - Reconn#Aulas e materiais|Reconn]]  ·  [[14 - Red Team e avaliação de segurança/Mapa - Red Team e avaliação de segurança|Red Team e avaliação de segurança]]

Tags: Nmap

Aprendemos como detectar os serviços em execução e suas versões, juntamente com o sistema operacional do host. Aprendemos a habilitar o **traceroute** e cobrimos a seleção de um ou mais **scripts** para auxiliar nos testes de penetração. Por fim, discutimos os diferentes formatos para salvar os resultados das varreduras para referência futura. A tabela abaixo resume as opções mais importantes que abordamos nesta sala.

### Opções e seus Significados:

- **sV**: Determina informações sobre o serviço/versão nas portas abertas
- **sV --version-light**: Testa as sondagens mais prováveis (2)
- **sV --version-all**: Testa todas as sondagens disponíveis (9)
- **O**: Detecta o sistema operacional (OS)
- **-traceroute**: Executa o traceroute para o alvo
- **-script=SCRIPTS**: Executa scripts do Nmap
- **sC ou --script=default**: Executa os scripts padrões
- **A**: Equivalente a `sV -O -sC --traceroute`
- **oN**: Salva a saída em formato normal
- **oG**: Salva a saída em formato "grepable" (para fácil filtragem com grep)
- **oX**: Salva a saída em formato XML
- **oA**: Salva a saída nos formatos normal, XML e grepable simultaneamente
