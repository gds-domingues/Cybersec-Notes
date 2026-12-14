---
tipo: referência
notion_id: 1c3b843c69aa817b8ed2f345baa1a472
fonte_url: https://app.notion.com/p/1c3b843c69aa817b8ed2f345baa1a472
titulo_original: Capítulo 11 - Automatizando a Análise de Memória com o Volatility
caminho_original:
- GDS Defence
- Conteúdo
- 'Biblioteca '
- Biblioteca
- Black Hat Python
- Capítulos
tags_originais: []
ultima_edicao_origem: '2025-03-27T17:46:52.322Z'
tags:
- area/programacao-e-automacao
- tipo/referencia
- origem/gds-defence
- tema/memoria-e-disco
- tema/analise-de-memoria
- estudo/capitulo
- tecnologia/python
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Biblioteca/Biblioteca/Black Hat Python/Capítulos/Capítulo 11 - Automatizando a Análise de Memória c 1c3b843c69aa817b8ed2f345baa1a472.md
cobertura_conteudo: completa
responsavel: gds_area_04
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Validar a fonte e a atualidade técnica do conteúdo e complementar links oficiais quando necessário.
areas_de_origem:
- 20 - Forense digital
papel_estudo: capitulo
obra: Black Hat Python
capitulo: 11
areas_relacionadas:
- area/forense-digital
ordem_leitura: 22
---
# 11 - Automatizando a Análise de Memória com o Volatility

[[04 - Programação e automação/Livros/Black Hat Python/00 - Índice - Black Hat Python|Black Hat Python]]  ·  [[04 - Programação e automação/Livros/Black Hat Python/10 - Elevação de Privilégios no Windows|← Anterior]]  ·  [[04 - Programação e automação/Livros/Black Hat Python/12 - Técnicas Avançadas de Persistência|Próximo →]]

Capítulo: 11
Tópico: Forense

# **Capítulo 11: Automatizando a Análise de Memória com o Volatility**

A análise de memória (RAM) é uma parte importante da análise forense em incidentes de segurança. Ela permite que você veja o que estava sendo executado na máquina comprometida no momento da coleta de memória, incluindo processos, conexões de rede, chaves de registro e muito mais. O **Volatility Framework** é uma das ferramentas mais populares e poderosas para análise de memória e é amplamente utilizada em investigações forenses.

Neste capítulo, vamos aprender a usar o Volatility em conjunto com Python para automatizar algumas tarefas comuns de análise de memória. Também veremos como usar o Volatility para identificar processos maliciosos, conexões de rede e chaves de registro persistentes em um dump de memória.

## **Objetivos deste capítulo:**

- Usar o Volatility para extrair informações de dumps de memória.
- Automatizar a análise de memória com Python.
- Identificar processos maliciosos e conexões de rede usando Volatility.

## **Introdução ao Volatility Framework**

O Volatility Framework é uma ferramenta de código aberto que permite realizar a análise forense de dumps de memória. Ele suporta uma ampla gama de sistemas operacionais e oferece várias funcionalidades para analisar diferentes aspectos da memória, como processos, módulos carregados, conexões de rede, e muito mais.

Para começar a usar o Volatility, você pode instalá-lo no seu sistema usando o Python `pip`:

```bash
pip install volatility
```

