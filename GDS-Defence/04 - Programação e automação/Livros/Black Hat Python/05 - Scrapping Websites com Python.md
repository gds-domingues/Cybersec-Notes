---
tipo: referência
notion_id: 1c3b843c69aa8101a473de10597a168f
fonte_url: https://app.notion.com/p/1c3b843c69aa8101a473de10597a168f
titulo_original: Capítulo 5 - Scrapping Websites com Python
caminho_original:
- GDS Defence
- Conteúdo
- 'Biblioteca '
- Biblioteca
- Black Hat Python
- Capítulos
tags_originais: []
ultima_edicao_origem: '2025-03-27T17:46:52.323Z'
tags:
- area/programacao-e-automacao
- tipo/referencia
- origem/gds-defence
- tecnologia/python
- estudo/capitulo
- tema/linguagens-e-algoritmos
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Biblioteca/Biblioteca/Black Hat Python/Capítulos/Capítulo 5 - Scrapping Websites com Python 1c3b843c69aa8101a473de10597a168f.md
cobertura_conteudo: completa
responsavel: gds_area_04
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
papel_estudo: capitulo
obra: Black Hat Python
capitulo: 5
ordem_leitura: 10
---
# 05 - Scrapping Websites com Python

[[04 - Programação e automação/Livros/Black Hat Python/00 - Índice - Black Hat Python|Black Hat Python]]  ·  [[04 - Programação e automação/Livros/Black Hat Python/04 - Usando Scapy para Enviar Pacotes|← Anterior]]  ·  [[04 - Programação e automação/Livros/Black Hat Python/06 - Extensões para o Burp Suite|Próximo →]]

Capítulo: 5
Tópico: Scrapping

# **Capítulo 5. Scrapping Websites com Python**

Raspagem de dados (ou *web scraping*) é uma técnica que envolve a extração de informações de websites. Para um pentester, essa habilidade pode ser crucial para reunir informações sobre alvos e analisar o conteúdo de sites de forma automatizada. Neste capítulo, vamos aprender a utilizar Python para automatizar a raspagem de websites, extraindo informações úteis e manipulando conteúdo HTML para coletar dados de interesse.

Ao final deste capítulo, você será capaz de:

- Usar bibliotecas Python para fazer requisições HTTP.
- Navegar em páginas HTML e extrair dados.
- Automatizar a navegação em sites.
- Utilizar ferramentas para raspagem mais avançada.

**Introdução ao Web Scraping com Requests e BeautifulSoup**

Para começar com a raspagem de websites, vamos utilizar duas bibliotecas populares do Python: `requests` e `BeautifulSoup`. A biblioteca `requests` facilita a realização de requisições HTTP, enquanto o `BeautifulSoup` é ideal para analisar e navegar no conteúdo HTML.

Para instalar essas bibliotecas, use o seguinte comando:

```bash
pip install requests beautifulsoup4
```

Vamos começar com um exemplo simples que faz uma requisição HTTP e exibe o conteúdo HTML da página:

```python
import requests

# Realiza uma requisição GET para o site de destino
response = requests.get("http://example.com")

# Exibe o conteúdo HTML da resposta
print(response.text)
```

Neste exemplo, usamos `requests.get()` para fazer uma solicitação HTTP GET ao site `http://example.com` e, em seguida, exibimos o conteúdo da resposta usando `response.text`.

**Analisando HTML com BeautifulSoup**

Agora que conseguimos fazer uma requisição e obter o conteúdo HTML, vamos usar o `BeautifulSoup` para analisar essa resposta e extrair informações específicas. O exemplo a seguir demonstra como encontrar todos os links em uma página:

```python
import requests
from bs4 import BeautifulSoup

# Faz uma requisição para o site
response = requests.get("http://example.com")
soup = BeautifulSoup(response.text, "html.parser")

# Encontra todos os links da página
for link in soup.find_all("a"):
    print(link.get("href"))
```

Neste script:

- Usamos `BeautifulSoup` para analisar o HTML retornado.
- `soup.find_all("a")` encontra todas as tags `<a>` (links) na página.
- `link.get("href")` extrai o valor do atributo `href` de cada link, que contém o URL de destino.

**Extraindo Informações de Formulários**

Muitos websites contêm formulários que podem ser preenchidos automaticamente como parte de um ataque de *brute force* ou simplesmente para automatizar o envio de dados. O exemplo a seguir mostra como encontrar todos os formulários em uma página:

```python
import requests
from bs4 import BeautifulSoup

# Faz uma requisição para o site
response = requests.get("http://example.com")
soup = BeautifulSoup(response.text, "html.parser")

# Encontra todos os formulários na página
for form in soup.find_all("form"):
    action = form.get("action")
    method = form.get("method")
    print(f"Form action: {action}, method: {method}")

    # Encontra todos os campos de entrada do formulário
    for input_tag in form.find_all("input"):
        input_type = input_tag.get("type")
        input_name = input_tag.get("name")
        print(f"Campo de entrada: {input_type}, nome: {input_name}")
```

