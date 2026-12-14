---
tipo: referência
notion_id: 1c3b843c69aa81c3941dccc5eb186d7e
fonte_url: https://app.notion.com/p/1c3b843c69aa81c3941dccc5eb186d7e
titulo_original: Scripts Nmap Scripting Engine (NSE)
caminho_original:
- GDS Defence
- Conteúdo
- 'Biblioteca '
- Biblioteca
- Nmap para Iniciantes
- Capítulos
tags_originais: []
ultima_edicao_origem: '2025-03-27T17:39:22.960Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/referencia
- origem/gds-defence
- estudo/capitulo
- tema/redes
- tecnologia/nmap
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Biblioteca/Biblioteca/Nmap para Iniciantes/Capítulos/Scripts Nmap Scripting Engine (NSE) 1c3b843c69aa81c3941dccc5eb186d7e.md
cobertura_conteudo: completa
responsavel: gds_area_14
estado_pendencia: sem_pendencias_identificadas
pendencias: []
papel_estudo: capitulo
obra: Nmap para Iniciantes
capitulo: 8
ordem_leitura: 16
---
# 08 - Scripts Nmap Scripting Engine (NSE)

[[14 - Red Team e avaliação de segurança/Livros/Nmap para Iniciantes/00 - Índice - Nmap para Iniciantes|Nmap para Iniciantes]]  ·  [[14 - Red Team e avaliação de segurança/Livros/Nmap para Iniciantes/07 - Otimização de Performance|← Anterior]]  ·  [[14 - Red Team e avaliação de segurança/Livros/Nmap para Iniciantes/09 - Formatos de Saída|Próximo →]]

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
