---
tipo: referência
notion_id: 1c3b843c69aa81289449f4d4a29275ae
fonte_url: https://app.notion.com/p/1c3b843c69aa81289449f4d4a29275ae
titulo_original: Capítulo 3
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
- tema/redes
estado_importacao: integral
cobertura_conteudo: completa
responsavel: gds_area_03
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
papel_estudo: exercicio-livro
obra: Linux Basics for Hackers
capitulo: 3
ordem_leitura: 7
---
# 03 - Exercícios e respostas do capítulo 3

[[03 - Sistemas e endpoints/Livros/Linux Basics for Hackers/00 - Índice - Linux Basics for Hackers|Linux Basics for Hackers]]  ·  [[03 - Sistemas e endpoints/Livros/Linux Basics for Hackers/03 - Analisando e Gerenciando Redes|Leitura]]  ·  [[03 - Sistemas e endpoints/Livros/Linux Basics for Hackers/02 - Exercícios e respostas do capítulo 2|← Anterior]]  ·  [[03 - Sistemas e endpoints/Livros/Linux Basics for Hackers/04 - Exercícios e respostas do capítulo 4|Próximo →]]

Exercícios – Capítulo 3: Analisando e Gerenciando Redes

1. Qual comando você usaria para ver as interfaces de rede ativas no Linux?
2. Como você pode alterar o endereço IP da interface <code>eth0</code> para 192.168.1.10?
3. Qual o comando para mudar o endereço MAC da interface <code>eth0</code> para <code>00:11:22:33:44:55</code>?
4. Como você verifica se há adaptadores sem fio disponíveis no sistema?
5. Explique a diferença entre <code>ifconfig</code> e <code>iwconfig</code>.
6. Como você reinicia o DHCP para obter um novo endereço IP sem reiniciar o sistema?
7. Qual comando exibe informações detalhadas sobre o endereço de loopback (<code>localhost</code>)?
8. Como listar as informações de todas as interfaces de rede, incluindo as inativas?
9. Como verificar a máscara de rede e o endereço de broadcast de uma interface?
10. Qual comando altera a máscara de rede da interface <code>eth0</code> para <code>255.255.255.0</code>?
11. Explique o que é o modo gerenciado (<code>Managed Mode</code>) em uma interface sem fio.
12. O que significa spoofing do endereço MAC, e por que isso é útil para hackers?
13. Qual o comando para verificar a potência de transmissão de um adaptador sem fio?
14. Como adicionar manualmente um DNS ao arquivo <code>/etc/resolv.conf</code>?
15. Como verificar o nome do servidor de e-mail de um domínio usando a ferramenta <code>dig</code>?
16. Qual o propósito do arquivo <code>/etc/hosts</code> no gerenciamento de redes?
17. Como você verificaria o status atual do servidor DHCP em seu sistema?
18. O que é o endereço IP de broadcast, e como ele é útil na comunicação de redes?
19. Como você pode manipular os parâmetros de uma interface de rede usando <code>ifconfig</code> sem reiniciar o sistema?
20. Como verificar as conexões de rede e portas abertas usando a ferramenta <code>netstat</code>?

Respostas dos Exercícios - capítulo 3

1. O comando é <code>ifconfig</code>.
2. Use o comando <code>ifconfig eth0 192.168.1.10</code>.
3. O comando é <code>ifconfig eth0 hw ether 00:11:22:33:44:55</code>.
4. Use o comando <code>iwconfig</code>.
5. O <code>ifconfig</code> é usado para interfaces de rede em geral, enquanto <code>iwconfig</code> é específico para interfaces sem fio.
6. O comando é <code>dhclient eth0</code>.
7. O endereço de loopback pode ser verificado com <code>ifconfig lo</code>.
8. O comando é <code>ifconfig -a</code>.
9. Use <code>ifconfig eth0</code> para verificar a máscara e o broadcast.
10. O comando é <code>ifconfig eth0 netmask 255.255.255.0</code>.
11. O modo gerenciado conecta a interface a um ponto de acesso sem fio, geralmente para navegar na internet.
12. Spoofing de MAC altera o endereço físico da interface de rede, útil para enganar medidas de segurança.
13. Use o comando <code>iwconfig</code> para verificar a potência de transmissão.
14. Edite o arquivo <code>/etc/resolv.conf</code> manualmente com um editor de texto.
15. Use o comando <code>dig exemplo.com mx</code>.
16. O arquivo <code>/etc/hosts</code> mapeia endereços IP para nomes de domínio localmente, ignorando o DNS.
17. O comando é <code>systemctl status dhcpd</code>.
18. O IP de broadcast é usado para enviar dados a todos os dispositivos de uma rede.
19. O comando <code>ifconfig</code> permite configurar parâmetros da interface sem reiniciar.
20. O comando <code>netstat</code> exibe as conexões de rede ativas e as portas em uso.

[Original no Notion](https://app.notion.com/p/1c3b843c69aa81289449f4d4a29275ae)
