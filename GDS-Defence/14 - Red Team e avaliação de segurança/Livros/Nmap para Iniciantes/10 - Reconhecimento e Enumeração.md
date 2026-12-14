---
tipo: referência
notion_id: 1c3b843c69aa8132810bee5660c436fb
fonte_url: https://app.notion.com/p/1c3b843c69aa8132810bee5660c436fb
titulo_original: Reconhecimento e Enumeração
caminho_original:
- GDS Defence
- Conteúdo
- 'Biblioteca '
- Biblioteca
- Nmap para Iniciantes
- Capítulos
tags_originais: []
ultima_edicao_origem: '2025-03-27T17:39:22.958Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/referencia
- origem/gds-defence
- estudo/capitulo
- tema/redes
- tecnologia/nmap
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Biblioteca/Biblioteca/Nmap para Iniciantes/Capítulos/Reconhecimento e Enumeração 1c3b843c69aa8132810bee5660c436fb.md
cobertura_conteudo: completa
responsavel: gds_area_14
estado_pendencia: sem_pendencias_identificadas
pendencias: []
areas_de_origem:
- 25 - Hardware, firmware e sistemas embarcados
papel_estudo: capitulo
obra: Nmap para Iniciantes
capitulo: 10
areas_relacionadas:
- area/hardware-firmware-e-sistemas-embarcados
ordem_leitura: 20
---
# 10 - Reconhecimento e Enumeração

[[14 - Red Team e avaliação de segurança/Livros/Nmap para Iniciantes/00 - Índice - Nmap para Iniciantes|Nmap para Iniciantes]]  ·  [[14 - Red Team e avaliação de segurança/Livros/Nmap para Iniciantes/09 - Formatos de Saída|← Anterior]]  ·  [[14 - Red Team e avaliação de segurança/Livros/Nmap para Iniciantes/11 - Auditoria de Segurança|Próximo →]]

Capítulo: 10
Parte: 4
Tópico: Casos de Uso

A primeira etapa de qualquer auditoria ou teste de penetração é a coleta de informações. O Nmap oferece ferramentas poderosas para reconhecer alvos e enumerar serviços.

---

### **10.1 Identificando Hosts Ativos**

A identificação de hosts ativos em uma rede é essencial para focar os esforços. Use os seguintes comandos:

1. **Ping Sweep**:
    
    ```bash
    nmap -sn 192.168.1.0/24
    ```
    
    - Apenas verifica quais dispositivos estão respondendo ao ping.
2. **Detecção detalhada de hosts**:
    
    ```bash
    nmap -sP 192.168.1.0/24
    ```
    
    - Exibe detalhes adicionais sobre os hosts.

---

### **10.2 Descobrindo Portas e Serviços**

Para identificar portas abertas e serviços em execução:

1. **Escaneamento básico de portas**:
    
    ```bash
    nmap -p 22,80,443 192.168.1.1
    ```
    
2. **Escaneamento completo**:
    
    ```bash
    nmap -p- 192.168.1.1
    ```
    
3. **Enumeração de serviços e versões**:
    
    ```bash
    nmap -sV -p22,80,443 192.168.1.1
    ```
    

---

### **10.3 Detectando Sistemas Operacionais**

O Nmap pode identificar sistemas operacionais e dispositivos de rede:

1. **Comando de detecção de SO**:
    
    ```bash
    nmap -O 192.168.1.1
    ```
    
2. **Detecção de dispositivos específicos (impressoras, roteadores)**:
    
    ```bash
    nmap -A 192.168.1.1
    ```
