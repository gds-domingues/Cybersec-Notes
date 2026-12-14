---
tipo: curso
notion_id: 1c3b843c69aa8183b887c602b202cffc
fonte_url: https://app.notion.com/p/1c3b843c69aa8183b887c602b202cffc
titulo_original: Fortify against brute force cyber attacks
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
- Google Cybersecurity Certificate
- Assets, Threats, and Vulnerabilities V
- Module III
tags_originais: []
ultima_edicao_origem: '2025-03-27T17:39:00.841Z'
tags:
- area/engenharia-de-deteccao-e-threat-hunting
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/avaliacao-de-exposicao
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Google Cybersecurity Certificate/Assets, Threats, and Vulnerabilities V/Module III/Fortify against brute force cyber attacks 1c3b843c69aa8183b887c602b202cffc.md
cobertura_conteudo: completa
responsavel: gds_area_16
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
areas_de_origem:
- 08 - Segurança de aplicações e produtos
papel_estudo: aula
curso: Google Cybersecurity Certificate
modulo: 05 - Ativos e ameaças · Módulo III
areas_relacionadas:
- area/seguranca-de-aplicacoes-e-produtos
---
# Fortify against brute force cyber attacks

[[16 - Engenharia de detecção e threat hunting/Cursos/Google Cybersecurity/00 - Curso - Google Cybersecurity Certificate#05 - Ativos e ameaças · Módulo III|Google Cybersecurity Certificate]]  ·  [[08 - Segurança de aplicações e produtos/Mapa - Segurança de aplicações e produtos|Segurança de aplicações e produtos]]

**Usernames e Senhas: Defendendo-se Contra Ataques de Força Bruta**

**Introdução**

Nomes de usuário e senhas são um dos controles de segurança mais comuns e importantes em uso hoje. Eles são como a fechadura de porta que as organizações usam para restringir o acesso às suas redes, serviços e dados. Mas um grande problema ao depender de credenciais de login como uma linha de defesa crítica é que elas são vulneráveis a serem roubadas e adivinhadas por atacantes.

---

**Uma Questão de Tentativa e Erro**

Uma maneira de abrir uma fechadura fechada é tentar o maior número possível de combinações. Ameaçadores às vezes usam táticas semelhantes para obter acesso a um aplicativo ou rede.

Atacantes usam várias táticas para entrar em um sistema:

1. **Ataques simples de força bruta:** uma abordagem em que os atacantes adivinham as credenciais de login de um usuário. Eles podem fazer isso inserindo qualquer combinação de nome de usuário e senha que conseguirem pensar até encontrar uma que funcione.
2. **Ataques de dicionário:** uma técnica semelhante, exceto que, nesses casos, os atacantes usam uma lista de credenciais comumente usadas para acessar um sistema. Essa lista é semelhante a combinar uma definição a uma palavra em um dicionário.
3. **Ataques de força bruta reversa:** são semelhantes aos ataques de dicionário, exceto que começam com uma única credencial e a testam em vários sistemas até encontrar uma correspondência.
4. **Preenchimento de credenciais:** é uma tática em que os atacantes usam credenciais de login roubadas de violações de dados anteriores para acessar contas de usuário em outra organização. Um tipo especializado de preenchimento de credenciais é chamado de "pass the hash". Esses ataques reutilizam credenciais roubadas e não salgadas para enganar um sistema de autenticação a criar uma nova sessão de usuário autenticada na rede.
    
    *Observação: Além das credenciais de acesso, informações criptografadas às vezes podem ser submetidas a força bruta usando uma técnica conhecida como pesquisa exaustiva de chave.*
    

Cada um desses métodos envolve muita tentativa e erro. Forçar a entrada em um sistema pode ser um processo tedioso e demorado, especialmente quando é feito manualmente. É por isso que os ameaçadores frequentemente usam ferramentas para realizar seus ataques.

---

**Ferramentas do Ofício**

Existem muitas combinações que podem ser usadas para criar um único conjunto de credenciais de login. O número de caracteres, letras e números que podem ser misturados é verdadeiramente incrível. Feito manualmente, alguém poderia levar anos para tentar todas as combinações possíveis.

Em vez de dedicar o tempo para fazer isso, os atacantes frequentemente usam software para realizar o trabalho de adivinhação por eles. Aqui estão algumas ferramentas comuns de força bruta:

1. **Aircrack-ng**
2. **Hashcat**
3. **John the Ripper**
4. **Ophcrack**
5. **THC Hydra**

Às vezes, profissionais de segurança usam essas ferramentas para testar e analisar seus próprios sistemas. Elas servem a propósitos diferentes. Por exemplo, você pode usar o Aircrack-ng para testar uma rede Wi-Fi em busca de vulnerabilidades a ataques de força bruta.

---

**Medidas Preventivas**

Organizações defendem-se contra ataques de força bruta com uma combinação de controles técnicos e gerenciais. Cada um torna menos provável a quebra de sistemas de defesa por força bruta:

1. **Hashing e Salting**
2. **Autenticação Multifator (MFA)**
3. **CAPTCHA**
4. **Políticas de Senhas**

**Hashing e Salting**

Hashing converte informações em um valor único que pode então ser usado para determinar sua integridade. Salting é uma salvaguarda adicional usada para fortalecer funções hash. Ele funciona adicionando caracteres aleatórios aos dados, como senhas. Isso aumenta o comprimento e a complexidade dos valores de hash, tornando-os mais difíceis de serem quebrados por força bruta e menos suscetíveis a ataques de dicionário.

**Autenticação Multifator (MFA)**

A autenticação multifator (MFA) é uma medida de segurança que exige que um usuário verifique sua identidade de duas ou mais maneiras para acessar um sistema ou rede. MFA é uma abordagem em camadas para proteger informações. MFA limita as chances de ataques de força bruta, pois é improvável que usuários não autorizados atendam a cada requisito de autenticação, mesmo que uma credencial seja comprometida.

**CAPTCHA**

CAPTCHA significa Teste de Turing Público Totalmente Automatizado para Diferenciar Computadores e Humanos. É conhecido como um sistema de autenticação de desafio e resposta. CAPTCHA pede aos usuários que completem um teste simples para provar que são humanos e não software tentando força bruta em uma senha.

Existem dois tipos comuns de testes CAPTCHA. Um embaralha e distorce uma sequência aleatória de letras e/ou números e pede aos usuários que os insiram em uma caixa de texto. O outro teste pede aos usuários que correspondam imagens a uma palavra gerada aleatoriamente. Você provavelmente teve que passar por um teste CAPTCHA ao acessar um serviço da web que contenha informações sensíveis, como uma conta bancária online.

**Política de Senhas**

Organizações usam esses controles gerenciais para padronizar boas práticas de senha em seus negócios. Por exemplo, uma dessas políticas pode exigir que os usuários criem senhas com pelo menos 8 caracteres de comprimento e apresentem uma letra, número e símbolo. Outros requisitos comuns podem incluir políticas de bloqueio de senha. Por exemplo, um bloqueio de senha pode limitar o número de tentativas de login antes que o acesso a uma conta seja suspenso e exigir que os usuários criem senhas novas e únicas após um certo período de tempo.

O objetivo de cada um desses requisitos é criar mais combinações possíveis de senhas. Isso prolonga o tempo necessário para um atacante encontrar uma que funcione. O documento Publicação Especial 800-63B do Instituto Nacional de Padrões e Tecnologia (NIST) fornece orientações detalhadas que as organizações podem consultar ao criar suas próprias políticas de senha.

---

**Conclusões Importantes**

Ataques de força bruta são maneiras simples, porém confiáveis, de obter acesso não autorizado a sistemas. Geralmente, quanto mais forte for uma senha, mais resiliente ela é para ser quebrada. Como profissional de segurança, você pode se encontrar usando as ferramentas descritas acima para testar a segurança dos sistemas de sua organização. Reconhecer as táticas e ferramentas usadas para conduzir um ataque de força bruta é o primeiro passo para impedir os atacantes.
