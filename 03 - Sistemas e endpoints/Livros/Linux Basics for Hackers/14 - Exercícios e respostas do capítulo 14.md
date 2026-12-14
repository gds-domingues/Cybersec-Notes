---
tipo: referência
notion_id: 1c3b843c69aa81d28d88fd8831aab3d2
fonte_url: https://app.notion.com/p/1c3b843c69aa81d28d88fd8831aab3d2
titulo_original: Capítulo 14
caminho_original:
- GDS Defence
- Conteúdo
- 'Biblioteca '
- Biblioteca
- Linux Basics for Hackers
- Exercícios e respostas
tags_originais: []
ultima_edicao_origem: '2025-03-27T17:46:52.319Z'
tags:
- area/sistemas-e-endpoints
- tipo/referencia
- origem/gds-defence
- tecnologia/linux
- estudo/exercicio-livro
- tema/redes-sem-fio
- tema/wireless
estado_importacao: integral
cobertura_conteudo: completa
responsavel: gds_area_03
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
papel_estudo: exercicio-livro
obra: Linux Basics for Hackers
capitulo: 14
ordem_leitura: 29
---
# 14 - Exercícios e respostas do capítulo 14

[[03 - Sistemas e endpoints/Livros/Linux Basics for Hackers/00 - Índice - Linux Basics for Hackers|Linux Basics for Hackers]]  ·  [[03 - Sistemas e endpoints/Livros/Linux Basics for Hackers/14 - Compreendendo e Inspecionando Redes Wireless|Leitura]]  ·  [[03 - Sistemas e endpoints/Livros/Linux Basics for Hackers/13 - Exercícios e respostas do capítulo 13|← Anterior]]  ·  [[03 - Sistemas e endpoints/Livros/Linux Basics for Hackers/15 - Exercícios e respostas do capítulo 15|Próximo →]]

Exercícios – Capítulo 14: Compreendendo e Inspecionando Redes Wireless

1. Qual comando é utilizado para listar as interfaces de rede no Linux?
2. Como colocar uma interface Wi-Fi no modo monitor?
3. Qual ferramenta da suíte aircrack-ng é usada para capturar dados de APs?
4. Explique o que é ESSID e BSSID.
5. Qual comando exibe os APs dentro do alcance de sua interface Wi-Fi?
6. Como iniciar uma varredura de dispositivos Bluetooth usando <code>hcitool</code>?
7. Qual a diferença entre os modos <b>gerenciado</b> e <b>monitor</b> nas interfaces Wi-Fi?
8. Como capturar o tráfego wireless com <code>airodump-ng</code>?
9. O que é o comando <code>hciconfig</code> e para que ele é usado?
10. Quais informações são exibidas pelo comando <code>iwconfig</code>?

Respostas dos Exercícios – Capítulo 14

1. Use o comando <code>ifconfig</code>.
2. Use o comando <code>airmon-ng start wlan0</code>.
3. O comando é <code>airodump-ng</code>.
4. ESSID é o nome da rede, enquanto BSSID é o identificador único (MAC) do AP.
5. Use o comando <code>iwlist wlan0 scan</code>.
6. O comando é <code>hcitool scan</code>.
7. O modo gerenciado conecta a APs, enquanto o modo monitor captura todo o tráfego wireless.
8. O comando é <code>airodump-ng wlan0mon</code>.
9. O <code>hciconfig</code> é utilizado para gerenciar interfaces Bluetooth.
10. O <code>iwconfig</code> exibe informações como o ESSID, modo, potência do sinal, entre outros detalhes.

[Original no Notion](https://app.notion.com/p/1c3b843c69aa81d28d88fd8831aab3d2)
