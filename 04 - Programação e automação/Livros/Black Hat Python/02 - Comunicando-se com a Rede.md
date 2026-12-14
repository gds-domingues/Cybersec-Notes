---
tipo: referência
notion_id: 1c3b843c69aa81b3892af8c5a5479fe2
fonte_url: https://app.notion.com/p/1c3b843c69aa81b3892af8c5a5479fe2
titulo_original: Capítulo 2 - Comunicando-se com a Rede
caminho_original:
- GDS Defence
- Conteúdo
- 'Biblioteca '
- Biblioteca
- Black Hat Python
- Capítulos
tags_originais: []
ultima_edicao_origem: '2025-03-27T17:46:52.323Z'
tags:
- area/programacao-e-automacao
- tipo/referencia
- origem/gds-defence
- estudo/capitulo
- tema/linguagens-e-algoritmos
- tecnologia/python
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Biblioteca/Biblioteca/Black Hat Python/Capítulos/Capítulo 2 - Comunicando-se com a Rede 1c3b843c69aa81b3892af8c5a5479fe2.md
cobertura_conteudo: completa
responsavel: gds_area_04
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
papel_estudo: capitulo
obra: Black Hat Python
capitulo: 2
ordem_leitura: 4
---
# 02 - Comunicando-se com a Rede

[[04 - Programação e automação/Livros/Black Hat Python/00 - Índice - Black Hat Python|Black Hat Python]]  ·  [[04 - Programação e automação/Livros/Black Hat Python/01 - Configurando o Seu Ambiente Python|← Anterior]]  ·  [[04 - Programação e automação/Livros/Black Hat Python/03 - Interagindo com a Rede|Próximo →]]

Capítulo: 2
Tópico: Comunicação

# **Capítulo 2. Comunicando-se com a Rede**

Neste capítulo, vamos nos aprofundar em um dos principais aspectos do hacking: comunicação com a rede. Ser capaz de criar, modificar e analisar pacotes de rede é essencial para um hacker que deseja construir suas próprias ferramentas. Python oferece uma série de bibliotecas para manipulação de redes, sendo que neste capítulo exploraremos o uso de *raw sockets* e bibliotecas como `socket` para criar nossos próprios scripts.

Ao final deste capítulo, você será capaz de:

- Criar um *sniffer* de pacotes.
- Implementar um scanner de portas simples.
- Manipular pacotes TCP e ICMP diretamente.
- Entender melhor como o Python pode ser usado para criar ferramentas que interajam com a camada de rede.

## **Introdução aos *Raw Sockets***

Um *raw socket* permite que você crie e manipule pacotes diretamente na camada de rede. Diferentemente de um *socket* comum, que está associado a um protocolo específico, como TCP ou UDP, um *raw socket* dá a você a capacidade de criar e enviar pacotes "crus" sem qualquer processamento adicional.

Vamos começar criando um *sniffer* de pacotes básico que funcionará em sistemas Linux. Isso nos permitirá capturar e visualizar tráfego de rede de forma simples, utilizando Python.

> Nota: Raw sockets exigem privilégios de root, então certifique-se de que você está executando seus scripts Python com permissões adequadas.
> 

## **Construindo um Sniffer de Pacotes**

Para capturar pacotes de rede, vamos usar a biblioteca `socket` do Python. O exemplo a seguir cria um *sniffer* simples que captura pacotes de qualquer protocolo:

```python
import socket

# Cria um socket de captura
sniffer = socket.socket(socket.AF_INET, socket.SOCK_RAW, socket.IPPROTO_IP)
sniffer.bind(("192.168.0.1", 0))

# Inclui o cabeçalho IP nos pacotes capturados
sniffer.setsockopt(socket.IPPROTO_IP, socket.IP_HDRINCL, 1)

# Coloca a interface em modo promíscuo (apenas no Windows)
# sniffer.ioctl(socket.SIO_RCVALL, socket.RCVALL_ON)

# Captura um único pacote
print(sniffer.recvfrom(65565))
```

Neste script:

- Usamos `socket.AF_INET` para especificar que estamos usando IPv4.
- `socket.SOCK_RAW` cria um *raw socket*, permitindo que recebamos pacotes diretamente da camada de rede.
- `socket.IPPROTO_IP` captura todos os pacotes IP.
- `bind()` define o endereço IP local a ser usado para captura.
- `setsockopt()` com `IP_HDRINCL` garante que os cabeçalhos IP sejam incluídos nos pacotes capturados.

O script captura e exibe o conteúdo de um pacote, permitindo que você veja os dados brutos trafegando pela rede. Caso esteja usando o Windows, será necessário habilitar o modo promíscuo da interface, conforme indicado no comentário

## **Capturando Pacotes no Linux**

Se você estiver usando o Linux, não precisará ajustar sua interface para o modo promíscuo, já que a maioria das distribuições faz isso automaticamente ao criar um *raw socket*. Caso contrário, você pode usar o comando `ifconfig` para colocar a interface de rede em modo promíscuo manualmente:

```bash
root@kali:~# ifconfig eth0 promisc
```

Isso permite que a interface de rede capture todos os pacotes que passam, não apenas aqueles destinados a ela.

