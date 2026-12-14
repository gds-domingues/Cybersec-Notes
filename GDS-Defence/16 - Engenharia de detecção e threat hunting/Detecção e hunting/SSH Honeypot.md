---
tipo: projeto
notion_id: 1c3b843c69aa81138c3aca144fc8b475
fonte_url: https://app.notion.com/p/1c3b843c69aa81138c3aca144fc8b475
titulo_original: SSH Honeypot
caminho_original:
- GDS Defence
- Conteúdo
- Projetos
- Projetos
tags_originais:
- Python tool
ultima_edicao_origem: '2025-03-27T17:38:26.284Z'
tags:
- area/engenharia-de-deteccao-e-threat-hunting
- tipo/projeto
- github/revisado
- origem/github
- github/repositorio
- tema/telemetria
- github/em-colecao
- origem/gds-defence
- tema/deteccao-e-hunting
- tecnologia/python
- tema/protocolos-de-rede
estado_importacao: integral
cobertura_conteudo: completa
responsavel: gds_area_16
estado_pendencia: sem_pendencias_identificadas
pendencias: []
github_id: '749578745'
github_repositorio: GDS-Honeypot
github_conta: gds-domingues
github_url: https://github.com/gds-domingues/GDS-Honeypot
github_fork: false
github_visibilidade: publico
github_branch: main
github_commit: 0396f4f7b1ca6be40c6fa1f66b4629257214c417
github_data_commit: '2024-08-19'
github_consulta: '2026-12-13'
github_licenca: MIT
github_linguagem: Python
github_vinculo: escopo_parcial
github_tema: Detecção
github_recuperado: false
github_colecoes:
- Cybersec-Tools
- Cybersec-Notes
aliases:
- GDS-Honeypot
github_codigo: referencia
github_verificado_em: '2026-12-13'
github_associacao_revisada: true
---
# SSH Honeypot

<!-- github-gds -->
## Projeto no GitHub

O repositório descreve um honeypot SSH didático. Nesta trilha, o interesse é interpretar eventos simulados e distinguir um registro de tentativa de uma confirmação de acesso.

