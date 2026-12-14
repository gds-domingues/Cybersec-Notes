---
tipo: referência
notion_id: 1c3b843c69aa81598e28cf7284f47bd9
fonte_url: https://app.notion.com/p/1c3b843c69aa81598e28cf7284f47bd9
titulo_original: Capítulo 1
caminho_original:
- GDS Defence
- Conteúdo
- 'Biblioteca '
- Biblioteca
- Linux Basics for Hackers
- Linux Basics for Hackers
tags_originais:
- Fundamentos do Linux
ultima_edicao_origem: '2025-03-27T17:47:12.855Z'
tags:
- area/sistemas-e-endpoints
- tipo/referencia
- origem/gds-defence
- tecnologia/linux
- estudo/capitulo
- tema/sistemas-operacionais
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Biblioteca/Biblioteca/Linux Basics for Hackers/Linux Basics for Hackers/Capítulo 1 1c3b843c69aa81598e28cf7284f47bd9.md
cobertura_conteudo: completa
responsavel: gds_area_03
estado_pendencia: sem_pendencias_identificadas
pendencias: []
notion_ids_associados:
- 1c3b843c69aa81b3a284c75d51fa52aa
fontes_associadas:
- https://app.notion.com/p/1c3b843c69aa81b3a284c75d51fa52aa
caminhos_notion_associados:
- GDS Defence / Cursos / 30 Dias de CyberSec / Linux Basics for Hackers
papel_estudo: capitulo
obra: Linux Basics for Hackers
capitulo: 1
cursos_associados:
- 30 Dias de CyberSec
ordem_leitura: 2
---
# 01 - Fundamentos do Linux

[[03 - Sistemas e endpoints/Livros/Linux Basics for Hackers/00 - Índice - Linux Basics for Hackers|Linux Basics for Hackers]]  ·  [[03 - Sistemas e endpoints/Livros/Linux Basics for Hackers/01 - Exercícios e respostas do capítulo 1|Prática]]  ·  [[03 - Sistemas e endpoints/Livros/Linux Basics for Hackers/00 - Introdução|← Anterior]]  ·  [[03 - Sistemas e endpoints/Livros/Linux Basics for Hackers/02 - Manipulação de Texto|Próximo →]]

Também em [[01 - Fundamentos de segurança/Cursos/30 Dias de CyberSec/00 - Curso - 30 Dias de CyberSec|30 Dias de CyberSec]]

Tags: Fundamentos do Linux
Capítulo: 1

### Capítulo 1: Iniciando com o Básico

Antes de mergulharmos no emocionante mundo do Linux Basics for Hackers, vamos começar com alguns termos e conceitos introdutórios que serão abordados ao longo deste capítulo.

### Termos e Conceitos Introdutórios

- **Binaries**: Arquivos que podem ser executados, similares aos executáveis no Windows. Os binários geralmente residem nos diretórios `/usr/bin` ou `/usr/sbin` e incluem utilitários como `ps`, `cat`, `ls`, e `cd`.
- **Case sensitivity (Sensibilidade a maiúsculas/minúsculas)**: Diferente do Windows, o Linux diferencia maiúsculas de minúsculas. Isso significa que "Desktop" é diferente de "desktop", e ambos são diferentes de "DeskTop".
- **Directory (Diretório)**: O mesmo que uma pasta no Windows. Um diretório organiza arquivos de maneira hierárquica.
- **Home**: Cada usuário tem o seu próprio diretório `/home`, onde os arquivos criados por padrão são salvos.
- **Kali**: Kali Linux é uma distribuição Linux projetada para testes de penetração, com centenas de ferramentas pré-instaladas. Este livro usa Kali 2018.2.
- **root**: O administrador ou superusuário em Linux, com permissões totais para modificar o sistema.
- **Script**: Uma série de comandos executados em um ambiente interpretativo, como Bash, Python, Perl, ou Ruby. Python é o mais popular atualmente entre hackers.
- **Shell**: O ambiente para executar comandos no Linux, sendo o mais comum o Bash (Bourne-again shell).
- **Terminal**: A interface de linha de comando (CLI).

