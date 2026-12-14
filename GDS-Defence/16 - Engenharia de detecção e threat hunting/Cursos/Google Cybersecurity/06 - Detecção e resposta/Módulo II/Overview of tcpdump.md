---
tipo: curso
notion_id: 1c3b843c69aa8185be97e12fd6a4ee04
fonte_url: https://app.notion.com/p/1c3b843c69aa8185be97e12fd6a4ee04
titulo_original: Overview of tcpdump
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
- Google Cybersecurity Certificate
- 'Sound the Alarm: Detection and Response VI'
- Module II
tags_originais: []
ultima_edicao_origem: '2025-03-27T17:39:22.921Z'
tags:
- area/engenharia-de-deteccao-e-threat-hunting
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/resposta-a-incidentes
estado_importacao: integral
cobertura_conteudo: completa
responsavel: gds_area_16
estado_pendencia: sem_pendencias_identificadas
pendencias: []
areas_de_origem:
- 02 - Redes e telecomunicações
papel_estudo: aula
curso: Google Cybersecurity Certificate
modulo: 06 - Detecção e resposta · Módulo II
areas_relacionadas:
- area/redes-e-telecomunicacoes
---
# Overview of tcpdump

[[16 - Engenharia de detecção e threat hunting/Cursos/Google Cybersecurity/00 - Curso - Google Cybersecurity Certificate#06 - Detecção e resposta · Módulo II|Google Cybersecurity Certificate]]  ·  [[02 - Redes e telecomunicações/Mapa - Redes e telecomunicações|Redes e telecomunicações]]

### Como Analista de Segurança, Usando tcpdump para Defender Contra Intrusões de Rede

Como analista de segurança, você usará analisadores de protocolo de rede, como o <b>tcpdump</b>, para capturar e visualizar comunicações de rede. Aqui está uma introdução ao tcpdump e suas funcionalidades principais.

### O que é tcpdump?

Tcpdump é um analisador de protocolo de rede baseado em linha de comando, utilizado para capturar o tráfego de rede. Esse tráfego pode ser salvo em um arquivo de captura de pacotes (p-cap), que pode ser analisado posteriormente. Tcpdump é amplamente utilizado para resolução de problemas e detecção de atividades maliciosas, e já vem pré-instalado em muitas distribuições Linux.

> Nota: O tráfego de rede geralmente está criptografado, exigindo chaves privadas apropriadas para a inspeção dos pacotes.

### Capturando Pacotes com tcpdump

Para capturar o tráfego com tcpdump, são necessários privilégios de administrador. Aqui está a estrutura básica do comando para capturar pacotes:

```txt
sudo tcpdump [-i interface] [opção(s)] [expressão(s)]
```

- <b>i interface</b>: Especifica a interface de rede para captura. Por exemplo, <code>i any</code> captura de todas as interfaces.
- <b>Opção(s)</b>: Altera a execução do comando.
- <b>Expressão(s)</b>: Filtra o tráfego de rede.

### Opções Comuns do tcpdump

- <b>w</b>: Salva os pacotes capturados em um arquivo p-cap.
  ```txt
  sudo tcpdump -i any -w packetcapture.pcap
  ```
- <b>r</b>: Lê um arquivo p-cap especificado.
  ```txt
  sudo tcpdump -r packetcapture.pcap
  ```
- <b>v, -vv, -vvv</b>: Define o nível de detalhamento da saída do tcpdump.
  ```txt
  sudo tcpdump -r packetcapture.pcap -v
  ```
- <b>c</b>: Define o número de pacotes a serem capturados.
  ```txt
  sudo tcpdump -i any -c 3
  ```
- <b>n</b>: Desativa a resolução automática de nomes, evitando que IPs e portas sejam traduzidos para nomes de domínio e serviços.
  ```txt
  sudo tcpdump -r packetcapture.pcap -v -n
  ```

> Dica: Opções podem ser combinadas, como -vn, mas algumas opções, como -c 1, devem estar separadas.

### Expressões

Tcpdump permite o uso de expressões para filtrar pacotes específicos, como:

- <b>Protocolo</b>: Exemplo: <code>ip6</code> para filtrar apenas pacotes IPv6.
- <b>Operadores Booleanos</b>: <code>and</code>, <code>or</code>, <code>not</code> permitem combinações de filtros, como no exemplo:
  ```txt
  sudo tcpdump -r packetcapture.pcap -n 'ip and port 80'
  ```

> Dica: Use aspas e parênteses para comandos complexos, como (port 80 or port 443).

### Interpretando a Saída

Ao executar o tcpdump, cada linha representa um pacote capturado, com detalhes como:

- <b>Timestamp</b>: Horário da captura.
- <b>IP de Origem e Porta</b>: Identificam a origem do pacote.
- <b>IP de Destino e Porta</b>: Destino do pacote.

Aqui está um exemplo de comando e saída:

```txt
sudo tcpdump -i any -v -c 1
```

### Conclusões Principais

Tcpdump é uma ferramenta essencial para captura e análise de pacotes na linha de comando, e entender suas opções e expressões é crucial para a análise de rede.

<b>Recursos Adicionais</b>

Explore mais tutoriais do tcpdump para obter conhecimento aprofundado sobre filtragem e análise de tráfego, incluindo o tutorial de <b>Daniel Miessler</b> sobre o uso de expressões no tcpdump.

[Original no Notion](https://app.notion.com/p/1c3b843c69aa8185be97e12fd6a4ee04)
