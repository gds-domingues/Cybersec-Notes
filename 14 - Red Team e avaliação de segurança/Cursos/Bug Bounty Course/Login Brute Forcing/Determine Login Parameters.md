---
tipo: curso
notion_id: 1c3b843c69aa8119815df1761c4a200f
fonte_url: https://app.notion.com/p/1c3b843c69aa8119815df1761c4a200f
titulo_original: Determine Login Parameters
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
- Bug Bounty Course
- Bug Bounty Hunter Courses Notes
- Login Brute Forcing
- Login Brute Notes
tags_originais:
- Web Forms Brute Forcing
ultima_edicao_origem: '2025-03-27T17:41:19.110Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/seguranca-web
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/Login Brute Forcing/Login Brute Notes/Determine Login Parameters 1c3b843c69aa8119815df1761c4a200f.md
cobertura_conteudo: completa
responsavel: gds_area_14
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
papel_estudo: aula
curso: Bug Bounty Course
modulo: Login Brute Forcing
---
# Determine Login Parameters

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#Login Brute Forcing|Bug Bounty Course]]

Tags: Web Forms Brute Forcing
Página: 6

### Encontrando Parâmetros POST para Ataques de Força Bruta

Para realizar um ataque de força bruta em um formulário de login, é essencial identificar os parâmetros POST utilizados pela aplicação. Aqui estão algumas formas práticas de encontrar esses parâmetros:

### Usando o Navegador

Uma das maneiras mais fáceis de capturar os parâmetros de um formulário é usar as ferramentas de desenvolvedor embutidas no navegador. Por exemplo, você pode usar o Firefox para isso:

1. **Abra o Firefox no PwnBox** e acesse as Ferramentas de Rede pressionando `[CTRL + SHIFT + E]`.
2. Tente fazer login com qualquer credencial (por exemplo, `test:test`) para disparar o formulário.
3. As Ferramentas de Rede mostrarão as requisições HTTP enviadas.
4. Clique com o botão direito em uma das requisições e selecione **Copy > Copy POST data** para obter os parâmetros POST.

![[99 - Anexos/GDS Defence/attachments/a79266ca-9ead-44cd-8c3d-f9107ace1d18/Untitled.png]]

**Parâmetros POST Exemplares:**

```bash
username=test&password=test
```

Outra opção é usar **Copy > Copy as cURL**, o que copiará o comando cURL inteiro para o Terminal, permitindo repetir a mesma requisição HTTP:

**Exemplo de comando cURL:**

```bash
curl 'http://178.128.40.63:31554/login.php' \
  -H 'User-Agent: Mozilla/5.0 (Windows NT 10.0; rv:68.0) Gecko/20100101 Firefox/68.0' \
  -H 'Accept: text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8' \
  -H 'Accept-Language: en-US,en;q=0.5' \
  --compressed \
  -H 'Content-Type: application/x-www-form-urlencoded' \
  -H 'Origin: http://178.128.40.63:31554' \
  -H 'DNT: 1' \
  -H 'Connection: keep-alive' \
  -H 'Referer: http://178.128.40.63:31554/login.php' \
  -H 'Cookie: PHPSESSID=8iafr4t6c3s2nhkaj63df43v05' \
  -H 'Upgrade-Insecure-Requests: 1' \
  -H 'Sec-GPC: 1' \
  --data-raw 'username=test&password=test'
```

Neste comando, `--data-raw 'username=test&password=test'` contém os parâmetros POST.

### Usando Burp Suite

Se a página web enviar muitas requisições HTTP, pode ser mais eficiente usar o Burp Suite para capturar e revisar essas requisições:

**Inicie o Burp Suite** a partir do Dock de Aplicações no PwnBox.

Pule todas as mensagens até que a aplicação inicie, e clique na aba **Proxy**.

![[99 - Anexos/GDS Defence/attachments/ed03dce2-f57c-470f-a7c6-bed4cbf84757/Untitled.png]]

No Firefox, ative o Proxy do Burp clicando no botão FoxyProxy e selecionando Burp, como mostrado na captura de tela abaixo.

![[99 - Anexos/GDS Defence/attachments/2ec57d4f-5471-483e-85ad-33b6e1533318/Untitled.png]]

Tente fazer login com qualquer nome de usuário/senha (por exemplo, `admin:admin`) e volte ao Burp Suite para encontrar a requisição de login capturada.

**Dica:** Se outra requisição for capturada antes da requisição de login, clique em **Forward** até alcançar a requisição de `/login.php`.

**Parâmetros POST Exemplares Capturados:**

![[99 - Anexos/GDS Defence/attachments/9eb1704c-48ca-4f65-b8e7-af6afa514c28/Untitled.png]]

```bash
username=admin&password=admin
```

### Configuração para Hydra

Para usar esses parâmetros em um ataque de força bruta com Hydra, substitua os valores de nome de usuário e senha pelos placeholders `^USER^` e `^PASS^`. A especificação final do caminho alvo deve ser:

```
"/login.php:username=^USER^&password=^PASS^:F=<form name='login'"
```

Dessa forma, Hydra tentará diferentes combinações de usuários e senhas no formulário de login e usará a string `<form name='login'>` para identificar se a tentativa de login foi bem-sucedida ou não.
