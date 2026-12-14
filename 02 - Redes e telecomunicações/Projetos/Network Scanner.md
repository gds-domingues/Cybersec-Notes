---
tipo: projeto
notion_id: 1c3b843c69aa814d8ab3ef126f9acddd
fonte_url: https://app.notion.com/p/1c3b843c69aa814d8ab3ef126f9acddd
titulo_original: Network Scanner
caminho_original:
- GDS Defence
- Conteúdo
- Projetos
- Projetos
tags_originais:
- Python tool
ultima_edicao_origem: '2025-03-27T17:38:26.284Z'
tags:
- area/redes-e-telecomunicacoes
- tipo/projeto
- github/revisado
- origem/github
- github/repositorio
- tema/protocolos-de-rede
- tema/redes
- github/em-colecao
- origem/gds-defence
- tecnologia/python
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Projetos/Projetos/Network Scanner 1c3b843c69aa814d8ab3ef126f9acddd.md
cobertura_conteudo: completa
responsavel: gds_area_02
estado_pendencia: sem_pendencias_identificadas
pendencias: []
github_id: '753661062'
github_repositorio: Network-Scanner
github_conta: gds-domingues
github_url: https://github.com/gds-domingues/Network-Scanner
github_fork: false
github_visibilidade: publico
github_branch: main
github_commit: 794834b4a76f0d6668433d558eae5f817ca932cf
github_data_commit: '2024-08-19'
github_consulta: '2026-12-13'
github_licenca: MIT
github_linguagem: Python
github_vinculo: codigo_coincidente
github_tema: Redes
github_recuperado: false
github_colecoes:
- Cybersec-Tools
- Cybersec-Notes
aliases:
- Network-Scanner
github_codigo: existente
github_verificado_em: '2026-12-13'
github_associacao_revisada: true
---
# Network Scanner

<!-- github-gds -->
## Projeto no GitHub

Projeto de redes voltado à observação de endereços e serviços. A conexão com a base é o inventário defensivo e a qualidade da documentação de ativos.

