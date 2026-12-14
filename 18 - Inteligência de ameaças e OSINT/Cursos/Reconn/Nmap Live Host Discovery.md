---
tipo: curso
notion_id: 1c3b843c69aa8155a248e402b14a98a8
fonte_url: https://app.notion.com/p/1c3b843c69aa8155a248e402b14a98a8
titulo_original: Nmap Live Host Discovery
caminho_original:
- GDS Defence
- Cursos
- Reconn
- Nova base de dados
tags_originais:
- Nmap
ultima_edicao_origem: '2025-03-27T17:39:22.969Z'
tags:
- area/inteligencia-de-ameacas-e-osint
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/avaliacao-de-exposicao
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Reconn/Untitled/Nmap Live Host Discovery 1c3b843c69aa8155a248e402b14a98a8.md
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
# Nmap Live Host Discovery

[[18 - Inteligência de ameaças e OSINT/Cursos/Reconn/00 - Curso - Reconn#Aulas e materiais|Reconn]]  ·  [[14 - Red Team e avaliação de segurança/Mapa - Red Team e avaliação de segurança|Red Team e avaliação de segurança]]

Tags: Nmap

Você aprendeu como os protocolos **ARP**, **ICMP**, **TCP** e **UDP** podem detectar hosts ativos ao completar esta sala. Qualquer resposta de um host é uma indicação de que ele está online. Abaixo está um resumo rápido das opções de linha de comando do **Nmap** que cobrimos.

### Tipos de Varredura e Exemplos de Comando:

- **Varredura ARP**:
    
    Exemplo: `sudo nmap -PR -sn MACHINE_IP/24`
    
- **Varredura ICMP Echo**:
    
    Exemplo: `sudo nmap -PE -sn MACHINE_IP/24`
    
- **Varredura ICMP Timestamp**:
    
    Exemplo: `sudo nmap -PP -sn MACHINE_IP/24`
    
- **Varredura ICMP Address Mask**:
    
    Exemplo: `sudo nmap -PM -sn MACHINE_IP/24`
    
- **Varredura TCP SYN Ping** (para as portas 22, 80, 443):
    
    Exemplo: `sudo nmap -PS22,80,443 -sn MACHINE_IP/30`
    
- **Varredura TCP ACK Ping** (para as portas 22, 80, 443):
    
    Exemplo: `sudo nmap -PA22,80,443 -sn MACHINE_IP/30`
    
- **Varredura UDP Ping** (para as portas 53, 161, 162):
    
    Exemplo: `sudo nmap -PU53,161,162 -sn MACHINE_IP/30`
    

Lembre-se de adicionar **-sn** se você estiver interessado apenas na descoberta de hosts sem fazer uma varredura de portas. Se você não usar o **-sn**, o Nmap realizará automaticamente uma varredura de portas nos hosts ativos.

### Opções e seus Propósitos:

- **n**: Não faz a consulta DNS
- **R**: Faz uma consulta DNS reversa para todos os hosts
- **sn**: Apenas descoberta de hosts (sem escaneamento de portas)
