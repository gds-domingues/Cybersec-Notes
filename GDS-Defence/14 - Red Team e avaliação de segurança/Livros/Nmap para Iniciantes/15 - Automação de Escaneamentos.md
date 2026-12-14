---
tipo: referência
notion_id: 1c3b843c69aa815ca0b7edc1b3828d7e
fonte_url: https://app.notion.com/p/1c3b843c69aa815ca0b7edc1b3828d7e
titulo_original: Automação de Escaneamentos
caminho_original:
- GDS Defence
- Conteúdo
- 'Biblioteca '
- Biblioteca
- Nmap para Iniciantes
- Capítulos
tags_originais: []
ultima_edicao_origem: '2025-03-27T17:39:22.957Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/referencia
- origem/gds-defence
- estudo/capitulo
- tema/redes
- tecnologia/nmap
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Biblioteca/Biblioteca/Nmap para Iniciantes/Capítulos/Automação de Escaneamentos 1c3b843c69aa815ca0b7edc1b3828d7e.md
cobertura_conteudo: completa
responsavel: gds_area_14
estado_pendencia: sem_pendencias_identificadas
pendencias: []
areas_de_origem:
- 25 - Hardware, firmware e sistemas embarcados
papel_estudo: capitulo
obra: Nmap para Iniciantes
capitulo: 15
areas_relacionadas:
- area/hardware-firmware-e-sistemas-embarcados
ordem_leitura: 30
---
# 15 - Automação de Escaneamentos

[[14 - Red Team e avaliação de segurança/Livros/Nmap para Iniciantes/00 - Índice - Nmap para Iniciantes|Nmap para Iniciantes]]  ·  [[14 - Red Team e avaliação de segurança/Livros/Nmap para Iniciantes/14 - Uso do Nmap com Outras Ferramentas|← Anterior]]  ·  [[14 - Red Team e avaliação de segurança/Livros/Nmap para Iniciantes/16 - Nmap em Ambientes Empresariais|Próximo →]]

Capítulo: 15
Parte: 5
Tópico: Integrações Avançadas

Automatizar escaneamentos permite monitorar redes regularmente e detectar alterações ou novos dispositivos.

---

### **15.1 Usando Cronjobs para Escaneamentos Recorrentes**

1. **Crie um script Bash para o escaneamento**:
    
    ```bash
    #!/bin/bash
    nmap -sS -oX /var/log/nmap_results.xml 192.168.1.0/24
    ```
    
2. **Agende o script no cron**:
    - Edite o cron:
        
        ```bash
        crontab -e
        ```
        
    - Adicione a linha para executar o script diariamente:
        
        ```jsx
        0 2 * * * /path/to/nmap_script.sh
        ```
        

---

### **15.2 Monitoramento com Ndiff**

O **Ndiff** compara resultados de escaneamentos e destaca mudanças, como novos hosts ou serviços.

1. **Salve dois escaneamentos**:
    
    ```bash
    nmap -oX old_scan.xml 192.168.1.0/24
    nmap -oX new_scan.xml 192.168.1.0/24
    ```
    
2. **Compare os resultados**:
    
    ```bash
    ndiff old_scan.xml new_scan.xml
    ```
