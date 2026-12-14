# Automação de Escaneamentos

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