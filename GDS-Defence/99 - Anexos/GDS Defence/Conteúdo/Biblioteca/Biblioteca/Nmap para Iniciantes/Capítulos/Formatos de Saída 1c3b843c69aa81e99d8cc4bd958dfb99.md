# Formatos de Saída

Capítulo: 9
Parte: 3
Tópico: Otimização e Personalização

Gerar relatórios em diferentes formatos é essencial para documentar e compartilhar os resultados.

---

### **9.1 Salvando a Saída**

1. **Texto Simples (`oN`)**:
    
    ```bash
    nmap -oN scan.txt 192.168.1.1
    ```
    
2. **XML (`oX`)**:
    
    ```bash
    nmap -oX scan.xml 192.168.1.1
    ```
    
3. **Grepable (`oG`)**:
    
    ```bash
    nmap -oG scan.grep 192.168.1.1
    ```
    
4. **Todos os formatos simultaneamente (`oA`)**:
    
    ```bash
    nmap -oA scan_results 192.168.1.1
    ```
    

---

### **9.2 Integração com Outras Ferramentas**

1. **Importar XML no Metasploit**:
    
    ```bash
    db_import scan.xml
    ```
    
2. **Usar scripts em Python para processar resultados XML**:
    
    ```python
    import xml.etree.ElementTree as ET
    
    tree = ET.parse('scan.xml')
    root = tree.getroot()
    
    for host in root.findall('host'):
        ip = host.find('address').get('addr')
        print(f"Host: {ip}")
    ```
    

---