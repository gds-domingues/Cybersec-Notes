---
tipo: curso
notion_id: 1c3b843c69aa818087e2e32bd1d3ba9c
fonte_url: https://app.notion.com/p/1c3b843c69aa818087e2e32bd1d3ba9c
titulo_original: Security Misconfiguration
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
- OWASP
- Tópicos
tags_originais: []
ultima_edicao_origem: '2025-03-27T17:39:22.928Z'
tags:
- area/seguranca-de-aplicacoes-e-produtos
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/seguranca-web
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/OWASP/Tópicos/Security Misconfiguration 1c3b843c69aa818087e2e32bd1d3ba9c.md
cobertura_conteudo: completa
responsavel: gds_area_08
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
notion_ids_associados:
- 1c3b843c69aa811990ebd13bf06b9fc2
- 1c3b843c69aa81b79056f5bdf208002f
fontes_associadas:
- https://app.notion.com/p/1c3b843c69aa811990ebd13bf06b9fc2
- https://app.notion.com/p/1c3b843c69aa81b79056f5bdf208002f
caminhos_notion_associados:
- GDS Defence / Conteúdo / Cursos / Cursos / Uma Semana de CyberSec / Dias / Básico de Pentest Web / OWASP Top 10
- GDS Defence / Cursos / 30 Dias de CyberSec / OWASP Top 10
cursos_associados:
- 30 Dias de CyberSec
- Uma Semana de CyberSec
papel_estudo: aula
curso: OWASP
modulo: Aulas e materiais
---
# Security Misconfiguration

