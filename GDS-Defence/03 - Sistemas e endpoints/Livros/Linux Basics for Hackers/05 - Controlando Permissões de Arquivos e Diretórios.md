---
tipo: referência
notion_id: 1c3b843c69aa81e8b79ff8bc29c5ffea
fonte_url: https://app.notion.com/p/1c3b843c69aa81e8b79ff8bc29c5ffea
titulo_original: Capítulo 5
caminho_original:
- GDS Defence
- Conteúdo
- 'Biblioteca '
- Biblioteca
- Linux Basics for Hackers
- Linux Basics for Hackers
tags_originais:
- Controlando Permissões de Arquivos e Diretórios
ultima_edicao_origem: '2025-03-27T17:47:12.855Z'
tags:
- area/sistemas-e-endpoints
- tipo/referencia
- origem/gds-defence
- tecnologia/linux
- tema/diretorios
- estudo/capitulo
estado_importacao: integral
cobertura_conteudo: completa
responsavel: gds_area_03
estado_pendencia: sem_pendencias_identificadas
pendencias: []
notion_ids_associados:
- 1c3b843c69aa8190b998d1076f4db92b
fontes_associadas:
- https://app.notion.com/p/1c3b843c69aa8190b998d1076f4db92b
caminhos_notion_associados:
- GDS Defence / Cursos / 30 Dias de CyberSec / Linux Basics for Hackers
papel_estudo: capitulo
obra: Linux Basics for Hackers
capitulo: 5
cursos_associados:
- 30 Dias de CyberSec
ordem_leitura: 10
---
# 05 - Controlando Permissões de Arquivos e Diretórios

[[03 - Sistemas e endpoints/Livros/Linux Basics for Hackers/00 - Índice - Linux Basics for Hackers|Linux Basics for Hackers]]  ·  [[03 - Sistemas e endpoints/Livros/Linux Basics for Hackers/05 - Exercícios e respostas do capítulo 5|Prática]]  ·  [[03 - Sistemas e endpoints/Livros/Linux Basics for Hackers/04 - Adicionando e Removendo Software|← Anterior]]  ·  [[03 - Sistemas e endpoints/Livros/Linux Basics for Hackers/06 - Gerenciamento de Processos|Próximo →]]

Também em [[01 - Fundamentos de segurança/Cursos/30 Dias de CyberSec/00 - Curso - 30 Dias de CyberSec|30 Dias de CyberSec]]

### Capítulo 5: Controlando Permissões de Arquivos e Diretórios

Controlar as permissões de arquivos e diretórios é crucial em um sistema Linux para garantir a segurança de seus arquivos e impedir acessos indesejados. No Linux, cada arquivo e diretório tem um proprietário, e esse proprietário controla quem pode ler, escrever ou executar o arquivo. Vamos ver como definir e modificar essas permissões neste capítulo.

### Visualizando Permissões de Arquivos

Use o comando <code>ls -l</code> para visualizar as permissões de um arquivo ou diretório. A saída será algo assim:

```shell
kali > ls -l /etc/passwd
-rw-r--r-- 1 root root 2522 Apr 16 12:34 /etc/passwd
```

Isso indica as permissões para o arquivo <code>passwd</code>, como mostrado na <b>Figura 5-1</b>.

<b>Figura 5-1</b>: Permissões exibidas com o comando <code>ls -l</code>.

### Entendendo as Permissões

As permissões no Linux são representadas por uma combinação de letras e números. Elas seguem o padrão: <b>rwxr-xr-x</b>. Vamos decompô-las:

- <b>r</b>: Permissão de leitura (read).
- <b>w</b>: Permissão de escrita (write).
- <b>x</b>: Permissão de execução (execute).

Essas permissões são divididas em três grupos:

1. <b>Proprietário</b>: As primeiras três letras.
2. <b>Grupo</b>: As três letras do meio.
3. <b>Outros</b>: As três últimas letras.

### Modificando Permissões com chmod

Para modificar as permissões de um arquivo ou diretório, usamos o comando <code>chmod</code>. Por exemplo, para adicionar permissão de execução a um arquivo para o proprietário, usamos:

```shell
kali > chmod u+x script.sh
```

Isso concederá ao proprietário a permissão de execução para o arquivo <code>script.sh</code>. A saída será atualizada como visto na <b>Figura 5-2</b>.

<b>Figura 5-2</b>: Modificação de permissões com o comando <code>chmod</code>.

### Mudando o Proprietário de um Arquivo

Use o comando <code>chown</code> para mudar o proprietário de um arquivo ou diretório:

```shell
kali > chown novo_proprietario arquivo.txt
```

## Propriedades no Notion

- **Capítulo** — 5
- **Exercícios e respostas** — ["https://app.notion.com/p/1c3b843c69aa811ca267ff90bd878078"]
- **Tags** — ["Controlando Permissões de Arquivos e Diretórios"]

[Original no Notion](https://app.notion.com/p/1c3b843c69aa81e8b79ff8bc29c5ffea)
