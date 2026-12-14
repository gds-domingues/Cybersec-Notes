---
tipo: referência
notion_id: 1c3b843c69aa81f3957ee01b322fff29
fonte_url: https://app.notion.com/p/1c3b843c69aa81f3957ee01b322fff29
titulo_original: Opções Avançadas de Escaneamento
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
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Biblioteca/Biblioteca/Nmap para Iniciantes/Capítulos/Opções Avançadas de Escaneamento 1c3b843c69aa81f3957ee01b322fff29.md
cobertura_conteudo: completa
responsavel: gds_area_14
estado_pendencia: sem_pendencias_identificadas
pendencias: []
areas_de_origem:
- 25 - Hardware, firmware e sistemas embarcados
papel_estudo: capitulo
obra: Nmap para Iniciantes
capitulo: 5
areas_relacionadas:
- area/hardware-firmware-e-sistemas-embarcados
ordem_leitura: 10
---
# 05 - Opções Avançadas de Escaneamento

[[14 - Red Team e avaliação de segurança/Livros/Nmap para Iniciantes/00 - Índice - Nmap para Iniciantes|Nmap para Iniciantes]]  ·  [[14 - Red Team e avaliação de segurança/Livros/Nmap para Iniciantes/05 - Exercícios extras da parte 5|Prática]]  ·  [[14 - Red Team e avaliação de segurança/Livros/Nmap para Iniciantes/04 - Tipos de Escaneamento|← Anterior]]  ·  [[14 - Red Team e avaliação de segurança/Livros/Nmap para Iniciantes/06 - Bypass de Firewalls e IDS|Próximo →]]

Capítulo: 5
Parte: 2
Tópico: Técnicas de Escaneamento

### **5.1 Escaneamento de Portas Específicas**

Por padrão, o Nmap escaneia as 1.000 portas mais comuns. Para especificar outras portas:

- **Comando**:
    
    ```bash
    nmap -p 22,80,443 192.168.1.1
    ```
    
- Para escanear todas as portas:
    
    ```bash
    nmap -p- 192.168.1.1
    ```
    

---

### **5.2 Detecção de Serviços (`sV`)**

Identifique os serviços em execução e suas versões:

- **Comando**:
    
    ```bash
    nmap -sV 192.168.1.1
    ```
    
- **Exemplo de saída**:
    
    ```arduino
    PORT    STATE SERVICE VERSION
    22/tcp  open  ssh     OpenSSH 7.4
    80/tcp  open  http    Apache httpd 2.4.6
    ```
    

---

### **5.3 Detecção de Sistemas Operacionais (`O`)**

O Nmap tenta identificar o sistema operacional do alvo com base em suas respostas.

- **Comando**:
    
    ```bash
    nmap -O 192.168.1.1
    ```
    
- **Dica**: Combine com `v` (modo verboso) para mais detalhes:
    
    ```bash
    nmap -O -v 192.168.1.1
    ```
    

---

### **5.4 Uso de Scripts Nmap Scripting Engine (NSE)**

O NSE permite executar scripts para testes específicos, como enumeração de SMB ou detecção de vulnerabilidades.

- **Exemplo**: Enumerar usuários SMB:
    
    ```bash
    nmap --script smb-enum-users.nse -p445 192.168.1.1
    ```
    
- **Exemplo**: Detectar vulnerabilidades HTTP:
    
    ```bash
    nmap --script http-vuln-cve2017-5638.nse -p80 192.168.1.1
    ```
