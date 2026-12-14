---
tipo: curso
notion_id: 1c3b843c69aa8144b7f1cf100988ed2b
fonte_url: https://app.notion.com/p/1c3b843c69aa8144b7f1cf100988ed2b
titulo_original: SQL filtering versus Linux filtering
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
- Google Cybersecurity Certificate
- 'Tools of the Trade: Linux and SQL IV'
- Module IV
tags_originais: []
ultima_edicao_origem: '2025-03-27T17:39:00.830Z'
tags:
- area/engenharia-de-deteccao-e-threat-hunting
- tipo/curso
- origem/gds-defence
- tecnologia/linux
- estudo/aula
- tema/bancos-de-dados
estado_importacao: integral
cobertura_conteudo: completa
responsavel: gds_area_16
estado_pendencia: sem_pendencias_identificadas
pendencias: []
areas_de_origem:
- 03 - Sistemas e endpoints
papel_estudo: aula
curso: Google Cybersecurity Certificate
modulo: 04 - Linux e SQL · Módulo IV
areas_relacionadas:
- area/sistemas-e-endpoints
---
# SQL filtering versus Linux filtering

[[16 - Engenharia de detecção e threat hunting/Cursos/Google Cybersecurity/00 - Curso - Google Cybersecurity Certificate#04 - Linux e SQL · Módulo IV|Google Cybersecurity Certificate]]  ·  [[03 - Sistemas e endpoints/Mapa - Sistemas e endpoints|Sistemas e endpoints]]

### <b>Acesso ao SQL</b>

- Existem muitas interfaces para acessar o SQL e várias versões diferentes do SQL.
- Uma maneira de acessar o SQL é através da linha de comando do Linux.
- Por exemplo, para acessar o SQLite, você pode digitar o comando <b><code>sqlite3</code></b> na linha de comando.
- Após isso, os comandos digitados na linha de comando serão direcionados para o SQL em vez dos comandos do Linux.

### <b>Diferenças entre Filtragem em Linux e SQL</b>

### Estrutura

- SQL oferece muito mais estrutura do que o Linux, que é mais livre e não tão organizado.
- Ao acessar um registro de tentativas de login de funcionários, o SQL teria cada registro separado em colunas, enquanto o Linux imprimiria os dados como uma linha de texto sem essa organização.
- Em termos de estrutura, o SQL fornece resultados mais facilmente legíveis e que podem ser ajustados mais rapidamente do que ao usar o Linux.

### Junção de Tabelas

- Algumas decisões relacionadas à segurança requerem informações de diferentes tabelas. SQL permite que o analista una várias tabelas ao retornar dados, enquanto o Linux não tem essa funcionalidade.
- O Linux não permite a conexão de dados a outras informações em seu computador, sendo mais restritivo para um analista que está revisando registros de segurança.

### Melhores Usos

- Como analista de segurança, é importante entender quando usar cada ferramenta.
- Embora o SQL tenha uma estrutura mais organizada e permita a junção de tabelas, isso não significa que não haja situações que exijam a filtragem de dados no Linux.
- Dados usados em cibersegurança muitas vezes estão armazenados em um formato de banco de dados compatível com o SQL. No entanto, outros logs podem estar em um formato incompatível com o SQL, como um arquivo de texto, exigindo o uso da filtragem no Linux.

### <b>Conclusões Principais</b>

- Para trabalhar com SQL, é possível acessá-lo por várias interfaces, incluindo a linha de comando do Linux.
- Tanto SQL quanto Linux permitem filtrar dados específicos, mas o SQL oferece as vantagens de estruturar os dados e permitir a junção de dados de várias tabelas.

[Original no Notion](https://app.notion.com/p/1c3b843c69aa8144b7f1cf100988ed2b)
