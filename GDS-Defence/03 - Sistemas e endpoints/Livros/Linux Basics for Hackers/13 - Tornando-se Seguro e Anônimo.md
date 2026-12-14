---
tipo: referência
notion_id: 1c3b843c69aa815ea62ddce59f097aa6
fonte_url: https://app.notion.com/p/1c3b843c69aa815ea62ddce59f097aa6
titulo_original: Capítulo 13
caminho_original:
- GDS Defence
- Conteúdo
- 'Biblioteca '
- Biblioteca
- Linux Basics for Hackers
- Linux Basics for Hackers
tags_originais:
- Tornando-se Seguro e Anônimo
ultima_edicao_origem: '2025-03-27T17:47:12.854Z'
tags:
- area/sistemas-e-endpoints
- tipo/referencia
- origem/gds-defence
- tecnologia/linux
- estudo/capitulo
- tema/sistemas-operacionais
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Biblioteca/Biblioteca/Linux Basics for Hackers/Linux Basics for Hackers/Capítulo 13 1c3b843c69aa815ea62ddce59f097aa6.md
cobertura_conteudo: completa
responsavel: gds_area_03
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
notion_ids_associados:
- 1c3b843c69aa8128bd93dac6dc9deb75
fontes_associadas:
- https://app.notion.com/p/1c3b843c69aa8128bd93dac6dc9deb75
caminhos_notion_associados:
- GDS Defence / Cursos / 30 Dias de CyberSec / Linux Basics for Hackers
papel_estudo: capitulo
obra: Linux Basics for Hackers
capitulo: 13
cursos_associados:
- 30 Dias de CyberSec
ordem_leitura: 26
---
# 13 - Tornando-se Seguro e Anônimo

[[03 - Sistemas e endpoints/Livros/Linux Basics for Hackers/00 - Índice - Linux Basics for Hackers|Linux Basics for Hackers]]  ·  [[03 - Sistemas e endpoints/Livros/Linux Basics for Hackers/13 - Exercícios e respostas do capítulo 13|Prática]]  ·  [[03 - Sistemas e endpoints/Livros/Linux Basics for Hackers/12 - Usando e Abusando de Serviços|← Anterior]]  ·  [[03 - Sistemas e endpoints/Livros/Linux Basics for Hackers/14 - Compreendendo e Inspecionando Redes Wireless|Próximo →]]

Também em [[01 - Fundamentos de segurança/Cursos/30 Dias de CyberSec/00 - Curso - 30 Dias de CyberSec|30 Dias de CyberSec]]

Tags: Tornando-se Seguro e Anônimo
Capítulo: 13

### Capítulo 13: Tornando-se Seguro e Anônimo

Atualmente, praticamente tudo o que fazemos na internet é monitorado. Seja o Google acompanhando nossas pesquisas, visitas a sites e e-mails, ou a Agência de Segurança Nacional dos Estados Unidos (NSA) catalogando todas as nossas atividades, cada movimento online está sendo gravado e analisado. Um indivíduo comum — e principalmente um hacker — precisa entender como limitar essa vigilância e manter-se relativamente anônimo na web para minimizar essa vigilância constante.

Neste capítulo, você aprenderá a navegar na web de maneira anônima (ou o mais próximo disso possível) utilizando quatro métodos principais:

- **A Rede Onion (Tor)**
- **Servidores Proxy**
- **Redes Virtuais Privadas (VPNs)**
- **E-mail criptografado**

Nenhum método isolado pode garantir sua segurança contra olhares curiosos, e, com recursos suficientes, qualquer um pode ser rastreado. No entanto, esses métodos tornarão o trabalho do rastreador muito mais difícil.

### Como a Internet nos Entrega

Em um nível básico, existem algumas maneiras óbvias de como nossas atividades na internet são monitoradas. Primeiro, o **endereço IP** identifica você enquanto navega pela internet. Cada pacote de dados enviado da sua máquina contém o seu endereço IP, o que facilita o rastreamento das suas atividades. Além disso, serviços de e-mail como o Gmail escaneiam suas mensagens em busca de palavras-chave, para exibir anúncios mais relevantes.

A maioria dos sites rastreia seus visitantes por meio do endereço IP, armazenando informações como localização e histórico de navegação. Uma maneira de visualizar isso é com o comando `traceroute`, que permite ver os roteadores pelos quais seus pacotes passam até alcançar o destino final.

**Figura 13-1**: O sistema de roteamento em camadas (Tor) usando dados criptografados.

### O Sistema de Roteamento Onion (Tor)

O **Tor** (The Onion Router) foi desenvolvido inicialmente pelo Departamento de Pesquisa Naval dos EUA, com o objetivo de criar uma forma de navegação anônima na internet para espionagem. Esse sistema funciona criptografando o tráfego e criando múltiplas camadas de anonimato. Cada pacote de dados percorre uma rede de mais de 7.000 roteadores ao redor do mundo, com cada um removendo uma camada de criptografia e revelando apenas o próximo destino.

Para começar a usar o Tor, basta baixar o navegador **Tor Browser** no site oficial [torproject.org](https://www.torproject.org/). O navegador se conecta a uma rede separada de roteadores, ocultando sua identidade e permitindo a navegação anônima na web e no dark web, como mostrado na **Figura 13-2**.

**Figura 13-2**: Página inicial do navegador Tor.

### Preocupações com a Segurança

Embora o Tor seja eficaz contra serviços comerciais, como Google, ele não é infalível. Autoridades como a NSA executam seus próprios roteadores Tor e têm técnicas como **correlação de tráfego**, que examinam padrões de tráfego para quebrar o anonimato da rede.

### Servidores Proxy

Outra estratégia comum para alcançar o anonimato é o uso de **servidores proxy**. Eles atuam como intermediários: o usuário se conecta ao proxy, e o tráfego recebe o endereço IP do proxy antes de ser enviado ao destino. Ao retornar, o proxy redireciona o tráfego de volta para o usuário, conforme mostrado na **Figura 13-3**.

**Figura 13-3**: Tráfego sendo executado por um servidor proxy.

Kali Linux oferece a ferramenta **proxychains** para configurar proxies e ocultar seu tráfego.

### Redes Virtuais Privadas (VPNs)

As **VPNs** oferecem outra maneira de garantir anonimato. Com uma VPN, você se conecta a um roteador intermediário, que substitui seu IP real pelo IP da VPN, protegendo assim sua identidade. Além disso, todo o tráfego entre o computador e o servidor VPN é criptografado. Entre os principais serviços de VPN estão **IPVanish**, **NordVPN**, **ExpressVPN** e **CyberGhost**.

**Figura 13-4**: Configurando proxies no arquivo de configuração.

### E-mail Criptografado

Para proteger suas comunicações, uma alternativa ao e-mail tradicional é o uso de serviços como o **ProtonMail**, que criptografa suas mensagens de ponta a ponta, garantindo que nem mesmo os administradores do serviço possam lê-las. Isso torna a interceptação de comunicações muito mais difícil, conforme ilustrado na **Figura 13-5**.

**Figura 13-5**: Tela de login do ProtonMail.