Ou, se preferir, você pode baixar a versão mais recente diretamente do site oficial do Volatility em [https://www.volatilityfoundation.org/](https://www.volatilityfoundation.org/).

## **Coletando um Dump de Memória**

Antes de começar a análise de memória, precisamos de um dump de memória da máquina que estamos investigando. Ferramentas como `DumpIt` (para Windows) ou `LiME` (para Linux) podem ser usadas para capturar a memória de uma máquina em um arquivo de dump que pode ser analisado posteriormente.

Aqui está um exemplo de como usar o `DumpIt` para criar um dump de memória em uma máquina Windows:

1. Baixe o `DumpIt` (disponível no site da Comae Technologies).
2. Execute o `DumpIt.exe` na máquina de destino. Isso criará um arquivo `.raw` contendo o dump da memória.

Agora, com o dump de memória disponível, podemos usar o Volatility para analisá-lo.

## **Usando o Volatility para Identificar Processos**

Uma das funcionalidades mais úteis do Volatility é a capacidade de listar todos os processos em execução no momento da captura de memória. Isso pode nos ajudar a identificar processos maliciosos que estavam sendo executados na máquina.

Aqui está um exemplo de como usar o Volatility para listar os processos de um dump de memória:

```bash
volatility -f memory_dump.raw --profile=Win7SP1x64 pslist
```

Neste comando:

- **`f memory_dump.raw`** especifica o arquivo de dump de memória a ser analisado.
- **`-profile=Win7SP1x64`** especifica o perfil do sistema operacional da máquina (neste caso, Windows 7 SP1 x64).
- **`pslist`** é o comando do Volatility que lista os processos em execução.

Esse comando retornará uma lista de todos os processos que estavam sendo executados no momento da captura da memória.

## **Automatizando a Extração de Processos com Python**

Agora, vamos automatizar a análise de memória para identificar rapidamente processos que podem ser maliciosos. Vamos criar um script Python que usa o Volatility para extrair a lista de processos e destacar aqueles que parecem suspeitos, como processos que estão executando diretamente da pasta de **Downloads** ou **Temp**, que são locais comuns usados por malwares.

Aqui está um exemplo de script Python para isso:

```python
import os
import re

def analyze_processes(memory_dump, profile):
    # Executa o comando pslist do Volatility para extrair a lista de processos
    command = f"volatility -f {memory_dump} --profile={profile} pslist"
    process_output = os.popen(command).read()

    # Exibe a lista de processos
    print("[*] Processos encontrados:")
    print(process_output)

    # Verifica por processos suspeitos em diretórios como Downloads ou Temp
    suspicious_processes = re.findall(r"(C:\\Users\\.*\\Downloads\\|C:\\Windows\\Temp\\).*", process_output)

    if suspicious_processes:
        print("[!] Processos suspeitos encontrados:")
        for process in suspicious_processes:
            print(process)
    else:
        print("[*] Nenhum processo suspeito encontrado.")

# Exemplo de uso
memory_dump = "memory_dump.raw"
profile = "Win7SP1x64"
analyze_processes(memory_dump, profile)
```

Neste script:

- Usamos o comando `pslist` do Volatility para listar os processos e armazenamos a saída.
- Procuramos por processos que estejam sendo executados de locais comuns onde malware frequentemente é armazenado, como **Downloads** e **Temp**.
- Se um processo suspeito for encontrado, ele é exibido no terminal.

## **Identificando Conexões de Rede Ativas**

Outra funcionalidade importante do Volatility é a capacidade de listar conexões de rede ativas no momento da captura de memória. Isso pode nos ajudar a identificar conexões que estavam sendo feitas por processos maliciosos.

O seguinte comando pode ser usado para listar conexões de rede no dump de memória:

```bash
volatility -f memory_dump.raw --profile=Win7SP1x64 netscan
```

Esse comando retorna uma lista de todas as conexões de rede ativas no momento da captura de memória. Ele mostra o endereço IP e a porta de origem, o endereço IP e a porta de destino, e o processo que estava usando a conexão.

## **Automatizando a Análise de Conexões de Rede**

Agora vamos criar um script Python que automatiza a análise de conexões de rede ativas. Ele vai usar o Volatility para listar as conexões e destacar conexões suspeitas, como aquelas que estão sendo feitas para endereços IP externos desconhecidos ou para portas incomuns.

Aqui está um exemplo de script:

```python
import os

def analyze_network_connections(memory_dump, profile):
    # Executa o comando netscan do Volatility para extrair as conexões de rede
    command = f"volatility -f {memory_dump} --profile={profile} netscan"
    network_output = os.popen(command).read()

    # Exibe a lista de conexões de rede
    print("[*] Conexões de rede encontradas:")
    print(network_output)

    # Verifica por conexões suspeitas (exemplo: conexões para IPs externos)
    suspicious_ips = ["192.168.1.1", "10.0.0.1"]  # Substitua por IPs internos confiáveis
    suspicious_connections = []

    for line in network_output.split("\n"):
        if any(ip not in line for ip in suspicious_ips):
            suspicious_connections.append(line)

    if suspicious_connections:
        print("[!] Conexões suspeitas encontradas:")
        for connection in suspicious_connections:
            print(connection)
    else:
        print("[*] Nenhuma conexão suspeita encontrada.")

# Exemplo de uso
memory_dump = "memory_dump.raw"
profile = "Win7SP1x64"
analyze_network_connections(memory_dump, profile)
```

Neste script:

- Executamos o comando `netscan` para listar as conexões de rede.
- Verificamos se as conexões estão sendo feitas para IPs internos confiáveis (como 192.168.x.x ou 10.0.x.x). Se uma conexão for para um IP externo desconhecido, ela será marcada como suspeita.
- As conexões suspeitas são exibidas no terminal.

### **Analisando o Registro do Windows na Memória**

Outra funcionalidade útil do Volatility é a capacidade de acessar chaves de registro diretamente do dump de memória. Isso pode ser útil para identificar entradas persistentes de malware no registro, como entradas de **Run** que configuram a execução de programas maliciosos no login do usuário.

O seguinte comando pode ser usado para extrair entradas do registro:

```bash
volatility -f memory_dump.raw --profile=Win7SP1x64 printkey -K "Software\Microsoft\Windows\CurrentVersion\Run"
```

Esse comando lista todas as chaves de registro na localização **Run**, que é um local comum usado para garantir que programas sejam executados automaticamente quando o Windows iniciar.

## **Automatizando a Análise de Chaves de Registro Persistentes**

Agora vamos automatizar a busca por entradas de registro persistentes que podem estar sendo usadas por malwares para garantir que sejam executados toda vez que o sistema for reiniciado.

Aqui está um script Python que automatiza essa análise:

```python
import os

def analyze_registry(memory_dump, profile):
    # Executa o comando printkey para verificar a chave de execução automática no registro
    command = f"volatility -f {memory_dump} --profile={profile} printkey -K 'Software\\Microsoft\\Windows\\CurrentVersion\\Run'"
    registry_output = os.popen(command).read()

    # Exibe as chaves de execução automática encontradas
    print("[*] Chaves de execução automática encontradas no registro:")
    print(registry_output)

    # Verifica por entradas suspeitas
    suspicious_entries = []
    for line in registry_output.split("\n"):
        if "malware" in line.lower() or "unknown_program" in line.lower():  # Substitua por padrões relevantes
            suspicious_entries.append(line)

    if suspicious_entries:
        print("[!] Entradas suspeitas encontradas no registro:")
        for entry in suspicious_entries:
            print(entry)
    else:
        print("[*] Nenhuma entrada suspeita encontrada no registro.")

# Exemplo de uso
memory_dump = "memory_dump.raw"
profile = "Win7SP1x64"
analyze_registry(memory_dump, profile)
```

Neste código:

- Usamos o comando `printkey` do Volatility para listar as entradas de execução automática no registro do Windows.
- Procuramos por padrões que possam indicar programas maliciosos, como nomes de programas desconhecidos ou suspeitos.
- Exibimos as chaves encontradas e destacamos aquelas que podem ser maliciosas.

## **Automatizando a Análise Completa da Memória**

Agora que temos scripts para analisar processos, conexões de rede e chaves de registro, podemos combiná-los para automatizar a análise completa de um dump de memória. Abaixo está um exemplo de script Python que executa todas as etapas mencionadas anteriormente, permitindo a análise automatizada de diferentes aspectos da memória:

```python
import os
import re

def analyze_processes(memory_dump, profile):
    print("[*] Analisando processos...")
    command = f"volatility -f {memory_dump} --profile={profile} pslist"
    process_output = os.popen(command).read()
    print(process_output)

    suspicious_processes = re.findall(r"(C:\\Users\\.*\\Downloads\\|C:\\Windows\\Temp\\).*", process_output)
    if suspicious_processes:
        print("[!] Processos suspeitos encontrados:")
        for process in suspicious_processes:
            print(process)
    else:
        print("[*] Nenhum processo suspeito encontrado.")

def analyze_network_connections(memory_dump, profile):
    print("[*] Analisando conexões de rede...")
    command = f"volatility -f {memory_dump} --profile={profile} netscan"
    network_output = os.popen(command).read()
    print(network_output)

    suspicious_ips = ["192.168.1.1", "10.0.0.1"]
    suspicious_connections = []
    for line in network_output.split("\n"):
        if any(ip not in line for ip in suspicious_ips):
            suspicious_connections.append(line)

    if suspicious_connections:
        print("[!] Conexões suspeitas encontradas:")
        for connection in suspicious_connections:
            print(connection)
    else:
        print("[*] Nenhuma conexão suspeita encontrada.")

def analyze_registry(memory_dump, profile):
    print("[*] Analisando chaves de execução automática no registro...")
    command = f"volatility -f {memory_dump} --profile={profile} printkey -K 'Software\\Microsoft\\Windows\\CurrentVersion\\Run'"
    registry_output = os.popen(command).read()
    print(registry_output)

    suspicious_entries = []
    for line in registry_output.split("\n"):
        if "malware" in line.lower() or "unknown_program" in line.lower():
            suspicious_entries.append(line)

    if suspicious_entries:
        print("[!] Entradas suspeitas encontradas no registro:")
        for entry in suspicious_entries:
            print(entry)
    else:
        print("[*] Nenhuma entrada suspeita encontrada no registro.")

def full_memory_analysis(memory_dump, profile):
    analyze_processes(memory_dump, profile)
    analyze_network_connections(memory_dump, profile)
    analyze_registry(memory_dump, profile)

# Exemplo de uso
memory_dump = "memory_dump.raw"
profile = "Win7SP1x64"
full_memory_analysis(memory_dump, profile)
```

Neste script:

- **`analyze_processes()`**: Analisa os processos em execução no dump de memória e destaca aqueles que podem ser suspeitos.
- **`analyze_network_connections()`**: Lista conexões de rede e destaca conexões para IPs externos ou desconhecidos.
- **`analyze_registry()`**: Verifica o registro do Windows em busca de chaves de execução automática maliciosas.
- **`full_memory_analysis()`**: Combina todas as análises em uma única função que executa todas as verificações.

### **Conclusão**

Neste capítulo, vimos como usar o Volatility para realizar uma análise forense de memória, automatizando várias tarefas importantes com Python. Aprendemos a listar processos, verificar conexões de rede e analisar chaves de registro para identificar possíveis sinais de atividades maliciosas.

Automatizar a análise de memória permite que você processe rapidamente grandes volumes de dados e identifique potenciais ameaças de forma mais eficiente. Essas técnicas são especialmente úteis em investigações forenses de incidentes de segurança, onde a velocidade e precisão na análise podem fazer a diferença.

Nos próximos capítulos, continuaremos a explorar outras técnicas avançadas de análise e exploração de sistemas.
