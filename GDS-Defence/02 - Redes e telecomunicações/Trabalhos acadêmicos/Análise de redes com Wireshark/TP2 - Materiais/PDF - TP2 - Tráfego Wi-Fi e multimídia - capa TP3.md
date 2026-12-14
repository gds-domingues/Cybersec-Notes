---
tipo: pdf-convertido
titulo_original: Análise Técnica de Redes e Reconstrução de Ataques com Wireshark
arquivo_origem: 99 - Anexos/Análise_Técnica_de_Redes_e_Reconstrução_de_Ataques_com_Wireshark___TP2.pdf
sha256_pdf: 02d689b19d1cfc3c3e8930dedb7332a2d42fd15026db0b6915eadbbb925d63c1
paginas: 22
texto_extraido_caracteres: 47329
areas_relacionadas:
- area/redes-e-telecomunicacoes
tags:
- area/redes-e-telecomunicacoes
- tipo/pdf-convertido
- origem/anexo
- tecnologia/wireshark
- estudo/pdf
- tema/analise-de-trafego
- tema/redes-sem-fio
ocr: não necessário para texto digital
cobertura_conteudo: completa
responsavel: gds_area_02
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Reconciliar a indicação de 22 páginas nos metadados com os rótulos de 20 páginas ao final da extração.
papel_estudo: pdf
disciplina: Análise de redes com Wireshark
etapa: TP2
temas_anteriores:
- tema/seguranca-de-redes
- tema/forense
area_principal: 02 - Redes e telecomunicações
ordem_etapa: 20
---
# PDF - TP2 - Tráfego Wi-Fi e multimídia - capa TP3

[[00 - Início e mapas/Faculdade/Disciplina - Análise de redes com Wireshark|Análise de redes com Wireshark]]  ·  [[02 - Redes e telecomunicações/Trabalhos acadêmicos/Análise de redes com Wireshark/TP2 - Materiais/Mapa mental - TP2 - PDF - Tráfego Wi-Fi e multimídia - capa TP3|Mapa do PDF]]

**PDF original:** [[99 - Anexos/Análise_Técnica_de_Redes_e_Reconstrução_de_Ataques_com_Wireshark___TP2.pdf]]  
**Páginas:** 22 · **SHA-256:** `02d689b19d1cfc3c3e8930dedb7332a2d42fd15026db0b6915eadbbb925d63c1`  
**Área principal:** [[02 - Redes e telecomunicações/Mapa - Redes e telecomunicações|Redes e telecomunicações]]


## Índice do PDF

- Sumário (p. 2)
- Escopo e método de análise (p. 3)
- 1 Captura e análise de tráfego wireless (p. 4)
  - 1.1 modo_monitor.txt (p. 4)
  - 1.2 captura_wireless.pcap (p. 5)
  - 1.3 radiotap_analise.txt (p. 6)
  - 1.4 topologia_wireless.txt (p. 7)
  - 1.5 criptografia_80211.txt (p. 8)
  - 1.6 flag_atividade1.txt (p. 9)
- 2 Análise operacional de redes Wi-Fi (p. 10)
  - 2.1 quadros_80211.txt (p. 10)
  - 2.2 onboarding_wifi.txt (p. 10)
  - 2.3 eapol_handshake.txt (p. 11)
  - 2.4 descriptografia_wpa2.txt (p. 11)
  - 2.5 estatisticas_wifi.txt (p. 12)
  - 2.6 flag_atividade2.txt (p. 13)
- 3 Protocolos multimídia e streaming (p. 14)
  - 3.1 captura_streaming.pcap (p. 14)
  - 3.2 protocolo_transporte_midia.txt (p. 14)
  - 3.3 codificacao_midia.txt (p. 15)
  - 3.4 metricas_streaming.txt (p. 15)
  - 3.5 wireshark_midia_avancado.txt (p. 16)
  - 3.6 flag_atividade3.txt (p. 17)
- 4 Fluxos VoIP, RTP/SRTP e SIP/TLS (p. 18)
  - 4.1 captura_voip.pcap (p. 18)
  - 4.2 sip_analise.txt (p. 18)
  - 4.3 rtp_analise.txt (p. 19)
  - 4.4 srtp_analise.txt (p. 20)
  - 4.5 sip_tls_descriptografia.txt (p. 20)
  - 4.6 voip_extracao_audio.txt (p. 21)
  - 4.7 flag_atividade4.txt (p. 21)
- Síntese dos resultados (p. 22)
- Referências bibliográficas (p. 22)

## Conteúdo convertido

### Página 1

INSTITUTO INFNET
Segurança da Informação



TRABALHO PRÁTICO 03

Análise forense de tráfego
Wi-Fi e multimídia
com Wireshark



Relatório de laboratório simulado sobre redes sem fio, transmissão de áudio e vídeo e chamadas
de voz sobre IP.





  ATIVIDADES DO LABORATÓRIO


  01    Captura de quadros 802.11 e análise de metadados Radiotap.


  02     Associação de clientes Wi-Fi e negociação de chaves WPA2.


  03    Transmissão de áudio e vídeo e análise de fluxos RTP.


  04     Análise de chamadas VoIP e proteção da sinalização e da voz.





Discente       Gabriel Domingues Silva


Docente       Prof. Fabriano Domingues


Turma        26E4-3

                                  2026

### Página 2

Instituto Infnet                                                        Segurança da Informação – TP2

Sumário

Escopo e método de análise                                                 1

1  Captura e análise de tráfego wireless                                       2
    1.1  modo_monitor.txt  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .   2
    1.2  captura_wireless.pcap    .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .   3
    1.3  radiotap_analise.txt   .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .   4
    1.4  topologia_wireless.txt  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .   5
    1.5  criptografia_80211.txt  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .   6
    1.6  flag_atividade1.txt  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .   7

2  Análise operacional de redes Wi-Fi                                        8
    2.1  quadros_80211.txt   .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .   8
    2.2  onboarding_wifi.txt  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .   8
    2.3  eapol_handshake.txt  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .   9
    2.4  descriptografia_wpa2.txt   .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .   9
    2.5  estatisticas_wifi.txt    .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  10
    2.6  flag_atividade2.txt  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  11

