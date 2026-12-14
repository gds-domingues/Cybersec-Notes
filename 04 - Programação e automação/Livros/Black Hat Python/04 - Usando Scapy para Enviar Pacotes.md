---
tipo: referência
notion_id: 1c3b843c69aa81ec9684cdb81f43d7e0
fonte_url: https://app.notion.com/p/1c3b843c69aa81ec9684cdb81f43d7e0
titulo_original: Capítulo 4  - Usando Scapy para Enviar Pacotes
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
- estudo/capitulo
- tema/linguagens-e-algoritmos
- tecnologia/python
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Biblioteca/Biblioteca/Black Hat Python/Capítulos/Capítulo 4 - Usando Scapy para Enviar Pacotes 1c3b843c69aa81ec9684cdb81f43d7e0.md
cobertura_conteudo: completa
responsavel: gds_area_04
estado_pendencia: sem_pendencias_identificadas
pendencias: []
areas_de_origem:
- 02 - Redes e telecomunicações
papel_estudo: capitulo
obra: Black Hat Python
capitulo: 4
areas_relacionadas:
- area/redes-e-telecomunicacoes
ordem_leitura: 8
---
# 04 - Usando Scapy para Enviar Pacotes

[[04 - Programação e automação/Livros/Black Hat Python/00 - Índice - Black Hat Python|Black Hat Python]]  ·  [[04 - Programação e automação/Livros/Black Hat Python/03 - Interagindo com a Rede|← Anterior]]  ·  [[04 - Programação e automação/Livros/Black Hat Python/05 - Scrapping Websites com Python|Próximo →]]

Capítulo: 4
Tópico: Comunicação

# **Capítulo 4. Usando Scapy para Enviar Pacotes**

Neste capítulo, vamos explorar uma das bibliotecas Python mais poderosas para a manipulação de pacotes de rede: o *Scapy*. O *Scapy* permite que você envie, capture e manipule pacotes de diversos protocolos de rede de forma simples e flexível. É uma ferramenta essencial para qualquer pentester que deseja criar suas próprias ferramentas de rede e explorar o tráfego de forma mais profunda.

Ao final deste capítulo, você será capaz de:

- Usar o *Scapy* para criar e enviar pacotes de rede.
- Analisar pacotes recebidos.
- Manipular e modificar pacotes em tempo real.

## **Introdução ao Scapy**

O *Scapy* é uma biblioteca Python que facilita a criação de pacotes de rede, permitindo que você construa e envie pacotes personalizados para uma ampla variedade de protocolos. Ele oferece uma sintaxe intuitiva que facilita a criação e modificação de pacotes de rede, além de poder ser usado tanto para análise quanto para envio de pacotes.

Para instalar o *Scapy*, você pode utilizar o *pip*:

```bash
root@kali:~# pip install scapy
```

Após a instalação, você pode importar o *Scapy* em um script Python ou diretamente no shell do Python:

```python
from scapy.all import *
```

Agora, vamos explorar como usar o *Scapy* para realizar várias tarefas, desde a criação básica de pacotes até a construção de ferramentas de rede mais complexas.

## **Enviando Pacotes com o Scapy**

Vamos começar criando um pacote simples com o *Scapy* e enviando-o para um endereço IP de destino. O exemplo a seguir cria um pacote ICMP (semelhante ao comando *ping*):

```python
from scapy.all import *

# Cria um pacote ICMP para o endereço de destino
packet = IP(dst="8.8.8.8")/ICMP()
send(packet)
```

Neste exemplo:

- `IP(dst="8.8.8.8")` cria um pacote IP destinado ao endereço 8.8.8.8.
- `/ICMP()` adiciona um cabeçalho ICMP ao pacote.
- `send()` envia o pacote para o destino.

Você pode customizar o pacote adicionando outras camadas. Por exemplo, você pode adicionar uma carga de dados ao pacote ICMP:

```python
packet = IP(dst="8.8.8.8")/ICMP()/"Hello, world!"
send(packet)
```

Este exemplo envia um pacote ICMP com uma mensagem de texto "Hello, world!" como carga útil.

## **Sniffing de Pacotes com o Scapy**

Além de enviar pacotes, o *Scapy* também pode ser usado para capturar pacotes de rede. A função `sniff()` do *Scapy* permite que você capture pacotes em uma interface de rede e realize ações personalizadas quando pacotes são recebidos. Aqui está um exemplo básico de um sniffer usando *Scapy*:

