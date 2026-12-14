---
tipo: referência
notion_id: 1c3b843c69aa81f58e85de6ae5cf9395
fonte_url: https://app.notion.com/p/1c3b843c69aa81f58e85de6ae5cf9395
titulo_original: Capítulo 2
caminho_original:
- GDS Defence
- Conteúdo
- 'Biblioteca '
- Biblioteca
- Linux Basics for Hackers
- Linux Basics for Hackers
tags_originais:
- Manipulação de Texto
ultima_edicao_origem: '2025-03-27T17:47:12.855Z'
tags:
- area/sistemas-e-endpoints
- tipo/referencia
- origem/gds-defence
- tecnologia/linux
- estudo/capitulo
- tema/sistemas-operacionais
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Biblioteca/Biblioteca/Linux Basics for Hackers/Linux Basics for Hackers/Capítulo 2 1c3b843c69aa81f58e85de6ae5cf9395.md
cobertura_conteudo: completa
responsavel: gds_area_03
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
notion_ids_associados:
- 1c3b843c69aa816c9615d14cb2b5a222
fontes_associadas:
- https://app.notion.com/p/1c3b843c69aa816c9615d14cb2b5a222
caminhos_notion_associados:
- GDS Defence / Cursos / 30 Dias de CyberSec / Linux Basics for Hackers
papel_estudo: capitulo
obra: Linux Basics for Hackers
capitulo: 2
cursos_associados:
- 30 Dias de CyberSec
ordem_leitura: 4
---
# 02 - Manipulação de Texto

[[03 - Sistemas e endpoints/Livros/Linux Basics for Hackers/00 - Índice - Linux Basics for Hackers|Linux Basics for Hackers]]  ·  [[03 - Sistemas e endpoints/Livros/Linux Basics for Hackers/02 - Exercícios e respostas do capítulo 2|Prática]]  ·  [[03 - Sistemas e endpoints/Livros/Linux Basics for Hackers/01 - Fundamentos do Linux|← Anterior]]  ·  [[03 - Sistemas e endpoints/Livros/Linux Basics for Hackers/03 - Analisando e Gerenciando Redes|Próximo →]]

Também em [[01 - Fundamentos de segurança/Cursos/30 Dias de CyberSec/00 - Curso - 30 Dias de CyberSec|30 Dias de CyberSec]]

Tags: Manipulação de Texto
Capítulo: 2

### Capítulo 2: Manipulação de Texto

No Linux, praticamente tudo com o que você lida diretamente é um arquivo, e na maioria das vezes, esses arquivos serão de texto. Por exemplo, todos os arquivos de configuração no Linux são arquivos de texto. Para reconfigurar um aplicativo, você simplesmente abre o arquivo de configuração, altera o texto, salva o arquivo e reinicia o aplicativo — sua reconfiguração está completa.

Com tantos arquivos de texto, a manipulação de texto se torna crucial na administração do Linux e de suas aplicações. Neste capítulo, usaremos vários comandos e técnicas para manipular texto no Linux.

Para fins ilustrativos, utilizarei arquivos do melhor sistema de detecção de intrusões em rede (NIDS), o Snort, desenvolvido por Marty Roesch e atualmente de propriedade da Cisco. Os NIDSs são amplamente usados para detectar intrusões de hackers. Portanto, se você deseja ser um hacker bem-sucedido, deve se familiarizar com as maneiras como os NIDSs podem impedir ataques e como você pode contornar esses sistemas para evitar a detecção.

### Visualizando Arquivos

Como demonstrado no Capítulo 1, o comando mais básico para exibição de texto é o `cat`, mas ele tem suas limitações. Use o `cat` para exibir o arquivo de configuração do Snort (`snort.conf`), encontrado em `/etc/snort` (veja **Figura 2-1**).

```bash
kali > cat /etc/snort/snort.conf
```

**Figura 2-1**: Exibindo o arquivo `snort.conf` no terminal.

A sua tela deve agora exibir todo o conteúdo do arquivo `snort.conf`, que será transmitido até chegar ao final do arquivo. Esse não é o método mais conveniente ou prático de visualizar e trabalhar com esse arquivo.

### Pegando o Início

Se você quiser visualizar apenas o início de um arquivo, pode usar o comando `head`. Por padrão, este comando exibe as primeiras 10 linhas de um arquivo. O comando a seguir, por exemplo, mostra as primeiras 10 linhas de `snort.conf`:

```bash
kali > head /etc/snort/snort.conf
```

Se você quiser mais ou menos linhas, basta adicionar a flag `-n` e o número de linhas desejadas. Para exibir as primeiras 20 linhas, por exemplo:

```bash
kali > head -n 20 /etc/snort/snort.conf
```

### Pegando o Final

Da mesma forma, o comando `tail` exibe o final de um arquivo. O uso padrão do `tail` também exibe as últimas 10 linhas:

```bash
kali > tail /etc/snort/snort.conf
```

Novamente, você pode especificar quantas linhas deseja exibir com a flag `-n`:

```bash
kali > tail -n 20 /etc/snort/snort.conf
```

### Numerando as Linhas

Às vezes, é útil numerar as linhas do arquivo. O comando `nl` faz isso por você. Tente numerar as linhas de `snort.conf`:

```bash
kali > nl /etc/snort/snort.conf
```

O comando `nl` exibe o conteúdo do arquivo com as linhas numeradas, como mostrado na **Figura 2-2**.

**Figura 2-2**: Arquivo `snort.conf` com as linhas numeradas.

### Filtrando Texto com o grep

O comando `grep` é uma das ferramentas mais úteis para manipular texto no Linux. Ele é usado para procurar por padrões em arquivos de texto. Por exemplo, se você quiser encontrar todas as linhas que mencionam "output" em `snort.conf`, use o seguinte comando:

```bash
kali > grep "output" /etc/snort/snort.conf
```

Isso exibirá todas as linhas contendo "output". Você pode combinar o `grep` com outros comandos, como `cat`, para redirecionar a saída:

```bash
kali > cat /etc/snort/snort.conf | grep "output"
```

### Hacker Challenge: Usando grep, nl, tail e head

Agora que você aprendeu a usar `grep`, `nl`, `tail` e `head`, aqui está um desafio. Navegue até o diretório `/usr/share/wordlists/metasploit` e siga as instruções abaixo para testar seus novos conhecimentos:

1. Use o `cat` para exibir o arquivo `passwords.lst`.
2. Use o `nl` para numerar as linhas do arquivo `passwords.lst`.
3. Use o `tail` para exibir as últimas 10 linhas do arquivo.
4. Use o `grep` para encontrar todas as senhas que contêm "123" em `passwords.lst`.
