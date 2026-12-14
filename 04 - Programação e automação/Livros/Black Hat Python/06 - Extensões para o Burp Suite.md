---
tipo: referência
notion_id: 1c3b843c69aa810fa99bd0da9d72179f
fonte_url: https://app.notion.com/p/1c3b843c69aa810fa99bd0da9d72179f
titulo_original: Capítulo 6 - Extensões para o Burp Suite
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
- estudo/capitulo
- tema/linguagens-e-algoritmos
- tecnologia/python
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Biblioteca/Biblioteca/Black Hat Python/Capítulos/Capítulo 6 - Extensões para o Burp Suite 1c3b843c69aa810fa99bd0da9d72179f.md
cobertura_conteudo: completa
responsavel: gds_area_04
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
areas_de_origem:
- 14 - Red Team e avaliação de segurança
papel_estudo: capitulo
obra: Black Hat Python
capitulo: 6
areas_relacionadas:
- area/red-team-e-avaliacao-de-seguranca
ordem_leitura: 12
---
# 06 - Extensões para o Burp Suite

[[04 - Programação e automação/Livros/Black Hat Python/00 - Índice - Black Hat Python|Black Hat Python]]  ·  [[04 - Programação e automação/Livros/Black Hat Python/05 - Scrapping Websites com Python|← Anterior]]  ·  [[04 - Programação e automação/Livros/Black Hat Python/07 - Criando um Trojan Controlado pelo GitHub|Próximo →]]

Capítulo: 6
Tópico: Scripts

# **Capítulo 6. Extensões para o Burp Suite**

O Burp Suite é uma das ferramentas mais utilizadas em testes de penetração de aplicações web. Ele fornece uma interface gráfica que facilita a análise e a modificação de tráfego HTTP, permitindo que pentesters realizem desde análises de vulnerabilidades até automações complexas de ataques a sites. Neste capítulo, vamos aprender como criar extensões para o Burp Suite usando Python, o que nos permitirá estender as funcionalidades padrão da ferramenta e personalizar nossos próprios fluxos de trabalho.

Ao final deste capítulo, você será capaz de:

- Configurar o Burp Suite para suportar scripts Python.
- Criar uma extensão Python para o Burp Suite.
- Manipular solicitações e respostas HTTP diretamente no Burp Suite.
- Automatizar tarefas comuns de testes de penetração.

## **Configurando o Jython para o Burp Suite**

O Burp Suite permite que você escreva extensões em Java ou Python (usando o Jython). Para que possamos escrever scripts em Python, precisamos configurar o Jython no Burp Suite. Siga os passos abaixo para configurar o Jython:

1. Baixe o Jython em [https://www.jython.org/](https://www.jython.org/).
2. Abra o Burp Suite e vá até `Extender` > `Options`.
3. Em `Python Environment`, selecione o caminho para o arquivo `jython-standalone.jar` que você baixou.

Agora, o Burp Suite está pronto para executar scripts Python.

## **Estrutura Básica de uma Extensão Burp**

A estrutura de uma extensão para o Burp Suite escrita em Python é baseada em classes que implementam as interfaces fornecidas pelo Burp. Um exemplo básico de uma extensão que apenas imprime "Hello, Burp!" quando carregada é mostrado abaixo:

```python
from burp import IBurpExtender

class BurpExtender(IBurpExtender):
    def registerExtenderCallbacks(self, callbacks):
        # Defina o nome da extensão no Burp Suite
        callbacks.setExtensionName("Hello Burp")
        print("Hello, Burp!")
```

Neste código:

- `IBurpExtender` é a interface principal que todas as extensões devem implementar.
- O método `registerExtenderCallbacks` é chamado quando a extensão é carregada, e nele você pode acessar as APIs do Burp através do objeto `callbacks`.
- `setExtensionName` define o nome da extensão que aparecerá na interface do Burp.

Salve este código como um arquivo `.py` e carregue-o no Burp Suite através da aba `Extender`.

## **Interceptando Requisições HTTP**

Agora, vamos criar uma extensão que intercepta e modifica solicitações HTTP antes que elas sejam enviadas ao servidor. Isso é útil para automatizar modificações em parâmetros ou cabeçalhos de requisições durante testes de segurança.

```python
from burp import IBurpExtender, IHttpListener

class BurpExtender(IBurpExtender, IHttpListener):
    def registerExtenderCallbacks(self, callbacks):
        self._callbacks = callbacks
        self._helpers = callbacks.getHelpers()
        callbacks.setExtensionName("HTTP Interceptor")
        callbacks.registerHttpListener(self)

    def processHttpMessage(self, toolFlag, messageIsRequest, messageInfo):
        if messageIsRequest:
            request = messageInfo.getRequest()
            requestInfo = self._helpers.analyzeRequest(request)
            headers = requestInfo.getHeaders()

            # Adiciona um cabeçalho personalizado
            headers.add("X-Injected-Header: TestHeader")
            body = request[requestInfo.getBodyOffset():]

            # Recria a solicitação com o cabeçalho modificado
            new_request = self._helpers.buildHttpMessage(headers, body)
            messageInfo.setRequest(new_request)
```

Neste script:

- Implementamos `IHttpListener` para interceptar e modificar requisições.
- `processHttpMessage` é chamado sempre que uma mensagem HTTP é processada.
- Usamos `self._helpers.analyzeRequest` para obter informações sobre a solicitação, como cabeçalhos e corpo.
- Modificamos os cabeçalhos da requisição para adicionar um cabeçalho personalizado e recriamos a mensagem usando `buildHttpMessage`.

## **Manipulando Respostas HTTP**

Além de interceptar requisições, podemos também interceptar respostas HTTP e modificar o conteúdo antes que ele seja exibido no navegador. O exemplo abaixo mostra como interceptar respostas e adicionar um aviso de segurança ao corpo HTML:

```python
from burp import IBurpExtender, IHttpListener

class BurpExtender(IBurpExtender, IHttpListener):
    def registerExtenderCallbacks(self, callbacks):
        self._callbacks = callbacks
        self._helpers = callbacks.getHelpers()
        callbacks.setExtensionName("Response Modifier")
        callbacks.registerHttpListener(self)

    def processHttpMessage(self, toolFlag, messageIsRequest, messageInfo):
        if not messageIsRequest:
            response = messageInfo.getResponse()
            responseInfo = self._helpers.analyzeResponse(response)
            headers = responseInfo.getHeaders()
            body = response[responseInfo.getBodyOffset():].tostring()

            # Modifica o corpo da resposta
            modified_body = body.replace(b"</body>", b"<p>Este site foi testado com Burp Suite.</p></body>")
            new_response = self._helpers.buildHttpMessage(headers, modified_body)
            messageInfo.setResponse(new_response)
```

Neste código:

- Interceptamos respostas HTTP e modificamos o corpo para adicionar uma mensagem antes da tag `</body>`.
- O método `self._helpers.analyzeResponse` nos ajuda a obter os cabeçalhos e o corpo da resposta.
- `buildHttpMessage` é usado novamente para reconstruir a mensagem modificada.

## **Automatizando Fuzzing de Parâmetros**

Uma aplicação comum de extensões do Burp é automatizar o *fuzzing* de parâmetros para descobrir vulnerabilidades como injeções SQL e falhas de segurança. Aqui está um exemplo de como criar um script simples de *fuzzing* para injetar uma carga em parâmetros de uma requisição:

```python
from burp import IBurpExtender, IHttpListener

class BurpExtender(IBurpExtender, IHttpListener):
    def registerExtenderCallbacks(self, callbacks):
        self._callbacks = callbacks
        self._helpers = callbacks.getHelpers()
        callbacks.setExtensionName("Fuzzer")
        callbacks.registerHttpListener(self)

    def processHttpMessage(self, toolFlag, messageIsRequest, messageInfo):
        if messageIsRequest:
            request = messageInfo.getRequest()
            requestInfo = self._helpers.analyzeRequest(request)
            headers = requestInfo.getHeaders()
            body = request[requestInfo.getBodyOffset():]

            # Se o corpo tiver um parâmetro, injete uma carga
            if b"parametro=" in body:
                modified_body = body.replace(b"parametro=", b"parametro=' OR '1'='1")
                new_request = self._helpers.buildHttpMessage(headers, modified_body)
                messageInfo.setRequest(new_request)
```

Este script:

- Procura por um parâmetro específico no corpo da requisição e insere uma carga de teste de injeção SQL.
- Pode ser útil para automatizar tentativas de identificar vulnerabilidades de injeção em parâmetros de formulários.

## **Desenvolvendo uma Extensão para Coletar Credenciais**

Para completar o capítulo, vejamos um exemplo de como criar uma extensão que intercepta requisições de login e coleta as credenciais enviadas:

```python
from burp import IBurpExtender, IHttpListener

class BurpExtender(IBurpExtender, IHttpListener):
    def registerExtenderCallbacks(self, callbacks):
        self._callbacks = callbacks
        self._helpers = callbacks.getHelpers()
        callbacks.setExtensionName("Credential Harvester")
        callbacks.registerHttpListener(self)

    def processHttpMessage(self, toolFlag, messageIsRequest, messageInfo):
        if messageIsRequest:
            request = messageInfo.getRequest()
            requestInfo = self._helpers.analyzeRequest(request)
            body = request[requestInfo.getBodyOffset():].tostring()

            # Procura por campos de login comuns
            if b"username" in body or b"password" in body:
                print(f"[!] Credenciais interceptadas: {body}")
```

Neste código:

- O script intercepta todas as requisições que contêm os termos "username" ou "password" no corpo e imprime os dados interceptados.
- Pode ser usado para identificar rapidamente tentativas de login e verificar como as credenciais são enviadas em uma aplicação.

**Conclusão**

Neste capítulo, aprendemos a criar extensões para o Burp Suite usando Python e Jython. Desenvolvemos scripts para interceptar e modificar requisições e respostas HTTP, automatizar *fuzzing* de parâmetros e criar ferramentas personalizadas para coleta de informações. As extensões do Burp Suite são uma forma poderosa de personalizar e otimizar fluxos de trabalho de testes de penetração, permitindo que você crie soluções específicas para as suas necessidades.

Nos próximos capítulos, vamos continuar a explorar técnicas avançadas de criação de ferramentas de ataque, aproveitando o poder do Python em diferentes cenários de testes de segurança.
