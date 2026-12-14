---
tipo: curso
notion_id: 1c3b843c69aa818382b0f038f3072a07
fonte_url: https://app.notion.com/p/1c3b843c69aa818382b0f038f3072a07
titulo_original: Insecure Design
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
- OWASP
- Tópicos
tags_originais: []
ultima_edicao_origem: '2025-03-27T17:39:22.931Z'
tags:
- area/seguranca-de-aplicacoes-e-produtos
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/seguranca-web
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/OWASP/Tópicos/Insecure Design 1c3b843c69aa818382b0f038f3072a07.md
cobertura_conteudo: completa
responsavel: gds_area_08
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
notion_ids_associados:
- 1c3b843c69aa8136b14ad35fe60a6b59
- 1c3b843c69aa81f29f8ceed3619dc126
fontes_associadas:
- https://app.notion.com/p/1c3b843c69aa8136b14ad35fe60a6b59
- https://app.notion.com/p/1c3b843c69aa81f29f8ceed3619dc126
caminhos_notion_associados:
- GDS Defence / Cursos / 30 Dias de CyberSec / OWASP Top 10
- GDS Defence / Conteúdo / Cursos / Cursos / Uma Semana de CyberSec / Dias / Básico de Pentest Web / OWASP Top 10
cursos_associados:
- 30 Dias de CyberSec
- Uma Semana de CyberSec
papel_estudo: aula
curso: OWASP
modulo: Aulas e materiais
---
# Insecure Design

