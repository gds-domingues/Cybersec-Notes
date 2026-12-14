---
tipo: curso
notion_id: 1c3b843c69aa8192b26fd9a637aeb8bb
fonte_url: https://app.notion.com/p/1c3b843c69aa8192b26fd9a637aeb8bb
titulo_original: Reflected XSS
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
ultima_edicao_origem: '2025-03-27T17:42:03.387Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- tema/seguranca-web
- estudo/aula
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/Cross-Site Scripting (XSS)/XSS Notes/Reflected XSS 1c3b843c69aa8192b26fd9a637aeb8bb.md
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
# Reflected XSS

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#Cross-Site Scripting (XSS)|Bug Bounty Course]]  ·  [[08 - Segurança de aplicações e produtos/Mapa - Segurança de aplicações e produtos|Segurança de aplicações e produtos]]

Tags: XSS Basics
Página: 3

**Existem dois tipos de vulnerabilidades XSS Não-Persistentes: XSS Refletido, que é processado pelo servidor back-end, e XSS baseado em DOM, que é completamente processado no lado do cliente e nunca atinge o servidor back-end. Ao contrário do XSS Persistente, as vulnerabilidades XSS Não-Persistentes são temporárias e não persistem através de atualizações de página. Portanto, nossos ataques afetam apenas o usuário alvo e não afetam outros usuários que visitam a página.**

## **XSS Refletido**

As vulnerabilidades XSS Refletido ocorrem quando nossa entrada chega ao servidor back-end e é retornada para nós sem ser filtrada ou sanitizada. Existem muitos casos em que toda a nossa entrada pode ser retornada para nós, como mensagens de erro ou mensagens de confirmação. Nesses casos, podemos tentar usar cargas úteis de XSS para ver se elas são executadas. No entanto, como essas são geralmente mensagens temporárias, uma vez que nos movemos da página, elas não serão executadas novamente e, portanto, são Não-Persistentes.

Podemos iniciar o servidor abaixo para praticar em uma página web vulnerável a uma vulnerabilidade XSS Refletida. É um aplicativo de Lista de Tarefas semelhante ao que praticamos na seção anterior. Podemos tentar adicionar qualquer string de teste para ver como é tratada:

```jsx
[http://SERVER_IP/](http://SERVER_IP:PORT/)
```

![[99 - Anexos/GDS Defence/attachments/0c79e1d0-a5d2-4b6e-b069-60b58469db21/Untitled.png]]

Como podemos ver, recebemos a mensagem de erro "Task 'test' could not be added.", que inclui nossa entrada "test" como parte da mensagem de erro. Se nossa entrada não foi filtrada ou sanitizada, a página pode estar vulnerável a XSS. Podemos tentar a mesma carga útil XSS que usamos na seção anterior e clicar em Add:

[http://SERVER_IP/](http://SERVER_IP:PORT/)

![[99 - Anexos/GDS Defence/attachments/1126a377-ecfb-40e6-a5fc-7e4c891f07fa/Untitled.png]]

Uma vez que clicamos em Add, recebemos o pop-up de alerta:

```jsx
[http://SERVER_IP/](http://SERVER_IP:PORT/)
```

![[99 - Anexos/GDS Defence/attachments/76c5a6a0-6169-4b5a-9b63-a097fb726078/Untitled.png]]

Nesse caso, vemos que a mensagem de erro agora diz "Task '' could not be added.". Como nossa carga útil está envolvida com uma tag `<script>`, ela não é renderizada pelo navegador, então recebemos aspas simples vazias `''` em vez disso. Podemos novamente visualizar o código-fonte da página para confirmar que a mensagem de erro inclui nossa carga útil XSS:

```html
<div></div><ul class="list-unstyled" id="todo"><div style="padding-left:25px">Task '<script>alert(window.origin)</script>' could not be added.</div></ul>
```

Como podemos ver, as aspas simples realmente contêm nossa carga útil XSS `'<script>alert(window.origin)</script>'`.

Se visitarmos a página refletida novamente, a mensagem de erro não aparece mais, e nossa carga útil XSS não é executada, o que significa que essa vulnerabilidade XSS é realmente Não-Persistente.

### **Alvejando Vítimas com XSS Não-Persistente**

Mas se a vulnerabilidade XSS é Não-Persistente, como poderíamos alvejar vítimas com ela?

Isso depende de qual solicitação HTTP é usada para enviar nossa entrada ao servidor. Podemos verificar isso através das Ferramentas de Desenvolvedor do Firefox clicando em [CTRL+I] e selecionando a aba Network. Em seguida, podemos colocar nossa carga útil de teste novamente e clicar em Add para enviá-la:

```jsx
[http://SERVER_IP/](http://SERVER_IP:PORT/)
```

![[99 - Anexos/GDS Defence/attachments/89e35907-9067-41d4-8de6-f88d3536b15f/Untitled.png]]

Como podemos ver, a primeira linha mostra que nossa solicitação foi uma solicitação GET. Solicitações GET enviam seus parâmetros e dados como parte da URL. Portanto, para alvejar um usuário, podemos enviar a eles uma URL contendo nossa carga útil. Para obter a URL, podemos copiar a URL da barra de endereços no Firefox após enviar nossa carga útil XSS, ou podemos clicar com o botão direito na solicitação GET na aba Network e selecionar Copy > Copy URL. Uma vez que a vítima visite essa URL, a carga útil XSS será executada:

```jsx
http://SERVER_IP/index.php?task=<script>alert(window.origin)</script
```

![[99 - Anexos/GDS Defence/attachments/d4f6cfd5-a70d-49e8-b9ef-6860140cca62/Untitled.png]]
