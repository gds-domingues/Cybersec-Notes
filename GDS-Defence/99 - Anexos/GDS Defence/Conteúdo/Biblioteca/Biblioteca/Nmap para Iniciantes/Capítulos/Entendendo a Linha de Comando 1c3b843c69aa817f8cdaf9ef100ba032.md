# Entendendo a Linha de Comando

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