# Bypass de Firewalls e IDS

Capítulo: 6
Parte: 2
Tópico: Técnicas de Escaneamento

### **6.1 Fragmentação de Pacotes (`f`)**

Divide pacotes em fragmentos menores, dificultando a detecção por firewalls.

- **Comando**:
    
    ```bash
    nmap -f 192.168.1.1
    ```
    

---

### **6.2 Spoofing de IP (`-spoof-ip`)**

Permite enviar pacotes com um endereço IP falso.

- **Comando**:
    
    ```bash
    nmap --spoof-ip 1.2.3.4 192.168.1.1
    ```
    

---

### **6.3 Uso de Decoys (`D`)**

Engana sistemas de monitoramento ao simular múltiplas fontes de escaneamento.

- **Comando**:
    
    ```bash
    nmap -D RND:5 192.168.1.1
    ```