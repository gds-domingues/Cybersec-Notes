---
tipo: referência
notion_id: 1c3b843c69aa81e99d8cc4bd958dfb99
fonte_url: https://app.notion.com/p/1c3b843c69aa81e99d8cc4bd958dfb99
titulo_original: Formatos de Saída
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
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Biblioteca/Biblioteca/Nmap para Iniciantes/Capítulos/Formatos de Saída 1c3b843c69aa81e99d8cc4bd958dfb99.md
cobertura_conteudo: completa
responsavel: gds_area_14
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Validar tecnicamente conteúdo, exemplos e gabaritos com a fonte original; rever destino temático quando o conteúdo não for específico de hardware/firmware.
areas_de_origem:
- 25 - Hardware, firmware e sistemas embarcados
papel_estudo: capitulo
obra: Nmap para Iniciantes
capitulo: 9
areas_relacionadas:
- area/hardware-firmware-e-sistemas-embarcados
ordem_leitura: 18
---
# 09 - Formatos de Saída

[[14 - Red Team e avaliação de segurança/Livros/Nmap para Iniciantes/00 - Índice - Nmap para Iniciantes|Nmap para Iniciantes]]  ·  [[14 - Red Team e avaliação de segurança/Livros/Nmap para Iniciantes/08 - Scripts Nmap Scripting Engine (NSE)|← Anterior]]  ·  [[14 - Red Team e avaliação de segurança/Livros/Nmap para Iniciantes/10 - Reconhecimento e Enumeração|Próximo →]]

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
