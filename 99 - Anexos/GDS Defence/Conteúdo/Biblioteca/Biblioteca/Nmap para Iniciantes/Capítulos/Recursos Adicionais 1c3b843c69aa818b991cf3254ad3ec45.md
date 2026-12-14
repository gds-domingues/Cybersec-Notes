# Recursos Adicionais

Capítulo: 18
Parte: 6
Tópico: Apêndices

### **20.1 Links Úteis**

1. **Documentação oficial do Nmap**:
https://nmap.org/docs.html
2. **Nmap Scripting Engine (NSE)**:
https://nmap.org/book/nse.html
3. **Repositório de scripts NSE**:
[https://github.com/nmap/nmap/tree/master/scripts](https://github.com/nmap/nmap/tree/master/scripts)

---

### **20.2 Cheatsheets**

1. **Opções básicas de escaneamento**:
    - Escaneamento SYN Stealth:
        
        ```bash
        nmap -sS 192.168.1.1
        ```
        
    - Escaneamento UDP:
        
        ```bash
        nmap -sU 192.168.1.1
        ```
        
2. **Scripts NSE úteis**:
    - Enumeração SMB:
        
        ```bash
        nmap --script smb-enum-shares -p445 192.168.1.1
        ```
        
3. **Saída e relatórios**:
    - Salvar resultados:
        
        ```bash
        nmap -oA report 192.168.1.1
        ```