```python
from scapy.all import *

def packet_callback(packet):
    print(packet.show())

# Captura pacotes na interface padrão
sniff(prn=packet_callback, count=10)
```

Neste script:

- A função `packet_callback` é chamada sempre que um pacote é capturado e usa `packet.show()` para exibir os detalhes do pacote.
- `sniff()` captura 10 pacotes e chama `packet_callback` para cada um deles.
- `prn` especifica a função a ser chamada para cada pacote capturado.

## **Filtrando Pacotes com Scapy**

Você pode usar filtros para capturar apenas pacotes que atendem a critérios específicos. O exemplo a seguir captura apenas pacotes ICMP (como os usados pelo comando *ping*):

```python
sniff(filter="icmp", prn=packet_callback, count=10)
```

Com o argumento `filter`, você pode usar expressões de filtro similares às utilizadas no Wireshark ou no *tcpdump* para capturar apenas os pacotes de interesse.

**Manipulando Pacotes TCP com Scapy**

Além de trabalhar com pacotes ICMP, você também pode criar e manipular pacotes TCP usando o *Scapy*. Aqui está um exemplo de como criar um pacote TCP SYN para realizar um *scan* de porta:

```python
from scapy.all import *

# Cria um pacote SYN
packet = IP(dst="192.168.1.1")/TCP(dport=80, flags="S")
response = sr1(packet)

# Exibe a resposta
if response:
    print(response.show())
```

Neste script:

- `TCP(dport=80, flags="S")` cria um pacote TCP destinado à porta 80 com a flag SYN definida.
- `sr1()` envia o pacote e aguarda uma única resposta.
- `response.show()` exibe os detalhes da resposta recebida.

## **Construindo um Scanner de Portas com Scapy**

Com o poder do *Scapy*, você pode criar um scanner de portas simples, semelhante ao *Nmap*. O exemplo a seguir realiza um *scan* de portas em um intervalo de portas em um endereço de destino:

```python
from scapy.all import *

def scan_port(ip, port):
    packet = IP(dst=ip)/TCP(dport=port, flags="S")
    response = sr1(packet, timeout=1, verbose=0)

    if response:
        if response[TCP].flags == "SA":
            print(f"Porta {port} está aberta")
        elif response[TCP].flags == "RA":
            print(f"Porta {port} está fechada")
    else:
        print(f"Porta {port} está filtrada ou sem resposta")

# Varre as portas de 1 a 1024
for port in range(1, 1025):
    scan_port("192.168.1.1", port)
```

Neste scanner de portas:

- Enviamos pacotes SYN para cada porta.
- Verificamos a resposta. Se a resposta for um pacote SYN/ACK (`flags="SA"`), a porta está aberta. Se for um RST/ACK (`flags="RA"`), a porta está fechada.
- `sr1()` é usado com um tempo limite de 1 segundo para evitar que o script fique preso aguardando respostas.

## **Modificando Pacotes com Scapy**

O *Scapy* também permite que você modifique pacotes antes de enviá-los. Isso é útil em casos onde você deseja alterar um campo específico de um pacote. O exemplo a seguir cria um pacote TCP com uma janela de tamanho personalizado:

```python
packet = IP(dst="192.168.1.1")/TCP(dport=80, window=4096)
send(packet)
```

Aqui, alteramos o tamanho da janela TCP usando o parâmetro `window`.

## **Spoofing de Endereços IP**

Uma técnica comum em ataques de rede é o *IP spoofing*, que consiste em enviar pacotes com um endereço IP de origem falso. O *Scapy* facilita isso ao permitir que você defina manualmente o campo `src` do cabeçalho IP:

```python
packet = IP(src="10.0.0.1", dst="192.168.1.1")/ICMP()
send(packet)
```

Neste exemplo, o pacote ICMP parece ter origem no endereço `10.0.0.1`, mesmo que esteja sendo enviado de outra máquina.

**Conclusão**

Neste capítulo, exploramos o uso do *Scapy* para criar, modificar e enviar pacotes de rede em Python. Com ele, você pode construir ferramentas avançadas para análise e exploração de redes. As técnicas apresentadas aqui formam a base para o desenvolvimento de scripts de rede mais complexos que podem ser adaptados para necessidades específicas durante testes de penetração.

Nos próximos capítulos, continuaremos a construir sobre essas técnicas, desenvolvendo ferramentas mais robustas e poderosas para testes de segurança e exploração de redes. Pratique o uso do *Scapy* para entender melhor as possibilidades e criar suas próprias ferramentas personalizadas.
