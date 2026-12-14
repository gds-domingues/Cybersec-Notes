# Otimização de Performance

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