3  Protocolos multimídia e streaming                                        12
    3.1  captura_streaming.pcap  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  12
    3.2  protocolo_transporte_midia.txt   .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  12
    3.3  codificacao_midia.txt    .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  13
    3.4  metricas_streaming.txt  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  13
    3.5  wireshark_midia_avancado.txt  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  14
    3.6  flag_atividade3.txt  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  15

4  Fluxos VoIP, RTP/SRTP e SIP/TLS                                      16
    4.1  captura_voip.pcap   .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  16
    4.2  sip_analise.txt    .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  16
    4.3  rtp_analise.txt    .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  17
    4.4  srtp_analise.txt  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  18
    4.5  sip_tls_descriptografia.txt   .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  18
    4.6  voip_extracao_audio.txt   .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  19
    4.7  flag_atividade4.txt  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  19

Síntese dos resultados                                                     20

Referências bibliográficas                                                  20





                                                                                                                                                                                                                    i

### Página 3

Instituto Infnet                                                                 Análise com Wireshark – TP2

Sumário


Escopo e método de análise

O relatório examina três situações de laboratório. Na primeira, um cliente ingressa em uma rede
Wi-Fi protegida. Na segunda, um servidor transmite vídeo e áudio a um receptor. Na terceira,
dois terminais estabelecem uma chamada de voz.

    A investigação acompanha cada comunicação desde a negociação inicial até a transferência
dos dados. Em cada etapa, o relatório identifica os campos que sustentam a interpretação e distingue
o que pode ser determinado pela captura do que depende de informações externas.

Natureza dos resultados

Os endereços, números de quadros, tempos, contagens e resultados de reprodução foram defini-
 dos para a simulação. Os cálculos decorrem desses dados. As capturas públicas do Wireshark
 servem como referências independentes. Nenhum valor numérico do laboratório é atribuído a
 elas.



Organização do laboratório



                Tabela 1: Componentes e pontos de observação da simulação.

Atividade     Componentes                      Ponto de observação

1 e 2            Ponto de acesso, cliente Wi-Fi, adaptador    Interface de rádio do hospedeiro Linux, em
                 dedicado e contêiner de análise.          modo monitor.

3                 Servidor e receptor de mídia em contêine-    Interface do receptor, antes do processa-
                    res Docker, com aplicações baseadas em     mento da mídia pelo aplicativo.
                GStreamer.

4                Dois terminais SIP de laboratório em         Interface de um dos terminais, com visibi-
                   contêineres, com suporte a G.711, TLS       lidade dos dois sentidos da comunicação.
                  e SRTP.


Versões e reprodutibilidade. O relatório adota o Wireshark 5.0.0 como versão de referência.
Na execução prática, o inventário deve registrar a versão efetivamente instalada de cada aplicação,
a versão do Docker e o identificador imutável de cada imagem, denominado digest. Uma etiqueta
como latest pode passar a apontar para outra imagem após uma atualização.
      Preservação. O procedimento prevê a conservação do arquivo original, o cálculo de seu
resumo criptográfico SHA-256 e a análise de uma cópia. Arquivos convertidos, tabelas exportadas
e gravações de áudio constituem produtos derivados e recebem identificação própria.

     Convenção de leitura. Os números de quadro pertencem ao arquivo indicado em cada
atividade. Os tempos são relativos ao início da respectiva captura. Assim, o quadro 120 de uma
captura não tem relação necessária com o quadro 120 de outra.





Gabriel Domingues Silva                      Turma 26E4-3                                  Página 1 de 20

### Página 4

Instituto Infnet                                                                 Análise com Wireshark – TP2

1  Captura e análise de tráfego wireless

Objetivo. Determinar quais redes foram anunciadas no canal observado, qual cliente se associou
a uma delas e quais propriedades do rádio e da segurança puderam ser identificadas.


1.1  modo_monitor.txt

Preparação do adaptador

Em modo gerenciado, o adaptador atua como cliente de uma rede. Em modo monitor, ele pode
entregar ao analisador os quadros 802.11 recebidos no canal selecionado, inclusive quadros de geren-
ciamento e controle. Conforme o suporte do driver, esses quadros vêm acompanhados de metadados
Radiotap.

    O cenário utiliza um adaptador dedicado, identificado como wlan1. Uma segunda interface
mantém a conexão administrativa do hospedeiro. A configuração do rádio ocorre no Linux, pois a
interface Ethernet virtual de um contêiner Docker não fornece, por si só, metadados de rádio.


# 1. Identificacao da interface e dos modos suportados
iw dev
iw list

# 2. Alteracao do modo da interface dedicada
sudo ip link set dev wlan1 down
sudo iw dev wlan1 set type monitor
sudo ip link set dev wlan1 up

# 3. Selecao do canal e verificacao
sudo iw dev wlan1 set channel 6 HT20
iw dev wlan1 info


   1. iw dev relaciona as interfaces sem fio. O nome wlan1 corresponde ao adaptador dedicado do
      cenário.

   2. iw list apresenta as capacidades do rádio. A presença de monitor entre os modos suportados
      indica que o driver anuncia essa capacidade.

   3. ip link set dev wlan1 down desativa temporariamente a interface para permitir a mu-
     dança de modo.

   4. iw dev wlan1 set type monitor altera a função da interface. O comando seguinte a rea-
       tiva.

   5. set channel 6 HT20 seleciona o canal 6 com largura de 20 MHz. A permanência no mesmo
     canal favorece a observação de uma troca completa de mensagens.

   6. iw dev wlan1 info confirma o modo e o canal efetivamente configurados.


      Saída simulada da verificação




Gabriel Domingues Silva                      Turma 26E4-3                                  Página 2 de 20

### Página 5

Instituto Infnet                                                                 Análise com Wireshark – TP2


Interface wlan1
        type monitor
        channel 6 (2437 MHz), width: 20 MHz


Resultado
A interface manteve o nome wlan1. O campo type monitor confirmou a mudança de modo. A
 frequência de 2437 MHz correspondeu ao canal 6.


