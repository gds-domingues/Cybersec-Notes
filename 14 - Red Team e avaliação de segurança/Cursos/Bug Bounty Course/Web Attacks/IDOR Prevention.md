---
tipo: curso
notion_id: 1c3b843c69aa81e1ac2eceef1f86ea2b
fonte_url: https://app.notion.com/p/1c3b843c69aa81e1ac2eceef1f86ea2b
titulo_original: IDOR Prevention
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
ultima_edicao_origem: '2025-03-27T17:41:10.474Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- tema/seguranca-web
- estudo/aula
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/Web Attacks/Web Attacks Notes/IDOR Prevention 1c3b843c69aa81e1ac2eceef1f86ea2b.md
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
# IDOR Prevention

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#Web Attacks|Bug Bounty Course]]  ·  [[08 - Segurança de aplicações e produtos/Mapa - Segurança de aplicações e produtos|Segurança de aplicações e produtos]]

Tags: Insecure Direct Object References (IDOR)
Página: 12

### Protegendo Contra Vulnerabilidades IDOR: Controle de Acesso Baseado em Objetos e Referências

Aprendemos várias maneiras de identificar e explorar vulnerabilidades IDOR em páginas web, funções web e chamadas de API. Agora, devemos entender que as vulnerabilidades IDOR são principalmente causadas por um controle de acesso inadequado nos servidores back-end. Para evitar essas vulnerabilidades, primeiro devemos construir um sistema de controle de acesso a nível de objeto e, em seguida, usar referências seguras para nossos objetos ao armazená-los e chamá-los.

### Controle de Acesso a Nível de Objeto

Um sistema de controle de acesso deve ser o núcleo de qualquer aplicação web, pois pode afetar todo o seu design e estrutura. Para controlar adequadamente cada área da aplicação web, seu design deve suportar a segmentação de papéis e permissões de forma centralizada. No entanto, o Controle de Acesso é um tópico vasto, então focaremos em seu papel nas vulnerabilidades IDOR, representado pelos mecanismos de controle de acesso a nível de objeto.

Papéis e permissões dos usuários são partes vitais de qualquer sistema de controle de acesso, que são plenamente realizados em um sistema de Controle de Acesso Baseado em Papéis (RBAC). Para evitar a exploração de vulnerabilidades IDOR, devemos mapear o RBAC para todos os objetos e recursos. O servidor back-end pode permitir ou negar cada requisição, dependendo se o papel do requisitante tem privilégios suficientes para acessar o objeto ou o recurso.

Uma vez que um RBAC tenha sido implementado, cada usuário seria atribuído a um papel que possui certos privilégios. A cada requisição que o usuário faz, seus papéis e privilégios seriam testados para verificar se ele tem acesso ao objeto que está solicitando. Eles só seriam autorizados a acessar se tiverem o direito de fazê-lo.

Há muitas maneiras de implementar um sistema RBAC e mapeá-lo para os objetos e recursos da aplicação web, e projetá-lo no núcleo da estrutura da aplicação web é uma arte a ser aperfeiçoada. O exemplo abaixo mostra como uma aplicação web pode comparar papéis de usuário com objetos para permitir ou negar o controle de acesso:

```jsx
match /api/profile/{userId} {
    allow read, write: if user.isAuth == true
    && (user.uid == userId || user.roles == 'admin');
}
```

O exemplo acima usa o token do usuário, que pode ser mapeado a partir da requisição HTTP feita para o RBAC para recuperar os vários papéis e privilégios do usuário. Então, só permite acesso de leitura/escrita se o `uid` do usuário no sistema RBAC corresponder ao `uid` no endpoint da API que estão solicitando. Além disso, se um usuário tiver `admin` como seu papel no RBAC back-end, ele é permitido acesso de leitura/escrita.

Em nossos ataques anteriores, vimos exemplos do papel do usuário sendo armazenado nos detalhes do usuário ou em seu cookie, ambos sob controle do usuário e podendo ser manipulados para escalar seus privilégios de acesso. O exemplo acima demonstra uma abordagem mais segura para mapear papéis de usuário, já que os privilégios do usuário não são passados através da requisição HTTP, mas mapeados diretamente do RBAC no back-end usando o token da sessão logada do usuário como mecanismo de autenticação.

Há muito mais sobre sistemas de controle de acesso e RBACs, pois eles podem ser alguns dos sistemas mais desafiadores de projetar. No entanto, isso deve nos dar uma ideia de como devemos controlar o acesso dos usuários sobre os objetos e recursos das aplicações web.

### Referenciamento de Objetos

Embora a questão central com IDOR esteja no controle de acesso quebrado (Inseguro), ter acesso a referências diretas para objetos (Referenciamento Direto de Objetos) torna possível enumerar e explorar essas vulnerabilidades de controle de acesso. Podemos ainda usar referências diretas, mas somente se tivermos um sistema sólido de controle de acesso implementado.

Mesmo após construir um sistema sólido de controle de acesso, nunca devemos usar referências de objetos em texto claro ou padrões simples (por exemplo, `uid=1`). Sempre devemos usar referências fortes e únicas, como hashes salteados ou UUIDs. Por exemplo, podemos usar UUID V4 para gerar um id fortemente aleatório para qualquer elemento, que parece algo como `(89c9b29b-d19f-4515-b2dd-abb6e693eb20)`. Então, podemos mapear esse UUID para o objeto que está referenciando no banco de dados back-end, e sempre que esse UUID for chamado, o banco de dados back-end saberá qual objeto retornar. O exemplo de código PHP abaixo mostra como isso pode funcionar:

```php
$uid = intval($_REQUEST['uid']);
$query = "SELECT url FROM documents where uid=" . $uid;
$result = mysqli_query($conn, $query);
$row = mysqli_fetch_array($result));
echo "<a href='" . $row['url'] . "' target='_blank'></a>";
```

Além disso, como vimos anteriormente no módulo, nunca devemos calcular hashes no front-end. Devemos gerá-los quando um objeto é criado e armazená-los no banco de dados back-end. Então, devemos criar mapas de banco de dados para permitir uma rápida referência cruzada de objetos e referências.

Finalmente, devemos notar que o uso de UUIDs pode deixar vulnerabilidades IDOR indetectadas, já que torna mais desafiador testar para vulnerabilidades IDOR. É por isso que o referenciamento de objetos forte é sempre o segundo passo após implementar um sistema sólido de controle de acesso. Além disso, algumas das técnicas que aprendemos neste módulo funcionariam mesmo com referências únicas se o sistema de controle de acesso estiver quebrado, como repetir a requisição de um usuário com a sessão de outro usuário, como vimos anteriormente.

Se implementarmos ambos os mecanismos de segurança, devemos estar relativamente seguros contra vulnerabilidades IDOR.
