---
tipo: curso
notion_id: 1c3b843c69aa811d9347e939771aa075
fonte_url: https://app.notion.com/p/1c3b843c69aa811d9347e939771aa075
titulo_original: Identifying IDORs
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
ultima_edicao_origem: '2025-03-27T17:41:10.473Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- tema/seguranca-web
- estudo/aula
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/Web Attacks/Web Attacks Notes/Identifying IDORs 1c3b843c69aa811d9347e939771aa075.md
cobertura_conteudo: completa
responsavel: gds_area_14
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
papel_estudo: aula
curso: Bug Bounty Course
modulo: Web Attacks
---
# Identifying IDORs

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#Web Attacks|Bug Bounty Course]]

Tags: Insecure Direct Object References (IDOR)
Página: 7

### Parâmetros de URL e APIs

O primeiro passo para explorar vulnerabilidades IDOR é identificar Referências Diretas de Objetos. Sempre que recebemos um arquivo ou recurso específico, devemos estudar as solicitações HTTP para procurar parâmetros de URL ou APIs com uma referência de objeto (por exemplo, `?uid=1` ou `?filename=file_1.pdf`). Essas referências são frequentemente encontradas em parâmetros de URL ou APIs, mas também podem estar em outros cabeçalhos HTTP, como cookies.

Nos casos mais básicos, podemos tentar incrementar os valores das referências de objeto para recuperar outros dados, como `?uid=2` ou `?filename=file_2.pdf`. Também podemos usar uma aplicação de fuzzing para tentar milhares de variações e ver se elas retornam algum dado. Qualquer sucesso em acessar arquivos que não são nossos indicaria uma vulnerabilidade IDOR.

### Chamadas AJAX

Também podemos identificar parâmetros ou APIs não utilizados no código front-end na forma de chamadas AJAX em JavaScript. Algumas aplicações web desenvolvidas em frameworks JavaScript podem colocar inseguramente todas as chamadas de função no front-end e usar as apropriadas com base no papel do usuário.

Por exemplo, se não tivermos uma conta de administrador, apenas as funções de nível de usuário seriam usadas, enquanto as funções de administração estariam desativadas. No entanto, ainda podemos encontrar as funções de administração se examinarmos o código JavaScript do front-end e identificar chamadas AJAX para endpoints ou APIs específicas que contenham referências diretas de objetos. Se identificarmos referências diretas de objetos no código JavaScript, podemos testá-las para vulnerabilidades IDOR.

Isso não é exclusivo para funções de administração, claro, mas pode incluir qualquer função ou chamada que pode não ser encontrada através da monitoração de solicitações HTTP. O exemplo abaixo mostra uma chamada AJAX básica:

```jsx
function changeUserPassword() {
    $.ajax({
        url: "change_password.php",
        type: "post",
        dataType: "json",
        data: {uid: user.uid, password: user.password, is_admin: is_admin},
        success: function(result){
            //
        }
    });
}
```

A função acima pode nunca ser chamada quando usamos a aplicação web como um usuário não administrador. No entanto, se a localizarmos no código do front-end, podemos testá-la de diferentes maneiras para ver se conseguimos chamá-la para realizar alterações, o que indicaria que está vulnerável a IDOR. Podemos fazer o mesmo com o código back-end se tivermos acesso a ele (por exemplo, aplicações web de código aberto).

### Compreender Hashing/Encoding

Algumas aplicações web podem não usar números sequenciais simples como referências de objetos, mas podem codificar a referência ou hashá-la em vez disso. Se encontrarmos tais parâmetros usando valores codificados ou hashados, ainda podemos ser capazes de explorá-los se não houver um sistema de controle de acesso no back-end.

Suponha que a referência seja codificada com um codificador comum (por exemplo, base64). Nesse caso, poderíamos decodificá-la e visualizar o texto simples da referência do objeto, alterar seu valor e então codificá-lo novamente para acessar outros dados. Por exemplo, se vemos uma referência como `?filename=ZmlsZV8xMjMucGRm`, podemos imediatamente supor que o nome do arquivo está codificado em base64 (pelo conjunto de caracteres), que podemos decodificar para obter a referência original do objeto `file_123.pdf`. Em seguida, podemos tentar codificar uma referência de objeto diferente (por exemplo, `file_124.pdf`) e tentar acessá-la com a referência codificada (`?filename=ZmlsZV8xMjQucGRm`), o que pode revelar uma vulnerabilidade IDOR se conseguirmos recuperar qualquer dado.

Por outro lado, a referência do objeto pode estar hashada, como `download.php?filename=c81e728d9d4c2f636f067f89cc14862c`. À primeira vista, podemos pensar que essa é uma referência de objeto segura, pois não usa texto claro ou codificação fácil. No entanto, se olharmos o código-fonte, podemos ver o que está sendo hashado antes da chamada da API:

```jsx
$.ajax({
    url: "download.php",
    type: "post",
    dataType: "json",
    data: {filename: CryptoJS.MD5('file_1.pdf').toString()},
    success: function(result){
        //
    }
});
```

Neste caso, podemos ver que o código usa o nome do arquivo e o hash com CryptoJS.MD5, tornando fácil calcular o nome do arquivo para outros arquivos potenciais. Caso contrário, podemos tentar identificar manualmente o algoritmo de hashing em uso (por exemplo, com ferramentas de identificação de hash) e então hashá-lo para ver se coincide com o hash usado. Uma vez que possamos calcular hashes para outros arquivos, podemos tentar baixá-los, o que pode revelar uma vulnerabilidade IDOR se conseguirmos baixar arquivos que não nos pertencem.

### Comparar Papéis de Usuário

Se quisermos realizar ataques IDOR mais avançados, podemos precisar registrar vários usuários e comparar suas solicitações HTTP e referências de objetos. Isso pode nos permitir entender como os parâmetros de URL e identificadores únicos estão sendo calculados e, em seguida, calculá-los para outros usuários para reunir seus dados.

Por exemplo, se tivermos acesso a dois usuários diferentes, um dos quais pode visualizar seu salário após fazer a seguinte chamada de API:

```json
{
  "attributes": {
    "type": "salary",
    "url": "/services/data/salaries/users/1"
  },
  "Id": "1",
  "Name": "User1"
}
```

O segundo usuário pode não ter todos esses parâmetros da API para replicar a chamada e não deve ser capaz de fazer a mesma chamada que o User1. No entanto, com esses detalhes em mãos, podemos tentar repetir a mesma chamada da API enquanto estamos logados como User2 para ver se a aplicação web retorna algo. Esses casos podem funcionar se a aplicação web apenas exigir uma sessão de login válida para fazer a chamada da API, mas não tiver controle de acesso no back-end para comparar a sessão do chamador com os dados sendo chamados.

Se esse for o caso e conseguirmos calcular os parâmetros da API para outros usuários, isso seria uma vulnerabilidade IDOR. Mesmo que não possamos calcular os parâmetros da API para outros usuários, ainda teríamos identificado uma vulnerabilidade no sistema de controle de acesso do back-end e poderíamos começar a procurar outras referências de objetos para explorar.