1.2  captura_wireless.pcap

Aquisição com o Dumpcap

O Dumpcap, componente de captura do Wireshark, foi escolhido para delimitar a observação em
60 segundos e gravar o arquivo diretamente no formato PCAP solicitado.

    O procedimento pressupõe que o usuário do laboratório dispõe de permissão de captura na
interface dedicada.


# 1. Preparacao das pastas e consulta dos formatos
mkdir -p originais analise
dumpcap -i wlan1 -L

# 2. Captura de 60 segundos com Radiotap
dumpcap -i wlan1 -y IEEE802_11_RADIO \
  -a duration:60 -P \
  -w originais/captura_wireless.pcap

# 3. Preservacao e conferencia da copia
sha256sum originais/captura_wireless.pcap
cp originais/captura_wireless.pcap analise/
sha256sum analise/captura_wireless.pcap
capinfos analise/captura_wireless.pcap



                   Tabela 2: Função dos parâmetros usados na aquisição.

Parâmetro ou comando   Função

-i wlan1                     Seleciona a interface de captura.
-L                            Lista os tipos de enlace oferecidos pela interface.
-y IEEE802_11_RADIO         Solicita quadros 802.11 com Radiotap. O tipo deve constar na lista retor-
                         nada por -L.
-a duration:60            Encerra a captura após 60 segundos.
-P e -w                     Selecionam o formato PCAP e definem o arquivo de saída.
sha256sum                  Permite comparar o conteúdo binário do original com o da cópia.
capinfos                   Apresenta o encapsulamento, a quantidade de pacotes e informações tempo-
                                  rais do arquivo.



Gabriel Domingues Silva                      Turma 26E4-3                                  Página 3 de 20

### Página 6

Instituto Infnet                                                                 Análise com Wireshark – TP2


      Resultado simulado. A janela de 60 segundos reuniu 12 000 quadros. A taxa média de
observação foi de
                             12 000 quadros
                           = 200 quadros/s.
                                 60 s
Essa média descreve a quantidade de quadros registrados por segundo. Para calcular a vazão em
bits por segundo, também seria necessário conhecer o tamanho dos quadros.


Análise em contêiner Docker

O exemplo utiliza uma imagem local do laboratório denominada TP2-analise:local, preparada
com TShark e Capinfos. A pasta de análise é montada somente para leitura. O contêiner não
precisa acessar o adaptador nem a rede para examinar um arquivo já capturado.


docker version
docker image inspect TP2-analise:local \
  --format ’{{.Id}} {{json .RepoDigests}}’

docker run --rm -it --network none \
  -v "$PWD/analise:/dados:ro" \
  --entrypoint /bin/sh TP2-analise:local

# Dentro do container
tshark --version
cd /dados
capinfos captura_wireless.pcap


    A opção –rm remove o contêiner ao término da sessão. A opção –network none desativa
sua conectividade externa. O sufixo :ro impede alterações na pasta montada. Em uma imagem
construída localmente, a lista RepoDigests pode estar vazia. Nesse caso, o inventário registra o
identificador local da imagem e a receita de construção.


Restauração do adaptador

Após a aquisição, o hospedeiro devolve a interface ao modo gerenciado.


sudo ip link set dev wlan1 down
sudo iw dev wlan1 set type managed
sudo ip link set dev wlan1 up
iw dev wlan1 info


1.3  radiotap_analise.txt

O Radiotap é acrescentado pelo sistema de captura. Seus campos descrevem como o adaptador
recebeu determinado quadro. O nível de sinal, por exemplo, corresponde à posição do adaptador
de monitoramento.


tshark -r captura_wireless.pcap \


Gabriel Domingues Silva                      Turma 26E4-3                                  Página 4 de 20

### Página 7

Instituto Infnet                                                                 Análise com Wireshark – TP2


  -Y "radiotap && frame.number == 216" \
  -T fields -E header=y \
  -e frame.number \
  -e radiotap.dbm_antsignal \
  -e radiotap.channel.freq \
  -e radiotap.datarate \
  -e radiotap.flags


    O parâmetro -r abre a cópia da captura. O filtro -Y seleciona o quadro 216, desde que
contenha Radiotap. A opção -T fields produz uma saída em colunas, e cada ocorrência de -e
acrescenta um campo.


                    Tabela 3: Interpretação do quadro 216 da simulação.

Campo           Valor           Interpretação

Sinal recebido      −48 dBm         Potência recebida pelo adaptador naquele instante.

Frequência          2437 MHz        Compatível com o canal 6 configurado no hospedeiro.

Taxa física          54 Mbit/s        Taxa de transmissão indicada para aquele quadro.

Flags              0x10        O bit correspondente à presença do FCS está ativo. O quadro
                                              inclui a sequência de verificação ao final.


    Como interpretar os dBm. Na escala logarítmica, um sinal de −48 dBm tem potência
dez vezes maior que um de −58 dBm, pois


                                                 −48−(−58)
                                    10    10  = 10.

A diferença, isoladamente, não determina a distância entre o transmissor e o receptor. Obstáculos,
antenas e reflexões também influenciam a potência recebida.

    Como interpretar as flags. A presença do FCS informa que seus bytes foram incluídos
na captura. Para afirmar que a verificação foi bem-sucedida, a análise também precisa consultar o
resultado da validação.

     Campos ausentes. Em transmissões que usam outros esquemas de modulação, a taxa
pode depender de informações como o índice MCS e a largura do canal. Um campo de taxa vazio
não equivale a zero Mbit/s.


1.4  topologia_wireless.txt

A reconstrução começou pelos beacons, quadros em que os pontos de acesso anunciam a existência
e as capacidades de suas redes.


# Redes anunciadas no canal observado
tshark -r captura_wireless.pcap \
  -Y "wlan.fc.type_subtype == 0x08" \
  -T fields -e wlan.bssid -e wlan.ssid | sort -u

# Pedidos e respostas de associacao


Gabriel Domingues Silva                      Turma 26E4-3                                  Página 5 de 20

### Página 8

Instituto Infnet                                                                 Análise com Wireshark – TP2


