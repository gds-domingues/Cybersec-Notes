---
tipo: referência
notion_id: 1c3b843c69aa818aa407f41649501748
fonte_url: https://app.notion.com/p/1c3b843c69aa818aa407f41649501748
titulo_original: Otimização de Performance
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
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Biblioteca/Biblioteca/Nmap para Iniciantes/Capítulos/Otimização de Performance 1c3b843c69aa818aa407f41649501748.md
cobertura_conteudo: completa
responsavel: gds_area_14
estado_pendencia: sem_pendencias_identificadas
pendencias: []
areas_de_origem:
- 25 - Hardware, firmware e sistemas embarcados
papel_estudo: capitulo
obra: Nmap para Iniciantes
capitulo: 7
areas_relacionadas:
- area/hardware-firmware-e-sistemas-embarcados
ordem_leitura: 14
---
# 07 - Otimização de Performance

[[14 - Red Team e avaliação de segurança/Livros/Nmap para Iniciantes/00 - Índice - Nmap para Iniciantes|Nmap para Iniciantes]]  ·  [[14 - Red Team e avaliação de segurança/Livros/Nmap para Iniciantes/06 - Bypass de Firewalls e IDS|← Anterior]]  ·  [[14 - Red Team e avaliação de segurança/Livros/Nmap para Iniciantes/08 - Scripts Nmap Scripting Engine (NSE)|Próximo →]]

Capítulo: 7
Parte: 3
Tópico: Otimização e Personalização

Quando escaneamos grandes redes ou realizamos tarefas intensivas, otimizar o desempenho do Nmap é essencial. Este capítulo cobre técnicas e comandos para tornar os escaneamentos mais rápidos e eficazes.

---

### **7.1 Ajustando Threads e Tempo de Espera**

O Nmap permite controlar o número de tarefas simultâneas e o tempo de espera entre os pacotes enviados.

- **Configurar paralelismo mínimo/máximo (`-min-parallelism` e `-max-parallelism`)**:
Define quantas tarefas paralelas o Nmap deve executar.
    
    ```bash
    nmap --min-parallelism 10 --max-parallelism 50 192.168.1.0/24
    ```
    
- **Definir tempo de resposta máximo (`-max-rtt-timeout`)**:
Configura quanto tempo o Nmap deve aguardar por respostas antes de abandonar a tentativa.
    
    ```bash
    nmap --max-rtt-timeout 200ms 192.168.1.0/24
    ```
    

---

### **7.2 Escaneamento em Grandes Redes**

Escanear redes inteiras pode consumir muito tempo. Algumas estratégias podem ajudar:

- **Reduza o intervalo de portas escaneadas (`p`)**:
    
    ```bash
    nmap -p 22,80,443 192.168.1.0/24
    ```
    
- **Habilite o modo agressivo (`T4`)**:
    
    ```bash
    nmap -T4 192.168.1.0/24
    ```
    
- **Escaneamento aleatório de hosts (`-randomize-hosts`)**:
    
    ```bash
    nmap --randomize-hosts 192.168.1.0/24
    ```
    

---

### **7.3 Configurações de Timing (`T`)**

O Nmap oferece 6 perfis de timing para diferentes cenários:

- `T0`: Paranoico (lento, evita detecção).
- `T1`: Sneaky (para evitar IDS).
- `T2`: Polite (minimiza impacto na rede).
- `T3`: Normal (padrão).
- `T4`: Agressivo (mais rápido, mas detectável).
- `T5`: Insano (máxima velocidade, menos confiável).

**Exemplo**:

```bash
nmap -T4 192.168.1.1
```
