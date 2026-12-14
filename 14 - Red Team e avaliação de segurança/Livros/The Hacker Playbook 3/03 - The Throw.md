---
tipo: referência
notion_id: 1c3b843c69aa819d9c46fe5cbe74acef
fonte_url: https://app.notion.com/p/1c3b843c69aa819d9c46fe5cbe74acef
titulo_original: 'Capítulo: The Throw '
caminho_original:
- GDS Defence
- Conteúdo
- 'Biblioteca '
- Biblioteca
- The Hacker Playbook 3
- Capítulos
tags_originais:
- Web Application Exploitation
ultima_edicao_origem: '2025-03-27T17:46:52.318Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/referencia
- origem/gds-defence
- estudo/capitulo
- tema/avaliacoes-e-escopo
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Biblioteca/Biblioteca/The Hacker Playbook 3/Capítulos/Capítulo The Throw 1c3b843c69aa819d9c46fe5cbe74acef.md
cobertura_conteudo: completa
responsavel: gds_area_14
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
papel_estudo: capitulo
obra: The Hacker Playbook 3
capitulo: 3
ordem_leitura: 6
---
# 03 - The Throw

[[14 - Red Team e avaliação de segurança/Livros/The Hacker Playbook 3/00 - Índice - The Hacker Playbook 3|The Hacker Playbook 3]]  ·  [[14 - Red Team e avaliação de segurança/Livros/The Hacker Playbook 3/03 - Exercícios do capítulo 3|Prática]]  ·  [[14 - Red Team e avaliação de segurança/Livros/The Hacker Playbook 3/02 - Before the Snap|← Anterior]]  ·  [[14 - Red Team e avaliação de segurança/Livros/The Hacker Playbook 3/04 - The Drive|Próximo →]]

Tags: Web Application Exploitation
Capítulo: 3

# Capítulo 3: O Lançamento - Exploração de Aplicações Web

![[99 - Anexos/GDS Defence/attachments/b0890e77-b646-4757-a296-9ed84fd91ddb/image.png]]

### **Introdução**

A exploração de aplicações web é uma das áreas mais comuns e valiosas para um Red Team. Com o aumento de aplicativos baseados na web, APIs, e serviços em nuvem, as superfícies de ataque continuam a se expandir. Este capítulo foca nas técnicas avançadas de exploração de aplicações web, bem como no uso de bug bounty programs e vulnerabilidades específicas de aplicações modernas.

Espaço para **diagrama de arquitetura de uma aplicação web**.

---

### **Programas de Bug Bounty**

Os programas de *bug bounty* são plataformas onde empresas convidam pesquisadores de segurança para identificar vulnerabilidades em seus sistemas em troca de recompensas financeiras. Algumas das plataformas mais populares incluem:

- **HackerOne**
- **Bugcrowd**
- **Synack**

Esses programas oferecem uma maneira legal e estruturada para os profissionais de segurança testarem aplicações de grandes empresas. Embora muitos bugs sejam superficiais, alguns podem levar a explorações críticas que afetam dados sensíveis e sistemas de produção.

![[99 - Anexos/GDS Defence/attachments/d490cb82-3037-4ecb-8117-287dd789359b/image.png]]

---

### **Ataques Web do Red Team**

Existem várias categorias de ataques a aplicações web que um Red Team pode empregar. Abaixo, discutiremos algumas das técnicas mais avançadas.

---

### **Cross-Site Scripting (XSS)**

O **Cross-Site Scripting (XSS)** continua sendo uma das vulnerabilidades mais comuns em aplicações web. Ela permite que atacantes injetem scripts maliciosos em páginas web visualizadas por outros usuários. Há três tipos principais de XSS:

- **Reflected XSS**: O payload malicioso é refletido na resposta do servidor e é executado imediatamente.
- **Stored XSS**: O script malicioso é armazenado no servidor e é executado quando outros usuários acessam a página.
- **DOM-based XSS**: O script malicioso é injetado diretamente no Document Object Model (DOM) da página web sem interagir com o servidor.

Exemplo básico de XSS:

```html
<script>alert('XSS')</script>
```

Espaço para **captura de tela de um exemplo de ataque XSS**.

---

### **Blind XSS**

O **Blind XSS** ocorre quando a exploração de XSS é realizada em um local onde a vítima não vê imediatamente o resultado. Isso geralmente acontece em áreas administrativas, onde os administradores visualizam dados injetados por usuários.

Blind XSS pode ser mais difícil de detectar, já que o atacante não vê diretamente o efeito do ataque. Usar ferramentas como **XSSHunter** pode ajudar a capturar respostas do servidor onde o XSS foi acionado.

Espaço para **imagem ilustrativa de como o Blind XSS opera**.

---

### **DOM-based XSS**

No **DOM-based XSS**, o script malicioso é injetado diretamente no navegador do cliente, sem nunca interagir com o servidor. Isso pode ser difícil de detectar usando ferramentas tradicionais de análise de tráfego.

Exemplo básico de vulnerabilidade DOM XSS em JavaScript:

```jsx
var input = location.hash;
document.write(input);
```

Esse código pega qualquer dado no fragmento da URL (hash) e o insere diretamente no DOM, criando uma potencial vulnerabilidade de XSS.

![[99 - Anexos/GDS Defence/attachments/a2c1b632-fe0f-4644-a45f-a069669d6359/image.png]]

---

### **XSS Avançado em NodeJS**

