---
tipo: referência
notion_id: 1c3b843c69aa813c8611fcd30170024b
fonte_url: https://app.notion.com/p/1c3b843c69aa813c8611fcd30170024b
titulo_original: Bypass de Firewalls e IDS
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
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Biblioteca/Biblioteca/Nmap para Iniciantes/Capítulos/Bypass de Firewalls e IDS 1c3b843c69aa813c8611fcd30170024b.md
cobertura_conteudo: completa
responsavel: gds_area_14
estado_pendencia: sem_pendencias_identificadas
pendencias: []
papel_estudo: capitulo
obra: Nmap para Iniciantes
capitulo: 6
ordem_leitura: 12
---
# 06 - Bypass de Firewalls e IDS

[[14 - Red Team e avaliação de segurança/Livros/Nmap para Iniciantes/00 - Índice - Nmap para Iniciantes|Nmap para Iniciantes]]  ·  [[14 - Red Team e avaliação de segurança/Livros/Nmap para Iniciantes/06 - Exercícios extras da parte 6|Prática]]  ·  [[14 - Red Team e avaliação de segurança/Livros/Nmap para Iniciantes/05 - Opções Avançadas de Escaneamento|← Anterior]]  ·  [[14 - Red Team e avaliação de segurança/Livros/Nmap para Iniciantes/07 - Otimização de Performance|Próximo →]]

Capítulo: 6
Parte: 2
Tópico: Técnicas de Escaneamento

### **6.1 Fragmentação de Pacotes (`f`)**

Divide pacotes em fragmentos menores, dificultando a detecção por firewalls.

- **Comando**:
    
    ```bash
    nmap -f 192.168.1.1
    ```
    

---

### **6.2 Spoofing de IP (`-spoof-ip`)**

Permite enviar pacotes com um endereço IP falso.

- **Comando**:
    
    ```bash
    nmap --spoof-ip 1.2.3.4 192.168.1.1
    ```
    

---

### **6.3 Uso de Decoys (`D`)**

Engana sistemas de monitoramento ao simular múltiplas fontes de escaneamento.

- **Comando**:
    
    ```bash
    nmap -D RND:5 192.168.1.1
    ```
