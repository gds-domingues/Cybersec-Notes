---
tipo: referência
notion_id: 1c3b843c69aa81c2980fe7cb5131dbe5
fonte_url: https://app.notion.com/p/1c3b843c69aa81c2980fe7cb5131dbe5
titulo_original: Capítulo 8
caminho_original:
- GDS Defence
- Conteúdo
- 'Biblioteca '
- Biblioteca
- Linux Basics for Hackers
- Linux Basics for Hackers
tags_originais:
- Scripting Bash
ultima_edicao_origem: '2025-03-27T17:47:12.853Z'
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
- 1c3b843c69aa81f59cfacfad18d28015
fontes_associadas:
- https://app.notion.com/p/1c3b843c69aa81f59cfacfad18d28015
caminhos_notion_associados:
- GDS Defence / Cursos / 30 Dias de CyberSec / Linux Basics for Hackers
papel_estudo: capitulo
obra: Linux Basics for Hackers
capitulo: 8
cursos_associados:
- 30 Dias de CyberSec
ordem_leitura: 16
---
# 08 - Scripting Bash

[[03 - Sistemas e endpoints/Livros/Linux Basics for Hackers/00 - Índice - Linux Basics for Hackers|Linux Basics for Hackers]]  ·  [[03 - Sistemas e endpoints/Livros/Linux Basics for Hackers/08 - Exercícios e respostas do capítulo 8|Prática]]  ·  [[03 - Sistemas e endpoints/Livros/Linux Basics for Hackers/07 - Gerenciamento de Variáveis de Ambiente de Usuário|← Anterior]]  ·  [[03 - Sistemas e endpoints/Livros/Linux Basics for Hackers/09 - Compactação e Arquivamento|Próximo →]]

Também em [[01 - Fundamentos de segurança/Cursos/30 Dias de CyberSec/00 - Curso - 30 Dias de CyberSec|30 Dias de CyberSec]]

### Capítulo 8: Scripting em Bash

Escrever scripts em Bash é uma habilidade fundamental para hackers e administradores de sistemas. Com scripts, você pode automatizar tarefas repetitivas e criar ferramentas personalizadas. Vamos criar nosso primeiro script.

### Criando um Script Simples

Primeiro, crie um arquivo para o script:

```txt
kali > nano meu_script.sh
```

Em seguida, adicione o seguinte código:

```shell
#!/bin/bash
echo "Olá, Hackers-Arise!"
```

Salve o arquivo e torne-o executável:

```shell
kali > chmod +x meu_script.sh
```

Agora, execute o script:

```shell
kali > ./meu_script.sh
```

A saída no terminal deve ser "Olá, Hackers-Arise!", como mostrado na <b>Figura 8-1</b>.

<b>Figura 8-1</b>: Executando um script Bash.

### Adicionando Variáveis e Entrada de Usuário

Você pode melhorar seus scripts adicionando variáveis e solicitando entrada do usuário. Aqui está um exemplo de script que solicita o nome do usuário e o capítulo em que ele está:

```shell
#!/bin/bash
echo "Qual é o seu nome?"
read nome
echo "Em qual capítulo você está?"
read capitulo
echo "Bem-vindo, $nome, ao capítulo $capitulo!"
```

Salve este arquivo como <code>welcome_script.sh</code> e torne-o executável:

```shell
kali > chmod +x welcome_script.sh
```

Ao executá-lo, o script pedirá seu nome e o número do capítulo, e retornará uma saudação personalizada, conforme mostrado na <b>Figura 8-2</b>.

<b>Figura 8-2</b>: Script solicitando entrada de usuário e utilizando variáveis.

## Propriedades no Notion

- **Capítulo** — 8
- **Exercícios e respostas** — ["https://app.notion.com/p/1c3b843c69aa8148bbe6d59c29ece68a"]
- **Tags** — ["Scripting Bash"]

[Original no Notion](https://app.notion.com/p/1c3b843c69aa81c2980fe7cb5131dbe5)
