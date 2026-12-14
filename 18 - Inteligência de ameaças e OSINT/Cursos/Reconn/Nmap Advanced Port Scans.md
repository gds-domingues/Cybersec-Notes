---
tipo: curso
notion_id: 1c3b843c69aa81718a17dee163e0d408
fonte_url: https://app.notion.com/p/1c3b843c69aa81718a17dee163e0d408
titulo_original: Nmap Advanced Port Scans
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
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Reconn/Untitled/Nmap Advanced Port Scans 1c3b843c69aa81718a17dee163e0d408.md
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
# Nmap Advanced Port Scans

[[18 - Inteligência de ameaças e OSINT/Cursos/Reconn/00 - Curso - Reconn#Aulas e materiais|Reconn]]  ·  [[14 - Red Team e avaliação de segurança/Mapa - Red Team e avaliação de segurança|Red Team e avaliação de segurança]]

Tags: Nmap

### Tipos de Varredura de Portas e Exemplos de Comando:

- **Varredura TCP Null**:
    
    Exemplo: `sudo nmap -sN MACHINE_IP`
    
- **Varredura TCP FIN**:
    
    Exemplo: `sudo nmap -sF MACHINE_IP`
    
- **Varredura TCP Xmas**:
    
    Exemplo: `sudo nmap -sX MACHINE_IP`
    
- **Varredura TCP Maimon**:
    
    Exemplo: `sudo nmap -sM MACHINE_IP`
    
- **Varredura TCP ACK**:
    
    Exemplo: `sudo nmap -sA MACHINE_IP`
    
- **Varredura TCP Window**:
    
    Exemplo: `sudo nmap -sW MACHINE_IP`
    
- **Varredura TCP Personalizada**:
    
    Exemplo: `sudo nmap --scanflags URGACKPSHRSTSYNFIN MACHINE_IP`
    
- **Spoofing de IP de Origem**:
    
    Exemplo: `sudo nmap -S SPOOFED_IP MACHINE_IP`
    
- **Spoofing de Endereço MAC**:
    
    Exemplo: `--spoof-mac SPOOFED_MAC`
    
- **Varredura com Decoy**:
    
    Exemplo: `nmap -D DECOY_IP,ME MACHINE_IP`
    
- **Varredura Idle (Zombie)**:
    
    Exemplo: `sudo nmap -sI ZOMBIE_IP MACHINE_IP`
    
- **Fragmentar dados IP em 8 bytes**:
    
    Exemplo: `-f`
    
- **Fragmentar dados IP em 16 bytes**:
    
    Exemplo: `-ff`
    

### Opções e seus Propósitos:

- **-source-port PORT_NUM**: Especifica o número da porta de origem
- **-data-length NUM**: Acrescenta dados aleatórios para atingir o comprimento especificado

Esses tipos de varredura se baseiam em configurar flags TCP de maneiras inesperadas para provocar respostas das portas. As varreduras **Null**, **FIN** e **Xmas** provocam respostas de portas fechadas, enquanto as varreduras **Maimon**, **ACK** e **Window** provocam respostas tanto de portas abertas quanto fechadas.

### Opções Adicionais e seus Propósitos:

- **-reason**: Explica como o Nmap chegou à sua conclusão
- **v**: Saída detalhada
- **vv**: Saída muito detalhada
- **d**: Depuração (debugging)
- **dd**: Mais detalhes para depuração