Agora que temos esses conceitos básicos esclarecidos, podemos começar a desenvolver as habilidades essenciais de Linux necessárias para se tornar um hacker ou pentester. Neste primeiro capítulo, faremos uma introdução ao Kali Linux.

### Tour pelo Kali

Quando você inicia o Kali, será recebido por uma tela de login, como mostrado na **Figura 1-1**.

**Figura 1-1**: Fazendo login no Kali usando a conta root.

Após o login, você terá acesso à área de trabalho do Kali, como mostrado na **Figura 1-2**.

**Figura 1-2**: A área de trabalho do Kali.

### O Terminal

O primeiro passo ao usar o Kali é abrir o terminal, a interface de linha de comando (CLI) que será utilizada neste livro. No Kali Linux, o ícone do terminal fica na parte inferior da área de trabalho. Clique duas vezes neste ícone ou pressione `Ctrl-Alt-T`. O seu terminal deve se parecer com o da **Figura 1-3**.

**Figura 1-3**: O terminal do Kali.

Esse terminal abre o ambiente de linha de comando, conhecido como shell, que permite a execução de comandos e scripts. Embora o Linux tenha muitos ambientes de shell diferentes, o mais popular é o Bash, que também é o padrão no Kali e em muitas outras distribuições de Linux.

Para alterar a sua senha, você pode usar o comando `passwd`.

### O Sistema de Arquivos do Linux

A estrutura de diretórios do Linux é diferente do Windows. No topo está o diretório `/`, conhecido como "root", como mostrado na **Figura 1-4**. Note que este é diferente do usuário root.

**Figura 1-4**: O sistema de arquivos do Linux.

Os diretórios mais importantes incluem:

- `/root`: O diretório do superusuário root.
- `/etc`: Contém arquivos de configuração do sistema.
- `/home`: Diretórios dos usuários.
- `/mnt`: Ponto de montagem de sistemas de arquivos.
- `/media`: Ponto de montagem de CDs e dispositivos USB.
- `/bin`: Contém binários (aplicativos executáveis).
- `/lib`: Contém bibliotecas (arquivos compartilhados similares aos DLLs no Windows).

### Comandos Básicos no Linux

Agora, vamos examinar alguns comandos básicos para ajudá-lo a iniciar no Linux.

### Encontrando sua localização com `pwd`

Use o comando `pwd` para descobrir onde você está no sistema de arquivos:

```bash
kali > pwd
/root
```

### Verificando seu login com `whoami`

Use o comando `whoami` para verificar com qual usuário você está logado:

```bash
kali > whoami
roo
```

### Navegando no Sistema de Arquivos do Linux

Navegar no sistema de arquivos pela linha de comando é uma habilidade essencial. Você pode usar o comando `cd` para mudar de diretório.

### Criando e Modificando Arquivos e Diretórios

### Criando Arquivos

Para criar um novo arquivo, use o comando `touch`:

```bash
kali > touch novoarquivo
```

### Criando Diretórios

Para criar um diretório, use o comando `mkdir`:

```arduino
kali > mkdir novodiretório
```

### Copiando Arquivos

Use o comando `cp` para copiar arquivos:

```bash
kali > cp antigoarquivo /novo/diretório/novoarquivo
```

### Renomeando Arquivos

Use o comando `mv` para renomear ou mover arquivos:

```bash
kali > mv novoarquivo novoarquivo2
```

### Removendo Arquivos e Diretórios

Use o comando `rm` para remover arquivos e `rmdir` para remover diretórios vazios:

```bash
kali > rm novoarquivo2
kali > rmdir novodiretório
```

Agora, vá em frente e pratique esses comandos! Use a linha de comando para navegar e manipular arquivos e diretórios no Kali.
