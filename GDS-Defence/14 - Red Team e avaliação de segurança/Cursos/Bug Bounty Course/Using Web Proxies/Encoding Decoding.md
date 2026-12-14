---
tipo: curso
notion_id: 1c3b843c69aa81968a90e28240d5040f
fonte_url: https://app.notion.com/p/1c3b843c69aa81968a90e28240d5040f
titulo_original: Encoding/Decoding
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
- Bug Bounty Course
- Bug Bounty Hunter Courses Notes
- Using Web Proxies
- Web Proxies Notes
tags_originais:
- Web Proxy
ultima_edicao_origem: '2025-03-27T17:41:41.852Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/seguranca-web
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/Using Web Proxies/Web Proxies Notes/Encoding Decoding 1c3b843c69aa81968a90e28240d5040f.md
cobertura_conteudo: completa
responsavel: gds_area_14
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
areas_de_origem:
- 02 - Redes e telecomunicações
papel_estudo: aula
curso: Bug Bounty Course
modulo: Using Web Proxies
areas_relacionadas:
- area/redes-e-telecomunicacoes
---
# Encoding Decoding

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#Using Web Proxies|Bug Bounty Course]]  ·  [[02 - Redes e telecomunicações/Mapa - Redes e telecomunicações|Redes e telecomunicações]]

Tags: Web Proxy
Página: 8

### Codificação e Decodificação de Dados

À medida que modificamos e enviamos solicitações HTTP personalizadas, podemos precisar realizar vários tipos de codificação e decodificação para interagir corretamente com o servidor web. Ambas as ferramentas possuem codificadores integrados que podem nos ajudar a codificar e decodificar rapidamente vários tipos de texto.

### Codificação de URL

É essencial garantir que nossos dados de solicitação estejam codificados em URL e que os cabeçalhos da solicitação estejam configurados corretamente. Caso contrário, podemos obter um erro do servidor na resposta. É por isso que codificar e decodificar dados se torna essencial à medida que modificamos e repetimos solicitações web. Alguns dos caracteres-chave que precisamos codificar são:

- Espaços: Podem indicar o fim dos dados da solicitação se não estiverem codificados.
- &: Caso contrário, é interpretado como um delimitador de parâmetro.
- #: Caso contrário, é interpretado como um identificador de fragmento.

Para codificar texto em URL no Burp Repeater, podemos selecionar esse texto e clicar com o botão direito sobre ele, em seguida selecionar `(Convert Selection>URL>URL encode key characters)`, ou selecionando o texto e clicando `[CTRL+U]`. O Burp também suporta a codificação de URL conforme digitamos, se clicarmos com o botão direito e ativarmos essa opção, que codificará todo o nosso texto conforme o digitamos. Por outro lado, o ZAP deve codificar automaticamente todos os nossos dados de solicitação em segundo plano antes de enviar a solicitação, embora possamos não ver isso explicitamente.

Existem outros tipos de codificação de URL, como codificação de URL completa ou codificação de URL Unicode, que também podem ser úteis para solicitações com muitos caracteres especiais.

### Decodificação

Embora a codificação de URL seja essencial para solicitações HTTP, não é o único tipo de codificação que encontraremos. É muito comum que aplicativos web codifiquem seus dados, então devemos ser capazes de decodificar rapidamente esses dados para examinar o texto original. Por outro lado, servidores back-end podem esperar que os dados sejam codificados em um formato específico ou com um codificador específico, então precisamos ser capazes de codificar rapidamente nossos dados antes de enviá-los.

A seguir estão alguns dos outros tipos de codificadores suportados por ambas as ferramentas:

- HTML
- Unicode
- Base64
- ASCII hex

Para acessar o codificador completo no Burp, podemos ir à aba `Decoder`. No ZAP, podemos usar o `Encoder/Decoder/Hash` pressionando `[CTRL+E]`. Com esses codificadores, podemos inserir qualquer texto e codificá-lo ou decodificá-lo rapidamente. Por exemplo, talvez tenhamos encontrado o seguinte cookie codificado em base64 e precisemos decodificá-lo: `eyJ1c2VybmFtZSI6Imd1ZXN0IiwgImlzX2FkbWluIjpmYWxzZX0=`

Podemos inserir a string acima no Burp Decoder e selecionar `Decode as > Base64`, e obteremos o valor decodificado:

![[99 - Anexos/GDS Defence/attachments/f01a9914-334e-4b04-bef2-322046a5edaf/Untitled.png]]

Nas versões recentes do Burp, também podemos usar a ferramenta Burp Inspector para realizar codificação e decodificação (entre outras coisas), que pode ser encontrada em vários lugares como Burp Proxy ou Burp Repeater:

![[99 - Anexos/GDS Defence/attachments/6676bd27-fa59-4d68-9112-a6ddeb6850b2/Untitled.png]]

No ZAP, podemos usar a ferramenta `Encoder/Decoder/Hash`, que decodificará automaticamente strings usando vários decodificadores na aba `Decode`:

![[99 - Anexos/GDS Defence/attachments/e1a23144-2fca-4b04-9477-65fae6a0570c/Untitled.png]]

**Dica:** Podemos criar abas personalizadas no `Encoder/Decoder/Hash` do ZAP com o botão `Add New Tab`, e então podemos adicionar qualquer tipo de codificador/decodificador que quisermos que o texto seja exibido. Tente criar sua própria aba com alguns codificadores/decodificadores.

### Codificação

Como podemos ver, o texto contém o valor `{"username":"guest", "is_admin":false}`. Portanto, se estivermos realizando um teste de penetração em um aplicativo web e encontrarmos que o cookie contém esse valor, podemos querer testá-lo modificando-o para ver se isso altera nossos privilégios de usuário. Podemos copiar o valor acima, mudar `guest` para `admin` e `false` para `true`, e tentar codificá-lo novamente usando seu método de codificação original (base64):

![[99 - Anexos/GDS Defence/attachments/2b049593-6080-47e4-b2ae-8801b3f1373e/Untitled.png]]

![[99 - Anexos/GDS Defence/attachments/9816cf73-f825-4b3c-b886-20f75ad042ee/Untitled.png]]

**Dica:** A saída do Burp Decoder pode ser diretamente codificada/decodificada com um codificador diferente. Selecione o novo método de codificação no painel de saída na parte inferior, e ele será codificado/decodificado novamente. No ZAP, podemos copiar o texto de saída e colá-lo no campo de entrada acima.

Podemos então copiar a string codificada em base64 e usá-la em nossa solicitação no Burp Repeater ou no ZAP Request Editor. O mesmo conceito pode ser usado para codificar e decodificar vários tipos de texto codificado para realizar testes de penetração web eficazes sem utilizar outras ferramentas para fazer a codificação.