tshark -r captura_wireless.pcap \
  -Y "wlan.fc.type_subtype == 0x00 || \
      wlan.fc.type_subtype == 0x01" \
  -T fields -e frame.number \
  -e wlan.sa -e wlan.da -e wlan.bssid


    O primeiro comando seleciona os anúncios e elimina repetições da mesma combinação de
BSSID e SSID. O segundo relaciona os pedidos de associação às respectivas respostas. O código de
status da resposta é conferido nos detalhes do quadro no Wireshark.


               Tabela 4: Redes e associação identificadas no cenário simulado.

SSID          BSSID                 Evidência

INFNET-LAB         02:00:00:00:06:01        Anúncios e associação bem-sucedida do cliente
                                            02:00:00:00:10:01.
INFNET-SAE         02:00:00:00:06:02        Anúncios de rede. Nenhuma associação foi confirmada.
INFNET-OPEN        02:00:00:00:06:03        Anúncios de rede. Nenhuma associação foi confirmada.


      Conclusão topológica. A captura indica três redes em modo infraestrutura e comprova
uma associação. Os três BSSIDs não demonstram a existência de três equipamentos físicos, pois
um único ponto de acesso pode anunciar mais de uma rede.


1.5  criptografia_80211.txt

A classificação considera três aspectos distintos. O método de autenticação indica como o cliente
comprova sua participação na rede. A cifra protege os dados transmitidos. A proteção de quadros
de gerenciamento, denominada PMF, abrange determinados quadros usados no controle da conexão.


# Detalhamento de um anuncio da rede principal
tshark -r captura_wireless.pcap \
  -Y "wlan.fc.type_subtype == 0x08 && \
      wlan.bssid == 02:00:00:00:06:01" \
  -V | less


    A opção -V expande os campos do quadro. A análise consulta o elemento RSN, a lista de
métodos de autenticação e gerenciamento de chaves, denominada AKM, e as cifras anunciadas.





Gabriel Domingues Silva                      Turma 26E4-3                                  Página 6 de 20

### Página 9

Instituto Infnet                                                                 Análise com Wireshark – TP2



                   Tabela 5: Segurança anunciada e alcance da conclusão.

Rede           Campos simulados                 Conclusão

INFNET-LAB       RSN com PSK e CCMP-128. O pedido    WPA2-Personal com CCMP-128 na as-
                   de associação seleciona esses parâmetros.   sociação analisada.

INFNET-SAE       RSN com SAE, CCMP-128 e PMF obri-   Anúncio compatível com WPA3-
                       gatório.                                    Personal. Não houve sessão de cliente
                                                           para verificar a negociação.

INFNET-OPEN         Bit de privacidade desativado e ausência   Rede aberta convencional, sem cifragem
                   de elementos WPA, RSN e indicação de    de enlace anunciada.
              OWE.



 Distinção importante

O termo Open System em um quadro de autenticação 802.11 também pode aparecer em uma
 conexão WPA2-Personal. A classificação da rede depende dos parâmetros de segurança anuncia-
 dos e negociados. Além disso, uma rede sem senha pode usar OWE para cifrar o enlace.


1.6  flag_atividade1.txt


                      Tráfego wireless capturado e analisado





Gabriel Domingues Silva                      Turma 26E4-3                                  Página 7 de 20

### Página 10

Instituto Infnet                                                                 Análise com Wireshark – TP2

2  Análise operacional de redes Wi-Fi

Objetivo. Reconstruir a entrada do cliente 02:00:00:00:10:01 na rede INFNET-LAB e verificar
em que momento a conexão passou a transportar tráfego IP.


2.1  quadros_80211.txt

A análise utiliza a mesma captura da Atividade 1. O campo wlan.fc.type identifica a categoria
do quadro. O subtipo esclarece sua função dentro da categoria.


                 Tabela 6: Exemplos de quadros 802.11 da captura simulada.

Categoria         Filtro              Exemplo e função

Gerenciamento     wlan.fc.type == 0    O quadro 120 contém o pedido de associação do cliente.
Controle          wlan.fc.type == 1    O quadro 121 contém um ACK que confirma a recepção do
                                           pedido no enlace.

Dados            wlan.fc.type == 2    O quadro 216 transporta um DHCP ACK identificável
                                          após a descriptografia.


     Por que aparecem dois tipos de ACK? O ACK 802.11 confirma a recepção de um
quadro pelo rádio. O DHCP ACK confirma a concessão de parâmetros IP pelo servidor. Já a
aceitação do pedido de associação aparece no código de status da Association Response.


2.2  onboarding_wifi.txt

A linha do tempo correlaciona o endereço do cliente, o BSSID e as mensagens da mesma transação
DHCP.


                    Tabela 7: Entrada do cliente na rede WPA2-Personal.

Quadros  Tempo (s)  Etapa              Resultado simulado

 100–103   0,500–0,510  Probe           Re-  O cliente encontrou a rede INFNET-LAB.
                        quest/Response

 110–113   0,540–0,550   Authentication      O ponto de acesso respondeu com sucesso à autentica-
                                               ção 802.11 de sistema aberto.

 120–124   0,580–0,600   Association        A resposta apresentou código de status 0, indicando
                                                     sucesso.

 130–145   0,630–0,705  EAPOL-Key       O cliente e o ponto de acesso concluíram a troca de
                                               quatro mensagens.

     180         0,900  DHCP Discover     O cliente procurou um servidor DHCP.

     192         0,960  DHCP Offer       O servidor ofereceu o endereço 10.20.0.25.

     204         1,020  DHCP Request     O cliente solicitou o endereço oferecido.

     216         1,080  DHCP ACK       O servidor confirmou a concessão de 10.20.0.25.





Gabriel Domingues Silva                      Turma 26E4-3                                  Página 8 de 20

### Página 11

Instituto Infnet                                                                 Análise com Wireshark – TP2


    O intervalo entre o primeiro pedido de descoberta e a confirmação da concessão IP foi de

                              Tentrada = 1,080 −0,500 = 0,580 s = 580 ms.

    A etapa DHCP ocupou

                         TDHCP = 1,080 −0,900 = 180 ms.


