# SQL filtering versus Linux filtering

### **Acesso ao SQL**

- Existem muitas interfaces para acessar o SQL e várias versões diferentes do SQL.
- Uma maneira de acessar o SQL é através da linha de comando do Linux.
- Por exemplo, para acessar o SQLite, você pode digitar o comando **`sqlite3`** na linha de comando.
- Após isso, os comandos digitados na linha de comando serão direcionados para o SQL em vez dos comandos do Linux.

### **Diferenças entre Filtragem em Linux e SQL**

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

### **Conclusões Principais**

- Para trabalhar com SQL, é possível acessá-lo por várias interfaces, incluindo a linha de comando do Linux.
- Tanto SQL quanto Linux permitem filtrar dados específicos, mas o SQL oferece as vantagens de estruturar os dados e permitir a junção de dados de várias tabelas.