---
tipo: referência
notion_id: 1c3b843c69aa8181a2d2d151b4f3c885
fonte_url: https://app.notion.com/p/1c3b843c69aa8181a2d2d151b4f3c885
titulo_original: Capítulo 12
caminho_original:
- GDS Defence
- Conteúdo
- 'Biblioteca '
- Biblioteca
- Linux Basics for Hackers
- Linux Basics for Hackers
tags_originais:
- Usando e Abusando de Serviços
ultima_edicao_origem: '2025-03-27T17:47:12.852Z'
tags:
- area/sistemas-e-endpoints
- tipo/referencia
- origem/gds-defence
- tecnologia/linux
- estudo/capitulo
- tema/sistemas-operacionais
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Biblioteca/Biblioteca/Linux Basics for Hackers/Linux Basics for Hackers/Capítulo 12 1c3b843c69aa8181a2d2d151b4f3c885.md
cobertura_conteudo: completa
responsavel: gds_area_03
estado_pendencia: sem_pendencias_identificadas
pendencias: []
notion_ids_associados:
- 1c3b843c69aa81ab9a84e87717112db6
fontes_associadas:
- https://app.notion.com/p/1c3b843c69aa81ab9a84e87717112db6
caminhos_notion_associados:
- GDS Defence / Cursos / 30 Dias de CyberSec / Linux Basics for Hackers
papel_estudo: capitulo
obra: Linux Basics for Hackers
capitulo: 12
cursos_associados:
- 30 Dias de CyberSec
ordem_leitura: 24
---
# 12 - Usando e Abusando de Serviços

[[03 - Sistemas e endpoints/Livros/Linux Basics for Hackers/00 - Índice - Linux Basics for Hackers|Linux Basics for Hackers]]  ·  [[03 - Sistemas e endpoints/Livros/Linux Basics for Hackers/12 - Exercícios e respostas do capítulo 12|Prática]]  ·  [[03 - Sistemas e endpoints/Livros/Linux Basics for Hackers/11 - Sistema de Logs|← Anterior]]  ·  [[03 - Sistemas e endpoints/Livros/Linux Basics for Hackers/13 - Tornando-se Seguro e Anônimo|Próximo →]]

Também em [[01 - Fundamentos de segurança/Cursos/30 Dias de CyberSec/00 - Curso - 30 Dias de CyberSec|30 Dias de CyberSec]]

Tags: Usando e Abusando de Serviços
Capítulo: 12

### Capítulo 12: Usando e Abusando de Serviços

No Linux, um serviço é uma aplicação que roda em segundo plano, esperando ser utilizada. O sistema Linux oferece dezenas de serviços pré-instalados, dos quais o mais conhecido é o servidor Apache, amplamente utilizado para criar e gerenciar servidores web. Neste capítulo, você aprenderá a configurar e explorar quatro serviços críticos para hackers: o servidor web Apache, o SSH (Secure Shell), o banco de dados MySQL e o PostgreSQL.

### Iniciando, Parando e Reiniciando Serviços

Antes de trabalharmos com esses quatro serviços cruciais, vamos começar examinando como iniciar, parar e reiniciar serviços no Linux.

Alguns serviços podem ser gerenciados por meio de interfaces gráficas, como em sistemas operacionais como o Windows ou o macOS. No entanto, muitos serviços exigem o uso da linha de comando. O comando básico para gerenciar serviços é o seguinte:

```arduino
service nome_do_serviço start|stop|restart
```

Por exemplo, para iniciar o serviço **apache2** (o servidor web), digite:

```sql
kali > service apache2 start
```

Para parar o servidor web Apache, use:

```arduino
kali > service apache2 stop
```

Se você fizer alterações na configuração do serviço, precisará reiniciá-lo para que as novas configurações entrem em vigor. Para isso, execute:

```
kali > service apache2 restart
```

### Criando um Servidor Web HTTP com Apache

O servidor web Apache é provavelmente o serviço mais utilizado em sistemas Linux. Ele está presente em mais de 60% dos servidores web no mundo. Para um hacker, é fundamental entender o funcionamento do Apache, bem como o desenvolvimento de sites e os bancos de dados de backend que os suportam.

Se você tem o Kali Linux instalado, o Apache já estará disponível. Caso contrário, você pode instalá-lo com o seguinte comando:

```arduino
kali > apt-get install apache2
```

Após a instalação, inicie o serviço Apache:

```sql
kali > service apache2 start
```

Você pode verificar se o Apache está funcionando corretamente abrindo o navegador e acessando `http://localhost/`. A página padrão do Apache deverá aparecer com a mensagem “It works!”, conforme mostrado na **Figura 12-1**.

**Figura 12-1**: Página padrão do servidor web Apache.

### Editando o Arquivo index.html

A página padrão exibida pelo Apache está localizada em `/var/www/html/index.html`. Você pode editar esse arquivo para personalizar o conteúdo do seu servidor web. Use o editor de texto de sua escolha para modificar o arquivo `index.html`. Aqui está um exemplo simples de como ele pode ser editado:

```php
<!DOCTYPE html>
<html>
<head>
  <title>Bem-vindo ao meu servidor web!</title>
</head>
<body>
  <h1>Olá, mundo!</h1>
  <p>Este é o meu primeiro servidor web.</p>
</body>
</html>
```

Salve as alterações e, ao recarregar o navegador, você verá a nova página com seu conteúdo personalizado.

### Explorando o OpenSSH

O SSH (Secure Shell) é um dos serviços mais importantes para administrar sistemas Linux de maneira segura e remota. No Kali Linux, o servidor SSH já está pré-instalado. Para iniciar o serviço SSH, use o comando:

```sql
kali > service ssh start
```

Agora, você pode conectar-se ao seu sistema Kali a partir de outro computador na rede usando o seguinte comando (substitua o IP pelo do sistema Kali):

```css
ssh nome_de_usuário@192.168.1.100
```

### Trabalhando com MySQL

O MySQL é um dos sistemas de gerenciamento de banco de dados mais populares no Linux. Para iniciar o serviço MySQL no Kali, use o seguinte comando:

```sql
kali > service mysql start
```

Agora, você pode se conectar ao MySQL a partir da linha de comando com:

```css
kali > mysql -u root -p
```

### Configurando o PostgreSQL para o Metasploit

O PostgreSQL é um banco de dados utilizado pelo Metasploit para armazenar resultados de varreduras e módulos de exploração. Para iniciar o serviço PostgreSQL, use:

```sql
kali > service postgresql start
```

Depois de iniciar o PostgreSQL, você pode conectá-lo ao Metasploit usando o comando:

```bash
msf > db_connect msf_user:senha@127.0.0.1/hackers_arise_db
```

Isso conectará o Metasploit ao banco de dados PostgreSQL para armazenar seus resultados de exploração.
