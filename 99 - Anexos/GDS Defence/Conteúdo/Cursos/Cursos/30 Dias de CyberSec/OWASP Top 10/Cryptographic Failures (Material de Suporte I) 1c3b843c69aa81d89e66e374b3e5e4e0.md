# Cryptographic Failures (Material de Suporte I)

Assunto: Cryptographic Failures
Aula: 4
Status: Done
Tipo: Teórico

### Armazenamento de Dados: Bancos de Dados

**Métodos de Armazenamento Comum:**

- **Bancos de Dados (SQL):** A maneira mais comum de armazenar uma grande quantidade de dados de forma acessível a partir de vários locais é em um banco de dados. Isso é ideal para aplicativos web, pois muitos usuários podem interagir com o site ao mesmo tempo.
- **Serviços de Banco de Dados:** Em ambientes de produção, é comum ver bancos de dados configurados em servidores dedicados rodando serviços como MySQL ou MariaDB.
- **Bancos de Dados Flat-File:** Para aplicações menores, os bancos de dados podem ser armazenados como arquivos em disco, conhecidos como "flat-file" databases. Esses arquivos podem ser acessados diretamente e são mais fáceis de configurar do que um servidor de banco de dados completo.

---

### Vulnerabilidade em Flat-File Databases

**Exemplo de Vulnerabilidade:**

Se um banco de dados flat-file estiver armazenado no diretório raiz do site (ou seja, um dos arquivos acessíveis ao usuário), ele pode ser baixado e consultado por qualquer pessoa, expondo dados sensíveis — uma clara falha de exposição de dados.

### Exemplo: Banco de Dados SQLite

- **Banco de Dados SQLite:** Um formato comum e simples de banco de dados flat-file. É suportado pela maioria das linguagens de programação e possui um cliente dedicado chamado `sqlite3` para consultar dados via linha de comando.

### Passos para Acessar o Banco de Dados:

1. **Verificar o Arquivo:**
    
    ```bash
    bash
    Copy code
    user@linux$ ls -l
    -rw-r--r-- 1 user user 8192 Feb  2 20:33 example.db
    
    ```
    
    ```bash
    user@linux$ file example.db
    example.db: SQLite 3.x database...
    ```
    
    O arquivo `example.db` foi identificado como um banco de dados SQLite.
    
2. **Acessar o Banco de Dados:**
    
    ```bash
    user@linux$ sqlite3 example.db
    SQLite version 3.39.2
    sqlite
    ```
    
3. **Listar as Tabelas no Banco:**
    
    ```bash
    sqlite> .tables
    customers
    ```
    
4. **Visualizar a Estrutura da Tabela:**
    
    Utilizar o comando `PRAGMA table_info(<table_name>)` para ver as colunas e tipos de dados da tabela.
    
    ```bash
    sqlite> PRAGMA table_info(customers);
    0|custID|INT|1||1
    1|custName|TEXT|1||0
    2|creditCard|TEXT|0||0
    3|password|TEXT|1||
    ```
    
5. **Consultar os Dados da Tabela:**
    
    ```bash
    sqlite> SELECT * FROM customers;
    0|Joy Paulson|4916 9012 2231 7905|5f4dcc3b5aa765d61d8327deb882cf99
    1|John Walters|4671 5376 3366 8125|fef08f333cc53594c8097eba1f35726a
    ```
    

Neste exemplo, conseguimos acessar informações sensíveis, como nomes de clientes, números de cartões de crédito e senhas (ou seus hashes).

## Responda as perguntas a seguir:

### Leia o material de suporte sobre SQLite Databases

- [ ]  Marcar como lido

---

### Próximos Passos

No próximo passo, será abordado como quebrar o hash das senhas obtidas.

## Perguntas Extra

[Perguntas sobre Falhas Criptográficas e Bancos de Dados](Cryptographic%20Failures%20(Material%20de%20Suporte%20I)/Perguntas%20sobre%20Falhas%20Criptogr%C3%A1ficas%20e%20Bancos%20de%20%201c3b843c69aa81fe9091ff0cb065f45d.md)