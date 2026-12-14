---
tipo: curso
notion_id: 1c3b843c69aa81b3b7efe9f3f4acfff2
fonte_url: https://app.notion.com/p/1c3b843c69aa81b3b7efe9f3f4acfff2
titulo_original: The evolution of hash functions
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
- Google Cybersecurity Certificate
- Assets, Threats, and Vulnerabilities V
- Module II
tags_originais: []
ultima_edicao_origem: '2025-03-27T17:39:00.843Z'
tags:
- area/engenharia-de-deteccao-e-threat-hunting
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/avaliacao-de-exposicao
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Google Cybersecurity Certificate/Assets, Threats, and Vulnerabilities V/Module II/The evolution of hash functions 1c3b843c69aa81b3b7efe9f3f4acfff2.md
cobertura_conteudo: completa
responsavel: gds_area_16
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
areas_de_origem:
- 06 - Identidade e acesso
papel_estudo: aula
curso: Google Cybersecurity Certificate
modulo: 05 - Ativos e ameaças · Módulo II
areas_relacionadas:
- area/identidade-e-acesso
---
# The evolution of hash functions

[[16 - Engenharia de detecção e threat hunting/Cursos/Google Cybersecurity/00 - Curso - Google Cybersecurity Certificate#05 - Ativos e ameaças · Módulo II|Google Cybersecurity Certificate]]  ·  [[06 - Identidade e acesso/Mapa - Identidade e acesso|Identidade e acesso]]

**Funções de Hash: Garantindo a Integridade dos Dados**

Anteriormente, você aprendeu que funções de hash são controles importantes que fazem parte da estratégia de segurança de toda empresa. A hash é amplamente utilizada para autenticação e não repúdio, o conceito de que a autenticidade das informações não pode ser negada.

---

**Origens da Hashing**

As funções de hash existem desde os primeiros dias da computação e foram originalmente criadas como uma maneira de pesquisar rapidamente dados. Desde o início, esses algoritmos foram projetados para representar dados de qualquer tamanho como valores pequenos e fixos, ou "digests". Usando uma tabela de hash, uma estrutura de dados usada para armazenar e referenciar valores de hash, esses valores pequenos se tornaram uma maneira mais segura e eficiente para os computadores referenciarem dados.

Uma das primeiras funções de hash é o Message Digest 5, mais comumente conhecido como MD5. O Professor Ronald Rivest do Instituto de Tecnologia de Massachusetts (MIT) desenvolveu o MD5 no início da década de 1990 como uma forma de verificar se um arquivo enviado por uma rede correspondia ao seu arquivo de origem.

Geralmente, quanto mais longo o valor hash, mais seguro ele é. Não demorou muito após a criação do MD5 para que os profissionais de segurança descobrissem que digestos de 128 bits resultavam em uma grande vulnerabilidade.

---

**Colisões de Hash**

Uma das falhas no MD5 acontece ser uma característica de todas as funções de hash. Algoritmos de hash mapeiam qualquer entrada, independentemente do seu comprimento, em um valor de tamanho fixo de letras e números. Qual é o problema? Embora existam uma quantidade infinita de entradas possíveis, há apenas um conjunto finito de saídas disponíveis!

Os valores MD5 são limitados a 32 caracteres de comprimento. Devido ao tamanho de saída limitado, o algoritmo é considerado vulnerável a colisões de hash, uma instância em que diferentes entradas produzem o mesmo valor hash. Como os hashes são usados para autenticação, uma colisão de hash é semelhante a copiar a identidade de alguém. Atacantes podem realizar ataques de colisão para se passar fraudulentamente por dados autênticos.

---

**Hashing da Próxima Geração**

Para evitar o risco de colisões de hash, foram necessárias funções que gerassem valores mais longos. As deficiências do MD5 deram origem a um novo grupo de funções conhecido como Algoritmos Seguros de Hashing, ou SHAs.

O Instituto Nacional de Padrões e Tecnologia (NIST) aprova cada um desses algoritmos. Os números ao lado de cada função SHA indicam o tamanho de seu valor de hash em bits. Exceto pelo SHA-1, que produz um digest de 160 bits, esses algoritmos são considerados resistentes a colisões. No entanto, isso não os torna invulneráveis a outros exploits.

Cinco funções compõem a família de algoritmos SHA:

- SHA-1
- SHA-224
- SHA-256
- SHA-384
- SHA-512

---

**Armazenamento Seguro de Senhas**

Senhas são normalmente armazenadas em um banco de dados, onde são associadas a um nome de usuário. O servidor recebe uma solicitação de autenticação que contém as credenciais fornecidas pelo usuário. Em seguida, ele procura o nome de usuário no banco de dados e compara com a senha fornecida, verificando se coincide antes de conceder acesso.

Este é um sistema seguro, a menos que um atacante ganhe acesso ao banco de dados de usuários. Se as senhas forem armazenadas em texto simples, um atacante pode roubar essas informações e usá-las para acessar recursos da empresa. O hashing adiciona uma camada adicional de segurança. Como os valores de hash não podem ser revertidos, um atacante não seria capaz de roubar as credenciais de login se conseguisse acessar o banco de dados.

---

**Tabelas de Arco-Íris**

Uma tabela de arco-íris é um arquivo de valores de hash pré-gerados e seus textos correspondentes em plano. Elas são como dicionários de senhas fracas. Atacantes capazes de obter o banco de dados de senhas de uma organização podem usar uma tabela de arco-íris para compará-las com todos os valores possíveis.

Adicionando um "sal"

Funções com digestos maiores são menos vulneráveis a colisões e ataques de tabela de arco-íris. Mas, como você está aprendendo, nenhum controle de segurança é perfeito.

O "salting" é uma salvaguarda adicional usada para fortalecer funções de hash. Um "sal" é uma sequência aleatória de caracteres que é adicionada aos dados antes de serem hash. Os caracteres adicionais produzem um valor de hash mais único, tornando os dados salgados resistentes a ataques de tabela de arco-íris.

Por exemplo, um banco de dados contendo senhas pode ter várias entradas hash para a senha "senha". Se essas senhas fossem todas salgadas, cada entrada seria completamente diferente. Isso significa que um atacante usando uma tabela de arco-íris seria incapaz de encontrar valores correspondentes para "senha" no banco de dados.

---

**Conclusões Principais**

Profissionais de segurança frequentemente usam hashing como uma ferramenta para validar a integridade de arquivos de programas, documentos e outros tipos de dados. Outra maneira de usá-lo é reduzir as chances de uma violação de dados. Como você aprendeu, nem todas as funções de hash fornecem o mesmo nível de proteção. Ataques de tabela de arco-íris são mais propensos a funcionar contra algoritmos que geram chaves mais curtas, como o MD5. Muitas empresas de pequeno e médio porte ainda dependem do MD5 para proteger dados sensíveis. Conhecer algoritmos alternativos e o uso de "salting" o prepara melhor para fazer recomendações de segurança impactantes.