[[08 - Segurança de aplicações e produtos/Cursos/OWASP/00 - Curso - OWASP#Aulas e materiais|OWASP]]

Também em [[01 - Fundamentos de segurança/Cursos/30 Dias de CyberSec/00 - Curso - 30 Dias de CyberSec|30 Dias de CyberSec]] · [[01 - Fundamentos de segurança/Cursos/Uma Semana de CyberSec/00 - Curso - Uma Semana de CyberSec|Uma Semana de CyberSec]]

Assunto: Security Misconfiguration
Aula: 10
Status: Done
Tipo: Teórico

# Misconfiguração de Segurança

**Misconfigurações de Segurança** são diferentes das outras vulnerabilidades do Top 10 da OWASP porque elas ocorrem quando a segurança poderia ter sido configurada corretamente, mas não foi. Mesmo que você baixe o software mais atualizado, configurações incorretas podem tornar sua instalação vulnerável.

**Exemplos de misconfigurações de segurança incluem:**

- Permissões mal configuradas em serviços de nuvem, como buckets S3.
- Recursos desnecessários habilitados, como serviços, páginas, contas ou privilégios.
- Contas padrão com senhas não alteradas.
- Mensagens de erro detalhadas demais, que permitem que atacantes descubram mais sobre o sistema.
- Não usar cabeçalhos de segurança HTTP.

Essa vulnerabilidade pode levar a outras, como credenciais padrão que dão acesso a dados sensíveis, **XML External Entities (XXE)** ou injeção de comandos em páginas administrativas.

Para mais informações, consulte a entrada de **Security Misconfiguration** no **OWASP Top 10**.

---

## Interfaces de Depuração

Uma **misconfiguração de segurança** comum envolve a exposição de funcionalidades de depuração (debugging) em software em produção. Essas funcionalidades são frequentemente ativadas em frameworks de programação para ajudar os desenvolvedores a depurar um aplicativo durante seu desenvolvimento. No entanto, se os desenvolvedores esquecerem de desativá-las antes de colocar a aplicação em produção, essas funcionalidades podem ser exploradas por atacantes.

Um exemplo desse tipo de vulnerabilidade ocorreu quando o **Patreon** foi hackeado em 2015. Cinco dias antes do hack, um pesquisador de segurança reportou ao Patreon que havia encontrado uma interface de depuração aberta para o console do **Werkzeug**. O **Werkzeug** é um componente essencial em aplicações web baseadas em Python, pois fornece uma interface para que servidores web executem código Python. O Werkzeug inclui um console de depuração que pode ser acessado via **URL** no caminho `/console`, ou é apresentado ao usuário caso uma exceção seja gerada pela aplicação. Em ambos os casos, o console permite a execução de qualquer código enviado a ele. Para um atacante, isso significa que ele pode executar comandos arbitrariamente.

---

## Console do Werkzeug

O console do Werkzeug é uma ferramenta poderosa para depurar aplicações Python, mas sua exposição pode ser perigosa se esquecida em produção. A falha reportada no Patreon exemplifica como essa negligência pode ser explorada.

![[99 - Anexos/GDS Defence/attachments/318c10f9-3701-40fc-a9f6-9f2712ac6bc0/image.png]]

---

## Exemplo Prático

Esta **VM** demonstra uma **Misconfiguração de Segurança** como parte da lista de vulnerabilidades do **OWASP Top 10**.

Acesse o endereço `http://<IP_MÁQUINA>` e tente explorar a misconfiguração de segurança para ler o código-fonte da aplicação.

---

Dessa forma, uma configuração incorreta de segurança, mesmo que sutil, pode expor funcionalidades perigosas e abrir portas para ataques maiores, reforçando a necessidade de revisões de segurança antes da publicação de software em produção.

## Responda as perguntas abaixo:

### **Navegue para [http://<IP_MÁQUINA>/console](http://10.10.227.65:86/console) para acessar o Werkzeug console.**

- [ ]  Acesse o link indicado

### Use o console do Werkzeug para executar o seguinte código Python para rodar o comando `ls -l` no servidor:

`import os; print(os.popen("ls -l").read())`

Apenas executamos o comando indicado e podemos visualizar os conteúdos presentes no sistema

![[99 - Anexos/GDS Defence/attachments/f92ee251-122d-4178-bfd6-b54f08aee0b2/image.png]]

### **Qual é o nome do arquivo de banco de dados (aquele com a extensão .db) no diretório atual?**

Com base na imagem anterior, podemos ver que o único arquivo indicando um database com a extenção .db é o <u>**todo.db**</u>

### Modifique o código para ler o conteúdo do arquivo **app.py**, que contém o código-fonte da aplicação. Qual é o valor da variável **secret_flag** no código-fonte?

Como se trata de um terminal python, devemos utilizar a linguagem para nos comunicarmos com o terminal, portanto, uma simples linha de comando é suficiente para editarmos com o comando: 

```jsx
f = open("app,py", "r"); print(f.read())
```

Esse código apenas abre o arquivo com “open” e printa o conteúdo dele com “print”

Desta forma conseguimos visualizar o que está dentro do arquivo app.py:

![[99 - Anexos/GDS Defence/attachments/b972afa0-0906-440d-99f8-0f21f16ed282/image.png]]

## Perguntas Extra

- O que caracteriza uma **Misconfiguração de Segurança** e como ela pode afetar a segurança de uma aplicação?
- Quais são os exemplos mais comuns de **misconfigurações de segurança** mencionados no conteúdo?
- Como a exposição de mensagens de erro detalhadas pode facilitar ataques a um sistema?
- Por que é importante desabilitar **interfaces de depuração** em ambientes de produção, e quais riscos estão envolvidos se isso não for feito?
- Como a falha de segurança na interface de depuração do **Werkzeug** contribuiu para o ataque ao **Patreon** em 2015?
- O que é o **Werkzeug console**, e como ele pode ser utilizado por desenvolvedores e atacantes?
- No exemplo prático fornecido, como o comando `ls -l` ajuda a visualizar os arquivos e diretórios do servidor?
- Com base na saída do comando `ls -l`, como você identifica o nome do arquivo de banco de dados no diretório atual?
- Como seria possível modificar o código Python para ler o conteúdo do arquivo **app.py**, e por que isso é importante para descobrir a variável **secret_flag**?
- Por que uma **misconfiguração de segurança** pode abrir portas para outras vulnerabilidades, como **XML External Entities (XXE)** ou **injeção de comandos**?