[gds-domingues/Network-Scanner](https://github.com/gds-domingues/Network-Scanner) · [Documentação da revisão](https://github.com/gds-domingues/Network-Scanner/blob/794834b4a76f0d6668433d558eae5f817ca932cf/README.md) · [Revisão 794834b4](https://github.com/gds-domingues/Network-Scanner/commit/794834b4a76f0d6668433d558eae5f817ca932cf)

Ramo **main** · Commit de **19/08/2024** · Linguagem principal **Python** · Licença **MIT**.

**Revisão da associação em 13/12/2026** · Um bloco preexistente coincide com o identificador de conteúdo do arquivo no GitHub após normalizar as quebras de linha. Não foi preciso inserir uma segunda cópia. [[90 - Manutenção/Sincronização GitHub e Obsidian|Ver critérios da comparação]].

Também aparece em [[00 - Início e mapas/Projetos/Ferramentas de Cibersegurança|Cybersec-Tools]] em `Network-Scanner` e [[00 - Início e mapas/Projetos/Notas da Faculdade de Segurança da Informação|Cybersec-Notes]] em `Projetos/Network-Scanner`. A comparação entre coleções considera os identificadores dos arquivos de código na data da consulta.

### Prática sugerida

Compare dois inventários fictícios já fornecidos. Classifique as diferenças por responsável, autorização de mudança e qualidade dos dados.

**Entrega** · Uma lista de divergências com identificador fictício, serviço esperado, justificativa e responsável pela conferência.

### Conexões para estudar

- **Leitura** · [[16 - Engenharia de detecção e threat hunting/Cursos/Google Cybersecurity/03 - Redes/Módulo II/Common network protocols|Common network protocols]]
- **Complemento** · [[15 - Blue Team e operações de segurança/Trabalhos acadêmicos/Gestão de vulnerabilidades com HIDS e SIEM/AT - Planejamento de um SIEM|Planejamento de um SIEM]]
- **Projetos relacionados** · [[16 - Engenharia de detecção e threat hunting/Detecção e hunting/SSH Honeypot|GDS-Honeypot]] · [[16 - Engenharia de detecção e threat hunting/Telemetria e logs/Log Analysis|Log-Analyzer]]

[[00 - Início e mapas/Projetos|Índice de projetos]] · [[00 - Início e mapas/Projetos do GitHub.base|Base do GitHub]] · [[02 - Redes e telecomunicações/Mapa - Redes e telecomunicações|Mapa da área]] · [[02 - Redes e telecomunicações/Projetos/Mapa mental - Projetos|Mapa da pasta]]
<!-- fim-github-gds -->


Tags: Python tool

This script allows users to perform network scanning by specifying the target IP address or range and the ports to scan. It provides flexibility in output format (JSON or CSV) and handles various aspects of the scanning process, including sending packets, receiving responses, and saving results.

Code:

```python
# Importing necessary libraries
import scapy.all as scapy  # Importing Scapy for network scanning
import argparse  # Importing argparse for command-line argument parsing
import json  # Importing json for JSON file handling

def get_arguments():
    # Setting up command-line argument parser
    parser = argparse.ArgumentParser(description="Network Scanner")
    parser.add_argument("target", help="Target IP address or range (CIDR notation)")
    parser.add_argument("-p", "--ports", default="1-1024", help="Ports to scan (default: 1-1024)")
    parser.add_argument("-o", "--output", choices=["json", "csv"], help="Output format (json/csv)")
    return parser.parse_args()

def scan_port(ip, port):
    try:
        # Attempting to scan a specific port on the target IP
        print(f"Scanning port {port} on {ip}")
        src_port = 12345  # Source port for sending packets
        response = scapy.sr1(scapy.IP(dst=ip)/scapy.TCP(sport=src_port, dport=port, flags="S"), timeout=1, verbose=False)
        print(f"Response: {response}")  # Debugging: Printing the response
        if response and response.haslayer(scapy.TCP):
            print(f"Port {port} is open on {ip}")
            return port, True  # Returning port number and True if open
        else:
            print(f"Port {port} is closed on {ip}")
            return port, False  # Returning port number and False if closed
    except Exception as e:
        print(f"Error scanning port {port} on {ip}: {e}")
        return port, False  # Returning port number and False if error occurs

def scan_host(ip, ports):
    # Scanning open ports on a specific host
    print(f"Scanning ports on host {ip}")
    open_ports = []
    for port in range(ports[0], ports[1] + 1):
        result = scan_port(ip, port)
        if result[1]:
            open_ports.append(result[0])
    print(f"Open ports on host {ip}: {open_ports}")
    return {ip: open_ports}  # Returning a dictionary with host IP and open ports

def scan_network(target, ports_range):
    # Scanning the entire network to find active hosts and open ports
    interface = "Ethernet"  # Network interface to use for scanning
    print("Scanning network...")
    hosts = scapy.ARP(pdst=target)
    answered_list = scapy.srp(hosts, timeout=60, iface=interface, verbose=False)[0]
    print("ARP responses:", answered_list)  # Debugging: Printing the list of ARP responses

    scan_results = {}
    for element in answered_list:
        ip = element[1].psrc
        try:
            scan_results.update(scan_host(ip, ports_range))
        except Exception as e:
            print(f"Error scanning {ip}: {e}")

    print("Scan completed.")
    return scan_results  # Returning a dictionary with scan results

def main():
    # Main function to execute the network scanning process
    args = get_arguments()
    target = args.target
    ports_range = list(map(int, args.ports.split("-")))

    print(f"Scanning target: {target}")
    print(f"Scanning ports: {ports_range[0]}-{ports_range[1]}")
    print(f"Output format: {args.output}")

    scan_results = scan_network(target, ports_range)
    print("Scan results:", scan_results)  # Debugging: Printing the scan results

    if args.output == "json":
        # Saving scan results to a JSON file
        with open("scan_results.json", "w") as file:
            json.dump(scan_results, file, indent=4)
        print("Results saved to 'scan_results.json'")
    elif args.output == "csv":
        # Saving scan results to a CSV file
        with open("scan_results.csv", "w") as file:
            for ip, ports in scan_results.items():
                file.write(f"{ip},{','.join(map(str, ports))}\n")
        print("Results saved to 'scan_results.csv'")
    else:
        # Printing scan results to the terminal
        for ip, ports in scan_results.items():
            print(f"IP: {ip}\tOpen Ports: {', '.join(map(str, ports))}")

if __name__ == "__main__":
    main()
```

The code explanation:

1. **Importing Libraries**:
    - **`scapy.all as scapy`**: This line imports the Scapy library, which is a powerful tool for network scanning and manipulation of network packets. The **`as scapy`** part aliases the library to **`scapy`**, making it easier to reference its functions and classes throughout the code.
    - **`argparse`**: Here, the argparse module is imported from Python's standard library. It allows the script to parse command-line arguments in a structured and convenient way.
    - **`json`**: The json module is imported, enabling the script to handle JSON data, including serialization and deserialization.
2. **Defining `get_arguments()` Function**:
    - This function sets up an ArgumentParser object to parse command-line arguments.
    - **`ArgumentParser(description="Network Scanner")`**: Creates an ArgumentParser object with a description indicating that it's for a network scanner.
    - **`add_argument()`**: This method defines the command-line arguments that the script expects. It specifies the target IP address or range, ports to scan, and output format.
    - **`parse_args()`**: Finally, the function parses the provided arguments and returns them for further use in the script.

```python
def get_arguments():
    # Setting up command-line argument parser
    parser = argparse.ArgumentParser(description="Network Scanner")
    parser.add_argument("target", help="Target IP address or range (CIDR notation)")
    parser.add_argument("-p", "--ports", default="1-1024", help="Ports to scan (default: 1-1024)")
    parser.add_argument("-o", "--output", choices=["json", "csv"], help="Output format (json/csv)")
    return parser.parse_args()
```

1. **Defining `scan_port(ip, port)` Function**:
    - This function scans a specific port on a given IP address.
    - It constructs a TCP SYN packet using Scapy, a powerful packet manipulation tool.
    - The **`scapy.sr1()`** function sends the packet and waits for a response with a timeout of 1 second.
    - If a response is received and it contains a TCP layer, indicating that the port is open, the function returns the port number and True. Otherwise, it returns the port number and False.

```python
def scan_port(ip, port):
    try:
        # Scanning port using TCP SYN packet
        response = scapy.sr1(scapy.IP(dst=ip)/scapy.TCP(dport=port, flags="S"), timeout=1, verbose=False)
        if response and response.haslayer(scapy.TCP):
            return port, True  # Port is open
        else:
            return port, False  # Port is closed
    except Exception as e:
        print(f"Error scanning port {port} on {ip}: {e}")
        return port, False
```

1. **Defining `scan_network(target, ports_range)` Function**:
    - This function performs a network scan to find active hosts and open ports within the specified target range.
    - It constructs an ARP request packet using Scapy to discover hosts within the target network.
    - The **`scapy.srp()`** function sends the ARP request and receives responses, indicating active hosts on the network.
    - For each active host, the function calls the **`scan_host()`** function to scan for open ports.
    - Finally, it returns a dictionary containing the scan results, with host IPs as keys and lists of open ports as values.

```python
def scan_network(target, ports_range):
    interface = "Ethernet"  # Network interface to use for scanning
    print("Scanning network...")
    # Constructing ARP request packet
    hosts = scapy.ARP(pdst=target)
    # Sending ARP request and receiving responses
    answered_list = scapy.srp(hosts, timeout=60, iface=interface, verbose=False)[0]
    scan_results = {}
    for element in answered_list:
        ip = element[1].psrc
        scan_results.update(scan_host(ip, ports_range))  # Scan open ports on each host
    print("Scan completed.")
    return scan_results
```

1. **Defining `main()` Function**:
    - This function serves as the entry point for the script and orchestrates the entire network scanning process.
    - It first parses command-line arguments using the **`get_arguments()`** function.
    - Then, it calls the **`scan_network()`** function to perform the network scan based on the provided target and ports range.
    - Depending on the specified output format (JSON or CSV), the function saves the scan results to files or prints them to the terminal.

```python
def main():
    args = get_arguments()
    target = args.target
    ports_range = list(map(int, args.ports.split("-")))
    scan_results = scan_network(target, ports_range)
    if args.output == "json":
        with open("scan_results.json", "w") as file:
            json.dump(scan_results, file, indent=4)
    elif args.output == "csv":
        with open("scan_results.csv", "w") as file:
            for ip, ports in scan_results.items():
                file.write(f"{ip},{','.join(map(str, ports))}\n")
    else:
        for ip, ports in scan_results.items():
            print(f"IP: {ip}\tOpen Ports: {', '.join(map(str, ports))}")

if __name__ == "__main__":
    main()
```

This breakdown explains how each part of the code contributes to the network scanning process, from parsing command-line arguments to processing scan results.
