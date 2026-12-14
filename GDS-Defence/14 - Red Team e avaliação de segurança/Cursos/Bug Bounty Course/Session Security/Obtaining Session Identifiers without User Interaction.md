---
tipo: curso
notion_id: 1c3b843c69aa817a933bc92cb42c6a47
fonte_url: https://app.notion.com/p/1c3b843c69aa817a933bc92cb42c6a47
titulo_original: Obtaining Session Identifiers without User Interaction
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
- Bug Bounty Course
- Bug Bounty Hunter Courses Notes
- Session Security
- Session Security Notes
tags_originais:
- Session Attacks
ultima_edicao_origem: '2025-03-27T17:41:19.185Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/seguranca-web
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/Session Security/Session Security Notes/Obtaining Session Identifiers without User Interac 1c3b843c69aa817a933bc92cb42c6a47.md
cobertura_conteudo: completa
responsavel: gds_area_14
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
papel_estudo: aula
curso: Bug Bounty Course
modulo: Session Security
---
# Obtaining Session Identifiers without User Interaction

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#Session Security|Bug Bounty Course]]

Tags: Session Attacks
Página: 4

### Obtenção de Identificadores de Sessão

Existem várias técnicas de ataque através das quais um caçador de bugs ou um tester de penetração pode obter identificadores de sessão. Essas técnicas podem ser divididas em duas categorias:

1. **Ataques para Obtenção de ID de Sessão sem Interação do Usuário**
2. **Ataques para Obtenção de ID de Sessão Requerendo Interação do Usuário**

Esta seção se concentrará nos ataques para obtenção de ID de sessão que não requerem interação do usuário.

### Obtendo Identificadores de Sessão via Captura de Tráfego

A captura de tráfego é uma técnica comum que a maioria dos testers de penetração utiliza ao avaliar a segurança de uma rede internamente. Normalmente, eles conectam seus laptops ou Raspberry Pis em portas Ethernet disponíveis. Isso permite monitorar o tráfego e obter uma visão sobre o tráfego que passa pela rede (segmento) e os serviços que podem ser atacados. A captura de tráfego requer que o atacante e a vítima estejam na mesma rede local. Somente assim o tráfego HTTP pode ser inspecionado pelo atacante. Não é possível para um atacante realizar captura de tráfego remotamente.

Você pode ter notado que mencionamos tráfego HTTP. Isso ocorre porque o HTTP é um protocolo que transfere dados sem criptografia. Assim, se um atacante estiver monitorando a rede, ele pode capturar todos os tipos de informações, como nomes de usuário, senhas e até mesmo identificadores de sessão. Esse tipo de informação será mais difícil e, na maioria das vezes, impossível de obter se o tráfego HTTP estiver criptografado através de SSL ou IPsec.

**Resumindo**, a obtenção de identificadores de sessão por captura de tráfego requer:

- O atacante deve estar posicionado na mesma rede local que a vítima
- Tráfego HTTP não criptografado

Existem inúmeras ferramentas de captura de pacotes. Neste módulo, usaremos o Wireshark. O Wireshark possui uma função de filtro integrada que permite aos usuários filtrar o tráfego por um protocolo específico, como HTTP, SSH, FTP e até mesmo por um endereço IP de origem específico.

Vamos praticar o sequestro de sessão via captura de tráfego contra uma aplicação web. Esta aplicação web é o alvo que podemos criar no exercício ao final desta seção.

1. Navegue até o final desta seção e clique em "Clique aqui para criar o sistema alvo!" ou no ícone "Reset Target". Use o Pwnbox fornecido ou uma VM local com a chave VPN fornecida para acessar a aplicação alvo e seguir os passos. Não se esqueça de configurar o vhost especificado (`xss.htb.net`) para acessar a aplicação.
    
    **Uma maneira rápida de especificar este (e qualquer outro) vhost no seu sistema de ataque é a seguinte:**
    
    ```bash
    Gabriel D@htb[/htb]$ IP=ENTER SPAWNED TARGET IP HERE
    Gabriel D@htb[/htb]$ printf "%s\t%s\n\n" "$IP" "xss.htb.net csrf.htb.net oredirect.htb.net minilab.htb.net" | sudo tee -a /etc/hosts
    ```
    

**Parte 1: Simular o Atacante**

Navegue para `http://xss.htb.net` e, usando as Ferramentas de Desenvolvedor Web (Shift+Ctrl+I no Firefox), observe que a aplicação usa um cookie chamado `auth-session` como identificador de sessão.

![[99 - Anexos/GDS Defence/attachments/0fcc6b9b-cf7b-4ff4-b9c2-3492f0d4b51b/Untitled.png]]

Agora, inicie o Wireshark para começar a capturar tráfego na rede local com o seguinte comando:

```bash
Gabriel D@htb[/htb]$ sudo -E wireshark
```

Você verá a tela do Wireshark. Clique com o botão direito em "tun0" e selecione "Start capture".

![[99 - Anexos/GDS Defence/attachments/5579da15-6ded-41fc-bda0-7fa357e65593/Untitled.png]]

**Parte 2: Simular a Vítima**

1. Navegue para `http://xss.htb.net` através de uma Nova Janela Privada e faça login na aplicação usando as credenciais abaixo:
    - **Email:** heavycat106
    - **Senha:** rocknrol
    
    Esta é uma conta que criamos para explorar a aplicação!
    

**Parte 3: Obter o Cookie da Vítima através da Análise de Pacotes**

