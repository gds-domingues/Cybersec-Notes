---
tipo: curso
notion_id: 1c3b843c69aa81f297bbd9133bcbfadd
fonte_url: https://app.notion.com/p/1c3b843c69aa81f297bbd9133bcbfadd
titulo_original: Intro to IDOR
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
- Bug Bounty Course
- Bug Bounty Hunter Courses Notes
- Web Attacks
- Web Attacks Notes
tags_originais:
- Insecure Direct Object References (IDOR)
ultima_edicao_origem: '2025-03-27T17:41:10.476Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- tema/seguranca-web
- estudo/aula
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/Web Attacks/Web Attacks Notes/Intro to IDOR 1c3b843c69aa81f297bbd9133bcbfadd.md
cobertura_conteudo: completa
responsavel: gds_area_14
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
areas_de_origem:
- 08 - Segurança de aplicações e produtos
papel_estudo: aula
curso: Bug Bounty Course
modulo: Web Attacks
areas_relacionadas:
- area/seguranca-de-aplicacoes-e-produtos
---
# Intro to IDOR

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#Web Attacks|Bug Bounty Course]]  ·  [[08 - Segurança de aplicações e produtos/Mapa - Segurança de aplicações e produtos|Segurança de aplicações e produtos]]

Tags: Insecure Direct Object References (IDOR)
Página: 6

### Referências Diretas de Objetos Inseguras (IDOR)

As vulnerabilidades de Referências Diretas de Objetos Inseguras (IDOR) estão entre as mais comuns em aplicações web e podem impactar significativamente a aplicação vulnerável. As vulnerabilidades IDOR ocorrem quando uma aplicação web expõe uma referência direta a um objeto, como um arquivo ou um recurso de banco de dados, que o usuário final pode controlar diretamente para obter acesso a outros objetos semelhantes. Se qualquer usuário puder acessar qualquer recurso devido à falta de um sistema de controle de acesso sólido, o sistema é considerado vulnerável.

Construir um sistema de controle de acesso sólido é um desafio significativo, e é por isso que as vulnerabilidades IDOR são tão comuns. Além disso, automatizar o processo de identificação de fraquezas em sistemas de controle de acesso também é bastante difícil, o que pode levar essas vulnerabilidades a não serem identificadas até que cheguem à produção.

### Exemplo de Vulnerabilidade IDOR

Por exemplo, se os usuários solicitam acesso a um arquivo que carregaram recentemente, eles podem receber um link como (download.php?file_id=123). Então, se o link faz referência direta ao arquivo com (file_id=123), o que aconteceria se tentássemos acessar outro arquivo (que pode não pertencer a nós) com (download.php?file_id=124)? Se a aplicação web não tiver um sistema de controle de acesso adequado no back-end, podemos ser capazes de acessar qualquer arquivo enviando uma solicitação com seu file_id. Em muitos casos, podemos descobrir que o id é facilmente adivinhável, tornando possível recuperar muitos arquivos ou recursos aos quais não deveríamos ter acesso com base nas nossas permissões.

### O Que Torna uma Vulnerabilidade IDOR

Apenas expor uma referência direta a um objeto ou recurso interno não é uma vulnerabilidade por si só. No entanto, isso pode tornar possível explorar outra vulnerabilidade: um sistema de controle de acesso fraco. Muitas aplicações web restringem o acesso dos usuários aos recursos, limitando o acesso às páginas, funções e APIs que podem recuperar esses recursos. No entanto, o que aconteceria se um usuário, de alguma forma, obtivesse acesso a essas páginas (por exemplo, através de um link compartilhado/adivinhado)? Eles ainda seriam capazes de acessar os mesmos recursos simplesmente tendo o link para acessá-los? Se a aplicação web não tiver um sistema de controle de acesso no back-end que compare a autenticação do usuário com a lista de acesso do recurso, eles poderiam.

Existem muitas maneiras de implementar um sistema sólido de controle de acesso para aplicações web, como ter um sistema de Controle de Acesso Baseado em Funções (RBAC). A principal lição é que uma vulnerabilidade IDOR geralmente existe devido à falta de controle de acesso no back-end. Se um usuário tivesse referências diretas a objetos em uma aplicação web que não possui controle de acesso, seria possível para os atacantes visualizar ou modificar dados de outros usuários.

Muitos desenvolvedores ignoram a construção de um sistema de controle de acesso; portanto, muitas aplicações web e móveis ficam desprotegidas no back-end. Em tais aplicações, todos os usuários podem ter acesso arbitrário a todos os dados de outros usuários no back-end. A única coisa que impede os usuários de acessar dados de outros usuários seria a implementação front-end da aplicação, que é projetada para mostrar apenas os dados do usuário. Nesses casos, a manipulação manual de solicitações HTTP pode revelar que todos os usuários têm acesso total a todos os dados, levando a um ataque bem-sucedido.

Isso tudo torna as vulnerabilidades IDOR algumas das mais críticas para qualquer aplicação web ou móvel, não apenas devido à exposição de referências diretas de objetos, mas principalmente devido à falta de um sistema sólido de controle de acesso. Mesmo um sistema básico de controle de acesso pode ser desafiador de desenvolver. Um sistema de controle de acesso abrangente que cubra toda a aplicação web sem interferir em suas funções pode ser uma tarefa ainda mais difícil. É por isso que as vulnerabilidades IDOR/Controle de Acesso são encontradas mesmo em aplicações web muito grandes, como Facebook, Instagram e Twitter.

### Impacto das Vulnerabilidades IDOR

Como mencionado anteriormente, as vulnerabilidades IDOR podem ter um impacto significativo em aplicações web. O exemplo mais básico de uma vulnerabilidade IDOR é acessar arquivos e recursos privados de outros usuários que não deveriam estar acessíveis a nós, como arquivos pessoais ou dados de cartões de crédito, conhecido como Vulnerabilidades de Divulgação de Informações IDOR. Dependendo da natureza da referência direta exposta, a vulnerabilidade pode até permitir a modificação ou exclusão de dados de outros usuários, o que pode levar a uma tomada de controle completa da conta.

Uma vez que um atacante identifica as referências diretas, que podem ser IDs de banco de dados ou parâmetros de URL, eles podem começar a testar padrões específicos para ver se podem obter acesso a qualquer dado e eventualmente entender como extrair ou modificar dados para qualquer usuário arbitrário.

Vulnerabilidades IDOR também podem levar à elevação de privilégios de usuário de um usuário padrão para um usuário administrador, com Chamadas de Funções Inseguras IDOR. Por exemplo, muitas aplicações web expõem parâmetros de URL ou APIs para funções exclusivas de administração no código front-end da aplicação web e desativam essas funções para usuários não administradores. No entanto, se tivermos acesso a tais parâmetros ou APIs, podemos chamá-los com nossos privilégios de usuário padrão. Suponha que o back-end não negue explicitamente que usuários não administradores chamem essas funções. Nesse caso, podemos ser capazes de realizar operações administrativas não autorizadas, como alterar senhas de usuários ou conceder certos papéis aos usuários, o que pode eventualmente levar a uma tomada de controle total da aplicação web.
