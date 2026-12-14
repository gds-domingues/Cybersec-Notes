# Reconhecimento e Enumeração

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