[[08 - Segurança de aplicações e produtos/Cursos/OWASP/00 - Curso - OWASP#Aulas e materiais|OWASP]]

Também em [[01 - Fundamentos de segurança/Cursos/30 Dias de CyberSec/00 - Curso - 30 Dias de CyberSec|30 Dias de CyberSec]] · [[01 - Fundamentos de segurança/Cursos/Uma Semana de CyberSec/00 - Curso - Uma Semana de CyberSec|Uma Semana de CyberSec]]

Assunto: Insecure Design
Aula: 9
Status: Done
Tipo: Teórico

**Design Inseguro**

Design inseguro refere-se a vulnerabilidades que são inerentes à arquitetura de uma aplicação. Não são vulnerabilidades relacionadas a implementações ou configurações ruins, mas a própria ideia por trás de toda a aplicação (ou parte dela) já é falha desde o início. Na maioria das vezes, essas vulnerabilidades ocorrem quando uma modelagem de ameaças inadequada é realizada nas fases de planejamento da aplicação, propagando-se até o produto final. Em outros casos, vulnerabilidades de design inseguro também podem ser introduzidas pelos desenvolvedores ao adicionar "atalhos" no código para facilitar os testes. Um desenvolvedor poderia, por exemplo, desativar a validação OTP (One-Time Password) nas fases de desenvolvimento para testar rapidamente o resto da aplicação sem precisar inserir um código manualmente em cada login, mas esquecer de reativá-la ao enviar a aplicação para produção.

**Redefinição de Senhas Insegura**

Um bom exemplo dessas vulnerabilidades ocorreu no Instagram há algum tempo. O Instagram permitia que os usuários redefinissem suas senhas esquecidas enviando um código de 6 dígitos para o número de celular via SMS para validação. Se um atacante quisesse acessar a conta de uma vítima, ele poderia tentar fazer um ataque de força bruta ao código de 6 dígitos. Como esperado, isso não era diretamente possível, pois o Instagram implementava uma limitação de tentativas, de forma que, após 250 tentativas, o usuário era bloqueado de tentar mais.

![[99 - Anexos/GDS Defence/attachments/e41c72b8-288f-4a22-be0d-ef02aa833d1d/image.png]]

**Força Bruta no Código**

No entanto, descobriu-se que a limitação de tentativas aplicava-se apenas aos códigos enviados a partir do mesmo endereço IP. Se um atacante tivesse vários endereços IP diferentes para enviar as requisições, ele poderia tentar 250 códigos por IP. Para um código de 6 dígitos, há um milhão de combinações possíveis, então um atacante precisaria de 1.000.000/250 = 4.000 IPs para cobrir todas as combinações. Isso pode parecer uma quantidade absurda de IPs, mas os serviços de nuvem facilitam a obtenção deles a um custo relativamente baixo, tornando esse ataque viável.

![[99 - Anexos/GDS Defence/attachments/a57bf2de-c319-4c64-951e-df7bf58a4475/image.png]]

**Força Bruta Distribuída**

Perceba como a vulnerabilidade está relacionada à ideia de que nenhum usuário seria capaz de usar milhares de endereços IP para fazer requisições simultâneas e tentar adivinhar o código numérico. O problema está no design, e não na implementação da aplicação em si.

Como as vulnerabilidades de design inseguro são introduzidas em uma fase tão inicial no processo de desenvolvimento, resolvê-las geralmente requer a reconstrução da parte vulnerável da aplicação do zero e, por isso, costuma ser mais difícil do que outras vulnerabilidades simples relacionadas ao código. A melhor abordagem para evitar essas vulnerabilidades é realizar a modelagem de ameaças nas primeiras etapas do ciclo de desenvolvimento. Para mais informações sobre como implementar ciclos de desenvolvimento seguro, confira a sala SSDLC.

**Exemplo Prático**

Acesse [http://](http://10.10.145.49:85/)(Machine_IP:85) e entre na conta de Joseph. Esta aplicação também tem uma falha de design no mecanismo de redefinição de senha. Você consegue identificar a fraqueza no design proposto e como abusá-la?

## **Responda às Perguntas Abaixo**

### Tente redefinir a senha de Joseph. Lembre-se do método usado pelo site para validar se você é realmente Joseph.

- [ ]  Nenhuma resposta necessária

### Qual é o valor da flag na conta de Joseph?

Primeiramente acessamos a aplicação com o IP da sua máquina na porta 85 (http://seu_ip:85) como na imagem a seguir. Em seguida, iremos redefinir a senha pelo método de design inseguro:

![[99 - Anexos/GDS Defence/attachments/cc209be7-7708-40f1-a9dc-43a786adb2cf/image.png]]

![[99 - Anexos/GDS Defence/attachments/4c51f982-88cf-4b5c-8f9f-f1297370ab95/image.png]]

Ao inserir o nome de usuário, nos deparamos com uma tela de pergunta de segurança, então podemos usar informações simples para tentar responder a pergunta, no caso, usaremos “qual sua cor preferida” e tentaremos chutar as cores padrões.

OBS: Você pode automatizar essa resposta via ffuf ou burp suite para acelerar o processo, mas no caso aqui, iremos apenas chutar algumas cores comuns (em inglês) para responder a pergunta e tentar redefinir a senha de Joseph:

![[99 - Anexos/GDS Defence/attachments/4a20d26a-1898-426b-8f22-faf16fec0f97/image.png]]

após alguns chutes de cores comuns, a cor “GREEN” foi a resposta correta e agora temos uma nova senha para nos autenticarmos:

![[99 - Anexos/GDS Defence/attachments/571f60a8-3afb-4657-838a-288388b11cb2/image.png]]

agora vamos nos logar para pegarmos a flag:

![[99 - Anexos/GDS Defence/attachments/560b9c05-e908-4964-a77b-f0bc847b8e8a/image.png]]

após o login, temos a aba private que contém a flag que buscamos:

![[99 - Anexos/GDS Defence/attachments/b1b828b2-f7d4-4918-ae50-d5f5a11e992f/image.png]]

abrindo o arquivo, temos a flag: 

THM{Not_3ven_c4tz_c0uld_sav3_U!}

![[99 - Anexos/GDS Defence/attachments/30de5219-85bf-45db-af67-9ef5ebb24f4d/image.png]]

Agora temos todas as perguntas respondidas:

![[99 - Anexos/GDS Defence/attachments/ee6f9f21-b73a-4860-bdac-7692049581c1/image.png]]

## Perguntas Extra

- O que é um design inseguro em uma aplicação?
- Como as vulnerabilidades de design inseguro diferem de vulnerabilidades de implementação?
- Quando as vulnerabilidades de design inseguro são geralmente introduzidas no ciclo de desenvolvimento?
- Qual é o impacto de um design inseguro na segurança de uma aplicação?
- Como uma modelagem de ameaças inadequada pode levar a um design inseguro?
- Quais são os riscos de os desenvolvedores introduzirem "atalhos" no código durante os testes?
- Como a falha no processo de redefinição de senha do Instagram ilustra um design inseguro?
- O que é um ataque de força bruta e como ele pode ser utilizado para explorar vulnerabilidades?
- Por que a limitação de tentativas de código por IP não é suficiente para impedir ataques de força bruta distribuídos?
- Como os serviços de nuvem facilitam ataques de força bruta distribuídos?
- Qual é a diferença entre uma falha de design e uma falha de implementação?
- Por que corrigir vulnerabilidades de design inseguro é mais difícil do que corrigir vulnerabilidades simples de código?
- O que é o ciclo de desenvolvimento seguro (SSDL) e como ele pode ajudar a prevenir vulnerabilidades de design inseguro?
- Como o uso de vários endereços IP pode permitir que um atacante contorne as limitações de segurança?
- O que você pode fazer para identificar vulnerabilidades de design inseguro em uma aplicação em desenvolvimento?
