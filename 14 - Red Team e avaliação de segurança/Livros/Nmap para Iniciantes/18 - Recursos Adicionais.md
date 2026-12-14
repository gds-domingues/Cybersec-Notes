---
tipo: referência
notion_id: 1c3b843c69aa818b991cf3254ad3ec45
fonte_url: https://app.notion.com/p/1c3b843c69aa818b991cf3254ad3ec45
titulo_original: Recursos Adicionais
caminho_original:
- GDS Defence
- Conteúdo
- 'Biblioteca '
- Biblioteca
- Nmap para Iniciantes
- Capítulos
tags_originais: []
ultima_edicao_origem: '2025-03-27T17:39:22.958Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/referencia
- origem/gds-defence
- estudo/capitulo
- tema/redes
- tecnologia/nmap
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Biblioteca/Biblioteca/Nmap para Iniciantes/Capítulos/Recursos Adicionais 1c3b843c69aa818b991cf3254ad3ec45.md
cobertura_conteudo: completa
responsavel: gds_area_14
estado_pendencia: sem_pendencias_identificadas
pendencias: []
areas_de_origem:
- 25 - Hardware, firmware e sistemas embarcados
papel_estudo: capitulo
obra: Nmap para Iniciantes
capitulo: 18
areas_relacionadas:
- area/hardware-firmware-e-sistemas-embarcados
ordem_leitura: 36
---
# 18 - Recursos Adicionais

[[14 - Red Team e avaliação de segurança/Livros/Nmap para Iniciantes/00 - Índice - Nmap para Iniciantes|Nmap para Iniciantes]]  ·  [[14 - Red Team e avaliação de segurança/Livros/Nmap para Iniciantes/17 - Comandos Nmap de Referência|← Anterior]]  ·  [[14 - Red Team e avaliação de segurança/Livros/Nmap para Iniciantes/19 - FAQ do Nmap|Próximo →]]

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
