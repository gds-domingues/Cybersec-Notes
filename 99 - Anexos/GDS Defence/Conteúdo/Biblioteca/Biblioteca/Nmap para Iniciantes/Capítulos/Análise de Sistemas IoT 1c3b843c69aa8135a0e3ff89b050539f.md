# Análise de Sistemas IoT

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