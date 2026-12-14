---
tipo: curso
notion_id: 1c3b843c69aa81feb205c56139b56050
fonte_url: https://app.notion.com/p/1c3b843c69aa81feb205c56139b56050
titulo_original: Prevent injection attacks
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
- Google Cybersecurity Certificate
- Assets, Threats, and Vulnerabilities V
- Module IV
tags_originais: []
ultima_edicao_origem: '2025-03-27T17:39:00.837Z'
tags:
- area/engenharia-de-deteccao-e-threat-hunting
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/avaliacao-de-exposicao
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Google Cybersecurity Certificate/Assets, Threats, and Vulnerabilities V/Module IV/Prevent injection attacks 1c3b843c69aa81feb205c56139b56050.md
cobertura_conteudo: completa
responsavel: gds_area_16
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
areas_de_origem:
- 08 - Segurança de aplicações e produtos
papel_estudo: aula
curso: Google Cybersecurity Certificate
modulo: 05 - Ativos e ameaças · Módulo IV
areas_relacionadas:
- area/seguranca-de-aplicacoes-e-produtos
---
# Prevent injection attacks

[[16 - Engenharia de detecção e threat hunting/Cursos/Google Cybersecurity/00 - Curso - Google Cybersecurity Certificate#05 - Ativos e ameaças · Módulo IV|Google Cybersecurity Certificate]]  ·  [[08 - Segurança de aplicações e produtos/Mapa - Segurança de aplicações e produtos|Segurança de aplicações e produtos]]

**Structured Query Language (SQL) e Defesa Contra Injeções Maliciosas**

**Introdução**

Anteriormente, você aprendeu que a Linguagem de Consulta Estruturada (SQL) é uma linguagem de programação usada para criar, interagir e solicitar informações de um banco de dados. O SQL é uma das linguagens de programação mais comuns usadas para interagir com bancos de dados porque é amplamente suportado por uma variedade de produtos de banco de dados.

---

**Injeção Maliciosa de SQL**

Como você pode se lembrar, a injeção maliciosa de SQL é um tipo de ataque que executa consultas inesperadas em um banco de dados. Atacantes realizam injeções SQL para modificar, excluir ou roubar informações de bancos de dados. A injeção SQL é um vetor de ataque comum usado para obter acesso não autorizado a aplicativos da web. Devido à popularidade da linguagem entre os desenvolvedores, injeções SQL são regularmente listadas no Top 10 da OWASP® porque os desenvolvedores tendem a focar em fazer seus aplicativos funcionarem corretamente, em vez de proteger seus produtos contra injeções.

Nesta leitura, você aprenderá sobre consultas SQL e como são usadas para solicitar informações de um banco de dados. Também conhecerá as três classes de ataques de injeção SQL usadas para manipular consultas vulneráveis. Além disso, aprenderá maneiras de identificar quando os sites estão vulneráveis e como abordar essas lacunas.

---

**Consultas SQL**

Toda informação acessada online é armazenada em um banco de dados. Um banco de dados é uma coleção organizada de informações ou dados em um só lugar. Pode incluir dados como o diretório de funcionários de uma organização ou métodos de pagamento de clientes. Em SQL, informações de banco de dados são organizadas em tabelas. O SQL é comumente usado para recuperar, inserir, atualizar ou excluir informações em tabelas usando consultas.

Uma consulta SQL é uma solicitação de dados de um banco de dados. Por exemplo, uma consulta SQL pode solicitar dados do diretório de funcionários de uma organização, como IDs de funcionários, nomes e cargos. Uma aplicação de recursos humanos pode aceitar uma entrada que consulta uma tabela SQL para filtrar os dados e localizar uma pessoa específica. Injeções SQL podem ocorrer em qualquer lugar dentro de um aplicativo vulnerável que pode aceitar uma consulta SQL.

As consultas geralmente são iniciadas em locais onde os usuários podem inserir informações em um aplicativo ou site por meio de um campo de entrada. Campos de entrada incluem recursos que aceitam entrada de texto, como formulários de login, barras de pesquisa ou caixas de envio de comentários. Uma injeção SQL ocorre quando um atacante explora campos de entrada que não são programados para filtrar texto indesejado. Injeções SQL podem ser usadas para manipular bancos de dados, roubar dados sensíveis ou até assumir o controle de aplicativos vulneráveis.

---

**Categorias de Injeção SQL**

Existem três categorias principais de injeção SQL:

1. **In-band (dentro de banda):** A mais comum, onde o ataque e os resultados usam o mesmo canal de comunicação.
2. **Out-of-band (fora de banda):** Usa um canal de comunicação diferente para lançar o ataque e obter os resultados.
3. **Inferencial:** Ocorre quando um atacante não pode ver diretamente os resultados do ataque, mas pode interpretá-los com base no comportamento do sistema.

Nas seções seguintes, você aprenderá como cada tipo descreve o início e o retorno dos resultados do ataque.

---

**Injeção SQL In-band**

A injeção in-band, ou clássica, é a mais comum. Usa o mesmo canal de comunicação para lançar o ataque e obter os resultados.

Por exemplo, isso pode ocorrer na caixa de pesquisa de um site de varejo que permite aos clientes encontrar produtos para comprar. Se a caixa de pesquisa for vulnerável à injeção, um atacante poderá inserir uma consulta maliciosa que será executada no banco de dados, fazendo-o retornar informações sensíveis como senhas de usuários. Os dados retornados são exibidos na caixa de pesquisa onde o ataque foi iniciado.

---

**Injeção SQL Fora de Banda**

A injeção fora de banda usa um canal de comunicação diferente para lançar o ataque e obter os resultados.

Por exemplo, um atacante pode usar uma consulta maliciosa para criar uma conexão entre um site vulnerável e um banco de dados que controlam. Este canal separado permitiria a eles contornar quaisquer controles de segurança no servidor do site, permitindo roubar dados sensíveis.

Observação: Ataques de injeção fora de banda são muito incomuns, pois só funcionarão quando certos recursos estiverem ativados no servidor de destino.

---

**Injeção SQL Inferencial**

A injeção SQL inferencial ocorre quando um atacante não pode ver diretamente os resultados do ataque. Em vez disso, eles interpretam os resultados analisando o comportamento do sistema.

Por exemplo, um atacante pode realizar um ataque de injeção SQL no formulário de login de um site, fazendo com que o sistema responda com uma mensagem de erro. Embora dados sensíveis não sejam retornados, o atacante pode deduzir a estrutura do banco de dados com base no erro. Eles podem então usar essas informações para criar ataques que darão a eles acesso a dados sensíveis ou para assumir o controle do sistema.

---

**Prevenção de Injeção**

As consultas SQL muitas vezes são programadas com a suposição de que os usuários só inserirão informações relevantes. Por exemplo, um formulário de login que espera que os usuários insiram seu endereço de e-mail assume que a entrada será formatada de uma maneira específica, como jdoe@dominio.com. Infelizmente, nem sempre é o caso.

Uma chave para prevenir ataques de injeção SQL é escapar das entradas do usuário, impedindo que alguém insira qualquer código que um programa não esteja esperando.

Existem várias maneiras de escapar das entradas do usuário:

1. **Declarações preparadas:** Uma técnica de codificação que executa declarações SQL antes de passá-las para um banco de dados.
2. **Sanitização de entrada:** Programação que remove a entrada do usuário que pode ser interpretada como código.
3. **Validação de entrada:** Programação que garante que a entrada do usuário atenda às expectativas de um sistema.

O uso de uma combinação dessas técnicas pode ajudar a prevenir ataques de injeção SQL. No campo de segurança, você pode precisar trabalhar em estreita colaboração com desenvolvedores de aplicativos para abordar vulnerabilidades que podem levar a injeções SQL. As técnicas de detecção de injeção SQL da
OWASP
são um recurso útil se você estiver interessado em investigar vulnerabilidades de injeção SQL por conta própria.

---

**Conclusões Importantes**

Muitos aplicativos da web recuperam dados de bancos de dados usando SQL, e ataques de injeção são bastante comuns devido à popularidade da linguagem. Como acontece com outros tipos de ataques de injeção, as injeções SQL são resultado de entrada de usuário inesperada. É importante colaborar com desenvolvedores de aplicativos para ajudar a prevenir esses tipos de ataques, compartilhando seu entendimento das técnicas de injeção SQL e as defesas que devem ser implementadas.

---

**Recursos para Mais Informações:**

1. Técnicas de Detecção de Injeção SQL da OWASP

Essas informações fornecem uma compreensão abrangente das consultas SQL, injeções SQL e estratégias de prevenção. Explore os recursos adicionais fornecidos para aprofundar seu entendimento sobre esses tópicos.