## **Analisando Pacotes Capturados**

Nosso *sniffer* inicial é funcional, mas ainda falta uma análise detalhada dos pacotes recebidos. Vamos melhorar isso criando um analisador simples para os cabeçalhos IP. O exemplo abaixo mostra como decodificar os cabeçalhos IP de um pacote capturado:

```python
import socket
import struct

# Cria um socket de captura
sniffer = socket.socket(socket.AF_INET, socket.SOCK_RAW, socket.IPPROTO_IP)
sniffer.bind(("192.168.0.1", 0))

# Inclui o cabeçalho IP nos pacotes capturados
sniffer.setsockopt(socket.IPPROTO_IP, socket.IP_HDRINCL, 1)

# Função para decodificar o cabeçalho IP
def ip_header(data):
    header = struct.unpack('!BBHHHBBH4s4s', data[:20])
    return {
        'version': header[0] >> 4,
        'header_length': header[0] & 0xF,
        'ttl': header[5],
        'protocol': header[6],
        'source_address': socket.inet_ntoa(header[8]),
        'destination_address': socket.inet_ntoa(header[9])
    }

# Captura e analisa um pacote
packet = sniffer.recvfrom(65565)[0]
ip_info = ip_header(packet)
print(f"Versão: {ip_info['version']} TTL: {ip_info['ttl']}")
print(f"Origem: {ip_info['source_address']} Destino: {ip_info['destination_address']}")
```

Neste código:

- A função `ip_header` usa `struct.unpack` para decodificar o cabeçalho IP.
- Usamos `socket.inet_ntoa` para converter os endereços IP do formato binário para uma string legível.

**Construindo um Scanner de Portas**

Outra ferramenta essencial para qualquer pentester é um scanner de portas, que permite verificar quais portas estão abertas em um host de destino. Vamos criar um scanner básico que verifica se uma porta está aberta usando o módulo `socket` do Python:

```python
import socket

def scan_port(ip, port):
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(1)
        sock.connect((ip, port))
        print(f"Porta {port} aberta")
    except:
        print(f"Porta {port} fechada")
    finally:
        sock.close()

# Varre as portas de 1 a 1024
for port in range(1, 1025):
    scan_port('192.168.0.1', port)
```

Neste script:

- Usamos `socket.AF_INET` e `socket.SOCK_STREAM` para criar um socket TCP.
- A função `scan_port` tenta se conectar à porta especificada. Se a conexão for bem-sucedida, a porta está aberta.
- Ajustamos `settimeout` para garantir que o programa não fique preso em uma única porta.

## **Manipulando Pacotes ICMP**

O protocolo ICMP é usado principalmente para enviar mensagens de erro e é a base do comando `ping`. Podemos criar nosso próprio *ping* usando pacotes ICMP. Abaixo, um exemplo de como criar um *ping* customizado:

```python
import socket
import os
import struct
import time

def checksum(source_string):
    count_to = (len(source_string) // 2) * 2
    count = 0
    sum = 0
    while count < count_to:
        this_val = source_string[count + 1] * 256 + source_string[count]
        sum = sum + this_val
        sum = sum & 0xffffffff
        count = count + 2

    if count_to < len(source_string):
        sum = sum + source_string[len(source_string) - 1]
        sum = sum & 0xffffffff

    sum = (sum >> 16) + (sum & 0xffff)
    sum = sum + (sum >> 16)
    answer = ~sum
    answer = answer & 0xffff
    answer = answer >> 8 | (answer << 8 & 0xff00)
    return answer

def create_icmp_packet():
    header = struct.pack('bbHHh', 8, 0, 0, 1, 1)
    data = struct.pack('d', time.time())
    my_checksum = checksum(header + data)
    header = struct.pack('bbHHh', 8, 0, socket.htons(my_checksum), 1, 1)
    return header + data

def ping(host):
    icmp = socket.getprotobyname("icmp")
    sock = socket.socket(socket.AF_INET, socket.SOCK_RAW, icmp)
    packet = create_icmp_packet()
    sock.sendto(packet, (host, 1))
    print(f"Ping enviado para {host}")

ping('8.8.8.8')
```

Este script cria um pacote ICMP tipo 8 (solicitação de *ping*) e o envia para o endereço IP especificado:

- A função `checksum` calcula a soma de verificação (checksum) do pacote ICMP, necessária para o protocolo.
- `create_icmp_packet` constrói o cabeçalho e o corpo do pacote ICMP.
- `ping` envia o pacote para o destino usando um *raw socket*.

**Conclusão**

Neste capítulo, cobrimos os conceitos fundamentais para trabalhar com *raw sockets* e manipulação de pacotes em Python. Aprendemos a capturar pacotes de rede, criar um scanner de portas e construir um comando de *ping* personalizado. Essas habilidades são a base para desenvolver ferramentas de rede mais sofisticadas nos próximos capítulos, onde exploraremos técnicas de análise de tráfego e desenvolvimento de ferramentas para testes de penetração.

Agora que você tem uma compreensão sólida de como criar e manipular pacotes de rede em Python, nos próximos capítulos, você estará preparado para construir ferramentas que podem explorar e analisar redes de forma mais profunda.
