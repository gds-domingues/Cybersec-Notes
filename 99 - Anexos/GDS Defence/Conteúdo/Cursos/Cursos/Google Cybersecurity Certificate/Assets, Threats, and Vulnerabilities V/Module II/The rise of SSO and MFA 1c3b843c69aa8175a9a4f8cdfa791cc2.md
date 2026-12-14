# The rise of SSO and MFA

**Single Sign-On (SSO) e Autenticação Multi-Fator (MFA): Reforçando a Segurança da Informação**

Na maioria das empresas, os dados são mantidos com segurança atrás de sistemas de autenticação. Nomes de usuário e senhas são as chaves que desbloqueiam informações para a maioria das organizações. Mas será que essas credenciais são suficientes? A segurança da informação muitas vezes se concentra em gerenciar o acesso e a autorização do usuário às informações.

---

**Uma Abordagem Melhor para Autenticação**

O Single Sign-On (SSO) é uma tecnologia que combina vários logins diferentes em um único. Mais empresas estão recorrendo ao SSO como solução para suas necessidades de autenticação por três razões:

1. O SSO melhora a experiência do usuário, eliminando o número de nomes de usuário e senhas que as pessoas precisam lembrar.
2. Empresas podem reduzir custos ao otimizar a forma como gerenciam serviços conectados.
3. O SSO melhora a segurança geral, reduzindo o número de pontos de acesso que os atacantes podem visar.

Essa tecnologia ficou disponível em meados da década de 1990 como uma maneira de combater a fadiga de senha, que se refere à tendência das pessoas de reutilizar senhas em vários serviços. Lembrar de muitas senhas diferentes pode ser um desafio, mas usar a mesma senha repetidamente é um grande risco de segurança. O SSO resolve esse dilema transferindo o ônus da autenticação do usuário.

---

**Como o SSO Funciona**

O SSO funciona automatizando como a confiança é estabelecida entre um usuário e um provedor de serviços. Em vez de colocar a responsabilidade em um funcionário ou cliente, as soluções de SSO usam terceiros confiáveis para provar que um usuário é quem ele diz ser. Isso é feito por meio da troca de tokens de acesso criptografados entre o provedor de identidade e o provedor de serviços.

Semelhante a outras formas de informações digitais, esses tokens de acesso são trocados usando protocolos específicos. Implementações de SSO geralmente dependem de dois protocolos de autenticação diferentes: LDAP e SAML. O LDAP, que significa Lightweight Directory Access Protocol, é usado principalmente para transmitir informações no local; o SAML, que significa Security Assertion Markup Language, é usado principalmente para transmitir informações fora do local, como na nuvem.

Nota: Os protocolos LDAP e SAML são frequentemente usados juntos.

Aqui está um exemplo de como o SSO pode conectar um usuário a várias aplicações com um único token de acesso:

- Um usuário se conecta a várias aplicações com um único token de acesso.

---

**Limitações do SSO**

Nomes de usuário e senhas sozinhos nem sempre são a forma mais segura de proteger informações sensíveis. O SSO fornece benefícios úteis, mas ainda há o risco associado ao uso de uma única forma de autenticação. Por exemplo, uma senha perdida ou roubada pode expor informações em vários serviços. Felizmente, há uma solução para esse problema.

---

**MFA para o Resgate**

A Autenticação Multi-Fator (MFA) exige que um usuário verifique sua identidade de duas ou mais maneiras para acessar um sistema ou rede. Em certo sentido, a MFA é semelhante ao uso de um caixa eletrônico para sacar dinheiro de sua conta bancária. Primeiro, você insere um cartão de débito na máquina como uma forma de identificação. Em seguida, você insere seu número PIN como uma segunda forma de identificação. Combinados, ambos os passos, ou fatores, são usados para verificar sua identidade antes de autorizá-lo a acessar a conta.

- Uma equação mostrando login do usuário mais dispositivos biométricos ou físicos igual a acesso.

---

**Fortalecendo a Autenticação**

A MFA se baseia nos benefícios do SSO. Funciona ao fazer com que os usuários provem que são quem dizem ser. O usuário deve fornecer dois fatores (2FA) ou três fatores (3FA) para autenticar sua identificação. O processo de MFA solicita que os usuários forneçam essas provas, como:

1. Algo que o usuário sabe: mais comumente um nome de usuário e senha.
2. Algo que o usuário tem: normalmente recebido de um provedor de serviços, como um código de uso único (OTP) enviado via SMS.
3. Algo que o usuário é: refere-se às características físicas de um usuário, como suas impressões digitais ou scans faciais.

Exigir múltiplas formas de identificação é uma medida de segurança eficaz, especialmente em ambientes de nuvem. Pode ser difícil para as empresas na nuvem garantir que os usuários que acessam seus sistemas remotamente não sejam atores maliciosos. A MFA pode reduzir o risco de autenticar os usuários errados, exigindo formas de identificação difíceis de imitar ou atacar por força bruta.

---

**Principais Conclusões**

A implementação dos controles de segurança SSO e MFA melhora a segurança sem sacrificar a experiência do usuário. Confiar apenas em senhas é uma séria vulnerabilidade. Implementar o SSO significa menos pontos de entrada, mas isso não é suficiente. Combinar SSO e MFA pode ser uma maneira eficaz de proteger informações, para que os usuários tenham uma experiência simplificada, enquanto pessoas não autorizadas são mantidas longe de informações importantes.