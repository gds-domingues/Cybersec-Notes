# Scripts Nmap Scripting Engine (NSE)

Capítulo: 8
Parte: 3
Tópico: Otimização e Personalização

O **NSE (Nmap Scripting Engine)** é uma das funcionalidades mais poderosas do Nmap. Ele permite automatizar tarefas complexas e realizar escaneamentos personalizados.

---

### **8.1 Introdução ao NSE**

- **O que é**: Um mecanismo baseado em scripts em **LUA** que amplia as funcionalidades do Nmap.
- **Onde encontrar scripts**: Eles estão armazenados no diretório do Nmap:
    
    ```bash
    /usr/share/nmap/scripts/
    ```
    

---

### **8.2 Scripts Populares do NSE**

1. **Enumeração de SMB**:
    
    ```bash
    nmap --script smb-enum-shares -p445 192.168.1.1
    ```
    
2. **Detecção de vulnerabilidades HTTP**:
    
    ```bash
    nmap --script http-vuln-cve2017-5638 -p80 192.168.1.1
    ```
    
3. **Identificação de servidores DNS recursivos**:
    
    ```bash
    nmap --script dns-recursion 192.168.1.0/24
    ```
    
4. **Busca por vulnerabilidades específicas**:
    
    ```bash
    nmap --script vulners 192.168.1.1
    ```
    

---

### **8.3 Criando Seus Próprios Scripts NSE**

Você pode escrever scripts personalizados para atender às suas necessidades. Vamos criar um script que verifica se uma porta responde com HTTP.

1. **Crie o arquivo de script**:
Salve o arquivo como `meu_script.nse` no diretório de scripts.
    
    ```lua
    description = [[
    Verifica se uma porta responde com HTTP.
    ]]
    categories = {"default", "discovery"}
    action = function(host, port)local socket = nmap.new_socket()
        socket:connect(host.ip, port.number)
        socket:send("HEAD / HTTP/1.1\r\n\r\n")
        local response = socket:receive_lines(1)
        socket:close()
        return response
    end
    ```
    
2. **Execute o script**:
    
    ```bash
    nmap --script meu_script.nse -p80 192.168.1.1
    ```