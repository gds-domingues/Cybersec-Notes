---
tipo: curso
notion_id: 1c3b843c69aa8197849ff5789460d20e
fonte_url: https://app.notion.com/p/1c3b843c69aa8197849ff5789460d20e
titulo_original: Software Integrity Failures
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
- OWASP
- Tópicos
tags_originais: []
ultima_edicao_origem: '2025-03-27T17:39:22.930Z'
tags:
- area/seguranca-de-aplicacoes-e-produtos
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/seguranca-web
estado_importacao: parcial
cobertura_conteudo: a_revisar
responsavel: gds_area_08
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Nota duplicada com outra cópia de mesmo conteúdo; identificar a cópia canônica e confirmar a origem antes de consolidar a cobertura.
notion_ids_associados:
- 1c3b843c69aa812cb3fbe415b01d2efd
fontes_associadas:
- https://app.notion.com/p/1c3b843c69aa812cb3fbe415b01d2efd
caminhos_notion_associados:
- GDS Defence / Cursos / 30 Dias de CyberSec / OWASP Top 10
cursos_associados:
- 30 Dias de CyberSec
papel_estudo: aula
curso: OWASP
modulo: Aulas e materiais
---
# Software Integrity Failures

[[08 - Segurança de aplicações e produtos/Cursos/OWASP/00 - Curso - OWASP#Aulas e materiais|OWASP]]

Também em [[01 - Fundamentos de segurança/Cursos/30 Dias de CyberSec/00 - Curso - 30 Dias de CyberSec|30 Dias de CyberSec]]

# Falhas de Integridade de Software

Suponha que você tenha um site que utiliza bibliotecas de terceiros armazenadas em servidores externos, fora do seu controle. Embora isso possa parecer um pouco estranho, na verdade, é uma prática comum. Como exemplo, podemos citar o <b>jQuery</b>, uma biblioteca de JavaScript bastante usada. Se você quiser, pode incluir o jQuery no seu site diretamente dos servidores deles, sem precisar baixar a biblioteca, incluindo a seguinte linha no código HTML do seu site:

```html
&lt;script src=&quot;https://code.jquery.com/jquery-3.6.1.min.js&quot;&gt;&lt;/script&gt;
```

Quando um usuário acessa o seu site, o navegador lê o código HTML e baixa o jQuery a partir da fonte externa especificada.


O problema surge quando um atacante consegue hackear o repositório oficial do jQuery e altera o conteúdo do arquivo [<b>https://code.jquery.com/jquery-3.6.1.min.js</b>](https://code.jquery.com/jquery-3.6.1.min.js) para injetar código malicioso. Como resultado, qualquer pessoa que visitar o seu site vai baixar e executar esse código malicioso em seu navegador sem saber. Isso configura uma <b>falha de integridade de software</b>, já que o seu site não realiza nenhuma verificação para garantir que a biblioteca de terceiros não foi modificada.

Navegadores modernos permitem que você especifique um <b>hash</b> junto ao URL da biblioteca, de forma que o código da biblioteca só seja executado se o hash do arquivo baixado corresponder ao valor esperado. Esse mecanismo de segurança é chamado de <b>Subresource Integrity (SRI)</b>, e você pode ler mais sobre ele em outras fontes.

A forma correta de incluir a biblioteca no código HTML seria utilizar o SRI e incluir um hash de integridade, para que, caso um atacante consiga modificar a biblioteca, qualquer cliente que acessar o seu site não execute a versão modificada. Veja como isso deve aparecer no HTML:

```html
&lt;script src=&quot;https://code.jquery.com/jquery-3.6.1.min.js&quot; integrity=&quot;sha256-o88AwQnZB+VDvE9tvIXrMQaPlFFSUTR+nldQm1LuPXQ=&quot; crossorigin=&quot;anonymous&quot;&gt;&lt;/script&gt;
```

Você pode acessar [<b>https://www.srihash.org/</b>](https://www.srihash.org/) para gerar hashes para qualquer biblioteca, caso seja necessário.

### Resumo

Essa prática de utilizar bibliotecas de terceiros sem verificação de integridade pode expor seu site a riscos. A implementação do SRI é uma maneira de garantir que o código que os usuários estão executando seja legítimo e não tenha sido alterado por um atacante.

## Responda as perguntas abaixo

### Qual a hash SHA-256 do <b><code>https://code.jquery.com/jquery-1.12.4.min.js</code></b>?

Apenas acessamos o site indicado “srihash” e colar o link na caixa do site e temos a hash que procuramos:


## Propriedades no Notion

- **Assunto** — ["Software and Data Integrity Failures"]
- **Aula** — 17
- **Status** — Done
- **Tipo** — Teórico

[Original no Notion](https://app.notion.com/p/1c3b843c69aa8197849ff5789460d20e)

## Anexos da exportação GDS Defense

![[ 99 - Anexos/GDS Defence/attachments/174bc6c5-3fa4-4574-a5ed-f2a46da7432d/image.png]]
![[ 99 - Anexos/GDS Defence/attachments/1d4bdc56-e325-41d1-8ae5-e3a6300cefaa/image.png]]
