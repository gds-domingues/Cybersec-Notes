# Bypassing Security Filters

Tags: HTTP Verb Tampering
Página: 4

### Explorando Vulnerabilidades de Manipulação de Verbos HTTP Causadas por Erros de Codificação Insegura

O outro e mais comum tipo de vulnerabilidade de Manipulação de Verbos HTTP é causado por erros de codificação insegura cometidos durante o desenvolvimento da aplicação web, que levam a aplicação web a não cobrir todos os métodos HTTP em determinadas funcionalidades. Isso é comumente encontrado em filtros de segurança que detectam solicitações maliciosas. Por exemplo, se um filtro de segurança estiver sendo usado para detectar vulnerabilidades de injeção e verificar apenas parâmetros POST (por exemplo, `$_POST['parameter']`), pode ser possível contorná-lo simplesmente alterando o método de solicitação para GET.

### Identificação

Na aplicação web de Gerenciador de Arquivos, se tentarmos criar um novo nome de arquivo com caracteres especiais em seu nome (por exemplo, `test;`), recebemos a seguinte mensagem:

![Untitled](../../../../../../../../attachments/03576b5a-d01c-4b46-83ed-c4cc3d5e1624/Untitled.png)

Esta mensagem mostra que a aplicação web usa certos filtros no back-end para identificar tentativas de injeção e bloqueia qualquer solicitação maliciosa. Não importa o que tentemos, a aplicação web bloqueia corretamente nossas solicitações e está protegida contra tentativas de injeção. No entanto, podemos tentar um ataque de Manipulação de Verbos HTTP para ver se conseguimos contornar o filtro de segurança completamente.

### Exploração

Para tentar explorar essa vulnerabilidade, vamos interceptar a solicitação no Burp Suite (Burp) e então usar "Change Request Method" para alterá-la para outro método:

![Untitled](../../../../../../../../attachments/e565fa9f-a8a3-4897-8c71-b7827ad5a25e/Untitled.png)

Desta vez, não recebemos a mensagem "Malicious Request Denied!" e nosso arquivo foi criado com sucesso:

![Untitled](../../../../../../../../attachments/09233448-747e-429b-9ff3-2b39c8dd48e5/Untitled.png)

Para confirmar se contornamos o filtro de segurança, precisamos tentar explorar a vulnerabilidade que o filtro está protegendo: uma vulnerabilidade de Injeção de Comando, neste caso. Portanto, podemos injetar um comando que cria dois arquivos e, em seguida, verificar se ambos os arquivos foram criados. Para isso, usaremos o seguinte nome de arquivo em nosso ataque (`file1; touch file2;`):

![Untitled](../../../../../../../../attachments/7f75edb4-264b-4abb-9614-473df610127f/Untitled.png)

Então, podemos novamente alterar o método de solicitação para uma solicitação GET:

![Untitled](../../../../../../../../attachments/be0347db-929d-40ca-954f-05346b3390e4/Untitled.png)

Depois de enviar nossa solicitação, vemos que desta vez ambos `file1` e `file2` foram criados:

![Untitled](../../../../../../../../attachments/a841d432-1021-4575-90a6-211ca07e4d25/Untitled.png)

Isso mostra que conseguimos contornar o filtro através de uma vulnerabilidade de Manipulação de Verbos HTTP e realizar a injeção de comando. Sem a vulnerabilidade de Manipulação de Verbos HTTP, a aplicação web poderia estar segura contra ataques de Injeção de Comando, e essa vulnerabilidade permitiu que contornássemos completamente os filtros em vigor.