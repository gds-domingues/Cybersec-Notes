# Intro to Databases

Página: 2
Assunto: Data Bases

Antes de aprendermos sobre injeções de SQL, precisamos aprender mais sobre bancos de dados e Structured Query Language (SQL), que os bancos de dados usarão para realizar as consultas necessárias. Aplicações web utilizam bancos de dados no back-end para armazenar diversos conteúdos e informações relacionadas à aplicação web. Isso pode incluir ativos principais da aplicação web, como imagens e arquivos, conteúdos como postagens e atualizações, ou dados de usuários, como nomes de usuário e senhas.

Existem muitos tipos diferentes de bancos de dados, cada um adequado para um tipo particular de uso. Tradicionalmente, uma aplicação utilizava bancos de dados baseados em arquivos, que eram muito lentos com o aumento de tamanho. Isso levou à adoção dos Sistemas de Gerenciamento de Banco de Dados (DBMS).

### Sistemas de Gerenciamento de Banco de Dados

Um Sistema de Gerenciamento de Banco de Dados (DBMS) ajuda a criar, definir, hospedar e gerenciar bancos de dados. Vários tipos de DBMS foram desenvolvidos ao longo do tempo, como baseados em arquivos, Relacional (RDBMS), NoSQL, baseados em Grafos e Armazenamento Chave/Valor.

Existem várias maneiras de interagir com um DBMS, como ferramentas de linha de comando, interfaces gráficas ou até mesmo APIs (Application Programming Interfaces). DBMS são usados em vários setores, como bancário, financeiro e educacional, para registrar grandes quantidades de dados. Algumas das características essenciais de um DBMS incluem:

| Característica | Descrição |
| --- | --- |
| **Concorrência** | Uma aplicação do mundo real pode ter vários usuários interagindo com ela simultaneamente. Um DBMS garante que essas interações concorrentes tenham sucesso sem corromper ou perder dados. |
| **Consistência** | Com tantas interações concorrentes, o DBMS precisa garantir que os dados permaneçam consistentes e válidos em todo o banco de dados. |
| **Segurança** | O DBMS fornece controles de segurança detalhados por meio de autenticação de usuário e permissões. Isso evita visualização ou edição não autorizada de dados sensíveis. |
| **Confiabilidade** | É fácil fazer backup dos bancos de dados e revertê-los para um estado anterior em caso de perda de dados ou violação. |
| **Linguagem de Consulta Estruturada (SQL)** | O SQL simplifica a interação do usuário com o banco de dados, com uma sintaxe intuitiva que suporta várias operações. |

### Arquitetura

O diagrama abaixo detalha uma arquitetura de duas camadas.

![Screenshot_2024-07-08_23-22-47.png](../../../../../../../../attachments/e55a149a-272f-44ba-9bd5-063caba1ddd6/Screenshot_2024-07-08_23-22-47.png)

O Tier I geralmente consiste em aplicativos do lado do cliente, como sites ou programas GUI. Esses aplicativos consistem em interações de alto nível, como login de usuário ou comentários. Os dados dessas interações são passados para o Tier II por meio de chamadas de API ou outras requisições.

O segundo tier é o middleware, que interpreta esses eventos e os coloca em uma forma necessária pelo DBMS. Finalmente, a camada de aplicação utiliza bibliotecas e drivers específicos, com base no tipo de DBMS, para interagir com eles. O DBMS recebe consultas do segundo tier e executa as operações solicitadas. Essas operações podem incluir inserção, recuperação, exclusão ou atualização de dados. Após o processamento, o DBMS retorna quaisquer dados solicitados ou códigos de erro em caso de consultas inválidas.

É possível hospedar o servidor de aplicação, bem como o DBMS, no mesmo host. No entanto, bancos de dados com grandes quantidades de dados que suportam muitos usuários são normalmente hospedados separadamente para melhorar o desempenho e a escalabilidade.