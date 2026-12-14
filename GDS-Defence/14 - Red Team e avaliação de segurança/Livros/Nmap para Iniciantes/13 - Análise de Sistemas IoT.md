---
tipo: referência
notion_id: 1c3b843c69aa8135a0e3ff89b050539f
fonte_url: https://app.notion.com/p/1c3b843c69aa8135a0e3ff89b050539f
titulo_original: Análise de Sistemas IoT
caminho_original:
- GDS Defence
- Conteúdo
- 'Biblioteca '
- Biblioteca
- Nmap para Iniciantes
- Capítulos
tags_originais: []
ultima_edicao_origem: '2025-03-27T17:39:22.960Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/referencia
- origem/gds-defence
- tema/sistemas-embarcados
- estudo/capitulo
- tecnologia/nmap
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Biblioteca/Biblioteca/Nmap para Iniciantes/Capítulos/Análise de Sistemas IoT 1c3b843c69aa8135a0e3ff89b050539f.md
cobertura_conteudo: completa
responsavel: gds_area_14
estado_pendencia: sem_pendencias_identificadas
pendencias: []
areas_de_origem:
- 25 - Hardware, firmware e sistemas embarcados
papel_estudo: capitulo
obra: Nmap para Iniciantes
capitulo: 13
areas_relacionadas:
- area/hardware-firmware-e-sistemas-embarcados
ordem_leitura: 26
---
# 13 - Análise de Sistemas IoT

[[14 - Red Team e avaliação de segurança/Livros/Nmap para Iniciantes/00 - Índice - Nmap para Iniciantes|Nmap para Iniciantes]]  ·  [[14 - Red Team e avaliação de segurança/Livros/Nmap para Iniciantes/12 - Monitoramento de Rede|← Anterior]]  ·  [[14 - Red Team e avaliação de segurança/Livros/Nmap para Iniciantes/14 - Uso do Nmap com Outras Ferramentas|Próximo →]]

Capítulo: 13
Parte: 4
Tópico: Casos de Uso

Dispositivos IoT (Internet das Coisas) frequentemente possuem vulnerabilidades específicas devido à sua baixa segurança.

---

### **13.1 Escaneamento Específico para IoT**

1. **Identificando dispositivos IoT comuns**:
    
    ```bash
    bash
    Copy code
    nmap -p80,443,554,8080 192.168.1.0/24 --open
    
    ```
    
2. **Enumerando configurações de câmera IP**:
    
    ```bash
    bash
    Copy code
    nmap --script http-camera-backdoor -p80 192.168.1.1
    
    ```
    

---

### **13.2 Testando Credenciais Padrão**

1. **Detectando autenticações padrão**:
Use scripts NSE para testar credenciais padrão em dispositivos IoT:
    
    ```bash
    bash
    Copy code
    nmap --script http-default-accounts -p80 192.168.1.1
    
    ```