O que a sequência comprova

O quadro 124 confirma a associação ao ponto de acesso. O quadro 216 confirma a concessão de
um endereço IPv4. O acesso à Internet exigiria evidência adicional, como uma resposta de um
 serviço externo.


2.3  eapol_handshake.txt

O filtro eapol permite localizar a negociação de chaves. Para associar as mensagens à conexão
correta, a análise também confere os endereços do cliente e do ponto de acesso.


              Tabela 8: Estrutura das quatro mensagens EAPOL-Key simuladas.

Msg.  Quadro  Sentido      Contador  Conteúdo relevante

M1         130  AP →cliente           7  O AP envia o valor aleatório ANonce.

M2         135   Cliente →AP           7  O cliente envia seu SNonce e um código de integridade
                                      MIC.

M3         140  AP →cliente           8  O AP envia o MIC e dados de chave protegidos, inclu-
                                              indo a chave de grupo do cenário.

M4         145   Cliente →AP           8  O cliente confirma a conclusão da troca com um MIC.


      Interpretação dos campos. Os valores ANonce e SNonce participam da derivação da
chave da sessão. O MIC permite verificar a integridade da mensagem. O contador de repetição, ou
replay counter, ajuda a correlacionar cada resposta ao pedido correspondente.

    A senha não é transmitida nas quatro mensagens. No cenário WPA2-Personal, as partes
derivam as chaves a partir do segredo compartilhado, dos valores aleatórios e dos endereços dos
participantes.

    A negociação simulada durou

                          TEAPOL = 0,705 −0,630 = 75 ms.


2.4  descriptografia_wpa2.txt

A validação compara o mesmo quadro antes e depois da configuração da credencial de laboratório
no Wireshark. Esse procedimento evita atribuir à descriptografia um pacote que já estivesse legível
na captura.


   1. O analista abre a cópia de captura_wireless.pcap e seleciona o quadro 216.


Gabriel Domingues Silva                      Turma 26E4-3                                  Página 9 de 20

### Página 12

Instituto Infnet                                                                 Análise com Wireshark – TP2


   2. Nas preferências do protocolo IEEE 802.11, habilita a descriptografia e abre a lista de chaves.

   3. Para uma senha textual, seleciona wpa-pwd e informa a senha do laboratório seguida de
      dois-pontos e do SSID exato INFNET-LAB.

   4. O analista recarrega a captura e retorna ao quadro 216 pelo filtro frame.number == 216.

   5. A análise confere a mensagem DHCP, o endereço concedido e o identificador da transação.



                    Tabela 9: Comparação do quadro 216 no Wireshark.

Condição           Resultado simulado

Sem a credencial    O analisador exibiu o cabeçalho 802.11 e o corpo protegido por CCMP.

Com a credencial    O analisador decodificou IPv4, UDP e DHCP ACK. O endereço concedido foi
                     10.20.0.25.


    A descriptografia alterou a interpretação exibida pelo analisador. O quadro armazenado no
PCAP original permaneceu cifrado. Uma aplicação que utilizasse TLS continuaria a ter sua própria
camada de proteção.


2.5  estatisticas_wifi.txt

A análise utilizou Wireless →WLAN Traffic para examinar as redes e os participantes, os filtros de
tipo para conferir as contagens e Analyze →Expert Information para revisar ocorrências sinalizadas
pelo Wireshark.


               Tabela 10: Distribuição dos 12 000 quadros simulados no canal 6.

                          Categoria     Quadros  Participação

                           Gerenciamento      2 400         20,0%

                             Controle            3 600         30,0%

                         Dados              6 000         50,0%

                           Total           12 000      100,0%


      Para examinar retransmissões de dados, a análise aplicou o filtro abaixo.


wlan.fc.type == 2 && wlan.fc.retry == 1


      Dos 6 000 quadros de dados, 180 apresentaram o bit Retry. A proporção foi de

                                   180
                         × 100 = 3,0%.
                                  6 000

    O denominador corresponde apenas aos quadros de dados. Se fossem considerados todos os
quadros da captura, o resultado seria 1,5%, uma medida diferente.



Gabriel Domingues Silva                      Turma 26E4-3                                 Página 10 de 20

### Página 13

Instituto Infnet                                                                 Análise com Wireshark – TP2


      Expert Information. No cenário simulado, o painel não indicou erro de decodificação que
impedisse a leitura da associação ou do DHCP. A contagem de retransmissões veio do filtro Retry.

 Limite da estatística

Uma retransmissão pode ter sido recebida com sucesso. Portanto, 3,0% de quadros de dados
 marcados como Retry não equivalem a 3,0% de perda de pacotes IP.


2.6  flag_atividade2.txt


                   Análise operacional de rede Wi-Fi executada





Gabriel Domingues Silva                      Turma 26E4-3                                 Página 11 de 20

### Página 14

Instituto Infnet                                                                 Análise com Wireshark – TP2

3  Protocolos multimídia e streaming

Objetivo. Relacionar a negociação da sessão aos fluxos de vídeo e áudio, interpretar a estrutura
dos pacotes e calcular métricas de continuidade e temporização.


3.1  captura_streaming.pcap

O cenário utiliza um servidor RTSP em 10.30.0.10 e um receptor em 10.30.0.20, conectados à
mesma rede Docker de laboratório. A captura começa antes da solicitação de reprodução e termina
após o encerramento da sessão.

    A transmissão contém 20 segundos de vídeo H.265 e uma faixa de áudio G.711 PCMA. A
faixa de áudio foi acrescentada ao cenário para permitir a demonstração do RTP Player.


                    Tabela 11: Fluxos previstos na captura de streaming.

Componente    Parâmetros          Função

Controle       RTSP sobre TCP, porta   Descrever, configurar, iniciar e encerrar a sessão.
                 8554

Vídeo         RTP sobre UDP, destino   Transportar vídeo H.265 com relógio de 90 kHz.
                 5004

Áudio         RTP sobre UDP, destino   Transportar áudio PCMA com relógio de 8 kHz.
                 5006

