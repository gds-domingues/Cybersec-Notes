---
tipo: curso
notion_id: 1c3b843c69aa81be84a3ed6dc9c29489
fonte_url: https://app.notion.com/p/1c3b843c69aa81be84a3ed6dc9c29489
titulo_original: Nmap Basic Port Scans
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
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Reconn/Untitled/Nmap Basic Port Scans 1c3b843c69aa81be84a3ed6dc9c29489.md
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
# Nmap Basic Port Scans

[[18 - Inteligência de ameaças e OSINT/Cursos/Reconn/00 - Curso - Reconn#Aulas e materiais|Reconn]]  ·  [[14 - Red Team e avaliação de segurança/Mapa - Red Team e avaliação de segurança|Red Team e avaliação de segurança]]

Tags: Nmap

### Tipos de Varredura de Portas e Exemplos de Comando:

- **Varredura TCP Connect**:
    
    Exemplo: `nmap -sT MACHINE_IP`
    
- **Varredura TCP SYN**:
    
    Exemplo: `sudo nmap -sS MACHINE_IP`
    
- **Varredura UDP**:
    
    Exemplo: `sudo nmap -sU MACHINE_IP`
    

Esses tipos de varredura são um bom ponto de partida para descobrir serviços TCP e UDP em execução em um host-alvo.

### Opções e seus Propósitos:

- **p-**: Varre todas as portas
- **p1-1023**: Varre as portas de 1 a 1023
- **F**: Varre as 100 portas mais comuns
- **r**: Varre as portas em ordem consecutiva
- **T<0-5>**: Define a velocidade da varredura (T0 sendo a mais lenta e T5 a mais rápida)
- **-max-rate 50**: Limita a taxa a 50 pacotes por segundo
- **-min-rate 15**: Garante uma taxa mínima de 15 pacotes por segundo
- **-min-parallelism 100**: Garante pelo menos 100 sondagens em paralelo
