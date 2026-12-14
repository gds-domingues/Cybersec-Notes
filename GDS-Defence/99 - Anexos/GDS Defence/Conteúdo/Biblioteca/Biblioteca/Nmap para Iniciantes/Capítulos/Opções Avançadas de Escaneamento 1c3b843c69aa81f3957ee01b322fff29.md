# Opções Avançadas de Escaneamento

Capítulo: 5
Parte: 2
Tópico: Técnicas de Escaneamento

### **5.1 Escaneamento de Portas Específicas**

Por padrão, o Nmap escaneia as 1.000 portas mais comuns. Para especificar outras portas:

- **Comando**:
    
    ```bash
    nmap -p 22,80,443 192.168.1.1
    ```
    
- Para escanear todas as portas:
    
    ```bash
    nmap -p- 192.168.1.1
    ```
    

---

### **5.2 Detecção de Serviços (`sV`)**

Identifique os serviços em execução e suas versões:

- **Comando**:
    
    ```bash
    nmap -sV 192.168.1.1
    ```
    
- **Exemplo de saída**:
    
    ```arduino
    PORT    STATE SERVICE VERSION
    22/tcp  open  ssh     OpenSSH 7.4
    80/tcp  open  http    Apache httpd 2.4.6
    ```
    

---

### **5.3 Detecção de Sistemas Operacionais (`O`)**

O Nmap tenta identificar o sistema operacional do alvo com base em suas respostas.

- **Comando**:
    
    ```bash
    nmap -O 192.168.1.1
    ```
    
- **Dica**: Combine com `v` (modo verboso) para mais detalhes:
    
    ```bash
    nmap -O -v 192.168.1.1
    ```
    

---

### **5.4 Uso de Scripts Nmap Scripting Engine (NSE)**

O NSE permite executar scripts para testes específicos, como enumeração de SMB ou detecção de vulnerabilidades.

- **Exemplo**: Enumerar usuários SMB:
    
    ```bash
    nmap --script smb-enum-users.nse -p445 192.168.1.1
    ```
    
- **Exemplo**: Detectar vulnerabilidades HTTP:
    
    ```bash
    nmap --script http-vuln-cve2017-5638.nse -p80 192.168.1.1
    ```