Relatórios      RTCP sobre UDP        Fornecer informações de temporização e recepção.


    A captura pública 1920x1080_H.265.pcapng é uma referência para vídeo H.265 sobre RTP
com negociação RTSP. A faixa PCMA, as portas e as métricas acima pertencem exclusivamente à
simulação.


3.2  protocolo_transporte_midia.txt

A identificação dos protocolos acompanha a ordem em que o receptor iniciou a reprodução.

   1. DESCRIBE. O receptor solicitou a descrição da sessão. A resposta trouxe o SDP com as
      faixas e os formatos disponíveis.

   2. SETUP. O receptor e o servidor negociaram o transporte e as portas de cada faixa.

   3. PLAY. O receptor solicitou o início da reprodução. Em seguida, apareceram os fluxos RTP.

   4. TEARDOWN. O receptor solicitou o encerramento da sessão.

       Filtro de exibição

rtsp || sdp || rtp || rtcp

      Conclusão. O RTSP controlou a sessão, o SDP descreveu a mídia e o RTP transpor-
tou os dados sobre UDP. A análise não identificou manifestos nem requisições de segmentos que
caracterizassem HLS ou DASH nessa sessão.


Gabriel Domingues Silva                      Turma 26E4-3                                 Página 12 de 20

### Página 15

Instituto Infnet                                                                 Análise com Wireshark – TP2


3.3  codificacao_midia.txt

O trecho simulado do SDP associou cada tipo de payload ao respectivo codec.


a=rtpmap:96 H265/90000
a=rtpmap:8 PCMA/8000


    O tipo de payload 96 é dinâmico. Sua associação a H.265 depende da descrição da sessão.
O valor 90 000 indica a frequência do relógio RTP do vídeo, em unidades por segundo.


                  Tabela 12: Fragmentação de uma unidade de vídeo H.265.

Sequência  Timestamp  Marcador  Interpretação

     10 000       900 000       0        Início de uma unidade NAL fragmentada.

     10 001       900 000       0       Continuação da mesma unidade.

     10 002       900 000       1      Fim do fragmento e último pacote da unidade de acesso neste
                                        exemplo.

     10 003       903 600       0        Início da unidade de acesso seguinte.


     Uma unidade NAL é uma estrutura do fluxo codificado H.265. Quando ela não cabe em
um único pacote, pode ser dividida em unidades de fragmentação. Os indicadores de início e fim
dessas unidades permitem reconhecer os limites da NAL.

      Derivação da cadência. No trecho simulado, duas imagens consecutivas apresentam
diferença de 3 600 unidades no relógio RTP.

                                 903 600 −900 000
                       ∆t =           = 0,040 s.
                                      90 000

Mantido esse intervalo, a cadência corresponde a

                                   1
                         = 25 imagens/s.
                                     0,040

      Os três primeiros pacotes compartilham o mesmo timestamp porque pertencem ao mesmo
instante de apresentação. O número de sequência, por sua vez, avança a cada pacote.


3.4  metricas_streaming.txt

Lacunas e reordenação

O fluxo de vídeo apresentou sequências de 10 000 a 14 999, sem reinício nem retorno do contador a
zero. A análise considerou todo o intervalo e contou apenas sequências únicas.

                               Nesperado = 14 999 −10 000 + 1 = 5 000,
                               Nobservado = 4 999,
                                Nausente = 5 000 −4 999 = 1,
                                      1
                                  Pausente =    × 100 = 0,02%.
                                     5 000


Gabriel Domingues Silva                      Turma 26E4-3                                 Página 13 de 20

### Página 16

Instituto Infnet                                                                 Análise com Wireshark – TP2



                 Tabela 13: Duas ocorrências com interpretações diferentes.

Ordem de chegada              Interpretação

12 340, 12 342, 12 341, 12 343      O pacote 12 341 chegou fora de ordem. A sequência ficou completa.

13 205, 13 206, 13 208, 13 209      O pacote 13 207 permaneceu ausente até o fim da captura.


    A lacuna comprova a ausência do pacote no arquivo examinado. Uma captura simultânea
na origem ajudaria a distinguir perda no caminho de descarte no próprio ponto de observação.


Jitter

O jitter RTP estima a variação do tempo de trânsito entre pacotes. O cálculo compara o intervalo
de chegada com o intervalo expresso pelos timestamps RTP, ambos convertidos para a mesma
unidade.

     Na faixa de áudio, dois pacotes consecutivos foram gerados com intervalo de 20 ms e che-
garam com intervalo de 24 ms. A diferença absoluta foi de 4 ms.

      Se a estimativa anterior era de 2 ms, a atualização segundo o método da RFC 3550 resulta
em
                                    |D| −Janterior       4 −2
                     Jnovo = Janterior +        = 2 +    = 2,125 ms.
                                       16             16

       Esse valor é uma atualização do estimador para o par selecionado. A média e o máximo do
fluxo completo exigem a análise dos demais pacotes.


Latência

A captura principal foi feita apenas no receptor. Por isso, a latência de rede em um único sentido
ficou indeterminada.

     Como demonstração independente, se duas sondas sincronizadas registrassem o mesmo pa-
cote na origem em 2,100 s e no destino em 2,135 s, o atraso estimado seria

                               2,135 −2,100 = 0,035 s = 35 ms.

Esse exemplo não inclui o tempo gasto na codificação, no armazenamento temporário ou na exibição
da imagem.


3.5  wireshark_midia_avancado.txt

   1. Em Telephony →RTP →RTP Streams, o analista separou as faixas por origem, destino e
    SSRC.

   2. Em Stream Analysis, examinou a sequência do vídeo e localizou a lacuna correspondente ao
     pacote 13 207.

   3. Na faixa de áudio, comparou os intervalos de chegada com a duração nominal de 20 ms por
      pacote.

   4. No RTP Player, selecionou o fluxo PCMA e reproduziu a faixa de áudio de teste.


Gabriel Domingues Silva                      Turma 26E4-3                                 Página 14 de 20

### Página 17

Instituto Infnet                                                                 Análise com Wireshark – TP2


   5. Para o vídeo H.265, a análise permaneceu nos cabeçalhos RTP e na fragmentação do payload.


