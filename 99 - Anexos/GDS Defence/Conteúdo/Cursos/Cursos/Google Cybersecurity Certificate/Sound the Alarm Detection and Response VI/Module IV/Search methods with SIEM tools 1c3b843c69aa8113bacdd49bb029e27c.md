# Search methods with SIEM tools

### Ferramentas e Técnicas de Pesquisa em SIEM

Até agora, você aprendeu como usar ferramentas de gerenciamento de informações e eventos de segurança (SIEM) para procurar eventos de segurança, como tentativas de login fracassadas. Lembre-se de que o SIEM é uma aplicação que coleta e analisa dados de logs para monitorar atividades críticas em uma organização. Nesta leitura, você examinará como ferramentas SIEM como Splunk e Chronicle usam diferentes métodos de pesquisa para encontrar, filtrar e transformar resultados de pesquisa.

Nem todas as organizações usam a mesma ferramenta SIEM para centralizar seus dados de segurança. Como analista de segurança, você precisará estar pronto para aprender a usar diferentes ferramentas SIEM. É importante entender os diferentes tipos de pesquisas que você pode realizar usando ferramentas SIEM para encontrar dados relevantes que apoiem suas investigações de segurança.

### Pesquisas no Splunk

Como você aprendeu, o Splunk possui sua própria linguagem de consulta chamada Linguagem de Processamento de Pesquisa (SPL). A SPL é usada para buscar e recuperar eventos de índices no aplicativo de Pesquisa e Relatórios do Splunk. Uma busca em SPL pode conter diversos comandos e argumentos. Por exemplo, você pode usar comandos para transformar seus resultados em formato de gráfico ou filtrar resultados para obter informações específicas.

**Exemplo de pesquisa básica em SPL:** `index=main fail`

- **index=main:** Início do comando de pesquisa que indica ao Splunk para recuperar eventos de um índice chamado "main".
- **fail:** Termo de pesquisa que instrui o Splunk a retornar qualquer evento que contenha o termo "fail".

**Pipes:** SPL usa o caractere pipe `|` para separar comandos individuais na pesquisa e encadear comandos. Por exemplo:

`index=main fail | chart count by host`

- **chart count by host:** Comando que instrui o Splunk a transformar os resultados criando um gráfico de acordo com a contagem de eventos por host.

**Wildcard:** Um caractere especial, geralmente representado por `*`, que pode ser substituído por outros caracteres para expandir os resultados da pesquisa. Por exemplo:

`index=main fail*`

Aqui, `fail*` procura todos os finais possíveis contendo "fail", como “failed” ou “failure”.

**Dica:** Use aspas duplas para especificar uma pesquisa exata. Por exemplo, `"login failure"` procura eventos que contenham exatamente essa frase.

### Pesquisas no Chronicle

No Chronicle, você pode procurar eventos usando o campo de Pesquisa. Também pode aplicar filtros com o Procedural Filtering para refinar os resultados. Existem dois tipos de pesquisa no Chronicle: **Pesquisa no Modelo de Dados Unificado (UDM)** e **Pesquisa em Log Bruto**.

### Pesquisa no Modelo de Dados Unificado (UDM)

A UDM é o tipo de pesquisa padrão no Chronicle, recuperando resultados de dados normalizados e estruturados no modelo UDM, o que torna a busca mais rápida. A pesquisa UDM contém campos como:

- **Entidades:** Informações sobre o dispositivo, usuário ou processo envolvido.
- **Metadados do evento:** Descrição básica de um evento, incluindo tipo, timestamps e mais.
- **Metadados de rede:** Informações sobre eventos e detalhes do protocolo de rede.
- **Resultados de segurança:** Exemplo de resultado de segurança: "vírus detectado e em quarentena".

**Exemplo de pesquisa UDM:** `metadata.event_type = "USER_LOGIN"`

Aqui, `metadata.event_type = "USER_LOGIN"` busca eventos relacionados a logins de usuários.

### Pesquisa em Log Bruto

Se a pesquisa em dados normalizados não encontrar o que você procura, a **Pesquisa em Log Bruto** busca nos logs brutos e não processados, mas demora mais tempo. Você pode especificar informações como nomes de usuários, arquivos, hashes, entre outros.

**Dica:** A Pesquisa em Log Bruto suporta expressões regulares, ajudando a refinar a busca para padrões específicos.

### Conclusões Principais

Ferramentas SIEM como Splunk e Chronicle possuem métodos próprios para pesquisar e recuperar dados de eventos. Como analista de segurança, entender como aproveitar essas ferramentas permitirá encontrar rapidamente as informações necessárias para detectar ameaças e responder a incidentes de segurança.