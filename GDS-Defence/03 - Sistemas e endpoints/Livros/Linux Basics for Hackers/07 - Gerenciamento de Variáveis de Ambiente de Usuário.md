---
tipo: referência
notion_id: 1c3b843c69aa81c69a7cef2111f3aea7
fonte_url: https://app.notion.com/p/1c3b843c69aa81c69a7cef2111f3aea7
titulo_original: Capítulo 7
caminho_original:
- GDS Defence
- Conteúdo
- 'Biblioteca '
- Biblioteca
- Linux Basics for Hackers
- Linux Basics for Hackers
tags_originais:
- Gerenciamento de Variáveis de Ambiente de Usuário
ultima_edicao_origem: '2025-03-27T17:47:12.854Z'
tags:
- area/sistemas-e-endpoints
- tipo/referencia
- origem/gds-defence
- tecnologia/linux
- estudo/capitulo
- tema/sistemas-operacionais
estado_importacao: integral
cobertura_conteudo: completa
responsavel: gds_area_03
estado_pendencia: sem_pendencias_identificadas
pendencias: []
notion_ids_associados:
- 1c3b843c69aa81b487b6dcf13804d1bb
fontes_associadas:
- https://app.notion.com/p/1c3b843c69aa81b487b6dcf13804d1bb
caminhos_notion_associados:
- GDS Defence / Cursos / 30 Dias de CyberSec / Linux Basics for Hackers
papel_estudo: capitulo
obra: Linux Basics for Hackers
capitulo: 7
cursos_associados:
- 30 Dias de CyberSec
ordem_leitura: 14
---
# 07 - Gerenciamento de Variáveis de Ambiente de Usuário

[[03 - Sistemas e endpoints/Livros/Linux Basics for Hackers/00 - Índice - Linux Basics for Hackers|Linux Basics for Hackers]]  ·  [[03 - Sistemas e endpoints/Livros/Linux Basics for Hackers/07 - Exercícios e respostas do capítulo 7|Prática]]  ·  [[03 - Sistemas e endpoints/Livros/Linux Basics for Hackers/06 - Gerenciamento de Processos|← Anterior]]  ·  [[03 - Sistemas e endpoints/Livros/Linux Basics for Hackers/08 - Scripting Bash|Próximo →]]

Também em [[01 - Fundamentos de segurança/Cursos/30 Dias de CyberSec/00 - Curso - 30 Dias de CyberSec|30 Dias de CyberSec]]

### Capítulo 7: Gerenciando Variáveis de Ambiente de Usuário

As variáveis de ambiente controlam muitos aspectos do comportamento do shell e dos programas. Elas armazenam informações que podem ser usadas pelos programas em execução no sistema. Saber como definir, modificar e visualizar essas variáveis é essencial ao trabalhar com o Linux.

### Visualizando Variáveis de Ambiente

O comando <code>printenv</code> exibe as variáveis de ambiente atuais. Para listar todas as variáveis definidas:

```shell
kali > printenv
```

Você verá uma saída listando todas as variáveis, como na <b>Figura 7-1</b>.

<b>Figura 7-1</b>: Saída do comando <code>printenv</code>.

### Definindo Variáveis de Ambiente Temporárias

Para definir uma variável de ambiente temporária (válida apenas durante a sessão atual), use o comando <code>export</code>. Por exemplo, para definir a variável <code>MYVAR</code> com o valor "meu\_valor":

```arduino
kali > export MYVAR=meu_valor
```

Isso cria a variável, mas ela será apagada ao sair da sessão, como mostrado na <b>Figura 7-2</b>.

<b>Figura 7-2</b>: Definindo uma variável de ambiente temporária.

### Definindo Variáveis de Ambiente Permanentes

Para tornar uma variável de ambiente permanente, adicione-a ao arquivo <code>.bashrc</code> ou <code>.bash_profile</code> no diretório home do usuário. Por exemplo:

```shell
kali > echo 'export MYVAR=meu_valor' >> ~/.bashrc
```

## Propriedades no Notion

- **Capítulo** — 7
- **Exercícios e respostas** — ["https://app.notion.com/p/1c3b843c69aa8155a218c2da122c6962"]
- **Tags** — ["Gerenciamento de Variáveis de Ambiente de Usuário"]

[Original no Notion](https://app.notion.com/p/1c3b843c69aa81c69a7cef2111f3aea7)
