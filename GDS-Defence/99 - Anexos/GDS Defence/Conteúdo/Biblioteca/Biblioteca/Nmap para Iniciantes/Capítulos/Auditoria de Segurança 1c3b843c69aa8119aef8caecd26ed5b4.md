# Auditoria de Segurança

Capítulo: 11
Parte: 4
Tópico: Casos de Uso

Após o reconhecimento, é hora de identificar vulnerabilidades em serviços e dispositivos.

---

### **11.1 Identificando Vulnerabilidades Conhecidas**

1. **Com NSE (Nmap Scripting Engine)**:
Execute scripts específicos para detecção de vulnerabilidades:
    
    ```bash
    nmap --script vuln 192.168.1.1
    ```
    
2. **Scripts de vulnerabilidades específicas**:
    - Apache Struts (CVE-2017-5638):
        
        ```bash
        nmap --script http-vuln-cve2017-5638 -p80 192.168.1.1
        ```
        
3. **Detecção de vulnerabilidades SMB**:
    
    ```bash
    nmap --script smb-vuln-ms17-010 -p445 192.168.1.1
    ```
    

---

### **11.2 Avaliando Configurações de Segurança**

1. **Detecção de senhas padrão**:
    - Usando o script `http-default-accounts`:
        
        ```bash
        nmap --script http-default-accounts 192.168.1.1
        ```
        
2. **Verificação de segurança SSH**:
    - Para descobrir métodos de autenticação suportados:
        
        ```bash
        nmap --script ssh-auth-methods -p22 192.168.1.1
        ```
        
3. **Enumeração SNMP**:
    - Verifique configurações SNMP mal protegidas:
        
        ```bash
        nmap --script snmp-info -p161 192.168.1.1
        ```