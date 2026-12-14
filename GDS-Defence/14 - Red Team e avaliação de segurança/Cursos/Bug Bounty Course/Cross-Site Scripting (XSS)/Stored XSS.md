---
tipo: curso
notion_id: 1c3b843c69aa8156be3cc337ebacb04a
fonte_url: https://app.notion.com/p/1c3b843c69aa8156be3cc337ebacb04a
titulo_original: Stored XSS
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
- Bug Bounty Course
- Bug Bounty Hunter Courses Notes
- Cross-Site Scripting (XSS)
- XSS Notes
tags_originais:
- XSS Basics
ultima_edicao_origem: '2025-03-27T17:42:03.386Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- tema/seguranca-web
- estudo/aula
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/Cross-Site Scripting (XSS)/XSS Notes/Stored XSS 1c3b843c69aa8156be3cc337ebacb04a.md
cobertura_conteudo: completa
responsavel: gds_area_14
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
areas_de_origem:
- 08 - Segurança de aplicações e produtos
papel_estudo: aula
curso: Bug Bounty Course
modulo: Cross-Site Scripting (XSS)
areas_relacionadas:
- area/seguranca-de-aplicacoes-e-produtos
---
# Stored XSS

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#Cross-Site Scripting (XSS)|Bug Bounty Course]]  ·  [[08 - Segurança de aplicações e produtos/Mapa - Segurança de aplicações e produtos|Segurança de aplicações e produtos]]

Tags: XSS Basics
Página: 2

**Antes de aprender como descobrir vulnerabilidades XSS e utilizá-las para vários ataques, devemos primeiro entender os diferentes tipos de vulnerabilidades XSS e suas diferenças para saber qual usar em cada tipo de ataque.**

## **XSS Armazenado (Persistente)**

O primeiro e mais crítico tipo de vulnerabilidade XSS é o XSS Armazenado ou XSS Persistente. Se nossa carga útil XSS injetada for armazenada no banco de dados do back-end e recuperada ao visitar a página, isso significa que nosso ataque XSS é persistente e pode afetar qualquer usuário que visite a página.

Isso torna esse tipo de XSS o mais crítico, pois afeta um público muito mais amplo, já que qualquer usuário que visite a página seria uma vítima desse ataque. Além disso, o XSS Armazenado pode não ser facilmente removível, e a carga útil pode precisar ser removida do banco de dados do back-end.

Podemos iniciar o servidor abaixo para visualizar e praticar um exemplo de XSS Armazenado. Como podemos ver, a página web é um aplicativo simples de Lista de Tarefas, ao qual podemos adicionar itens. Podemos tentar digitar "teste" e pressionar Enter/Retornar para adicionar um novo item e ver como a página lida com isso:

[http://SERVER_IP/](http://SERVER_IP:PORT/)

![[99 - Anexos/GDS Defence/attachments/23dfe7b6-d881-422d-b5ad-23ebc5327f1a/Untitled.png]]

Como podemos ver, nossa entrada foi exibida na página. Se nenhuma sanitização ou filtragem foi aplicada à nossa entrada, a página pode estar vulnerável a XSS.

### **Cargas Úteis para Teste de XSS**

Podemos testar se a página é vulnerável a XSS com a seguinte carga útil XSS básica:

```html
<script>alert(window.origin)</script>
```

Usamos essa carga útil, pois é um método muito fácil de identificar quando nossa carga útil XSS foi executada com sucesso. Suponha que a página permita qualquer entrada e não realize nenhuma sanitização nela. Nesse caso, o alerta deve aparecer com a URL da página onde está sendo executado, diretamente após inserirmos nossa carga útil ou ao atualizarmos a página:

[http://SERVER_IP/](http://SERVER_IP:PORT/)

![[99 - Anexos/GDS Defence/attachments/ddc5cabc-a19c-4977-92f5-8ece9d17a386/Untitled.png]]

Como podemos ver, realmente recebemos o alerta, o que significa que a página é vulnerável a XSS, já que nossa carga útil foi executada com sucesso. Podemos confirmar isso ainda mais olhando o código-fonte da página clicando em [CTRL+U] ou clicando com o botão direito e selecionando "Exibir código-fonte da página", e devemos ver nossa carga útil no código-fonte da página:

```html
<div></div><ul class="list-unstyled" id="todo"><ul><script>alert(window.origin)</script></ul></ul>
```

**Dica:** Muitas aplicações web modernas utilizam IFrames entre domínios para lidar com entradas do usuário, de modo que, mesmo que o formulário web seja vulnerável a XSS, não seria uma vulnerabilidade na aplicação web principal. É por isso que estamos mostrando o valor de `window.origin` na caixa de alerta, em vez de um valor estático como 1. Nesse caso, a caixa de alerta revelaria a URL onde está sendo executado e confirmaria qual formulário é o vulnerável, caso um IFrame estivesse sendo usado.

Como alguns navegadores modernos podem bloquear a função JavaScript `alert()` em locais específicos, pode ser útil conhecer algumas outras cargas úteis básicas de XSS para verificar a existência de XSS. Uma dessas cargas úteis de XSS é `<plaintext>`, que interrompe a renderização do código HTML que vem depois dela e o exibe como texto simples. Outra carga útil fácil de identificar é `<script>print()</script>`, que abrirá a caixa de diálogo de impressão do navegador, o que é improvável de ser bloqueado por qualquer navegador. Tente usar essas cargas úteis para ver como cada uma funciona. Você pode usar o botão de reset para remover qualquer carga útil atual.

Para ver se a carga útil é persistente e armazenada no back-end, podemos atualizar a página e ver se recebemos o alerta novamente. Se recebermos, veríamos que continuamos recebendo o alerta mesmo durante as atualizações da página, confirmando que isso é realmente uma vulnerabilidade XSS Armazenada/Persistente. Isso não é exclusivo para nós, pois qualquer usuário que visite a página acionará a carga útil XSS e receberá o mesmo alerta.