Resultado da análise multimídia

O fluxo de vídeo apresentou uma sequência ausente em 5 000 esperadas. A faixa de áudio pôde
 ser reproduzida na simulação. Sem reconstruir e decodificar o vídeo, a análise não determinou
 se a lacuna produziu defeito visível.


3.6  flag_atividade3.txt


                   Protocolos multimídia e streaming analisados





Gabriel Domingues Silva                      Turma 26E4-3                                 Página 15 de 20

### Página 18

Instituto Infnet                                                                 Análise com Wireshark – TP2

4  Fluxos VoIP, RTP/SRTP e SIP/TLS

Objetivo. Reconstruir uma chamada a partir da sinalização SIP, associar os parâmetros SDP aos
fluxos RTP e avaliar como a proteção da sinalização e da mídia altera a análise.


4.1  captura_voip.pcap

O cenário contém dois terminais SIP em uma rede Docker isolada. O terminal A utiliza o endereço
10.40.0.10 e o terminal B utiliza 10.40.0.20.
    O arquivo simulado reúne duas chamadas consecutivas, identificadas por valores distintos
de Call-ID. A separação permite comparar os resultados sem atribuir a uma chamada propriedades
observadas na outra.


                  Tabela 14: Chamadas simuladas e finalidade de cada uma.

Chamada    Sinalização       Mídia         Finalidade

A            SIP sobre UDP    RTP           Reconstrução do diálogo e extração de áudio G.711.

B            SIP sobre TLS 1.3   SRTP         Comparação entre a proteção da sinalização e a
                                                    proteção do conteúdo de voz.


4.2  sip_analise.txt

A chamada A recebeu o identificador TP2-a@lab.invalid. O campo Call-ID agrupou as mensagens
do diálogo. O campo CSeq permitiu distinguir a resposta ao convite da resposta ao encerramento.


                  Tabela 15: Linha do tempo da sinalização da chamada A.

Tempo (s)  Sentido  Mensagem  Significado

      0,000  A →B   INVITE    A propõe a chamada e envia uma oferta SDP.

      0,080  B →A    180 Ringing  B informa que está alertando o destinatário.

      1,200  B →A    200 OK    B aceita o INVITE e envia a resposta SDP.

      1,220  A →B  ACK      A confirma o recebimento da resposta final ao INVITE.

     31,250  A →B   BYE      A solicita o encerramento da chamada.

     31,270  B →A    200 OK    B confirma o recebimento do BYE.


     Tempo até o atendimento. O intervalo entre o INVITE e o 200 OK correspondente foi
de 1,200 s. O segundo 200 OK pertence à transação BYE.


Negociação da mídia

Oferta do terminal A


c=IN IP4 10.40.0.10
m=audio 40000 RTP/AVP 0 8
a=rtpmap:0 PCMU/8000


Gabriel Domingues Silva                      Turma 26E4-3                                 Página 16 de 20

### Página 19

Instituto Infnet                                                                 Análise com Wireshark – TP2


a=rtpmap:8 PCMA/8000
a=ptime:20
a=sendrecv

      Resposta do terminal B

c=IN IP4 10.40.0.20
m=audio 41000 RTP/AVP 0
a=rtpmap:0 PCMU/8000
a=ptime:20
a=sendrecv

    O terminal A ofereceu PCMU e PCMA. O terminal B selecionou PCMU, variante de G.711
que utiliza a lei µ. A linha c= informou o endereço de conexão. A linha m= indicou a porta de
recepção e os formatos de mídia. O atributo sendrecv indicou comunicação nos dois sentidos.


4.3  rtp_analise.txt

O SSRC identifica uma fonte de sincronização dentro da sessão RTP. A análise separou os dois
sentidos da chamada antes de calcular duração, continuidade e taxa de dados.


                          Tabela 16: Fluxos RTP da chamada A.

                 Campo          A →B    B →A

                         Porta de destino          41000        40000

                   SSRC                0x1A2B3C4D  0x5E6F7081

                      Codec            PCMU    PCMU

                         Sequência inicial          20 000        30 000

                         Sequência final            21 499        31 499

                      Timestamp inicial        160 000       320 000

                         Incremento por pacote      160          160

                         Pacotes únicos            1 500         1 500

                        Lacunas observadas          0            0



Duração de cada pacote

Com relógio de 8 000 unidades por segundo e incremento de 160 unidades, cada pacote representa
                                     160
                                   Tpacote =    = 0,020 s = 20 ms.
                                    8 000

Duração da mídia

Na ausência de supressão de silêncio e de lacunas, cada direção contém

                                     Táudio = 1 500 × 0,020 = 30 s.

Os dois fluxos ocorreram simultaneamente. A duração da conversa permaneceu em aproximada-
mente 30 segundos.


Gabriel Domingues Silva                      Turma 26E4-3                                 Página 17 de 20

### Página 20

Instituto Infnet                                                                 Análise com Wireshark – TP2


Taxa de dados

O G.711 PCMU representa cada amostra em 8 bits. Para um canal de áudio com 8 000 amostras
por segundo,
                                Ráudio = 8 000 × 8 = 64 000 bit/s.

      Cada pacote contém 160 bytes de áudio. Considerando cabeçalhos mínimos de IPv4, UDP
e RTP, sem opções ou extensões, a taxa por sentido na camada IP é

                    RIP = (160 + 20 + 8 + 12) × 8 × 50 = 80 000 bit/s.

    A diferença entre 64 e 80 kbit/s corresponde aos cabeçalhos. O cálculo exclui Ethernet,
RTCP e sinalização SIP.


4.4  srtp_analise.txt

Na chamada B, o cenário utiliza DTLS-SRTP para estabelecer a proteção da mídia. A configuração
dos terminais e o perfil de mídia negociado no SDP sustentam essa identificação.


                    Tabela 17: Visibilidade da mídia nas duas chamadas.

Elemento        Chamada A com RTP           Chamada B com SRTP

Endereços e portas     Visíveis.                                      Visíveis.

Sequência,    times-   Disponíveis para análise.               Permanecem observáveis no perfil ado-
tamp e SSRC                                                    tado.

