---
tipo: curso
notion_id: 1c3b843c69aa81fbbde6e143f89999dc
fonte_url: https://app.notion.com/p/1c3b843c69aa81fbbde6e143f89999dc
titulo_original: DNS
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
- Bug Bounty Course
- Bug Bounty Hunter Courses Notes
- Information Gathering - Web Edition
- Info Gathering Notes
tags_originais:
- DNS
ultima_edicao_origem: '2025-03-27T17:41:51.995Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- tema/protocolos-de-rede
- tecnologia/dns
- estudo/aula
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/Information Gathering - Web Edition/Info Gathering Notes/DNS 1c3b843c69aa81fbbde6e143f89999dc.md
cobertura_conteudo: completa
responsavel: gds_area_14
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
areas_de_origem:
- 02 - Redes e telecomunicações
papel_estudo: aula
curso: Bug Bounty Course
modulo: Information Gathering - Web Edition
areas_relacionadas:
- area/redes-e-telecomunicacoes
---
# DNS

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#Information Gathering - Web Edition|Bug Bounty Course]]  ·  [[02 - Redes e telecomunicações/Mapa - Redes e telecomunicações|Redes e telecomunicações]]

Tags: DNS
Página: 4

## O Sistema de Nomes de Domínio (DNS)

O Sistema de Nomes de Domínio (DNS) atua como o GPS da internet, guiando sua jornada online de pontos de referência memoráveis (nomes de domínio) para coordenadas numéricas precisas (endereços IP). Assim como o GPS traduz o nome de um destino em latitude e longitude para navegação, o DNS traduz nomes de domínio legíveis por humanos (como [www.exemplo.com](http://www.exemplo.com/)) em endereços IP numéricos (como 192.0.2.1) que os computadores usam para se comunicar.

Imagine navegar por uma cidade memorizando a latitude e a longitude exatas de cada local que você deseja visitar. Seria incrivelmente difícil e ineficiente. O DNS elimina essa complexidade ao permitir que usemos nomes de domínio fáceis de lembrar. Quando você digita um nome de domínio em seu navegador, o DNS age como seu navegador, encontrando rapidamente o endereço IP correspondente e direcionando sua solicitação para o destino correto na internet.

Sem o DNS, navegar pelo mundo online seria como dirigir sem um mapa ou GPS – uma tarefa frustrante e propensa a erros.

### Como Funciona o DNS

Imagine que você quer visitar um site como [www.exemplo.com](http://www.exemplo.com/). Você digita esse nome de domínio amigável no seu navegador, mas seu computador não entende palavras – ele fala a linguagem dos números, especificamente endereços IP. Então, como seu computador encontra o endereço IP do site? Entra em cena o DNS, o tradutor confiável da internet.

1. **Seu Computador Pede Direções (Consulta DNS)**: Quando você digita o nome de domínio, seu computador primeiro verifica sua memória (cache) para ver se lembra o endereço IP de uma visita anterior. Se não, ele entra em contato com um resolvedor DNS, geralmente fornecido pelo seu provedor de internet (ISP).
2. **O Resolvedor DNS Verifica Seu Mapa (Pesquisa Recursiva)**: O resolvedor também tem um cache, e se não encontrar o endereço IP lá, começa uma jornada pela hierarquia do DNS. Começa perguntando a um servidor raiz, que é como o bibliotecário da internet.
3. **Servidor Raiz Aponta o Caminho**: O servidor raiz não sabe o endereço exato, mas sabe quem sabe – o servidor de nomes de Domínio de Topo (TLD) responsável pelo final do domínio (por exemplo, .com, .org). Ele aponta o resolvedor na direção certa.
4. **Servidor de Nomes TLD Afina a Busca**: O servidor de nomes TLD é como um mapa regional. Ele sabe qual servidor de nomes autoritativo é responsável pelo domínio específico que você está procurando (por exemplo, exemplo.com) e envia o resolvedor para lá.
5. **Servidor de Nomes Autoritativo Fornece o Endereço**: O servidor de nomes autoritativo é a última parada. Ele é como o endereço da rua do site que você quer. Ele mantém o endereço IP correto e o envia de volta para o resolvedor.
6. **O Resolvedor DNS Retorna a Informação**: O resolvedor recebe o endereço IP e o dá ao seu computador. Ele também o lembra por um tempo (cache), caso você queira revisitar o site em breve.
7. **Seu Computador Conecta**: Agora que seu computador sabe o endereço IP, ele pode se conectar diretamente ao servidor web que hospeda o site, e você pode começar a navegar.

### O Arquivo Hosts

O arquivo hosts é um arquivo de texto simples usado para mapear nomes de host para endereços IP, fornecendo um método manual de resolução de nomes de domínio que ignora o processo DNS. Enquanto o DNS automatiza a tradução de nomes de domínio para endereços IP, o arquivo hosts permite substituições diretas e locais. Isso pode ser particularmente útil para desenvolvimento, solução de problemas ou bloqueio de sites.

O arquivo hosts está localizado em `C:\Windows\System32\drivers\etc\hosts` no Windows e em `/etc/hosts` no Linux e MacOS. Cada linha no arquivo segue o formato:

```php
<Endereço IP>    <Nome do Host> [<Alias> ...]
```

Por exemplo:

```lua
127.0.0.1       localhost
192.168.1.10    devserver.local
```

Para editar o arquivo hosts, abra-o com um editor de texto usando privilégios administrativos/root. Adicione novas entradas conforme necessário e salve o arquivo. As alterações entram em vigor imediatamente, sem necessidade de reiniciar o sistema.

Usos comuns incluem redirecionar um domínio para um servidor local para desenvolvimento:

```lua
127.0.0.1       myapp.local
```

Testar conectividade especificando um endereço IP:

```lua
192.168.1.20    testserver.loca
```

Ou bloquear sites indesejados redirecionando seus domínios para um endereço IP inexistente:

```
0.0.0.0       unwanted-site.com
```

### É Como uma Corrida de Revezamento

Pense no processo DNS como uma corrida de revezamento. Seu computador começa com o nome de domínio e o passa para o resolvedor. O resolvedor então passa a solicitação para o servidor raiz, o servidor TLD e, finalmente, o servidor autoritativo, cada um chegando mais perto do destino. Uma vez encontrado o endereço IP, ele é transmitido de volta para seu computador, permitindo que você acesse o site.

### Conceitos Chave do DNS

No Sistema de Nomes de Domínio (DNS), uma zona é uma parte distinta do namespace de domínio gerenciada por uma entidade ou administrador específico. Pense nisso como um contêiner virtual para um conjunto de nomes de domínio. Por exemplo, exemplo.com e todos os seus subdomínios (como mail.exemplo.com ou blog.exemplo.com) geralmente pertencem à mesma zona DNS.

O arquivo de zona, um arquivo de texto que reside em um servidor DNS, define os registros de recursos (discutidos abaixo) dentro dessa zona, fornecendo informações cruciais para traduzir nomes de domínio em endereços IP.

Para ilustrar, aqui está um exemplo simplificado de como um arquivo de zona para exemplo.com poderia parecer:

```python
$TTL 3600 ; Time-To-Live padrão (1 hora)
@       IN SOA   ns1.example.com. admin.example.com. (
                2024060401 ; Número de série (AAAAAAMMDDNN)
                3600       ; Intervalo de atualização
                900        ; Intervalo de tentativa
                604800     ; Tempo de expiração
                86400 )    ; TTL mínimo

@       IN NS    ns1.example.com.
@       IN NS    ns2.example.com.
@       IN MX 10 mail.example.com.
www     IN A     192.0.2.1
mail    IN A     198.51.100.1
ftp     IN CNAME www.example.com.
```

Este arquivo define os servidores de nomes autoritativos (registros NS), servidor de correio (registro MX) e endereços IP (registros A) para vários hosts dentro do domínio exemplo.com.

### Registros de Recursos DNS

Os servidores DNS armazenam vários registros de recursos, cada um servindo a um propósito específico no processo de resolução de nomes de domínio. Vamos explorar alguns dos conceitos DNS mais comuns:

| Conceito DNS | Descrição | Exemplo |
| --- | --- | --- |
| Nome de Domínio | Um rótulo legível por humanos para um recurso da internet. | [www.exemplo.com](http://www.exemplo.com/) |
| Endereço IP | Um identificador numérico exclusivo atribuído a cada dispositivo conectado à internet. | 192.0.2.1 |
| Resolvedor DNS | Um servidor que traduz nomes de domínio em endereços IP. | Servidor DNS do seu ISP ou resolvedores públicos como Google DNS (8.8.8.8) |
| Servidor Raiz | Os servidores de nível superior na hierarquia DNS. | Existem 13 servidores raiz no mundo, nomeados de A a M: a.root-servers.net |
| Servidor de Nomes TLD | Servidores responsáveis por domínios de nível superior específicos (por exemplo, .com, .org). | Verisign para .com, PIR para .org |
| Servidor de Nomes Autoritativo | O servidor que possui o endereço IP real para um domínio. | Muitas vezes gerenciado por provedores de hospedagem ou registradores de domínio. |
| Tipos de Registros DNS | Diferentes tipos de informações armazenadas no DNS. | A, AAAA, CNAME, MX, NS, TXT, etc. |

Agora que exploramos os conceitos fundamentais do DNS, vamos nos aprofundar nos blocos de construção das informações DNS – os vários tipos de registros. Esses registros armazenam diferentes tipos de dados associados a nomes de domínio, cada um servindo a um propósito específico:

### Tipos Comuns de Registros DNS

| Record Type | Full Name | Descrição | Exemplo |
| --- | --- | --- | --- |
| A | Address Record | Mapeia um nome de host para seu endereço IPv4. | [www.exemplo.com](http://www.exemplo.com/). IN A 192.0.2.1 |
| AAAA | IPv6 Address Record | Mapeia um nome de host para seu endereço IPv6. | [www.exemplo.com](http://www.exemplo.com/). IN AAAA 2001:db8:85a3::8a2e:370:7334 |
| CNAME | Canonical Name Record | Cria um alias para um nome de host, apontando-o para outro nome de host. | blog.exemplo.com. IN CNAME webserver.exemplo.net. |
| MX | Mail Exchange Record | Especifica o(s) servidor(es) de correio responsável(eis) por lidar com e-mails para o domínio. | exemplo.com. IN MX 10 mail.exemplo.com. |
| NS | Name Server Record | Delega uma zona DNS para um servidor de nomes autoritativo específico. | exemplo.com. IN NS ns1.exemplo.com. |
| TXT | Text Record | Armazena informações textuais arbitrárias, frequentemente usadas para verificação de domínio ou políticas de segurança. | exemplo.com. IN TXT "v=spf1 mx -all" (registro SPF) |
| SOA | Start of Authority Record | Especifica informações administrativas sobre uma zona DNS, incluindo o servidor de nome primário, o e-mail do responsável e outros parâmetros. | exemplo.com. IN SOA ns1.exemplo.com. admin.exemplo.com. 2024060301 10800 3600 604800 86400 |
| SRV | Service Record | Define o nome do host e o número da porta para serviços específicos. | _sip._udp.exemplo.com. IN SRV 10 5 5060 sipserver.exemplo.com. |
| PTR | Pointer Record | Usado para pesquisas de DNS reverso, mapeando um endereço IP para um nome de host. | 1.2.0.192.in-addr.arpa. IN PTR [www.exemplo.com](http://www.exemplo.com/). |

O "IN" nos exemplos significa "Internet". É um campo de classe nos registros DNS que especifica a família de protocolos. Na maioria dos casos, você verá "IN" usado, pois denota o conjunto de protocolos da Internet (IP) usado para a maioria dos nomes de domínio. Existem outros valores de classe (por exemplo, CH para Chaosnet, HS para Hesiod), mas raramente são usados em configurações modernas de DNS.

### Por que o DNS Importa para a Reconhecimento na Web

O DNS não é apenas um protocolo técnico para traduzir nomes de domínio; é um componente crítico da infraestrutura de um alvo que pode ser aproveitado para descobrir vulnerabilidades e obter acesso durante um teste de penetração:

- **Descoberta de Ativos**: Registros DNS podem revelar uma riqueza de informações, incluindo subdomínios, servidores de correio e registros de servidor de nome. Por exemplo, um registro CNAME apontando para um servidor desatualizado (dev.exemplo.com CNAME oldserver.exemplo.net) pode levar a um sistema vulnerável.
- **Mapeamento da Infraestrutura de Rede**: Você pode criar um mapa abrangente da infraestrutura de rede do alvo analisando dados DNS. Por exemplo, identificar os servidores de nome (registros NS) de um domínio pode revelar o provedor de hospedagem usado, enquanto um registro A para loadbalancer.exemplo.com pode identificar um balanceador de carga. Isso ajuda você a entender como diferentes sistemas estão conectados, identificar o fluxo de tráfego e localizar possíveis pontos de estrangulamento ou vulnerabilidades que podem ser exploradas durante um teste de penetração.
- **Monitoramento de Mudanças**: O monitoramento contínuo de registros DNS pode revelar mudanças na infraestrutura do alvo ao longo do tempo. Por exemplo, o surgimento repentino de um novo subdomínio (vpn.exemplo.com) pode indicar um novo ponto de entrada na rede, enquanto um registro TXT contendo um valor como _1password=... sugere fortemente que a organização está usando o 1Password, o que poderia ser aproveitado para ataques de engenharia social ou campanhas direcionadas de phishing.

O DNS não é apenas um sistema fundamental para a operação da internet; é também uma ferramenta poderosa para os profissionais de segurança cibernética e testadores de penetração, permitindo a descoberta e exploração de informações críticas sobre uma infraestrutura de rede.
