---
tipo: curso
notion_id: 1c3b843c69aa81b592f4e30b0d2711dd
fonte_url: https://app.notion.com/p/1c3b843c69aa81b592f4e30b0d2711dd
titulo_original: Passive Reconnaissance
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
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Reconn/Untitled/Passive Reconnaissance 1c3b843c69aa81b592f4e30b0d2711dd.md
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
# Passive Reconnaissance

[[18 - Inteligência de ameaças e OSINT/Cursos/Reconn/00 - Curso - Reconn#Aulas e materiais|Reconn]]  ·  [[14 - Red Team e avaliação de segurança/Mapa - Red Team e avaliação de segurança|Red Team e avaliação de segurança]]

Tags: Reconnaissance

Focamos em **reconhecimento passivo**. Em particular, abordamos ferramentas de linha de comando como **whois**, **nslookup** e **dig**. Também discutimos dois serviços públicos disponíveis: **DNSDumpster** e **Shodan.io**. O grande poder dessas ferramentas está no fato de que você pode coletar informações sobre seus alvos sem se conectar diretamente a eles. Além disso, a quantidade de informações que você pode encontrar utilizando essas ferramentas pode ser enorme, especialmente quando você domina as opções de busca e se acostuma a interpretar os resultados.

### Propósito e Exemplos de Comandos:

- **Buscar o registro WHOIS**:
    
    Exemplo: `whois tryhackme.com`
    
- **Buscar registros DNS do tipo A** (endereço IP associado a um domínio):
    
    Exemplo: `nslookup -type=A tryhackme.com`
    
- **Buscar registros DNS MX** (servidores de e-mail) em um servidor DNS específico:
    
    Exemplo: `nslookup -type=MX tryhackme.com 1.1.1.1`
    
- **Buscar registros DNS TXT** (informações adicionais sobre o domínio):
    
    Exemplo: `nslookup -type=TXT tryhackme.com`
    
- **Buscar registros DNS A** usando o comando `dig`:
    
    Exemplo: `dig tryhackme.com A`
    
- **Buscar registros DNS MX** em um servidor DNS específico com `dig`:
    
    Exemplo: `dig @1.1.1.1 tryhackme.com MX`
    
- **Buscar registros DNS TXT** com `dig`:
    
    Exemplo: `dig tryhackme.com TXT`
