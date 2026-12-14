---
tipo: curso
notion_id: 1c3b843c69aa81ca989cf92ab3747b42
fonte_url: https://app.notion.com/p/1c3b843c69aa81ca989cf92ab3747b42
titulo_original: Symmetric and asymmetric encryption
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
- tema/criptografia
- estudo/aula
estado_importacao: integral
cobertura_conteudo: completa
responsavel: gds_area_16
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
areas_de_origem:
- 07 - Criptografia e confiança digital
papel_estudo: aula
curso: Google Cybersecurity Certificate
modulo: 05 - Ativos e ameaças · Módulo II
areas_relacionadas:
- area/criptografia-e-confianca-digital
---
# Symmetric and asymmetric encryption

[[16 - Engenharia de detecção e threat hunting/Cursos/Google Cybersecurity/00 - Curso - Google Cybersecurity Certificate#05 - Ativos e ameaças · Módulo II|Google Cybersecurity Certificate]]  ·  [[07 - Criptografia e confiança digital/Mapa - Criptografia e confiança digital|Criptografia e confiança digital]]

<b>Fundamentos da Criptografia: Protegendo Informações Digitais</b>

Anteriormente, você aprendeu os seguintes termos:

- <b>Criptografia:</b> O processo de converter dados de um formato legível para um formato codificado.
- <b>Infraestrutura de Chave Pública (PKI):</b> Um framework de criptografia que assegura a troca de informações online.
- <b>Cifra:</b> Um algoritmo que criptografa informações.

Toda informação digital merece ser mantida privada, segura e protegida. A criptografia é uma chave para isso! Ela é útil para transformar informações em uma forma que destinatários não autorizados não possam entender. Nesta leitura, você comparará criptografia simétrica e assimétrica e aprenderá sobre alguns algoritmos conhecidos para cada uma.

---

<b>Tipos de Criptografia</b>

Existem dois tipos principais de criptografia:

- <b>Criptografia Simétrica:</b> É o uso de uma única chave secreta para trocar informações. Por utilizar uma chave tanto para criptografia quanto para descriptografia, o remetente e o destinatário devem conhecer a chave secreta para bloquear ou desbloquear a cifra.
- <b>Criptografia Assimétrica:</b> É o uso de um par de chaves pública e privada para criptografia e descriptografia de dados. Ela utiliza duas chaves separadas: uma chave pública e uma chave privada. A chave pública é usada para criptografar dados, e a chave privada os descriptografa. A chave privada é fornecida apenas a usuários com acesso autorizado.

---

<b>A Importância do Tamanho da Chave</b>

Cifras são vulneráveis a ataques de força bruta, que usam um processo de tentativa e erro para descobrir informações privadas. Essa tática é equivalente digitalmente a tentar cada número em uma combinação para encontrar o certo. Na criptografia moderna, comprimentos de chave mais longos são considerados mais seguros. Comprimentos de chave mais longos significam mais possibilidades que um atacante precisa tentar para desbloquear uma cifra.

Uma desvantagem de ter chaves de criptografia longas é o tempo de processamento mais lento. Embora comprimentos de chave curtos geralmente sejam menos seguros, eles são muito mais rápidos para computar. Proporcionar comunicação rápida de dados online mantendo as informações seguras é um ato delicado de equilíbrio.

---

<b>Algoritmos Aprovados</b>

Muitas aplicações web utilizam uma combinação de criptografia simétrica e assimétrica. É assim que equilibram a experiência do usuário com a segurança da informação. Como analista, você deve estar ciente dos algoritmos mais amplamente utilizados.

<b>Algoritmos Simétricos</b>

- <b>Triple DES (3DES):</b> Conhecido como cifra de bloco devido à forma como converte texto simples em texto cifrado em "blocos". Tem origens no Padrão de Criptografia de Dados (DES), desenvolvido no início da década de 1970. O DES foi um dos primeiros algoritmos de criptografia simétrica que gerava chaves de 64 bits. Como você pode imaginar, o Triple DES gera chaves que têm 192 bits, ou três vezes mais longas. Apesar das chaves mais longas, muitas organizações estão abandonando o Triple DES devido a limitações na quantidade de dados que podem ser criptografados. No entanto, o Triple DES provavelmente continuará a ser usado por razões de compatibilidade retroativa.
- <b>Padrão de Criptografia Avançado (AES):</b> É um dos algoritmos simétricos mais seguros atualmente. O AES gera chaves de 128, 192 ou 256 bits. Chaves criptográficas desse tamanho são consideradas seguras contra ataques de força bruta. Estima-se que quebrar uma chave AES de 128 bits levaria bilhões de anos em um computador moderno!

<b>Algoritmos Assimétricos</b>

- <b>Rivest Shamir Adleman (RSA):</b> Leva o nome de seus três criadores, que o desenvolveram enquanto estavam no Instituto de Tecnologia de Massachusetts (MIT). O RSA é um dos primeiros algoritmos de criptografia assimétrica que produz um par de chaves pública e privada. Algoritmos assimétricos, como o RSA, produzem comprimentos de chave ainda maiores. Em parte, isso se deve ao fato de que essas funções estão criando duas chaves. Os tamanhos das chaves RSA são de 1.024, 2.048 ou 4.096 bits. O RSA é usado principalmente para proteger dados altamente sensíveis.
- <b>Algoritmo de Assinatura Digital (DSA):</b> É um algoritmo assimétrico padrão introduzido pelo NIST no início da década de 1990. O DSA também gera comprimentos de chave de 2.048 bits. Este algoritmo é amplamente utilizado hoje como complemento ao RSA em infraestrutura de chave pública.

---

<b>Geração de Chaves</b>

Esses algoritmos devem ser implementados quando uma organização escolhe proteger seus dados. Uma maneira de fazer isso é usando o OpenSSL, que é uma ferramenta de linha de comando de código aberto que pode ser usada para gerar chaves pública e privada. O OpenSSL é comumente usado por computadores para verificar certificados digitais que são trocados como parte da infraestrutura de chave pública.

<i>Nota: OpenSSL é apenas uma opção. Existem várias outras disponíveis que podem gerar chaves com qualquer um desses algoritmos comuns.</i>

No início de 2014, o OpenSSL divulgou uma vulnerabilidade, conhecida como o<br />Heartbleed bug<br />, que expôs dados sensíveis na memória de sites e aplicativos. Embora versões desatualizadas do OpenSSL ainda estejam disponíveis, o Heartbleed bug foi corrigido mais tarde naquele ano (2014). Muitas empresas hoje usam versões seguras do OpenSSL para gerar chaves pública e privada, demonstrando a importância do uso de software atualizado.

---

<b>Obscuridade não é Segurança</b>

No mundo da criptografia, uma cifra deve ser comprovadamente inviolável antes de afirmar que é segura. De acordo com<br />o princípio de Kerckhoffs<br />, a criptografia deve ser projetada de tal forma que todos os detalhes de um algoritmo - exceto a chave privada - devem ser conhecíveis sem sacrificar sua segurança. Por exemplo, você pode acessar todos os detalhes sobre como funciona a criptografia AES online e ainda assim ela é inquebrável.

Ocasionalmente, organizações implementam seus próprios algoritmos de criptografia personalizados. Houve casos em que esses sistemas criptográficos secretos foram rapidamente quebrados após serem tornados públicos.

<i>Pro dica:</i> Um sistema criptográfico não deve ser considerado seguro se exigir sigilo sobre como funciona.

---

<b>A Criptografia Está em Todos os Lugares</b>

Empresas utilizam tanto criptografia simétrica quanto assimétrica. Elas frequentemente trabalham em conjunto, equilibrando segurança com experiência do usuário.

Por exemplo, websites tendem a usar criptografia assimétrica para proteger pequenos blocos de dados importantes. Nomes de usuários e senhas geralmente são protegidos com criptografia assimétrica durante o processamento de solicitações de login. Uma vez que um usuário ganha acesso, o restante de sua sessão na web frequentemente muda para usar criptografia simétrica por sua velocidade.

O uso de criptografia de dados assim está se tornando cada vez mais necessário por lei. Regulamentações como o Padrão Federal de Processamento de Informações (FIPS 140-3) e o Regulamento Geral de Proteção de Dados (GDPR) delineiam como os dados devem ser coletados, usados e manipulados. Alcançar a conformidade com qualquer uma das regulamentações é fundamental para demonstrar a parceiros comerciais e governos que os dados do cliente são tratados de maneira responsável.

---

<b>Principais Conclusões</b>

Conhecer os fundamentos da criptografia é importante para todos os profissionais de segurança. A criptografia simétrica depende de uma única chave secreta para proteger dados. Por outro lado, a assimétrica usa um par de chaves pública e privada. Seus algoritmos de criptografia criam diferentes tamanhos de chave. Ambos os tipos de criptografia são usados para atender regulamentações de conformidade e proteger dados online.

[Original no Notion](https://app.notion.com/p/1c3b843c69aa81ca989cf92ab3747b42)
