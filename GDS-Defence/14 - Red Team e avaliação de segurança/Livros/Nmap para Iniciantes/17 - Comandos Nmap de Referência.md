---
tipo: referência
notion_id: 1c3b843c69aa8143b532e997fdb04b4a
fonte_url: https://app.notion.com/p/1c3b843c69aa8143b532e997fdb04b4a
titulo_original: Comandos Nmap de Referência
caminho_original:
- GDS Defence
- Conteúdo
- 'Biblioteca '
- Biblioteca
- Nmap para Iniciantes
- Capítulos
tags_originais: []
ultima_edicao_origem: '2025-03-27T17:39:22.959Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/referencia
- origem/gds-defence
- estudo/capitulo
- tema/redes
- tecnologia/nmap
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Biblioteca/Biblioteca/Nmap para Iniciantes/Capítulos/Comandos Nmap de Referência 1c3b843c69aa8143b532e997fdb04b4a.md
cobertura_conteudo: completa
responsavel: gds_area_14
estado_pendencia: sem_pendencias_identificadas
pendencias: []
papel_estudo: capitulo
obra: Nmap para Iniciantes
capitulo: 17
ordem_leitura: 34
---
# 17 - Comandos Nmap de Referência

[[14 - Red Team e avaliação de segurança/Livros/Nmap para Iniciantes/00 - Índice - Nmap para Iniciantes|Nmap para Iniciantes]]  ·  [[14 - Red Team e avaliação de segurança/Livros/Nmap para Iniciantes/16 - Nmap em Ambientes Empresariais|← Anterior]]  ·  [[14 - Red Team e avaliação de segurança/Livros/Nmap para Iniciantes/18 - Recursos Adicionais|Próximo →]]

Capítulo: 17
Parte: 6
Tópico: Apêndices

Este apêndice reúne os comandos e opções mais úteis do Nmap, organizados por funcionalidade para fácil consulta.

---

### **19.1 Comandos Básicos**

1. **Escaneamento simples**:
    
    ```bash
    nmap 192.168.1.1
    ```
    
2. **Escaneamento de uma sub-rede inteira**:
    
    ```bash
    nmap 192.168.1.0/24
    ```
    
3. **Escaneamento de portas específicas**:
    
    ```bash
    nmap -p 22,80,443 192.168.1.1
    ```
    
4. **Escaneamento completo de portas (1-65535)**:
    
    ```bash
    nmap -p- 192.168.1.1
    ```
    

---

### **19.2 Ajustes de Performance**

1. **Definir perfil de timing**:
    
    ```bash
    nmap -T4 192.168.1.1
    ```
    
2. **Aumentar paralelismo**:
    
    ```bash
    nmap --min-parallelism 10 --max-parallelism 50 192.168.1.1
    ```
    
3. **Fragmentar pacotes para evitar detecção**:
    
    ```bash
    nmap -f 192.168.1.1
    ```
    

---

### **19.3 Descoberta e Enumeração**

1. **Ping Sweep (descobrir hosts ativos)**:
    
    ```bash
    nmap -sn 192.168.1.0/24
    ```
    
2. **Detectar sistemas operacionais**:
    
    ```bash
    nmap -O 192.168.1.1
    ```
    
3. **Detectar serviços e versões**:
    
    ```bash
    nmap -sV 192.168.1.1
    ```
    
4. **Lista de scripts NSE disponíveis**:
    
    ```bash
    nmap --script-help=all
    ```
    

---

### **19.4 Scripts NSE Populares**

1. **Detectar vulnerabilidades SMB**:
    
    ```bash
    nmap --script smb-vuln-ms17-010 -p445 192.168.1.1
    ```
    
2. **Identificar contas padrão HTTP**:
    
    ```bash
    nmap --script http-default-accounts -p80 192.168.1.1
    ```
    
3. **Verificar segurança SSL/TLS**:
    
    ```bash
    nmap --script ssl-enum-ciphers -p443 192.168.1.1
    ```
    

---

### **19.5 Opções de Saída**

1. **Salvar resultados em texto simples**:
    
    ```bash
    nmap -oN resultados.txt 192.168.1.1
    ```
    
2. **Salvar em formato XML**:
    
    ```bash
    nmap -oX resultados.xml 192.168.1.1
    ```
    
3. **Salvar em múltiplos formatos simultaneamente**:
    
    ```bash
    nmap -oA resultados 192.168.1.1
    ```
