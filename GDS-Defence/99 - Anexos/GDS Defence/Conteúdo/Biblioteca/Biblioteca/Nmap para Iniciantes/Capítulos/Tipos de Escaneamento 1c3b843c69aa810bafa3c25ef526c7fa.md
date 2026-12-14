# Tipos de Escaneamento

Capítulo: 4
Parte: 2
Tópico: Técnicas de Escaneamento

O Nmap oferece uma ampla gama de técnicas de escaneamento para diferentes cenários. Esta seção aborda os principais tipos e seus usos.

---

### **4.1 Escaneamento TCP Connect (`sT`)**

Este é o tipo mais básico de escaneamento, que utiliza uma conexão completa TCP. É útil quando você não tem permissões administrativas.

- **Como funciona**: O Nmap realiza o handshake completo (SYN, SYN-ACK, ACK) para determinar se uma porta está aberta.
- **Comando**:
    
    ```bash
    nmap -sT 192.168.1.1
    ```
    
- **Vantagens**:
    - Não requer privilégios administrativos.
    - Confiável e compatível com todas as redes.
- **Desvantagens**:
    - Mais lento.
    - Fácil de ser detectado por firewalls e IDS.

---

### **4.2 Escaneamento SYN Stealth (`sS`)**

Também conhecido como escaneamento "semi-aberto", é o mais utilizado devido à sua velocidade e eficiência.

- **Como funciona**: O Nmap envia um pacote SYN e analisa a resposta. Ele não completa o handshake, tornando-o mais discreto.
- **Comando**:
    
    ```bash
    nmap -sS 192.168.1.1
    ```
    
- **Vantagens**:
    - Rápido e menos detectável.
    - Requer privilégios administrativos.
- **Desvantagens**:
    - Pode ser bloqueado por firewalls configurados para rejeitar SYN.

---

### **4.3 Escaneamento UDP (`sU`)**

Este escaneamento verifica portas que utilizam o protocolo UDP, como DNS (53) e SNMP (161).

- **Como funciona**: Envia pacotes UDP e espera por respostas ICMP "Port Unreachable" ou pacotes UDP válidos.
- **Comando**:
    
    ```bash
    nmap -sU 192.168.1.1
    ```
    
- **Vantagens**:
    - Essencial para auditar serviços baseados em UDP.
- **Desvantagens**:
    - Lento e com alto consumo de recursos.
    - Difícil de interpretar sem respostas.

---

### **4.4 Escaneamento ICMP Ping Sweep (`sP`)**

Utilizado para descobrir quais hosts estão ativos em uma rede.

- **Como funciona**: Envia pacotes ICMP (ping) para todos os IPs de um intervalo.
- **Comando**:
    
    ```bash
    nmap -sP 192.168.1.0/24
    ```
    
- **Vantagens**:
    - Rápido para mapear redes.
- **Desvantagens**:
    - Ineficaz em redes que bloqueiam ICMP.