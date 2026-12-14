---
tipo: índice
notion_id: 1c3b843c69aa81d89e66e374b3e5e4e0
fonte_url: https://app.notion.com/p/1c3b843c69aa81d89e66e374b3e5e4e0
titulo_original: Cryptographic Failures (Material de Suporte I)
caminho_original:
- GDS Defence
- Cursos
- 30 Dias de CyberSec
- OWASP Top 10
tags_originais: []
ultima_edicao_origem: '2025-03-27T17:45:32.038Z'
tags:
- area/fundamentos-de-seguranca
- tipo/indice
- origem/gds-defence
- tema/criptografia
- estudo/aula
estado_importacao: integral
cobertura_conteudo: completa
responsavel: gds_area_01
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
areas_de_origem:
- 07 - Criptografia e confiança digital
papel_estudo: aula
curso: 30 Dias de CyberSec
modulo: OWASP Top 10
areas_relacionadas:
- area/criptografia-e-confianca-digital
---
# Cryptographic Failures (Material de Suporte I)

[[01 - Fundamentos de segurança/Cursos/30 Dias de CyberSec/00 - Curso - 30 Dias de CyberSec#OWASP Top 10|30 Dias de CyberSec]]  ·  [[07 - Criptografia e confiança digital/Mapa - Criptografia e confiança digital|Criptografia e confiança digital]]

### Armazenamento de Dados: Bancos de Dados

<b>Métodos de Armazenamento Comum:</b>

- <b>Bancos de Dados (SQL):</b> A maneira mais comum de armazenar uma grande quantidade de dados de forma acessível a partir de vários locais é em um banco de dados. Isso é ideal para aplicativos web, pois muitos usuários podem interagir com o site ao mesmo tempo.
- <b>Serviços de Banco de Dados:</b> Em ambientes de produção, é comum ver bancos de dados configurados em servidores dedicados rodando serviços como MySQL ou MariaDB.
- <b>Bancos de Dados Flat-File:</b> Para aplicações menores, os bancos de dados podem ser armazenados como arquivos em disco, conhecidos como "flat-file" databases. Esses arquivos podem ser acessados diretamente e são mais fáceis de configurar do que um servidor de banco de dados completo.

---

### Vulnerabilidade em Flat-File Databases

<b>Exemplo de Vulnerabilidade:</b>

Se um banco de dados flat-file estiver armazenado no diretório raiz do site (ou seja, um dos arquivos acessíveis ao usuário), ele pode ser baixado e consultado por qualquer pessoa, expondo dados sensíveis — uma clara falha de exposição de dados.

### Exemplo: Banco de Dados SQLite

- <b>Banco de Dados SQLite:</b> Um formato comum e simples de banco de dados flat-file. É suportado pela maioria das linguagens de programação e possui um cliente dedicado chamado <code>sqlite3</code> para consultar dados via linha de comando.

### Passos para Acessar o Banco de Dados:

1. <b>Verificar o Arquivo:</b>
   ```shell
   bash
   Copy code
   user@linux$ ls -l
   -rw-r--r-- 1 user user 8192 Feb  2 20:33 example.db

   ```

   ```shell
   user@linux$ file example.db
   example.db: SQLite 3.x database...
   ```

   

   O arquivo <code>example.db</code> foi identificado como um banco de dados SQLite.
   

2. <b>Acessar o Banco de Dados:</b>
   ```shell
   user@linux$ sqlite3 example.db
   SQLite version 3.39.2
   sqlite
   ```
3. <b>Listar as Tabelas no Banco:</b>
   ```shell
   sqlite> .tables
   customers
   ```
4. <b>Visualizar a Estrutura da Tabela:</b>
   

   Utilizar o comando <code>PRAGMA table_info(<table_name>)</code> para ver as colunas e tipos de dados da tabela.
   

   ```shell
   sqlite> PRAGMA table_info(customers);
   0|custID|INT|1||1
   1|custName|TEXT|1||0
   2|creditCard|TEXT|0||0
   3|password|TEXT|1||
   ```
5. <b>Consultar os Dados da Tabela:</b>
   ```shell
   sqlite> SELECT * FROM customers;
   0|Joy Paulson|4916 9012 2231 7905|5f4dcc3b5aa765d61d8327deb882cf99
   1|John Walters|4671 5376 3366 8125|fef08f333cc53594c8097eba1f35726a
   ```

Neste exemplo, conseguimos acessar informações sensíveis, como nomes de clientes, números de cartões de crédito e senhas (ou seus hashes).

## Responda as perguntas a seguir:

### Leia o material de suporte sobre SQLite Databases

- [ ] Marcar como lido

---

### Próximos Passos

No próximo passo, será abordado como quebrar o hash das senhas obtidas.

Perguntas Extra

[[08 - Segurança de aplicações e produtos/Cursos/OWASP/Perguntas sobre Falhas Criptográficas e Bancos de Dados|Perguntas sobre Falhas Criptográficas e Bancos de Dados]]

## Propriedades no Notion

- **Assunto** — ["Cryptographic Failures"]
- **Aula** — 4
- **Status** — Done
- **Tipo** — Teórico

[Original no Notion](https://app.notion.com/p/1c3b843c69aa81d89e66e374b3e5e4e0)
