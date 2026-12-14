---
tipo: curso
notion_id: 1c3b843c69aa8148ba29e0ce677e7a24
fonte_url: https://app.notion.com/p/1c3b843c69aa8148ba29e0ce677e7a24
titulo_original: Common Terms
caminho_original:
- GDS Defence
- Cursos
- Penetration Tester Course (HTB)
- Nova base de dados
- Getting Started
- Tópicos
tags_originais: []
ultima_edicao_origem: '2025-03-27T17:47:35.558Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/avaliacoes-e-escopo
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Penetration Tester Course (HTB)/Untitled/Getting Started/Tópicos/Common Terms 1c3b843c69aa8148ba29e0ce677e7a24.md
cobertura_conteudo: completa
responsavel: gds_area_14
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
papel_estudo: aula
curso: Penetration Tester Course (HTB)
modulo: Getting Started
---
# Common Terms

[[14 - Red Team e avaliação de segurança/Cursos/HTB - Penetration Tester/00 - Curso - Penetration Tester Course (HTB)#Getting Started|Penetration Tester Course (HTB)]]

Capítulo: 5
Tema: Pentesting Basics

### Termos Comuns

Testes de penetração/hacking são um campo vasto. Ao longo de nossas carreiras, nos depararemos com inúmeras tecnologias. A seguir estão alguns dos termos e tecnologias mais comuns que encontraremos repetidamente e que devemos compreender bem. Esta não é uma lista exaustiva, mas é suficiente para começar com os módulos fundamentais e as caixas fáceis do Hack The Box (HTB).

### O que é uma Shell?

**Shell** é um termo muito comum que ouviremos repetidamente ao longo de nossa jornada. Ele tem alguns significados. Em um sistema Linux, a shell é um programa que recebe comandos do usuário (geralmente via teclado) e os transmite ao sistema operacional para realizar uma função específica. Nos primeiros dias da computação, a shell era a única interface disponível para interagir com os sistemas. Desde então, muitos outros tipos de sistemas operacionais e interfaces gráficas (GUI) surgiram, complementando as interfaces de linha de comando (shell), como o terminal Linux, o prompt de comando do Windows (**cmd.exe**) e o **PowerShell** do Windows.

A maioria dos sistemas Linux usa um programa chamado **Bash** (Bourne Again Shell) como programa de shell para interagir com o sistema operacional. Bash é uma versão aprimorada do **sh**, o shell original dos sistemas Unix. Além do Bash, também existem outras shells, incluindo **Zsh**, **Tcsh**, **Ksh**, **Fish**, entre outras.

Frequente ouviremos sobre "obter uma shell" em uma caixa (sistema). Isso significa que o host alvo foi explorado e conseguimos acesso ao nível de shell (geralmente **bash** ou **sh**), podendo executar comandos de forma interativa, como se estivéssemos logados diretamente no host. Uma shell pode ser obtida explorando uma vulnerabilidade de uma aplicação web ou serviço de rede, ou obtendo credenciais para acessar o host remotamente. Existem três tipos principais de conexões de shell:

| **Tipo de Shell** | **Descrição** |
| --- | --- |
| **Reverse shell** | Inicia uma conexão de volta para um "listener" em nossa máquina de ataque. |
| **Bind shell** | "Vincula" a uma porta específica no host alvo e espera por uma conexão de nossa máquina de ataque. |
| **Web shell** | Executa comandos do sistema operacional via navegador da web, geralmente não interativo ou semi-interativo. Pode ser usado para executar comandos únicos (por exemplo, aproveitando uma vulnerabilidade de upload de arquivo para enviar um script PHP que executa um único comando). |

Cada tipo de shell tem seu caso de uso, e existem várias maneiras de obter uma shell. O programa auxiliar que usamos para obter uma shell pode ser escrito em diversas linguagens (Python, Perl, Go, Bash, Java, awk, PHP, etc.). Esses programas podem ser pequenos scripts ou ferramentas mais complexas que facilitam a conexão do host alvo de volta ao nosso sistema de ataque, obtendo o acesso à shell. Esse tópico será abordado em mais profundidade em seções posteriores.

### O que é uma Porta?

Uma **porta** pode ser comparada a uma janela ou porta de uma casa (sendo a casa um sistema remoto). Se uma janela ou porta estiver aberta ou mal trancada, muitas vezes podemos obter acesso não autorizado à casa. O mesmo ocorre na computação. As portas são pontos virtuais onde as conexões de rede começam e terminam. Elas são baseadas em software e gerenciadas pelo sistema operacional do host. As portas estão associadas a processos ou serviços específicos e permitem que os computadores diferenciem os tipos de tráfego (por exemplo, o tráfego SSH vai para uma porta diferente das solicitações web, mesmo que ambos sejam enviados pela mesma conexão de rede).

Cada porta é atribuída a um número, e muitas delas são padronizadas em todos os dispositivos conectados à rede (embora um serviço possa ser configurado para rodar em uma porta não padronizada). Por exemplo, mensagens **HTTP** (tráfego de sites) geralmente são enviadas para a porta 80, enquanto mensagens **HTTPS** vão para a porta 443, a menos que configurado de outra forma. As portas nos permitem acessar serviços ou aplicativos específicos rodando nos dispositivos alvo. Em termos simples, as portas ajudam os computadores a entender como lidar com os diferentes tipos de dados que recebem.

Existem duas categorias de portas: **Transmission Control Protocol (TCP)** e **User Datagram Protocol (UDP)**.

- **TCP** é orientado a conexões, ou seja, uma conexão entre o cliente e o servidor deve ser estabelecida antes de enviar dados. O servidor deve estar em estado de escuta aguardando solicitações de conexão de clientes.
- **UDP** usa um modelo de comunicação sem conexão. Não há um "handshake" e, portanto, apresenta um certo grau de confiabilidade menor, já que não há garantia de entrega dos dados. O UDP é útil quando a correção/verificação de erros não é necessária ou é gerenciada pelo próprio aplicativo. O UDP é adequado para tarefas sensíveis ao tempo, já que a perda de pacotes é mais rápida do que a retransmissão, como ocorre no TCP, o que pode impactar significativamente um sistema em tempo real.

Existem 65.535 portas TCP e 65.535 portas UDP, cada uma identificada por um número. Algumas das portas TCP e UDP mais conhecidas estão listadas abaixo:

| **Porta(s)** | **Protocolo** |
| --- | --- |
| 20/21 (TCP) | FTP |
| 22 (TCP) | SSH |
| 23 (TCP) | Telnet |
| 25 (TCP) | SMTP |
| 80 (TCP) | HTTP |
| 161 (TCP/UDP) | SNMP |
| 389 (TCP/UDP) | LDAP |
| 443 (TCP) | SSL/TLS (HTTPS) |
| 445 (TCP) | SMB |
| 3389 (TCP) | RDP |

Como profissionais de segurança da informação, precisamos lembrar rapidamente grandes quantidades de informações sobre uma ampla variedade de tópicos. É essencial que, especialmente como testadores de penetração, tenhamos uma compreensão sólida de muitas portas TCP e UDP e que possamos reconhecê-las rapidamente pelo número (por exemplo, saber que a porta 21 é FTP, a porta 80 é HTTP, a porta 88 é Kerberos), sem precisar procurar. Isso virá com prática e repetição, até se tornar algo natural ao atacar mais caixas, laboratórios e redes do mundo real, o que nos ajudará a trabalhar de forma mais eficiente e priorizar melhor nossos esforços de enumeração e ataques.

Desafie-se a memorizar o maior número possível dessas portas e faça algumas pesquisas sobre os protocolos listados na tabela acima.

### O que é um Servidor Web?

Um **servidor web** é um aplicativo que roda no servidor de back-end, que lida com todo o tráfego **HTTP** vindo do navegador do cliente, direciona essas solicitações para as páginas de destino e, finalmente, responde ao navegador do cliente. Servidores web geralmente rodam nas portas TCP 80 ou 443 e são responsáveis por conectar os usuários finais a várias partes de uma aplicação web, além de gerenciar suas várias respostas.

Como as aplicações web geralmente estão abertas para interação pública e expostas à internet, elas podem levar ao comprometimento do servidor back-end se apresentarem alguma vulnerabilidade. As aplicações web fornecem uma ampla superfície de ataque, tornando-se um alvo de alto valor para atacantes e testadores de penetração.

Muitas vulnerabilidades podem afetar aplicações web. Frequentemente ouvimos falar ou vemos referências ao **OWASP Top 10**, uma lista padronizada das 10 vulnerabilidades mais perigosas em aplicações web, mantida pelo **Open Web Application Security Project (OWASP)**. Esta lista é considerada as 10 vulnerabilidades mais perigosas, mas não é uma lista exaustiva de todas as vulnerabilidades possíveis. As metodologias de avaliação de segurança de aplicações web geralmente são baseadas no **OWASP Top 10** como ponto de partida para as principais categorias de falhas que um avaliador deve verificar. A lista atual do OWASP Top 10 é:

| **Número** | **Categoria** | **Descrição** |
| --- | --- | --- |
| 1 | **Broken Access Control** | Controle de acesso inadequado, permitindo usuários acessarem contas, dados ou funcionalidades não autorizadas. |
| 2 | **Cryptographic Failures** | Falhas relacionadas à criptografia, frequentemente levando à exposição de dados sensíveis ou comprometimento do sistema. |
| 3 | **Injection** | Dados fornecidos pelo usuário não são validados, filtrados ou sanitizados pela aplicação. Exemplos incluem **SQL injection**, **command injection**, **LDAP injection**, entre outros. |
| 4 | **Insecure Design** | Problemas que surgem quando a aplicação não é projetada com a segurança em mente. |
| 5 | **Security Misconfiguration** | Falta de endurecimento adequado da segurança em qualquer parte da pilha da aplicação, configurações inseguras ou mensagens de erro detalhadas demais. |
| 6 | **Vulnerable and Outdated Components** | Uso de componentes (tanto do lado do cliente quanto do servidor) vulneráveis, desatualizados ou sem suporte. |
| 7 | **Identification and Authentication Failures** | Ataques relacionados à identidade do usuário, autenticação e gerenciamento de sessões. |
| 8 | **Software and Data Integrity Failures** | Falhas de integridade de software e dados relacionados ao uso de plugins, bibliotecas ou módulos de fontes não confiáveis. |
| 9 | **Security Logging and Monitoring Failures** | Falta de registro e monitoramento adequado para detectar e responder a violações de segurança. |
| 10 | **Server-Side Request Forgery (SSRF)** | Vulnerabilidades SSRF ocorrem quando uma aplicação web busca um recurso remoto sem validar a URL fornecida pelo usuário, permitindo que o atacante envie solicitações para destinos inesperados. |

Esses conceitos são fundamentais para quem trabalha com segurança da informação, especialmente na avaliação de vulnerabilidades em aplicações web.