1. Dentro do Wireshark, aplique um filtro para ver apenas o tráfego HTTP. Isso pode ser feito da seguinte forma (não se esqueça de pressionar Enter após especificar o filtro).
2. Agora, procure nos Bytes dos Pacotes por qualquer cookie `auth-session` da seguinte forma:
    - Navegue para Edit -> Find Packet
    - Clique em Packet list e depois em Packet bytes
    - Selecione String no terceiro menu suspenso e especifique `auth-session` no campo ao lado. Finalmente, clique em Find. O Wireshark apresentará os pacotes que incluem a string `auth-session`.
3. O cookie pode ser copiado clicando com o botão direito em uma linha que o contenha, selecionando "Copy" e depois "Value".

**Parte 4: Sequestrar a Sessão da Vítima**

1. Volte para a janela do navegador que você usou para acessar a aplicação (não a Janela Privada), abra as Ferramentas de Desenvolvedor, navegue até o armazenamento e altere o valor do cookie atual para o que você obteve através do Wireshark (lembre-se de remover a parte `auth-session=`).
2. Se você atualizar a página, verá que agora está logado como a vítima!

### Obtenção de Identificadores de Sessão Pós-Exploração (Acesso ao Servidor Web)

**Nota:** Os exemplos abaixo não podem ser replicados no exercício de laboratório desta seção!

Durante a fase de pós-exploração, identificadores de sessão e dados de sessão podem ser recuperados a partir do disco ou da memória de um servidor web. É claro que um atacante que comprometeu um servidor web pode fazer mais do que obter dados de sessão e identificadores de sessão. No entanto, um atacante pode não querer continuar emitindo comandos que aumentem as chances de ser descoberto.

### PHP

Vamos ver onde os identificadores de sessão PHP são geralmente armazenados.

A entrada `session.save_path` no `PHP.ini` especifica onde os dados de sessão serão armazenados.

```bash
bashCopy code
Gabriel D@htb[/htb]$ locate php.ini
Gabriel D@htb[/htb]$ cat /etc/php/7.4/cli/php.ini | grep 'session.save_path'
Gabriel D@htb[/htb]$ cat /etc/php/7.4/apache2/php.ini | grep 'session.save_path'

```

Em nossa configuração padrão, o caminho é `/var/lib/php/sessions`. Agora, observe que uma vítima precisa estar autenticada para que possamos visualizar seu identificador de sessão. Os arquivos que um atacante procurará usam a convenção de nomenclatura `sess_<sessionID>`.

- **Como um identificador de sessão PHP se parece em nossa configuração local:**
    
    ```bash
    bashCopy code
    Gabriel D@htb[/htb]$ ls /var/lib/php/sessions
    Gabriel D@htb[/htb]$ cat /var/lib/php/sessions/sess_s6kitq8d3071rmlvbfitpim9mm
    
    ```
    
    Como mencionado, para que um hacker sequestre a sessão do usuário relacionada ao identificador de sessão acima, um novo cookie deve ser criado no navegador web com os seguintes valores:
    
    - **Nome do Cookie:** PHPSESSID
    - **Valor do Cookie:** s6kitq8d3071rmlvbfitpim9mm

### Java

Agora, vejamos onde os identificadores de sessão Java são armazenados.

De acordo com a Apache Software Foundation:

"O elemento Manager representa o gerenciador de sessão usado para criar e manter sessões HTTP de uma aplicação web.

O Tomcat fornece duas implementações padrão do Manager. A implementação padrão armazena sessões ativas, enquanto a opcional armazena sessões ativas que foram trocadas (além de salvar sessões entre reinicializações do servidor) em um local de armazenamento selecionado via o uso de um elemento Store apropriado. O nome do arquivo de dados de sessão padrão é `SESSIONS.ser`."

Para mais informações, consulte a [documentação da Apache Software Foundation](https://tomcat.apache.org/tomcat-9.0-doc/config/manager.html).

### .NET

Finalmente, vejamos onde os identificadores de sessão .NET são armazenados.

Os dados da sessão podem ser encontrados em:

- O processo de trabalho da aplicação (aspnet_wp.exe) - Este é o caso no modo de sessão InProc
- StateServer (Um serviço Windows residente no IIS ou em um servidor separado) - Este é o caso no modo de sessão OutProc
- Um SQL Server

Consulte o recurso [Introdução às Sessões ASP.NET](https://docs.microsoft.com/en-us/aspnet/web-forms/overview/performance-and-caching/intro-to-aspnet-session-state) para mais detalhes.

### Obtenção de Identificadores de Sessão Pós-Exploração (Acesso ao Banco de Dados)

Em casos onde você tem acesso direto a um banco de dados, por exemplo, via injeção SQL ou credenciais identificadas, você deve sempre verificar se há sessões de usuário armazenadas. Veja um exemplo abaixo.

**Código: SQL**

```sql
sqlCopy code
show databases;
use project;
show tables;
select * from users;

```

Aqui, podemos ver que as senhas dos usuários estão criptografadas. Podemos gastar tempo tentando quebrar essas senhas, no entanto, também há uma tabela "all_sessions". Vamos extrair dados dessa tabela.

**Código: SQL**

```sql
sqlCopy code
select * from all_sessions;
select * from all_sessions where id=3;

```

Aqui, extraímos com sucesso as sessões! Agora você poderia se autenticar como o usuário "Developer".

Agora, vamos cobrir os ataques para obtenção de identificadores de sessão que requerem interação do usuário. Nas próximas seções, abordaremos:

- **XSS (Cross-Site Scripting)** <-- Com foco em sessões de usuário
- **CSRF (Cross-Site Request Forgery)**
- **Redirecionamentos Abertos** <-- Com foco em sessões de usuário