Conteúdo da voz       Decodificável com o codec negociado.      Cifrado. A análise não dispõe das cha-
                                                                  ves de mídia.

Integridade e repeti-  O RTP básico não oferece autenticação  O perfil adotado autentica os pacotes e
ção                      criptográfica.                           permite detectar repetições.


    A aparência dos bytes do payload, isoladamente, é insuficiente para comprovar o uso de
SRTP. O diagnóstico depende da negociação e das características do fluxo.


4.5  sip_tls_descriptografia.txt

A chamada B utiliza TLS 1.3 para proteger a sinalização SIP. O cenário pressupõe que o terminal
de teste forneceu ao analista um arquivo de segredos da própria sessão TLS. As chaves de mídia
SRTP permaneceram indisponíveis.

   1. O analista identificou a conexão TLS entre os terminais e verificou a presença do início da
      negociação.

   2. Nas preferências do protocolo TLS do Wireshark, selecionou o arquivo de segredos correspon-
     dente à sessão de laboratório.

   3. Após recarregar a captura, examinou as mensagens SIP e SDP decodificadas e conferiu o
     Call-ID da chamada B.

   4. A análise verificou separadamente se o conteúdo de voz podia ser reproduzido.


Gabriel Domingues Silva                      Turma 26E4-3                                 Página 18 de 20

### Página 21

Instituto Infnet                                                                 Análise com Wireshark – TP2


Resultado simulado

O Wireshark passou a exibir o INVITE, a resposta 200 OK, o ACK e o BYE da chamada B.
O áudio permaneceu cifrado. Nesse cenário, os segredos da conexão SIP/TLS não fornecem as
 chaves da sessão DTLS-SRTP.

    A chave privada do certificado do servidor, isoladamente, não permite recuperar os segredos
de tráfego de uma sessão TLS 1.3. O arquivo de segredos de laboratório deve permanecer separado
do relatório e das cópias de circulação pública.


4.6  voip_extracao_audio.txt

A extração foi modelada para a chamada A, cujo payload PCMU estava disponível. O procedimento
preserva a separação dos interlocutores para facilitar a conferência da gravação.

   1. Em Telephony →VoIP Calls, o analista selecionou a chamada A pelo Call-ID.

   2. Em RTP Streams, conferiu os dois SSRCs, o codec e as portas negociadas no SDP.

   3. No RTP Player, reproduziu cada direção separadamente e verificou a correspondência com o
     terminal de origem.

   4. O analista selecionou a exportação de áudio decodificado em formato WAV, mantendo um
     arquivo por direção.

   5. A duração de cada gravação foi comparada aos 30 segundos calculados a partir dos pacotes
    RTP.


                    Tabela 18: Produtos de áudio previstos na simulação.

Arquivo derivado    Origem            Resultado simulado

voz_a_b.wav         SSRC 0x1A2B3C4D     30 s de áudio do terminal A.
voz_b_a.wav         SSRC 0x5E6F7081     30 s de áudio do terminal B.

Chamada B             Fluxos SRTP        Sem exportação de voz inteligível.


      Conferência do tamanho. Se a exportação produzir áudio PCM mono de 16 bits a 8
kHz, cada direção conterá aproximadamente

                              30 × 8 000 × 2 = 480 000 bytes

de amostras, além do cabeçalho WAV. O tamanho pode variar conforme o formato de exportação
e o tratamento dos intervalos de silêncio.

      Rastreabilidade. O registro de cada derivado deve associar o nome do WAV ao arquivo
de origem, ao Call-ID, ao SSRC, à direção, às opções de reprodução e ao SHA-256 do arquivo
exportado.


4.7  flag_atividade4.txt


               Fluxos VoIP RTP e SIP analisados e mídia extraída



Gabriel Domingues Silva                      Turma 26E4-3                                 Página 19 de 20

### Página 22

Instituto Infnet                                                                 Análise com Wireshark – TP2

Síntese dos resultados



                Tabela 19: Conclusões sustentadas pelos dados da simulação.

Atividade     Resultado                            Limite da interpretação

1. Rádio        Três BSSIDs anunciaram redes no canal 6.  A captura não determina a quantidade
              Houve uma associação confirmada.          de equipamentos físicos nem descreve os
                                                        demais canais.

2. Wi-Fi     O cliente recebeu o endereço 10.20.0.25   A concessão DHCP não comprova acesso à
               580 ms após o primeiro Probe Request.       Internet.

3. Streaming   Uma sequência de vídeo permaneceu au-   O ponto de captura não permite localizar
                  sente entre 5 000 esperadas.                a causa da ausência nem determinar seu
                                                                       efeito visual.

4. VoIP      A chamada A forneceu 30 s de áudio por   A proteção SRTP impediu a recuperação
                  direção. Na chamada B, a sinalização ficou   da voz da chamada B sem as chaves de
                     legível.                                      mídia.


O resultado central da investigação foi a distinção entre eventos que ocorrem em camadas diferentes.
A associação Wi-Fi, a concessão de endereço IP, a negociação de mídia e a reprodução de áudio
exigem evidências próprias. A correlação entre quadros, identificadores de sessão e tempos permitiu
reconstruir essas etapas e delimitar as conclusões de cada atividade.


Referências bibliográficas

   1. Wireshark Foundation. Versões e distribuição do Wireshark.

   2. Wireshark Foundation. Catálogo de capturas de exemplo.

   3. Wireshark Foundation. Manual do Dumpcap e manual do TShark.

   4. Wireshark Foundation. Guia de análise e reprodução de fluxos RTP.

   5. IETF. RFC 3550 – RTP e cálculo do jitter de chegada.

   6. IETF. RFC 7798 – Transporte de vídeo H.265 sobre RTP.

   7. IETF. RFC 3261 – Protocolo SIP e RFC 8866 – Descrição de sessão com SDP.

   8. IETF. RFC 3711 – Proteção de mídia com SRTP e RFC 5764 – Estabelecimento de chaves
    SRTP com DTLS.





Gabriel Domingues Silva                      Turma 26E4-3                                 Página 20 de 20
