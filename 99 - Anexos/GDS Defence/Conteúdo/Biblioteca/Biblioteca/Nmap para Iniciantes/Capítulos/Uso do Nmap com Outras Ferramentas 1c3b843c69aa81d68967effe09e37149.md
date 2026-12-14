# Uso do Nmap com Outras Ferramentas

Capítulo: 14
Parte: 5
Tópico: Integrações Avançadas

Integrar o Nmap com outras ferramentas aumenta sua eficácia em auditorias e testes de segurança. Este capítulo apresenta as integrações mais úteis.

---

### **14.1 Integração com o Metasploit Framework**

O **Metasploit** é uma das ferramentas mais populares para exploração de vulnerabilidades, e pode trabalhar em conjunto com o Nmap para acelerar a coleta de informações.

1. **Importar resultados do Nmap para o Metasploit**:
    - Salve o escaneamento em formato XML:
        
        ```bash
        map -oX scan.xml 192.168.1.0/24
        ```
        
    - Importe o arquivo para o Metasploit:
        
        ```bash
        db_import scan.xml
        ```
        
2. **Usar os resultados para exploração**:
    - Liste os hosts identificados:
        
        ```bash
        hosts
        ```
        
    - Veja os serviços disponíveis:
        
        ```bash
        services
        ```
        
    - Escolha um exploit com base nos serviços encontrados.

---

### **14.2 Integração com o Wireshark**

O Nmap pode ser usado junto com o **Wireshark** para analisar pacotes gerados durante um escaneamento.

1. **Capturar pacotes durante o escaneamento**:
    - Execute o Wireshark para monitorar o tráfego na interface de rede.
    - Inicie um escaneamento com Nmap:
        
        ```bash
        nmap -sS -p80,443 192.168.1.1
        ```
        
    - Use filtros no Wireshark para analisar pacotes TCP e UDP.
2. **Analisar padrões de resposta**:
Identifique padrões de resposta para serviços específicos ou dispositivos suspeitos.

---

### **14.3 Integração com Scripts Python**

O Nmap fornece uma API chamada **python-nmap** que permite automatizar escaneamentos e processar os resultados em Python.

1. **Instale o python-nmap**:
    
    ```bash
    pip install python-nmap
    ```
    
2. **Exemplo de script para escanear portas**:
    
    ```python
    import nmap
    
    nm = nmap.PortScanner()
    
    # Escaneando um host
    nm.scan('192.168.1.1', '22-443')
    
    # Exibindo os resultados
    for host in nm.all_hosts():
        print(f"Host: {host} ({nm[host].hostname()})")
        print(f"Estado: {nm[host].state()}")
        for protocol in nm[host].all_protocols():
            ports = nm[host][protocol].keys()
            for port in ports:
                print(f"Porta {port}: {nm[host][protocol][port]['state']}")
    ```