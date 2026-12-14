---
tipo: referência
notion_id: 1c3b843c69aa813b99d4f8da99f1b23e
fonte_url: https://app.notion.com/p/1c3b843c69aa813b99d4f8da99f1b23e
titulo_original: Capítulo 14
caminho_original:
- GDS Defence
- Conteúdo
- 'Biblioteca '
- Biblioteca
- Linux Basics for Hackers
- Linux Basics for Hackers
tags_originais:
- Compreendendo e Inspecionando Redes Wireless
ultima_edicao_origem: '2025-03-27T17:47:12.852Z'
tags:
- area/sistemas-e-endpoints
- tipo/referencia
- origem/gds-defence
- tecnologia/linux
- tema/redes-sem-fio
- tema/wireless
- estudo/capitulo
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Biblioteca/Biblioteca/Linux Basics for Hackers/Linux Basics for Hackers/Capítulo 14 1c3b843c69aa813b99d4f8da99f1b23e.md
cobertura_conteudo: completa
responsavel: gds_area_03
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
notion_ids_associados:
- 1c3b843c69aa81de8be4f96eb38403b0
fontes_associadas:
- https://app.notion.com/p/1c3b843c69aa81de8be4f96eb38403b0
caminhos_notion_associados:
- GDS Defence / Cursos / 30 Dias de CyberSec / Linux Basics for Hackers
papel_estudo: capitulo
obra: Linux Basics for Hackers
capitulo: 14
cursos_associados:
- 30 Dias de CyberSec
ordem_leitura: 28
---
# 14 - Compreendendo e Inspecionando Redes Wireless

[[03 - Sistemas e endpoints/Livros/Linux Basics for Hackers/00 - Índice - Linux Basics for Hackers|Linux Basics for Hackers]]  ·  [[03 - Sistemas e endpoints/Livros/Linux Basics for Hackers/14 - Exercícios e respostas do capítulo 14|Prática]]  ·  [[03 - Sistemas e endpoints/Livros/Linux Basics for Hackers/13 - Tornando-se Seguro e Anônimo|← Anterior]]  ·  [[03 - Sistemas e endpoints/Livros/Linux Basics for Hackers/15 - Gerenciando o Kernel do Linux e Módulos de Kernel Carregáveis|Próximo →]]

Também em [[01 - Fundamentos de segurança/Cursos/30 Dias de CyberSec/00 - Curso - 30 Dias de CyberSec|30 Dias de CyberSec]]

Tags: Compreendendo e Inspecionando Redes Wireless
Capítulo: 14

### Capítulo 14: Compreendendo e Inspecionando Redes Wireless

Neste capítulo, vamos explorar como hackers e administradores podem identificar, inspecionar e atacar redes sem fio, incluindo redes Wi-Fi e Bluetooth. O foco será na utilização de ferramentas poderosas como **aircrack-ng** para Wi-Fi e **BlueZ** para Bluetooth.

### Redes Wi-Fi

As redes Wi-Fi são onipresentes, e entender como encontrá-las e analisá-las é fundamental para qualquer hacker. Vamos começar com uma revisão de alguns termos importantes relacionados a redes Wi-Fi:

- **AP (Access Point)**: O ponto de acesso ao qual os usuários se conectam para obter acesso à internet.
- **ESSID (Extended Service Set Identifier)**: É o mesmo que o SSID, mas pode ser usado por múltiplos APs em uma LAN sem fio.
- **BSSID (Basic Service Set Identifier)**: Identificador único de cada AP, que corresponde ao endereço MAC do dispositivo.
- **Canais**: As redes Wi-Fi podem operar em qualquer um dos 14 canais (1-14), embora, nos Estados Unidos, estejam limitadas aos canais 1-11.
- **Modos de Operação**: Wi-Fi pode operar em modo **gerenciado**, **master** (AP), ou **monitor** (modo de captura passiva de tráfego).

### Comandos Básicos de Wireless

Para listar as interfaces de rede e suas informações básicas, usamos o comando `ifconfig`. Quando focamos apenas em interfaces sem fio, usamos o comando `iwconfig`:

```
kali > iwconfi
```

Esse comando exibe informações chave, como a interface Wi-Fi, o modo (gerenciado, master, monitor), o ESSID e a potência do sinal, conforme mostrado na **Figura 14-1**.

**Figura 14-1**: Exibindo interfaces Wi-Fi e detalhes com `iwconfig`.

Se você deseja listar todos os APs dentro do alcance de sua interface Wi-Fi, use o comando `iwlist`:

```
kali > iwlist wlan0 scan
```

A saída deste comando mostrará todos os APs detectáveis, com detalhes como BSSID, canal, potência do sinal e segurança.

### Reconhecimento Wi-Fi com aircrack-ng

O **aircrack-ng** é uma das suítes mais poderosas para hackers realizarem reconhecimento de redes Wi-Fi. Para usar as ferramentas da suíte aircrack-ng, é necessário colocar a interface Wi-Fi no modo monitor:

```sql
kali > airmon-ng start wlan
```

Com a interface no modo monitor, você pode capturar o tráfego wireless na sua área. O comando `airodump-ng` é usado para capturar informações importantes sobre APs:

```
kali > airodump-ng wlan0mon
```

A saída mostrará informações detalhadas sobre os APs no alcance, como o BSSID, a potência do sinal, o canal, o tipo de criptografia e o ESSID, conforme ilustrado na **Figura 14-2**.

**Figura 14-2**: Capturando dados de APs com `airodump-ng`.

### Detectando e Conectando-se ao Bluetooth

O Bluetooth é uma tecnologia de comunicação de curto alcance que também pode ser explorada por hackers. No Linux, o **BlueZ** é uma pilha de protocolo Bluetooth que permite o gerenciamento e a varredura de dispositivos Bluetooth. Para começar, verifique se o adaptador Bluetooth está ativado usando o comando `hciconfig`:

```
kali > hciconfig
```

Este comando mostrará se o adaptador Bluetooth está ativo e pronto para varredura.

### Varredura de Bluetooth com hcitool

Para escanear dispositivos Bluetooth no modo de descoberta, use o seguinte comando:

```
kali > hcitool scan
```

A saída exibirá dispositivos Bluetooth descobertos, incluindo seus endereços MAC e nomes. Veja um exemplo de saída na **Figura 14-3**.

**Figura 14-3**: Scaneando dispositivos Bluetooth com `hcitool`.
