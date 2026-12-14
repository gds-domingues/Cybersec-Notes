# Introduction to NMAP

Tags: Introduction
Página: 2

O Network Mapper (Nmap) é uma ferramenta de análise de rede e auditoria de segurança de código aberto escrita em C, C++, Python e Lua. É projetado para escanear redes e identificar quais hosts estão disponíveis na rede usando pacotes brutos, e serviços e aplicativos, incluindo o nome e a versão, quando possível. Ele também pode identificar os sistemas operacionais e as versões desses hosts. Além de outras características, o Nmap também oferece capacidades de escaneamento que podem determinar se filtros de pacotes, firewalls ou sistemas de detecção de intrusão (IDS) estão configurados conforme necessário.

Casos de Uso
A ferramenta é uma das mais utilizadas por administradores de rede e especialistas em segurança de TI. É usada para:

Auditar os aspectos de segurança das redes
Simular testes de penetração
Verificar configurações e configurações de firewall e IDS
Tipos de conexões possíveis
Mapeamento de rede
Análise de resposta
Identificar portas abertas
Avaliação de vulnerabilidades também.
Arquitetura do Nmap
O Nmap oferece muitos tipos diferentes de escaneamentos que podem ser usados para obter vários resultados sobre nossos alvos. Basicamente, o Nmap pode ser dividido nas seguintes técnicas de escaneamento:

Descoberta de hosts
Escaneamento de portas
Enumeração e detecção de serviços
Detecção de SO
Interação scriptável com o serviço de destino (Nmap Scripting Engine)
Sintaxe
A sintaxe para o Nmap é bastante simples e se parece com isso:

```php
Introdução ao Nmap
Gabriel D@htb[/htb]$ nmap <tipos de escaneamento> <opções> <alvo>
Técnicas de Escaneamento
O Nmap oferece muitas técnicas de escaneamento diferentes, fazendo diferentes tipos de conexões e usando pacotes estruturados de maneira diferente para enviar. Aqui podemos ver todas as técnicas de escaneamento que o Nmap oferece:
```

Introdução ao Nmap

```php
Gabriel D@htb[/htb]$ nmap --help
  -sS/sT/sA/sW/sM: Escaneamentos TCP SYN/Connect()/ACK/Window/Maimon
  -sU: Escaneamento UDP
  -sN/sF/sX: Escaneamentos TCP Null, FIN e Xmas
  --scanflags <flags>: Personalize as flags de escaneamento TCP
  -sI <zombie host[:probeport]>: Escaneamento inativo
  -sY/sZ: Escaneamentos SCTP INIT/COOKIE-ECHO
  -sO: Escaneamento de protocolo IP
  -b <FTP relay host>: Escaneamento de rebote FTP
```

Por exemplo, o escaneamento TCP-SYN (-sS) é uma das configurações padrão a menos que tenhamos definido de outra forma e também é um dos métodos de escaneamento mais populares. Este método de escaneamento torna possível escanear vários milhares de portas por segundo. O escaneamento TCP-SYN envia um pacote com a bandeira SYN e, portanto, nunca completa o handshake de três vias, o que resulta em não estabelecer uma conexão TCP completa com a porta escaneada.

Se nosso alvo enviar de volta um pacote com bandeira SYN-ACK para a porta escaneada, o Nmap detecta que a porta está aberta.
Se o pacote receber uma bandeira RST, é um indicador de que a porta está fechada.
Se o Nmap não receber um pacote de volta, ele o mostrará como filtrado. Dependendo da configuração do firewall, certos pacotes podem ser descartados ou ignorados pelo firewall.
Vamos ver um exemplo de tal escaneamento.

Introdução ao Nmap
Gabriel D@htb[/htb]$ sudo nmap -sS localhost

```php
Iniciando Nmap 7.80 ( [https://nmap.org](https://nmap.org/) ) às 2020-06-11 22:50 UTC
Relatório de escaneamento do Nmap para localhost (127.0.0.1)
Host está acima (0.000010s de latência).
Não mostrado: 996 portas fechadas
PORT STATE SERVICE
22/tcp aberto ssh
80/tcp aberto http
5432/tcp aberto postgresql
5901/tcp aberto vnc-1
```

Nmap concluído: 1 endereço IP (1 host acima) escaneado em 0.18 segundos
Neste exemplo, podemos ver que temos quatro portas TCP diferentes abertas. Na primeira coluna, vemos o número da porta. Em seguida, na segunda coluna, vemos o status do serviço e depois que tipo de serviço é.