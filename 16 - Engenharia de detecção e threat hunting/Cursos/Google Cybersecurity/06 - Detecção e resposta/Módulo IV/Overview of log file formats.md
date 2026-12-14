---
tipo: curso
notion_id: 1c3b843c69aa81df809cf289132d419b
fonte_url: https://app.notion.com/p/1c3b843c69aa81df809cf289132d419b
titulo_original: Overview of log file formats
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
- Google Cybersecurity Certificate
- 'Sound the Alarm: Detection and Response VI'
- Module IV
tags_originais: []
ultima_edicao_origem: '2025-03-27T17:39:22.918Z'
tags:
- area/engenharia-de-deteccao-e-threat-hunting
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/analise-de-logs
estado_importacao: integral
cobertura_conteudo: completa
responsavel: gds_area_16
estado_pendencia: sem_pendencias_identificadas
pendencias: []
papel_estudo: aula
curso: Google Cybersecurity Certificate
modulo: 06 - Detecção e resposta · Módulo IV
---
# Overview of log file formats

[[16 - Engenharia de detecção e threat hunting/Cursos/Google Cybersecurity/00 - Curso - Google Cybersecurity Certificate#06 - Detecção e resposta · Módulo IV|Google Cybersecurity Certificate]]

### Análise de Logs para Analistas de Segurança

Você aprendeu como os logs registram eventos que ocorrem em uma rede ou sistema. Na segurança, os logs fornecem detalhes importantes sobre as atividades que ocorreram em toda a organização, como quem acessou um aplicativo em um momento específico. Como analista de segurança, você usará a análise de logs, que é o processo de examinar logs para identificar eventos de interesse. É importante saber ler e interpretar diferentes formatos de log para descobrir detalhes-chave sobre um evento e identificar atividades incomuns ou maliciosas. Nesta leitura, você revisará os seguintes formatos de log:

- <b>JSON</b>
- <b>Syslog</b>
- <b>XML</b>
- <b>CSV</b>
- <b>CEF</b>

### JSON (JavaScript Object Notation)

JSON (JavaScript Object Notation) é um formato de arquivo usado para armazenar e transmitir dados. JSON é conhecido por ser leve e fácil de ler e escrever, usado para transmissão de dados em tecnologias web e frequentemente em ambientes de nuvem. A sintaxe JSON é derivada da sintaxe JavaScript e inclui:

- <b>Pares chave-valor</b>
- <b>Vírgulas</b>
- <b>Aspas duplas</b>
- <b>Chaves</b>
- <b>Colchetes</b>

<b>Pares chave-valor:</b> Representam dois itens vinculados: uma chave e seu valor correspondente, como <code>"Alerta": "Malware"</code>.

<b>Vírgulas:</b> Separam os dados, como <code>"Alerta": "Malware", "Código de Alerta": 1090, "severidade": 10</code>.

<b>Aspas duplas:</b> Usadas para delimitar dados textuais, por exemplo: <code>"Alerta": "Malware"</code>. Números não precisam de aspas, por exemplo: <code>"Código de Alerta": 1090</code>.

<b>Chaves:</b> Envolvem um objeto, que é um tipo de dado que armazena uma lista de pares chave-valor.

<b>Colchetes:</b> Envolvem uma matriz (array), útil para armazenar uma coleção ordenada de dados, como <code>["Administradores", "Usuários", "Engenharia"]</code>.

### Syslog

Syslog é um padrão para registro e transmissão de dados, com três funcionalidades principais:

- <b>Protocolo:</b> Usado para transportar logs para um servidor central, usando porta 514 para logs em texto e 6514 para logs criptografados.
- <b>Serviço:</b> Atua como um serviço de encaminhamento de logs que consolida logs de várias fontes.
- <b>Formato de Log:</b> Nativo em sistemas Unix®, composto por três componentes: cabeçalho, dados estruturados e mensagem.

<b>Exemplo de Syslog:</b> <code><236>1 2022-03-21T01:11:11.003Z virtual.machine.com evntslog - ID01 [user@32473 iut="1" eventSource="Application" eventID="9999"] Este é um log!</code>

<b>Cabeçalho:</b> Inclui detalhes como timestamp, hostname, nome da aplicação e ID da mensagem.

<b>Dados Estruturados:</b> Contém informações adicionais em pares chave-valor, como <code>[user@32473 iut="1" eventSource="Application" eventID="9999"]</code>.

<b>Mensagem:</b> Detalha o evento. Aqui, a mensagem é "Este é um log!".

<b>Prioridade (PRI):</b> Campo que indica a urgência, como <code><236></code> neste exemplo.

### XML (eXtensible Markup Language)

XML é uma linguagem e formato usado para armazenamento e transmissão de dados, comum em sistemas Windows. A sintaxe XML usa:

- <b>Tags:</b> Envolvem dados com <code><tag></code> no início e <code></tag></code> no final.
- <b>Elementos:</b> Incluem dados dentro de uma tag e as próprias tags. Cada entrada XML deve ter pelo menos um elemento raiz, contendo outros elementos.
- <b>Atributos:</b> Fornecem informações adicionais sobre os elementos, por exemplo, <code><Data Name='UserSid'>S-2-3-11-160321</Data></code>.

### CSV (Comma Separated Value)

CSV (Valores Separados por Vírgula) usa vírgulas para separar valores de dados. Em logs CSV, a posição dos dados corresponde ao nome do campo, mas os nomes podem não estar incluídos no log. É essencial entender quais campos estão sendo incluídos no log de cada dispositivo.

<b>Exemplo:</b> <code>2009-11-24T21:27:09.534255,ALERTA,192.168.2.7,1041,x.x.250.50,80,TCP,PERMITIDO,1:2001999:9,"ET MALWARE BTGrab.com Spyware Downloading Ads",1</code>

### CEF (Common Event Format)

CEF (Formato de Evento Comum) usa pares chave-valor para estruturar dados e identificar campos e valores correspondentes. A sintaxe CEF contém os seguintes campos:

- <b>CEF\|Device Vendor\|Device Product\|Device Version\|Signature ID\|Name\|Severity\|Extension</b>

Campos são separados por "\|". A parte de <b>Extensão</b> deve ser escrita em formato chave-valor. Syslog é comumente usado para transportar logs CEF, adicionando um timestamp e hostname.

<b>Exemplo de CEF:</b> <code>Sep 29 08:26:10 host CEF:1|Segurança|gerenciador de ameaças|1.0|100|worm parado com sucesso|10|src=10.0.0.2 dst=2.1.2.2 spt=1232</code>

<b>Detalhamento dos Campos:</b>

- <b>Timestamp do Syslog:</b> Sep 29 08:26:10
- <b>Hostname do Syslog:</b> host
- <b>Versão:</b> CEF:1
- <b>Fornecedor do Dispositivo:</b> Segurança
- <b>Produto do Dispositivo:</b> gerenciador de ameaças
- <b>Versão do Dispositivo:</b> 1.0
- <b>ID de Assinatura:</b> 100
- <b>Nome:</b> worm parado com sucesso
- <b>Gravidade:</b> 10
- <b>Extensão:</b> src=10.0.0.2, dst=2.1.2.2, spt=1232

### Principais Conclusões

Não existe um formato padrão para logs, e diversos formatos de log estão disponíveis. Como analista de segurança, saber interpretar diferentes formatos de log ajudará a determinar informações-chave que podem ser usadas para apoiar suas investigações.

[Original no Notion](https://app.notion.com/p/1c3b843c69aa81df809cf289132d419b)
