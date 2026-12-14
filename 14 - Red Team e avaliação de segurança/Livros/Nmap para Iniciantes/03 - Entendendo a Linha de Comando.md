---
tipo: referência
notion_id: 1c3b843c69aa817f8cdaf9ef100ba032
fonte_url: https://app.notion.com/p/1c3b843c69aa817f8cdaf9ef100ba032
titulo_original: Entendendo a Linha de Comando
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
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Biblioteca/Biblioteca/Nmap para Iniciantes/Capítulos/Entendendo a Linha de Comando 1c3b843c69aa817f8cdaf9ef100ba032.md
cobertura_conteudo: completa
responsavel: gds_area_14
estado_pendencia: sem_pendencias_identificadas
pendencias: []
areas_de_origem:
- 25 - Hardware, firmware e sistemas embarcados
papel_estudo: capitulo
obra: Nmap para Iniciantes
capitulo: 3
areas_relacionadas:
- area/hardware-firmware-e-sistemas-embarcados
ordem_leitura: 6
---
# 03 - Entendendo a Linha de Comando

[[14 - Red Team e avaliação de segurança/Livros/Nmap para Iniciantes/00 - Índice - Nmap para Iniciantes|Nmap para Iniciantes]]  ·  [[14 - Red Team e avaliação de segurança/Livros/Nmap para Iniciantes/03 - Exercícios extras da parte 3|Prática]]  ·  [[14 - Red Team e avaliação de segurança/Livros/Nmap para Iniciantes/02 - Instalando o Nmap|← Anterior]]  ·  [[14 - Red Team e avaliação de segurança/Livros/Nmap para Iniciantes/04 - Tipos de Escaneamento|Próximo →]]

Capítulo: 3
Parte: 1
Tópico: Introdução ao Nmap

### **Estrutura básica**

O Nmap é executado via linha de comando, usando a seguinte sintaxe:

```bash
nmap [opções] [alvo]
```

- **Opções**: Especificam o tipo de escaneamento (ex.: `sS`, `O`).
- **Alvo**: Define o IP ou domínio a ser escaneado (ex.: `192.168.0.1`, `scanme.nmap.org`).

### **Exemplo básico**

```bash
nmap scanme.nmap.org
```

Esse comando realiza um escaneamento padrão no domínio especificado.

### **Usando múltiplos alvos**

O Nmap suporta escaneamento de vários alvos:

```bash
# Lista de IPs
nmap 192.168.1.1 192.168.1.2

# Intervalo de IPs
nmap 192.168.1.1-10

# Sub-rede inteira
nmap 192.168.1.0/24
```

### **Opções úteis iniciais**

- `p`: Define portas específicas para escaneamento.
    
    ```bash
    nmap -p 80,443 scanme.nmap.org
    ```
    
- `A`: Habilita detecção de SO e serviços.
    
    ```bash
    nmap -A scanme.nmap.org
    ```
    
- `oX` e `oN`: Salvam a saída em formato XML ou texto simples.
    
    ```bash
    nmap -oX scan.xml scanme.nmap.org
    ```
