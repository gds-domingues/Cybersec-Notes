# Overview of log file formats

### Análise de Logs para Analistas de Segurança

Você aprendeu como os logs registram eventos que ocorrem em uma rede ou sistema. Na segurança, os logs fornecem detalhes importantes sobre as atividades que ocorreram em toda a organização, como quem acessou um aplicativo em um momento específico. Como analista de segurança, você usará a análise de logs, que é o processo de examinar logs para identificar eventos de interesse. É importante saber ler e interpretar diferentes formatos de log para descobrir detalhes-chave sobre um evento e identificar atividades incomuns ou maliciosas. Nesta leitura, você revisará os seguintes formatos de log:

- **JSON**
- **Syslog**
- **XML**
- **CSV**
- **CEF**

### JSON (JavaScript Object Notation)

JSON (JavaScript Object Notation) é um formato de arquivo usado para armazenar e transmitir dados. JSON é conhecido por ser leve e fácil de ler e escrever, usado para transmissão de dados em tecnologias web e frequentemente em ambientes de nuvem. A sintaxe JSON é derivada da sintaxe JavaScript e inclui:

- **Pares chave-valor**
- **Vírgulas**
- **Aspas duplas**
- **Chaves**
- **Colchetes**

**Pares chave-valor:** Representam dois itens vinculados: uma chave e seu valor correspondente, como `"Alerta": "Malware"`.

**Vírgulas:** Separam os dados, como `"Alerta": "Malware", "Código de Alerta": 1090, "severidade": 10`.

**Aspas duplas:** Usadas para delimitar dados textuais, por exemplo: `"Alerta": "Malware"`. Números não precisam de aspas, por exemplo: `"Código de Alerta": 1090`.

**Chaves:** Envolvem um objeto, que é um tipo de dado que armazena uma lista de pares chave-valor.

**Colchetes:** Envolvem uma matriz (array), útil para armazenar uma coleção ordenada de dados, como `["Administradores", "Usuários", "Engenharia"]`.

### Syslog

Syslog é um padrão para registro e transmissão de dados, com três funcionalidades principais:

- **Protocolo:** Usado para transportar logs para um servidor central, usando porta 514 para logs em texto e 6514 para logs criptografados.
- **Serviço:** Atua como um serviço de encaminhamento de logs que consolida logs de várias fontes.
- **Formato de Log:** Nativo em sistemas Unix®, composto por três componentes: cabeçalho, dados estruturados e mensagem.

**Exemplo de Syslog:** `<236>1 2022-03-21T01:11:11.003Z virtual.machine.com evntslog - ID01 [user@32473 iut="1" eventSource="Application" eventID="9999"] Este é um log!`

**Cabeçalho:** Inclui detalhes como timestamp, hostname, nome da aplicação e ID da mensagem.

**Dados Estruturados:** Contém informações adicionais em pares chave-valor, como `[user@32473 iut="1" eventSource="Application" eventID="9999"]`.

**Mensagem:** Detalha o evento. Aqui, a mensagem é "Este é um log!".

**Prioridade (PRI):** Campo que indica a urgência, como `<236>` neste exemplo.

### XML (eXtensible Markup Language)

XML é uma linguagem e formato usado para armazenamento e transmissão de dados, comum em sistemas Windows. A sintaxe XML usa:

- **Tags:** Envolvem dados com `<tag>` no início e `</tag>` no final.
- **Elementos:** Incluem dados dentro de uma tag e as próprias tags. Cada entrada XML deve ter pelo menos um elemento raiz, contendo outros elementos.
- **Atributos:** Fornecem informações adicionais sobre os elementos, por exemplo, `<Data Name='UserSid'>S-2-3-11-160321</Data>`.

### CSV (Comma Separated Value)

CSV (Valores Separados por Vírgula) usa vírgulas para separar valores de dados. Em logs CSV, a posição dos dados corresponde ao nome do campo, mas os nomes podem não estar incluídos no log. É essencial entender quais campos estão sendo incluídos no log de cada dispositivo.

**Exemplo:** `2009-11-24T21:27:09.534255,ALERTA,192.168.2.7,1041,x.x.250.50,80,TCP,PERMITIDO,1:2001999:9,"ET MALWARE BTGrab.com Spyware Downloading Ads",1`

### CEF (Common Event Format)

CEF (Formato de Evento Comum) usa pares chave-valor para estruturar dados e identificar campos e valores correspondentes. A sintaxe CEF contém os seguintes campos:

- **CEF|Device Vendor|Device Product|Device Version|Signature ID|Name|Severity|Extension**

Campos são separados por "|". A parte de **Extensão** deve ser escrita em formato chave-valor. Syslog é comumente usado para transportar logs CEF, adicionando um timestamp e hostname.

**Exemplo de CEF:** `Sep 29 08:26:10 host CEF:1|Segurança|gerenciador de ameaças|1.0|100|worm parado com sucesso|10|src=10.0.0.2 dst=2.1.2.2 spt=1232`

**Detalhamento dos Campos:**

- **Timestamp do Syslog:** Sep 29 08:26:10
- **Hostname do Syslog:** host
- **Versão:** CEF:1
- **Fornecedor do Dispositivo:** Segurança
- **Produto do Dispositivo:** gerenciador de ameaças
- **Versão do Dispositivo:** 1.0
- **ID de Assinatura:** 100
- **Nome:** worm parado com sucesso
- **Gravidade:** 10
- **Extensão:** src=10.0.0.2, dst=2.1.2.2, spt=1232

### Principais Conclusões

Não existe um formato padrão para logs, e diversos formatos de log estão disponíveis. Como analista de segurança, saber interpretar diferentes formatos de log ajudará a determinar informações-chave que podem ser usadas para apoiar suas investigações.