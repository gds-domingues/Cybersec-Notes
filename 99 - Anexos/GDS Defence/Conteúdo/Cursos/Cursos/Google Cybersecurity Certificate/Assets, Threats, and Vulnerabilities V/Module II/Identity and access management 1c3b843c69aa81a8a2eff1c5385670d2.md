# Identity and access management

**Gestão de Identidade e Acesso (IAM): Princípios de Segurança e Implementação**

A segurança vai além de simplesmente combinar processos e tecnologias para proteger ativos. Em vez disso, a segurança envolve garantir que esses processos e tecnologias estejam criando um ambiente seguro que suporte uma estratégia de defesa. Uma chave para fazer isso é implementar dois princípios fundamentais de segurança que limitam o acesso aos recursos organizacionais:

1. **Princípio do Menor Privilégio:** Onde um usuário recebe apenas o nível mínimo de acesso e autorização necessário para concluir uma tarefa ou função.
2. **Separação de Deveres:** Princípio de que os usuários não devem receber níveis de autorização que lhes permitam utilizar indevidamente um sistema.

Ambos os princípios normalmente se complementam. Por exemplo, de acordo com o princípio do menor privilégio, uma pessoa que precisa de permissão para aprovar compras do departamento de TI não deve ter permissão para aprovar compras de todos os departamentos. Da mesma forma, de acordo com a separação de deveres, a pessoa que pode aprovar compras do departamento de TI deve ser diferente da pessoa que pode inserir novas compras.

---

**Framework AAA (Autenticação, Autorização e Contabilidade) vs. IAM (Gestão de Identidade e Acesso)**

Anteriormente, você aprendeu sobre o framework AAA (Autenticação, Autorização e Contabilidade). Muitas empresas usam esse modelo para implementar esses dois princípios de segurança e gerenciar o acesso do usuário. Nesta leitura, você aprenderá sobre o outro grande framework para gerenciar o acesso do usuário, a Gestão de Identidade e Acesso (IAM). Você descobrirá as semelhanças entre AAA e IAM e como eles são comumente implementados.

---

**Gestão de Identidade e Acesso (IAM)**

À medida que as organizações dependem mais da tecnologia, agências reguladoras as pressionam para demonstrar que estão fazendo tudo o que podem para prevenir ameaças. A Gestão de Identidade e Acesso (IAM) é uma coleção de processos e tecnologias que ajuda as organizações a gerenciar identidades digitais em seu ambiente. Ambos os sistemas AAA e IAM são projetados para autenticar usuários, determinar seus privilégios de acesso e rastrear suas atividades dentro de um sistema.

- Nota: Um usuário pode ser uma pessoa, um dispositivo ou um software.

**Autenticação de Usuários**

Para garantir que o usuário correto esteja tentando acessar um recurso, é necessário alguma forma de comprovação de que o usuário é quem diz ser. A autenticação de usuários é principalmente verificada com credenciais de login. Single sign-on (SSO), uma tecnologia que combina vários logins diferentes em um só, e autenticação multi-fator (MFA), uma medida de segurança que exige que um usuário verifique sua identidade de duas ou mais maneiras para acessar um sistema ou rede, são outras ferramentas que as organizações usam para autenticar indivíduos e sistemas.

- Dica profissional: Outra maneira de lembrar esse modelo de autenticação é: algo que você sabe, algo que você tem e algo que você é.

---

**Provisionamento de Usuários**

Sistemas de back-end precisam ser capazes de verificar se as informações fornecidas por um usuário são precisas. Para isso, os usuários devem ser devidamente provisionados. O provisionamento de usuários é o processo de criar e manter a identidade digital de um usuário. Por exemplo, uma faculdade pode criar uma nova conta de usuário quando um novo instrutor é contratado. A nova conta será configurada para fornecer acesso a recursos exclusivos para instrutores enquanto estiverem lecionando. Analistas de segurança frequentemente estão envolvidos no provisionamento de usuários e em seus privilégios de acesso.

- Dica profissional: Outro papel dos analistas na IAM é o desprovisionamento de usuários. Esta é uma prática importante que remove os direitos de acesso de um usuário quando eles não devem mais tê-los.

---

**Concessão de Autorização**

Se o usuário correto foi autenticado, a rede deve garantir que os recursos corretos estejam disponíveis. Existem três frameworks comuns que as organizações usam para lidar com esta etapa de IAM:

1. **Controle de Acesso Obrigatório (MAC):** É o mais rigoroso dos três frameworks. A autorização neste modelo é baseada em uma estrita necessidade de saber. O acesso às informações deve ser concedido manualmente por uma autoridade central ou administrador do sistema.
2. **Controle de Acesso Discricionário (DAC):** Geralmente aplicado quando um proprietário de dados decide os níveis apropriados de acesso.
3. **Controle de Acesso Baseado em Funções (RBAC):** Usado quando a autorização é determinada pela função do usuário dentro de uma organização.

---

**Tecnologias de Controle de Acesso**

Os usuários frequentemente experimentam a autenticação e a autorização como uma única experiência contínua. Em grande parte, isso se deve às tecnologias de controle de acesso configuradas para funcionar juntas. Essas ferramentas oferecem a velocidade e automação necessárias pelos administradores para monitorar e modificar os direitos de acesso. Elas também diminuem erros e riscos potenciais.

Um típico sistema IAM ou AAA consiste em um diretório de usuários, um conjunto de ferramentas para gerenciar dados nesse diretório, um sistema de autorização e um sistema de auditoria. Algumas organizações criam sistemas personalizados para adaptá-los às suas necessidades de segurança. No entanto, construir uma solução interna tem um custo elevado de tempo e outros recursos.

Em vez disso, muitas organizações optam por licenciar soluções de terceiros que oferecem um conjunto de ferramentas que lhes permitem garantir rapidamente seus sistemas de informação. Lembre-se, a segurança vai além de combinar um monte de ferramentas. É sempre importante configurar essas tecnologias para que possam ajudar a fornecer um ambiente seguro.

---

**Principais Conclusões**

Controlar o acesso requer uma coleção de sistemas e ferramentas. IAM e AAA são frameworks comuns para implementar o princípio do menor privilégio e a separação de deveres. Como analista de segurança, você pode ser responsável pelo provisionamento de usuários e colaboração com outras equipes de IAM ou AAA. Ter familiaridade com esses modelos é valioso para ajudar as organizações a alcançarem seus objetivos de segurança. Eles garantem que o usuário certo tenha acesso aos recursos certos no momento certo e pelos motivos certos.