Os ataques de XSS em ambientes **NodeJS** podem ser especialmente perigosos devido à maneira como o JavaScript é usado tanto no cliente quanto no servidor. Um exemplo avançado envolve injetar código que é interpretado diretamente no lado do servidor.

Exemplo de vulnerabilidade em um servidor NodeJS que usa `eval()`:

```jsx
app.get('/user', function(req, res) {
  var username = req.query.username;
  eval("var user = '" + username + "'");
  res.send(user);
})
```

Se o atacante enviar um input como `username="'; process.exit();"`, isso pode causar a execução de comandos no servidor.

![[99 - Anexos/GDS Defence/attachments/5861fac1-08fe-400a-abff-044f30cc90de/image.png]]

---

### **Injeções NoSQL**

![[99 - Anexos/GDS Defence/attachments/3c039679-2fc6-4e15-a8d4-c01f4aba0cda/image.png]]

Com o aumento do uso de bancos de dados **NoSQL**, como MongoDB, Redis e Couchbase, surgiram novas vulnerabilidades de injeção de comandos. Uma **NoSQL Injection** ocorre quando a entrada do usuário é manipulada para modificar consultas de banco de dados, de forma semelhante às clássicas injeções SQL.

Exemplo de vulnerabilidade de NoSQL Injection:

![[99 - Anexos/GDS Defence/attachments/b8a03584-fbf2-4c1c-af65-7a1404311d9e/image.png]]

```jsx
db.users.find({ username: req.body.username });
```

Se `req.body.username` for um objeto como `{ "$gt": "" }`, o atacante pode manipular a consulta para obter todos os usuários.

![[99 - Anexos/GDS Defence/attachments/0e1574c0-db6b-4f4b-878b-76b300804a01/image.png]]

---

### **Ataques de Desserialização**

Muitas linguagens modernas de programação utilizam objetos serializados para armazenar e transferir dados. Vulnerabilidades de **desserialização** ocorrem quando um sistema desserializa dados sem validar adequadamente sua origem ou conteúdo.

Exemplo de ataque de desserialização em PHP:

```php
$object = unserialize($_POST['data']);
```

Se o atacante controlar o valor de `$_POST['data']`, ele poderá injetar um objeto malicioso, resultando em execução de código arbitrário.

![[99 - Anexos/GDS Defence/attachments/fbed699d-4110-45c2-9661-bb319bc1fd9a/image.png]]

---

### **Injeções de Template (Template Injection)**

As injeções de templates ocorrem quando uma aplicação permite a entrada de dados não validados em um motor de templates. Motores de template como **Jinja2** (Python) ou **Twig** (PHP) podem ser vulneráveis se os dados do usuário forem passados diretamente para o motor sem sanitização.

Exemplo de vulnerabilidade em um motor Jinja2:

![[99 - Anexos/GDS Defence/attachments/bb5f667b-9364-4b73-a5c2-891ba6e6440d/image.png]]

```python
template = Template("Hello {{ name }}")
template.render(name=request.args.get('name'))
```

Se um atacante passar `{{ 7*7 }}`, ele poderá explorar a vulnerabilidade para executar código arbitrário no servidor.

![[99 - Anexos/GDS Defence/attachments/8ae21be5-af3f-4f3e-840c-c8898054ad9d/image.png]]

---

### **Server-Side Request Forgery (SSRF)**

O **Server-Side Request Forgery (SSRF)** permite que um atacante faça o servidor realizar requisições HTTP para destinos que o servidor pode acessar, mas o atacante não. Isso pode levar à exposição de serviços internos e sensíveis.

Exemplo de requisição SSRF em uma API mal configurada:

![[99 - Anexos/GDS Defence/attachments/1d195d29-8d1c-4e4d-ae1d-50b10c728888/image.png]]

```
GET /fetch?url=http://localhost/admin
```

Se a API permite que o atacante modifique o parâmetro `url`, ele pode usar isso para acessar endpoints internos da rede.

Espaço para **diagrama de ataque de SSRF**.

---

### **Entidades Externas XML (XXE)**

As vulnerabilidades de **XXE (XML External Entity)** ocorrem quando uma aplicação processa documentos XML de fontes não confiáveis. Um atacante pode injetar entidades XML maliciosas, que podem levar à exfiltração de dados ou até execução de código.

Exemplo básico de payload XXE:

```xml
<?xml version="1.0"?>
<!DOCTYPE foo [<!ELEMENT foo ANY >
<!ENTITY xxe SYSTEM "file:///etc/passwd" >]>
<foo>&xxe;</foo>
```

Isso pode resultar na exposição do arquivo `/etc/passwd` ao atacante.

### **XXE Avançado - Out of Band (OOB)**

O **XXE OOB** ocorre quando a exploração de XXE é usada para realizar ataques fora do canal normal de comunicação. Isso pode incluir exfiltração de dados através de canais laterais, como DNS ou HTTP.

![[99 - Anexos/GDS Defence/attachments/e27bc3f9-eec9-4bc5-bd47-84a9a11b3e2f/image.png]]

---

### **Conclusão**

A exploração de aplicações web continua a evoluir à medida que as aplicações se tornam mais complexas e novas tecnologias são introduzidas. Com o conhecimento de vulnerabilidades como XSS, injeções NoSQL, desserialização e SSRF, o Red Team pode identificar e explorar falhas críticas nos sistemas web. Lembre-se sempre de seguir as práticas de segurança, validar as entradas de usuários e manter-se atualizado sobre as novas ameaças que surgem no cenário de segurança da informação.

Espaço para **imagem final de resumo de ataques web**.
