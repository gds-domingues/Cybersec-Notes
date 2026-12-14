---
tipo: referência
notion_id: 1c3b843c69aa81488058c46336383ac3
fonte_url: https://app.notion.com/p/1c3b843c69aa81488058c46336383ac3
titulo_original: Capítulo 3 - Interagindo com a Rede
caminho_original:
- GDS Defence
- Conteúdo
- 'Biblioteca '
- Biblioteca
- Black Hat Python
- Capítulos
tags_originais: []
ultima_edicao_origem: '2025-03-27T17:46:52.324Z'
tags:
- area/programacao-e-automacao
- tipo/referencia
- origem/gds-defence
- estudo/capitulo
- tema/linguagens-e-algoritmos
- tecnologia/python
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Biblioteca/Biblioteca/Black Hat Python/Capítulos/Capítulo 3 - Interagindo com a Rede 1c3b843c69aa81488058c46336383ac3.md
cobertura_conteudo: completa
responsavel: gds_area_04
estado_pendencia: sem_pendencias_identificadas
pendencias: []
papel_estudo: capitulo
obra: Black Hat Python
capitulo: 3
ordem_leitura: 6
---
# 03 - Interagindo com a Rede

[[04 - Programação e automação/Livros/Black Hat Python/00 - Índice - Black Hat Python|Black Hat Python]]  ·  [[04 - Programação e automação/Livros/Black Hat Python/02 - Comunicando-se com a Rede|← Anterior]]  ·  [[04 - Programação e automação/Livros/Black Hat Python/04 - Usando Scapy para Enviar Pacotes|Próximo →]]

Capítulo: 3
Tópico: Comunicação

# **Capítulo 3. Interagindo com Redes**

Neste capítulo, daremos um passo além e aprenderemos a escrever scripts Python que interagem diretamente com os protocolos de rede mais comuns. Abordaremos tópicos como a criação de servidores e clientes TCP e UDP, manipulando conexões em ambos os lados da comunicação. Também exploraremos como interceptar e modificar pacotes HTTP e criar proxies de rede simples.

Ao final deste capítulo, você será capaz de:

- Criar servidores e clientes TCP e UDP.
- Interceptar e modificar conexões de rede.
- Desenvolver um proxy básico para manipulação de tráfego.

## **Criando Clientes e Servidores TCP**

Uma das tarefas mais comuns em redes é a construção de clientes e servidores TCP. Python facilita isso com o módulo `socket`. Vamos começar construindo um simples cliente e servidor TCP.

**Cliente TCP**

O exemplo abaixo mostra um cliente TCP que se conecta a um servidor e envia uma mensagem:

```python
import socket

def tcp_client():
    target_host = "www.google.com"
    target_port = 80

    # Criação de um socket
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    # Conectando ao servidor
    client.connect((target_host, target_port))

    # Enviando dados
    client.send(b"GET / HTTP/1.1\r\nHost: google.com\r\n\r\n")

    # Recebendo dados de resposta
    response = client.recv(4096)
    print(response.decode())

tcp_client()
```

Neste código:

- `socket.AF_INET` define que usaremos IPv4.
- `socket.SOCK_STREAM` define que usaremos TCP.
- `connect()` conecta ao servidor e `send()` envia a solicitação HTTP.
- `recv()` recebe a resposta do servidor e imprime o conteúdo.

## **Servidor TCP**

Agora, vejamos um servidor TCP simples que escuta em uma porta e responde a conexões:

```python
import socket
import threading

def handle_client(client_socket):
    # Exibe o que o cliente enviou
    request = client_socket.recv(1024)
    print(f"[*] Recebido: {request.decode()}")

    # Envia uma resposta
    client_socket.send(b"ACK")
    client_socket.close()

def tcp_server():
    bind_ip = "0.0.0.0"
    bind_port = 9999

    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind((bind_ip, bind_port))
    server.listen(5)

    print(f"[*] Escutando em {bind_ip}:{bind_port}")

    while True:
        client_socket, addr = server.accept()
        print(f"[*] Conexão aceita de: {addr[0]}:{addr[1]}")

        # Manipula a conexão do cliente em uma nova thread
        client_handler = threading.Thread(target=handle_client, args=(client_socket,))
        client_handler.start()

tcp_server()
```

Neste exemplo:

- Criamos um servidor que escuta em todas as interfaces (`0.0.0.0`) e na porta 9999.
- `bind()` e `listen()` preparam o servidor para aceitar conexões.
- `accept()` aguarda uma nova conexão e, quando uma é recebida, inicia uma nova thread para lidar com ela.
- A função `handle_client` exibe a mensagem recebida do cliente e envia uma resposta "ACK".

