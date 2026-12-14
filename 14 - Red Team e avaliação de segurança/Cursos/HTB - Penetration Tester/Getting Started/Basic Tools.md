---
tipo: curso
notion_id: 1c3b843c69aa81898621cf8b6b7f01a5
fonte_url: https://app.notion.com/p/1c3b843c69aa81898621cf8b6b7f01a5
titulo_original: Basic Tools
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
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Penetration Tester Course (HTB)/Untitled/Getting Started/Tópicos/Basic Tools 1c3b843c69aa81898621cf8b6b7f01a5.md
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
# Basic Tools

[[14 - Red Team e avaliação de segurança/Cursos/HTB - Penetration Tester/00 - Curso - Penetration Tester Course (HTB)#Getting Started|Penetration Tester Course (HTB)]]

Capítulo: 6
Tema: Pentesting Basics

Ferramentas como SSH, Netcat, Tmux e Vim são essenciais e são usadas diariamente pela maioria dos profissionais de segurança da informação. Embora essas ferramentas não tenham sido projetadas para testes de penetração, elas são fundamentais para o processo de pentest, e por isso precisamos dominá-las.

### Usando SSH

**Secure Shell (SSH)** é um protocolo de rede que roda na porta 22 por padrão e fornece uma maneira segura para que usuários, como administradores de sistema, acessem remotamente um computador. O SSH pode ser configurado com autenticação por senha ou sem senha, usando autenticação com chave pública e um par de chaves pública/privada SSH. SSH pode ser usado para acessar sistemas remotamente na mesma rede, pela internet, facilitar conexões com recursos em outras redes usando encaminhamento de porta/proxy e para fazer upload/download de arquivos para e de sistemas remotos.

SSH usa um modelo cliente-servidor, conectando um usuário que executa um aplicativo cliente SSH, como o OpenSSH, a um servidor SSH. Durante um ataque a um sistema ou uma avaliação real, muitas vezes obtemos credenciais em texto claro ou uma chave privada SSH que podem ser usadas para se conectar diretamente a um sistema via SSH. Uma conexão SSH geralmente é muito mais estável do que uma conexão de shell reverso e pode ser usada como um "ponto de salto" para enumerar e atacar outros hosts na rede, transferir ferramentas, configurar persistência, etc. Se obtivermos um conjunto de credenciais, podemos usar SSH para fazer login remotamente no servidor, usando `usuário@IP_do_servidor_remoto`, como segue:

```bash
Gabriel D@htb[/htb]$ ssh Bob@10.10.10.10

Senha de Bob@remotehost: *********

Bob@remotehost#
```

Também é possível ler chaves privadas locais em um sistema comprometido ou adicionar nossa chave pública para obter acesso SSH a um usuário específico, como discutiremos em uma seção posterior. SSH é uma excelente ferramenta para conectar-se com segurança a uma máquina remota e também fornece uma maneira de mapear portas locais na máquina remota para o localhost, o que pode ser útil em certos casos.

---

### Usando Netcat

Netcat, ncat ou nc, é uma excelente ferramenta de rede para interagir com portas TCP/UDP. Ela pode ser usada para muitas coisas durante um pentest. Seu uso principal é para conectar a shells, que discutiremos mais adiante neste módulo. Além disso, o netcat pode ser usado para se conectar a qualquer porta em escuta e interagir com o serviço em execução nessa porta. Por exemplo, o SSH é programado para lidar com conexões na porta 22 para enviar todos os dados e chaves. Podemos nos conectar à porta TCP 22 com o netcat:

```bash
Gabriel D@htb[/htb]$ netcat 10.10.10.10 22

SSH-2.0-OpenSSH_8.4p1 Debian-3
```

Como podemos ver, a porta 22 nos enviou seu banner, indicando que o SSH está em execução nela. Essa técnica é chamada de **Banner Grabbing** e pode ajudar a identificar qual serviço está sendo executado em uma porta específica. Netcat vem pré-instalado na maioria das distribuições Linux. Também podemos baixar uma cópia para máquinas Windows ou usar uma alternativa em PowerShell chamada PowerCat. Netcat também pode ser usado para transferir arquivos entre máquinas, como discutiremos mais tarde.

Outra ferramenta de rede semelhante é o **socat**, que possui alguns recursos que o netcat não suporta, como o encaminhamento de portas e a conexão com dispositivos seriais. Socat também pode ser usado para atualizar uma shell para um TTY interativo completo. Socat é uma ferramenta muito útil que deve fazer parte do kit de ferramentas de todo pentester.

---

### Usando Tmux

Multiplexadores de terminal, como **tmux** ou **Screen**, são ótimas ferramentas para expandir os recursos de um terminal Linux padrão, permitindo várias janelas dentro de um terminal e alternando entre elas. Vamos ver alguns exemplos de uso do tmux, que é o mais comum dos dois. Se o tmux não estiver presente em nosso sistema Linux, podemos instalá-lo com o seguinte comando:

![[99 - Anexos/GDS Defence/attachments/ffc41a02-82ef-44d1-80d8-ea227ae56230/image.png]]

```bash
bash
Copy code
Gabriel D@htb[/htb]$ sudo apt install tmux -y

```

Para iniciar o tmux, basta digitar `tmux` como nosso comando. A tecla de atalho padrão para inserir comandos no tmux é **[CTRL + B]**. Para abrir uma nova janela no tmux, pressione o prefixo (CTRL + B) e depois `C`. Para alternar entre as janelas, pressione o prefixo seguido do número da janela, como 0 ou 1. Também podemos dividir uma janela verticalmente em painéis pressionando o prefixo e depois **[SHIFT + %]** ou horizontalmente pressionando o prefixo e depois **[SHIFT + "]**.

![[99 - Anexos/GDS Defence/attachments/83562aef-c6ea-452f-be35-5c2376448dfe/image.png]]

![[99 - Anexos/GDS Defence/attachments/44c92080-4a00-4988-96f0-1d463ffdd165/image.png]]

![[99 - Anexos/GDS Defence/attachments/9341fa20-b80f-4a41-87e3-33fbb2b4f2d9/image.png]]

Esses comandos cobrem alguns usos básicos do tmux. É uma ferramenta poderosa que pode ser usada para várias tarefas, incluindo registro de logs, o que é muito importante em qualquer trabalho técnico.

---

### Usando Vim

**Vim** é um ótimo editor de texto que pode ser usado para escrever código ou editar arquivos de texto em sistemas Linux. Uma das grandes vantagens de usar o Vim é que ele depende inteiramente do teclado, então não é necessário usar o mouse, o que, após prática, aumentará bastante a produtividade na escrita e edição de código. Geralmente encontramos o Vim ou Vi instalado em sistemas Linux comprometidos, portanto, aprender a usá-lo permite editar arquivos até em sistemas remotos.

Para abrir um arquivo com o Vim, adicione o nome do arquivo após o comando:

![[99 - Anexos/GDS Defence/attachments/95d87673-f410-4f42-ad3f-ffb197bf519b/image.png]]

```bash
Gabriel D@htb[/htb]$ vim /etc/hosts
```

Para editar o arquivo, pressione **i** para entrar no modo de inserção. Quando terminar, pressione **esc** para sair do modo de inserção e retornar ao modo normal. No modo normal, você pode usar os seguintes atalhos:

- `x`: cortar caractere
- `dw`: cortar palavra
- `dd`: cortar linha inteira
- `yw`: copiar palavra
- `yy`: copiar linha inteira
- `p`: colar

Para salvar ou sair do Vim, pressione `:` para entrar no modo de comando. Alguns comandos úteis:

- `:1`: ir para a linha 1.
- `:w`: salvar o arquivo
- `:q`: sair
- `:q!`: sair sem salvar
- `:wq`: salvar e sair

Vim é uma ferramenta muito poderosa com muitos outros comandos e recursos.

---

Essas ferramentas são fundamentais para pentesters e aumentam bastante a eficiência no trabalho de segurança.

# Apply what you learned in this section to grab the banner of the above server and submit it as the answer.

Para capturar o banner de um servidor usando o Netcat, você pode seguir o exemplo abaixo. Suponha que o servidor ao qual queremos nos conectar está rodando na porta 22 (SSH). Use o comando `nc` (Netcat) para se conectar e capturar o banner:

```bash
nc <IP_ALVO> 22
```

Esse comando tenta abrir uma conexão TCP com o servidor no endereço IP `10.129.42.253` na porta `22`. Assim que a conexão for estabelecida, o servidor deve enviar seu banner, indicando a versão do serviço (como SSH) em execução na porta especificada.

Após executar o comando, o banner do servidor deve aparecer na tela. Esse banner pode ser algo como:

```
SSH-2.0-OpenSSH_8.2p1 Ubuntu-4ubuntu0.1
```

Este banner indica que o serviço em execução é o OpenSSH versão 8.4p1 em um sistema Debian.

Copie o banner exibido e envie-o como resposta conforme solicitado na tarefa.