[gds-domingues/GDS-Honeypot](https://github.com/gds-domingues/GDS-Honeypot) · [Documentação da revisão](https://github.com/gds-domingues/GDS-Honeypot/blob/0396f4f7b1ca6be40c6fa1f66b4629257214c417/README.md) · [Revisão 0396f4f7](https://github.com/gds-domingues/GDS-Honeypot/commit/0396f4f7b1ca6be40c6fa1f66b4629257214c417)

Ramo **main** · Commit de **19/08/2024** · Linguagem principal **Python** · Licença **MIT**.

**Revisão da associação em 13/12/2026** · A documentação descreve o mesmo tema. Os seis blocos didáticos não reproduzem o arquivo integral pelo hash. A parte que registra credenciais ficou fora da sincronização. [[90 - Manutenção/Sincronização GitHub e Obsidian|Ver critérios da comparação]].

Também aparece em [[00 - Início e mapas/Projetos/Ferramentas de Cibersegurança|Cybersec-Tools]] em `GDS-Honeypot` e [[00 - Início e mapas/Projetos/Notas da Faculdade de Segurança da Informação|Cybersec-Notes]] em `Projetos/GDS-Honeypot`. A comparação entre coleções considera os identificadores dos arquivos de código na data da consulta.

### Prática sugerida

Desenhe uma ficha de evento fictício sem senhas nem identificadores reais. Justifique quais campos são necessários para uma análise posterior.

**Entrega** · Um esquema de registro com horário, origem fictícia, desfecho, prazo de retenção e campos que devem ficar de fora.

### Conexões para estudar

- **Leitura** · [[16 - Engenharia de detecção e threat hunting/Cursos/Google Cybersecurity/06 - Detecção e resposta/Módulo I/Overview of SIEM technology|Overview of SIEM technology]]
- **Complemento** · [[15 - Blue Team e operações de segurança/Trabalhos acadêmicos/Gestão de vulnerabilidades com HIDS e SIEM/AT - Planejamento de um SIEM|Planejamento de um SIEM]]
- **Projetos relacionados** · [[16 - Engenharia de detecção e threat hunting/Telemetria e logs/Log Analysis|Log-Analyzer]] · [[02 - Redes e telecomunicações/Projetos/Network Scanner|Network-Scanner]]
- **Simulação fictícia** · [Dois segundos fora da janela](https://gds-defence-labs.booships.chatgpt.site/#lab/vpn)

[[00 - Início e mapas/Projetos|Índice de projetos]] · [[00 - Início e mapas/Projetos do GitHub.base|Base do GitHub]] · [[16 - Engenharia de detecção e threat hunting/Mapa - Engenharia de detecção e threat hunting|Mapa da área]] · [[16 - Engenharia de detecção e threat hunting/Detecção e hunting/Mapa mental - Detecção e hunting|Mapa da pasta]]
<!-- fim-github-gds -->


```py
# Gabriel Domingues Silva
# gabriel.domingues.silva@usp.br
# github.com/gds-domingues

# This is a simple SSH Honeypot that listens for incoming connections and prints the username and password for demonstration purposes.

# Importing Libraries
import socket
import paramiko
import threading

# Custom SSH server class that extends paramiko.ServerInterface
class SSHServer(paramiko.ServerInterface):
    def check_auth_password(self, username: str, password: str) -> int:
        # Print the username and password for demonstration purposes
        print(f"{username} : {password}")
        # Always return AUTH_FAILED for simplicity, you may implement proper authentication logic here
        return paramiko.AUTH_FAILED

# Function to handle incoming connections
def handle_connection(client_sock):
    # Create a new Transport object for the connection
    transport = paramiko.Transport(client_sock)
    
    # Load the server's private key for authentication
    server_key = paramiko.RSAKey.from_private_key_file('key')
    
    # Add the server's key to the transport
    transport.add_server_key(server_key)
    
    # Create an instance of the custom SSHServer class
    ssh = SSHServer()
    
    # Start the SSH server on the transport
    transport.start_server(server=ssh)

# Main function to run the SSH server
def main():
    # Create a TCP socket for the server
    server_sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    
    # Set socket option to allow reusing the address
    server_sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    
    # Bind the socket to the specified address and port
    server_sock.bind(('', 2222))
    
    # Listen for incoming connections with a backlog of 223
    server_sock.listen(223)

    # Main server loop
    while True:
        # Accept an incoming connection
        client_sock, addr = server_sock.accept()
        
        # Print a message indicating a successful connection
        print(f"Connected to {addr}")
        
        # Create a new thread to handle the connection
        client_thread = threading.Thread(target=handle_connection, args=(client_sock,))
        client_thread.start()

# Entry point of the script
if __name__ == '__main__':
    main()

"""
This code sets up a simple SSH server using the Paramiko library. 
It listens on port 2222 for incoming connections and, for each connection, 
spawns a new thread to handle the SSH communication. 
The authentication logic is minimal, printing the provided username and password 
for demonstration purposes and always returning paramiko.AUTH_FAILED.
"""
```

1. Import necessary modules:

```py
import socket
import paramiko
import threading
```

- <b><code>socket</code></b>: Provides low-level networking support and is used for creating sockets.
- <b><code>paramiko</code></b>: Implements the SSH protocol and is used for SSH server and client functionality.
- <b><code>threading</code></b>: Enables the creation and management of threads for concurrent execution.

1. Define a custom SSH server class:

```py
class SSHServer(paramiko.ServerInterface):
    def check_auth_password(self, username: str, password: str) -> int:
        print(f"{username} : {password}")
        return paramiko.AUTH_FAILED
```

- <b><code>SSHServer</code></b> is a subclass of <b><code>paramiko.ServerInterface</code></b>, providing a custom implementation of the server-side SSH protocol.
- The <b><code>check_auth_password</code></b> method is called during the authentication process, and in this example, it prints the provided username and password and returns <b><code>paramiko.AUTH_FAILED</code></b> (authentication failure).

1. Create a function to handle incoming connections:

```py
def handle_connection(client_sock):
    transport = paramiko.Transport(client_sock)
    server_key = paramiko.RSAKey.from_private_key_file('key')
    transport.add_server_key(server_key)
    ssh = SSHServer()
    transport.start_server(server=ssh)
```

- <b><code>handle_connection</code></b> is responsible for setting up the SSH connection when a client connects.
- It creates a <b><code>paramiko.Transport</code></b> object using the provided socket (<b><code>client_sock</code></b>).
- Loads the server's private key from the file 'key'.
- Adds the server's key to the transport.
- Instantiates the custom <b><code>SSHServer</code></b> class.
- Starts the SSH server on the transport.

1. Define the main function:

```py
def main():
    server_sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server_sock.bind(('', 2222))
    server_sock.listen(223)

    while True:
        client_sock, addr = server_sock.accept()
        print(f"Connected to {addr}")
        client_thread = threading.Thread(target=handle_connection, args=(client_sock,))
        client_thread.start()
```

- <b><code>main</code></b> is the main entry point of the script.
- Creates a TCP socket (<b><code>server_sock</code></b>) using IPv4 and TCP.
- Sets a socket option to allow reusing the address to avoid issues when restarting the script.
- Binds the socket to the specified address ('' for all available interfaces) and port 2222.
- Listens for incoming connections with a backlog of 223.
- Enters into a continuous loop to accept incoming connections.
- When a connection is accepted, it prints a message indicating the connection and starts a new thread (<b><code>client_thread</code></b>) to handle the connection using the <b><code>handle_connection</code></b> function.

1. Execute the script when it's run as the main program:

```py
if __name__ == '__main__':
    main()
```

- This block ensures that the <b><code>main</code></b> function is only executed if the script is run directly (not imported as a module).

## Propriedades no Notion

- **Tags** — ["Python tool"]

Área: [[Mapa - Engenharia de detecção e threat hunting]]. [Original no Notion](https://app.notion.com/p/1c3b843c69aa81138c3aca144fc8b475)