**Clientes e Servidores UDP**

Diferente do TCP, o UDP é um protocolo sem conexão. Isso significa que, ao usar UDP, não há garantias de que os pacotes chegarão ao destino. No entanto, o UDP é mais rápido e é ideal para aplicações que exigem menor latência. Vamos construir um simples cliente e servidor UDP.

**Cliente UDP**

Um cliente UDP é muito parecido com o cliente TCP, mas usa `SOCK_DGRAM` para criar um socket UDP:

```python
import socket

def udp_client():
    target_host = "127.0.0.1"
    target_port = 9999

    client = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

    client.sendto(b"Olá servidor UDP", (target_host, target_port))

    data, addr = client.recvfrom(4096)
    print(f"Recebido de {addr}: {data.decode()}")

udp_client()
```

## **Servidor UDP**

O servidor UDP também é semelhante ao servidor TCP, mas não precisa de `listen()` ou `accept()`:

```python
import socket

def udp_server():
    bind_ip = "0.0.0.0"
    bind_port = 9999

    server = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    server.bind((bind_ip, bind_port))

    print(f"[*] Servidor UDP escutando em {bind_ip}:{bind_port}")

    while True:
        data, addr = server.recvfrom(4096)
        print(f"[*] Recebido de {addr}: {data.decode()}")

        server.sendto(b"ACK UDP", addr)

udp_server()
```

Neste servidor UDP:

- `recvfrom()` recebe pacotes UDP do cliente e retorna os dados e o endereço de origem.
- `sendto()` envia uma resposta diretamente para o endereço de onde veio a mensagem.

**Construindo um Proxy de Rede Simples**

Um proxy de rede é uma ferramenta útil para redirecionar o tráfego entre um cliente e um servidor, permitindo que você visualize ou modifique o tráfego em trânsito. Aqui está um exemplo básico de um proxy TCP que pode redirecionar dados entre um cliente e um servidor:

```python
import sys
import socket
import threading

def hexdump(src, length=16):
    result = []
    digits = 4 if isinstance(src, str) else 2
    for i in range(0, len(src), length):
        s = src[i:i + length]
        hexa = ' '.join([f"{ord(x):02X}" for x in s])
        text = ''.join([x if 0x20 <= ord(x) < 0x7F else '.' for x in s])
        result.append(f"{i:04X}   {hexa:<{length * (digits + 1)}}   {text}")
    print('\n'.join(result))

def receive_from(connection):
    buffer = b""
    connection.settimeout(2)
    try:
        while True:
            data = connection.recv(4096)
            if not data:
                break
            buffer += data
    except:
        pass
    return buffer

def proxy_handler(client_socket, remote_host, remote_port):
    remote_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    remote_socket.connect((remote_host, remote_port))

    while True:
        local_buffer = receive_from(client_socket)
        if len(local_buffer):
            print("[*] Recebido do cliente:")
            hexdump(local_buffer)

            remote_socket.send(local_buffer)

        remote_buffer = receive_from(remote_socket)
        if len(remote_buffer):
            print("[*] Recebido do servidor:")
            hexdump(remote_buffer)

            client_socket.send(remote_buffer)

def tcp_proxy(local_host, local_port, remote_host, remote_port):
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind((local_host, local_port))
    server.listen(5)

    print(f"[*] Escutando em {local_host}:{local_port}")

    while True:
        client_socket, addr = server.accept()
        print(f"[*] Conexão recebida de {addr[0]}:{addr[1]}")

        proxy_thread = threading.Thread(
            target=proxy_handler,
            args=(client_socket, remote_host, remote_port)
        )
        proxy_thread.start()

tcp_proxy('127.0.0.1', 9999, 'www.google.com', 80)
```

Este proxy:

- Escuta em `local_host:local_port` e redireciona para `remote_host:remote_port`.
- Recebe dados do cliente, imprime o conteúdo em formato hexadecimal e os envia para o servidor.
- Recebe a resposta do servidor, imprime novamente o conteúdo e a envia de volta ao cliente.

**Conclusão**

Neste capítulo, aprendemos a criar clientes e servidores TCP e UDP e construímos um proxy básico para interceptar e modificar tráfego de rede. Essas técnicas são fundamentais para criar ferramentas de rede personalizadas, que você pode usar para explorar e analisar redes de maneira mais detalhada nos próximos capítulos.

Agora que você entende como interagir com redes usando Python, está preparado para se aprofundar em técnicas mais avançadas de comunicação e manipulação de tráfego de rede. Continue explorando para entender melhor o que está por vir!