Neste script:

- `soup.find_all("form")` encontra todos os formulários na página.
- Extraímos o valor dos atributos `action` e `method` para entender como o formulário será enviado.
- Iteramos sobre todas as tags `<input>` dentro de cada formulário para identificar os campos de entrada, como `type` e `name`.

**Automatizando Requisições a Formulários**

Com as informações dos formulários em mãos, podemos preencher e enviar automaticamente os dados. Isso pode ser útil para testar a robustez de formulários de login ou outros pontos de entrada de dados em uma aplicação web:

```python
import requests

# URL de destino do formulário
url = "http://example.com/login"

# Dados do formulário
data = {
    "username": "admin",
    "password": "senha123"
}

# Envia uma requisição POST com os dados do formulário
response = requests.post(url, data=data)

# Exibe a resposta
print(response.tex
```

Neste exemplo, enviamos uma solicitação POST para um formulário de login com os dados de nome de usuário e senha. Este script pode ser ajustado para realizar tentativas de login automatizadas.

**Raspando Dados de Tabelas HTML**

Muitos websites apresentam informações estruturadas em tabelas HTML. O *BeautifulSoup* facilita a extração de dados de tabelas, como no exemplo abaixo:

```python
import requests
from bs4 import BeautifulSoup

# Faz uma requisição para a página
response = requests.get("http://example.com/table")
soup = BeautifulSoup(response.text, "html.parser")

# Encontra todas as linhas de uma tabela
table = soup.find("table")
for row in table.find_all("tr"):
    columns = row.find_all("td")
    data = [column.get_text() for column in columns]
    print(data)
```

Neste código:

- `soup.find("table")` encontra a primeira tabela na página.
- `row.find_all("td")` obtém todas as células de cada linha.
- `get_text()` extrai o texto contido em cada célula da tabela.

**Usando a Biblioteca Selenium para Navegação Automatizada**

Quando um site depende fortemente de JavaScript para carregar conteúdo, o `requests` e o `BeautifulSoup` podem não ser suficientes. Nesses casos, o *Selenium* é uma ferramenta poderosa para automatizar a navegação em navegadores de forma programática.

Para instalar o *Selenium*, execute:

```bash
pip install selenium
```

E baixe o driver do Chrome para o Selenium em https://sites.google.com/chromium.org/driver/.

O exemplo a seguir demonstra como usar o *Selenium* para acessar uma página e capturar o título:

```python
from selenium import webdriver

# Configura o WebDriver do Chrome
driver = webdriver.Chrome(executable_path="/caminho/para/chromedriver")

# Abre uma página
driver.get("http://example.com")

# Exibe o título da página
print(driver.title)

# Fecha o navegador
driver.quit()
```

Com o *Selenium*, você pode interagir com elementos da página como se estivesse usando um navegador real, preenchendo campos, clicando em botões e navegando entre páginas.

**Construindo um Web Scraper Completo**

Aqui está um exemplo de um *web scraper* completo que utiliza *requests*, *BeautifulSoup*, e *Selenium* para extrair informações de um site:

```python
import requests
from bs4 import BeautifulSoup
from selenium import webdriver

def scrape_site(url):
    # Primeiro, usa requests para obter o HTML inicial
    response = requests.get(url)
    soup = BeautifulSoup(response.text, "html.parser")

    # Encontra links em um bloco específico
    links = [a.get("href") for a in soup.find_all("a", class_="link-class")]

    # Em seguida, usa Selenium para interagir com elementos dinâmicos
    driver = webdriver.Chrome(executable_path="/caminho/para/chromedriver")
    driver.get(url)

    # Captura o título da página carregada
    print(driver.title)

    # Itera sobre os links e coleta informações adicionais
    for link in links:
        driver.get(link)
        print(driver.page_source)

    driver.quit()

scrape_site("http://example.com")
```

Neste script:

- Primeiro, fazemos uma raspagem básica usando *requests* e *BeautifulSoup*.
- Em seguida, utilizamos *Selenium* para lidar com conteúdo dinâmico e interagir com os elementos carregados por JavaScript.

**Conclusão**

Neste capítulo, exploramos como automatizar a raspagem de dados de websites usando Python. Aprendemos a utilizar as bibliotecas `requests`, `BeautifulSoup` e `Selenium` para extrair dados de forma automatizada, além de automatizar a navegação em sites. Essas técnicas são essenciais para reunir informações durante a fase de reconhecimento de um teste de penetração e podem ser usadas para automatizar tarefas repetitivas em sites.

Nos próximos capítulos, vamos aplicar essas habilidades em cenários mais complexos, desenvolvendo ferramentas personalizadas que interagem com websites e APIs de forma mais avançada.
