---
tipo: curso
notion_id: 1c3b843c69aa8194beb0c27c32c27ad5
fonte_url: https://app.notion.com/p/1c3b843c69aa8194beb0c27c32c27ad5
titulo_original: ' Common Web Vulnerabilities'
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
- Bug Bounty Course
- Bug Bounty Hunter Courses Notes
- Introduction to Web Applications
- Intro Web Application Notes
tags_originais:
- Back End Vulnerabilities
ultima_edicao_origem: '2025-03-27T17:42:17.390Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/avaliacao-de-exposicao
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/Introduction to Web Applications/Intro Web Application Notes/Common Web Vulnerabilities 1c3b843c69aa8194beb0c27c32c27ad5.md
cobertura_conteudo: completa
responsavel: gds_area_14
estado_pendencia: sem_pendencias_identificadas
pendencias: []
areas_de_origem:
- 08 - Segurança de aplicações e produtos
papel_estudo: aula
curso: Bug Bounty Course
modulo: Introduction to Web Applications
areas_relacionadas:
- area/seguranca-de-aplicacoes-e-produtos
---
# Common Web Vulnerabilities

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#Introduction to Web Applications|Bug Bounty Course]]  ·  [[08 - Segurança de aplicações e produtos/Mapa - Segurança de aplicações e produtos|Segurança de aplicações e produtos]]

Tags: Back End Vulnerabilities
Página: 15

Se estivéssemos realizando um teste de penetração em uma aplicação web desenvolvida internamente ou não encontrássemos nenhum exploit público para uma aplicação web pública, poderíamos identificar manualmente várias vulnerabilidades. Também podemos descobrir vulnerabilidades causadas por configurações incorretas, mesmo em aplicações web publicamente disponíveis, já que esses tipos de vulnerabilidades não são causados pela versão pública da aplicação web, mas sim por uma configuração incorreta feita pelos desenvolvedores. Os exemplos abaixo são alguns dos tipos de vulnerabilidades mais comuns para aplicações web, parte das 10 principais vulnerabilidades da OWASP para aplicações web.

Autenticação/Acesso quebrado
A autenticação e o Controle de Acesso quebrados estão entre as vulnerabilidades mais comuns e perigosas para aplicações web.

Autenticação quebrada refere-se a vulnerabilidades que permitem que atacantes contornem funções de autenticação. Por exemplo, isso pode permitir que um invasor faça login sem ter um conjunto válido de credenciais ou permitir que um usuário normal se torne um administrador sem ter os privilégios para tal.

Controle de Acesso quebrado refere-se a vulnerabilidades que permitem que atacantes acessem páginas e recursos aos quais não deveriam ter acesso. Por exemplo, um usuário normal ganhando acesso ao painel de administração.

Por exemplo, o Sistema de Gerenciamento de Faculdade 1.2 tem uma vulnerabilidade simples de Bypass de Autenticação que nos permite fazer login sem ter uma conta, inserindo o seguinte no campo de e-mail: ' ou 0=0 #, e usando qualquer senha com ele.

Upload Malicioso de Arquivos
Outra forma comum de obter controle sobre aplicações web é através do upload de scripts maliciosos. Se a aplicação web tiver um recurso de upload de arquivos e não validar corretamente os arquivos enviados, podemos enviar um script malicioso (por exemplo, um script PHP), que nos permitirá executar comandos no servidor remoto.

Embora essa seja uma vulnerabilidade básica, muitos desenvolvedores não estão cientes dessas ameaças, então eles não verificam e validam corretamente os arquivos enviados. Além disso, alguns desenvolvedores fazem verificações e tentam validar os arquivos enviados, mas essas verificações muitas vezes podem ser contornadas, o que ainda nos permitiria enviar scripts maliciosos.

Por exemplo, o Plugin WordPress Responsive Thumbnail Slider 1.0 pode ser explorado para fazer upload de qualquer arquivo arbitrário, incluindo scripts maliciosos, fazendo upload de um arquivo com uma dupla extensão (por exemplo, shell.php.jpg). Há até um Módulo Metasploit que nos permite explorar essa vulnerabilidade facilmente.

Injeção de Comando
Muitas aplicações web executam comandos do sistema operacional local para realizar determinados processos. Por exemplo, uma aplicação web pode instalar um plugin de nossa escolha executando um comando do SO que baixa esse plugin, usando o nome do plugin fornecido. Se não forem filtrados e higienizados corretamente, os atacantes podem injetar outro comando a ser executado junto com o comando originalmente pretendido (ou seja, como o nome do plugin), o que lhes permite executar comandos diretamente no servidor de back-end e obter controle sobre ele. Esse tipo de vulnerabilidade é chamado de injeção de comando.

Essa vulnerabilidade é difundida, pois os desenvolvedores podem não filtrar corretamente a entrada do usuário ou usar testes fracos para fazê-lo, permitindo que os atacantes contornem quaisquer verificações ou filtragens implementadas e executem seus comandos.

Por exemplo, o Plugin WordPress Plainview Activity Monitor 20161228 tem uma vulnerabilidade que permite que os atacantes injetem seu comando no valor de ip, simplesmente adicionando | COMANDO... após o valor de ip.

Injeção de SQL (SQLi)
Outra vulnerabilidade muito comum em aplicações web é uma vulnerabilidade de Injeção de SQL. Similarmente a uma vulnerabilidade de Injeção de Comando, essa vulnerabilidade pode ocorrer quando a aplicação web executa uma consulta SQL, incluindo um valor retirado da entrada fornecida pelo usuário.

Por exemplo, na seção de banco de dados, vimos um exemplo de como uma aplicação web usaria a entrada do usuário para pesquisar dentro de uma determinada tabela, com a seguinte linha de código:

```php
$query = "select * from users where name like '%$searchInput%'";
```

Se a entrada do usuário não for filtrada e validada corretamente (como é o caso das Injeções de Comando), podemos executar outra consulta SQL junto com essa consulta, o que eventualmente pode nos permitir assumir o controle sobre o banco de dados e seu servidor de hospedagem.

Por exemplo, o mesmo Sistema de Gerenciamento de Faculdade 1.2 anterior sofre de uma vulnerabilidade de injeção de SQL, na qual podemos executar outra consulta SQL que sempre retorna true, o que significa que nos autenticamos com sucesso, o que nos permite fazer login na aplicação. Podemos usar a mesma vulnerabilidade para recuperar dados do banco de dados ou até mesmo assumir o controle sobre o servidor de hospedagem.

Veremos essas vulnerabilidades repetidamente em nossa jornada de aprendizado e avaliações do mundo real. É importante se familiarizar com cada uma delas, pois mesmo um entendimento básico de cada uma nos dará uma vantagem em qualquer área de segurança da informação. Módulos posteriores cobrirão cada uma dessas vulnerabilidades em detalhes.
