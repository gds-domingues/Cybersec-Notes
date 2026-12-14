---
tipo: curso
notion_id: 1c3b843c69aa816d8d44f5910038ec30
fonte_url: https://app.notion.com/p/1c3b843c69aa816d8d44f5910038ec30
titulo_original: Connecting Using VPN
caminho_original:
- GDS Defence
- Cursos
- Penetration Tester Course (HTB)
- Nova base de dados
- Getting Started
- Tópicos
tags_originais: []
ultima_edicao_origem: '2025-03-27T17:47:35.556Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/avaliacoes-e-escopo
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Penetration Tester Course (HTB)/Untitled/Getting Started/Tópicos/Connecting Using VPN 1c3b843c69aa816d8d44f5910038ec30.md
cobertura_conteudo: completa
responsavel: gds_area_14
estado_pendencia: sem_pendencias_identificadas
pendencias: []
areas_de_origem:
- 02 - Redes e telecomunicações
papel_estudo: aula
curso: Penetration Tester Course (HTB)
modulo: Getting Started
areas_relacionadas:
- area/redes-e-telecomunicacoes
---
# Connecting Using VPN

[[14 - Red Team e avaliação de segurança/Cursos/HTB - Penetration Tester/00 - Curso - Penetration Tester Course (HTB)#Getting Started|Penetration Tester Course (HTB)]]  ·  [[02 - Redes e telecomunicações/Mapa - Redes e telecomunicações|Redes e telecomunicações]]

Capítulo: 4
Tema: Setup

### Conectando Usando VPN

Uma **rede privada virtual (VPN)** permite que nos conectemos a uma rede privada (interna) e acessemos hosts e recursos como se estivéssemos diretamente conectados à rede alvo. É um canal de comunicação seguro sobre redes públicas, usado para conectar-se a uma rede privada (por exemplo, um funcionário se conectando remotamente à rede corporativa de sua empresa a partir de casa). As VPNs oferecem um grau de privacidade e segurança ao criptografar as comunicações no canal, evitando escutas e acessos a dados que trafegam por ele.

### Como Funciona a VPN?

A VPN funciona redirecionando a conexão de internet do nosso dispositivo através do servidor privado da VPN, em vez de usar nosso provedor de serviços de internet (ISP). Quando conectados a uma VPN, os dados parecem originar-se do servidor da VPN e não do nosso computador, com um endereço IP público diferente do noss

Existem dois tipos principais de VPNs de acesso remoto:

- **VPN baseada em cliente**: Requer o uso de software cliente para estabelecer a conexão VPN. Uma vez conectado, o dispositivo do usuário se comporta como se estivesse conectado diretamente à rede da empresa, com acesso a recursos conforme a configuração do servidor.
- **SSL VPN**: Usa o navegador da web como cliente VPN. A conexão é estabelecida entre o navegador e um gateway SSL VPN, que pode limitar o acesso a aplicativos baseados na web, como e-mails e intranets, ou mesmo à rede interna, sem a necessidade de software especializado.

### Por que Usar uma VPN?

Usar um serviço de VPN, como **NordVPN** ou **Private Internet Access**, pode nos permitir conectar a um servidor VPN em outra parte do país ou do mundo, ocultando nosso tráfego de navegação ou disfarçando nosso endereço IP público. Isso oferece um nível de segurança e privacidade, mas existe o risco de que os dados possam estar sendo registrados pelo provedor de VPN. Assim, uma VPN não garante anonimato completo, mas é útil para evitar certas restrições de rede/firewall ou ao se conectar a uma rede potencialmente hostil (por exemplo, uma rede pública de aeroporto).

### Conectando-se à VPN do HTB

**HTB** (Hack The Box) e outros serviços que oferecem VMs e redes vulneráveis exigem que os jogadores se conectem via VPN para acessar a rede de laboratório privada. Quando conectados à VPN do HTB (ou qualquer rede voltada para testes de penetração), devemos sempre considerar a rede como "hostil". Ao conectar-se à VPN, use sempre uma máquina virtual (VM) dedicada para evitar expor informações sensíveis.

Para se conectar à VPN no HTB, usamos o seguinte comando:

```bash
Gabriel D@htb[/htb]$ sudo openvpn user.ovpn
```

- **sudo**: Executa o comando como usuário root.
- **openvpn**: É o cliente VPN.
- **user.ovpn**: Arquivo de configuração da VPN, baixado do módulo da Academia ou da plataforma HTB.

A última linha, **Initialization Sequence Completed**, indica que a conexão VPN foi estabelecida com sucesso.

### Verificando a Conexão

Depois de conectar à VPN, podemos verificar a configuração da rede usando os seguintes comandos:

- **ifconfig**: Exibe os adaptadores de rede, incluindo o **tun0**, criado para a VPN.

```bash
Gabriel D@htb[/htb]$ ifconfig
```

- **netstat -rn**: Mostra as rotas de rede acessíveis via VPN.

### Ferramentas Básicas

Ferramentas como **SSH**, **Netcat**, **Tmux** e **Vim** são essenciais e usadas diariamente pela maioria dos profissionais de segurança da informação. Embora não sejam ferramentas projetadas especificamente para testes de penetração, elas são críticas para o processo, por isso devemos dominá-las.

### Usando SSH

**Secure Shell (SSH)** é um protocolo de rede que, por padrão, opera na porta 22 e oferece uma maneira segura de acessar um computador remotamente. Ele pode ser configurado com autenticação por senha ou sem senha, usando uma chave pública/privada SSH. O SSH permite o acesso remoto a sistemas na mesma rede, pela internet, facilita conexões para outros recursos de rede via encaminhamento de portas (port forwarding) ou proxy, além de possibilitar o envio e recebimento de arquivos para sistemas remotos.

O SSH usa um modelo cliente-servidor, conectando o usuário (que executa um cliente SSH, como o **OpenSSH**) a um servidor SSH. Durante um teste de penetração, frequentemente obtemos credenciais em texto claro ou uma chave privada SSH, que podem ser usadas para conectar diretamente a um sistema via SSH. Uma conexão SSH é geralmente mais estável do que uma shell reversa e pode ser usada para enumerar e atacar outros hosts na rede, transferir ferramentas ou configurar persistência. Se tivermos um conjunto de credenciais, podemos usar o seguinte comando SSH para fazer login remotamente:

```bash
Gabriel D@htb[/htb]$ ssh Bob@10.10.10.10
Bob@remotehost's password: *********
Bob@remotehost#
```

Também é possível ler chaves privadas locais em um sistema comprometido ou adicionar nossa chave pública para obter acesso SSH a um usuário específico.

### Usando Netcat

**Netcat** (também conhecido como **nc** ou **ncat**) é uma excelente ferramenta de rede para interagir com portas **TCP/UDP**. Ela pode ser usada para várias finalidades durante um pentest. Seu uso principal é para conectar-se a shells, o que será abordado mais adiante. Além disso, o Netcat pode ser usado para se conectar a qualquer porta em escuta e interagir com o serviço executado nela. Por exemplo, podemos conectar à porta 22 (onde normalmente roda o SSH) e ver o banner do serviço:

```bash
Gabriel D@htb[/htb]$ netcat 10.10.10.10 22
SSH-2.0-OpenSSH_8.4p1 Debian-3
```

Esse processo, chamado **Banner Grabbing**, ajuda a identificar o serviço que está rodando em uma porta específica. O Netcat geralmente vem pré-instalado em distribuições Linux, mas pode ser baixado para Windows. Uma alternativa em **PowerShell** para o Netcat no Windows é o **PowerCat**. O Netcat também pode ser usado para transferir arquivos entre máquinas.

Outra ferramenta útil é o **socat**, que tem funcionalidades extras, como encaminhamento de portas e conexão a dispositivos seriais. Ele também pode ser usado para melhorar uma shell, tornando-a totalmente interativa (TTY).

### Usando Tmux

**Tmux** é um multiplexador de terminal que permite expandir as funcionalidades de um terminal Linux, como abrir múltiplas janelas dentro de um terminal e alternar entre elas. Se o Tmux não estiver presente em nosso sistema Linux, podemos instalá-lo com o seguinte comando:

```bash
Gabriel D@htb[/htb]$ sudo apt install tmux -y
```

![[99 - Anexos/GDS Defence/attachments/8882eb2b-018b-4167-a6b1-d91581067779/image.png]]

A combinação de teclas padrão para comandos no Tmux é **[CTRL + B]**. Para abrir uma nova janela, pressione **[CTRL + B]** e depois **C**. Podemos dividir uma janela verticalmente com **[CTRL + B]** e **[SHIFT + %]** ou horizontalmente com **[CTRL + B]** e **[SHIFT + "]**. O Tmux também oferece funcionalidades de registro (logging), o que é muito importante em avaliações técnicas.

### Usando Vim

**Vim** é um excelente editor de texto, muito utilizado para escrever código ou editar arquivos em sistemas Linux. Uma grande vantagem do Vim é que ele depende totalmente do teclado, o que, depois de se acostumar, aumenta significativamente a produtividade. Para abrir um arquivo com Vim:

**i** para entrar no modo de inserção (**-- INSERT --** aparece na parte inferior). Após a edição, pressionamos **ESC** para voltar ao modo normal e usamos os seguintes comandos para operações comuns:

![[99 - Anexos/GDS Defence/attachments/285704db-ad65-4c37-a204-22f1cf2e3e80/image.png]]

| **Comando** | **Descrição** |
| --- | --- |
| `x` | Cortar caractere |
| `dw` | Cortar palavra |
| `dd` | Cortar linha completa |
| `yw` | Copiar palavra |
| `yy` | Copiar linha completa |
| `p` | Colar |

Para salvar o arquivo ou sair do Vim, usamos os seguintes comandos após pressionar `:`:

| **Comando** | **Descrição** |
| --- | --- |
| `:1` | Ir para a linha número 1 |
| `:w` | Salvar arquivo |
| `:q` | Sair |
| `:q!` | Sair sem salvar |
| `:wq` | Salvar e sair |

O Vim é uma ferramenta muito poderosa e tem muitos outros comandos e funcionalidades.

---

Essas ferramentas são fundamentais para qualquer profissional de segurança da informação. Quanto mais dominarmos essas ferramentas, mais eficazes seremos durante nossas avaliações e testes de penetração.

![[99 - Anexos/GDS Defence/attachments/6517ceec-f6da-4106-b005-983923fcf1af/image.png]]

![[99 - Anexos/GDS Defence/attachments/755b673f-5d10-4e37-aba5-2e39ca227cc9/image.png]]
