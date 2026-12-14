---
tipo: curso
notion_id: 1c3b843c69aa81d3af84dc7efecf7112
fonte_url: https://app.notion.com/p/1c3b843c69aa81d3af84dc7efecf7112
titulo_original: ' Public Vulnerabilities'
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
- Bug Bounty Course
- Bug Bounty Hunter Courses Notes
- Introduction to Web Applications
- Intro Web Application Notes
tags_originais:
- Back End Vulnerabilities
ultima_edicao_origem: '2025-03-27T17:42:17.390Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/avaliacao-de-exposicao
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/Introduction to Web Applications/Intro Web Application Notes/Public Vulnerabilities 1c3b843c69aa81d3af84dc7efecf7112.md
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
modulo: Introduction to Web Applications
areas_relacionadas:
- area/seguranca-de-aplicacoes-e-produtos
---
# Public Vulnerabilities

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#Introduction to Web Applications|Bug Bounty Course]]  ·  [[08 - Segurança de aplicações e produtos/Mapa - Segurança de aplicações e produtos|Segurança de aplicações e produtos]]

Tags: Back End Vulnerabilities
Página: 16

As vulnerabilidades mais críticas nos componentes do back-end são aquelas que podem ser atacadas externamente e podem ser aproveitadas para assumir o controle sobre o servidor do back-end sem precisar de acesso local a esse servidor (ou seja, teste de penetração externo). Essas vulnerabilidades geralmente são causadas por erros de codificação durante o desenvolvimento dos componentes do back-end de uma aplicação web. Portanto, há uma ampla variedade de tipos de vulnerabilidades nesta área, que vão desde vulnerabilidades básicas que podem ser exploradas com relativa facilidade até vulnerabilidades sofisticadas que exigem um conhecimento profundo de toda a aplicação web.

CVE Públicos
Como muitas organizações implantam aplicações web que são usadas publicamente, como aplicações web de código aberto e proprietárias, essas aplicações web tendem a ser testadas por muitas organizações e especialistas em todo o mundo. Isso leva à descoberta frequente de um grande número de vulnerabilidades, a maioria das quais é corrigida e depois compartilhada publicamente e atribuída a um registro e pontuação CVE (Vulnerabilidades e Exposições Comuns).

Muitos testadores de penetração também criam exploits de prova de conceito para testar se uma determinada vulnerabilidade pública pode ser explorada e geralmente disponibilizam esses exploits para uso público, para fins de teste e educacionais. Isso torna a busca por exploits públicos o primeiro passo que devemos seguir para aplicações web.

Dica: O primeiro passo é identificar a versão da aplicação web. Isso pode ser encontrado em muitos locais, como o código-fonte da aplicação web. Para aplicações web de código aberto, podemos verificar o repositório da aplicação web e identificar onde o número da versão é mostrado (por exemplo, na página (version.php)), e então verificar a mesma página em nossa aplicação web alvo para confirmar.

Depois de identificarmos a versão da aplicação web, podemos pesquisar no Google por exploits públicos para esta versão da aplicação web. Também podemos utilizar bancos de dados de exploits online, como Exploit DB, Rapid7 DB ou Vulnerability Lab. O exemplo a seguir mostra uma pesquisa por exploits públicos do WordPress no Rapid7 DB:

[https://www.rapid7.com/db/?q=wordpress&type=nexpose](https://www.rapid7.com/db/?q=wordpress&type=nexpose)

Normalmente, estaríamos interessados em exploits com uma pontuação CVE de 8-10 ou exploits que levem à Execução de Código Remoto. Outros tipos de exploits públicos também devem ser considerados se nenhum dos acima estiver disponível.

Além disso, essas vulnerabilidades não são exclusivas de aplicações web e se aplicam a componentes utilizados pela aplicação web. Se uma aplicação web usar componentes externos (por exemplo, um plugin), também devemos procurar vulnerabilidades para esses componentes externos.

Sistema Comum de Pontuação de Vulnerabilidade (CVSS)
O Sistema Comum de Pontuação de Vulnerabilidade (CVSS) é um padrão da indústria de código aberto para avaliar a gravidade das vulnerabilidades de segurança. Este sistema de pontuação é frequentemente usado como uma medida padrão para organizações e governos que precisam produzir pontuações de gravidade precisas e consistentes para as vulnerabilidades de seus sistemas. Isso ajuda na priorização de recursos e na resposta a uma determinada ameaça.

As pontuações do CVSS são baseadas em uma fórmula que usa várias métricas: Base, Temporal e Ambiental. Ao calcular a gravidade de uma vulnerabilidade usando o CVSS, as métricas Base produzem uma pontuação variando de 0 a 10, modificada pela aplicação de métricas Temporal e Ambiental. O Banco de Dados Nacional de Vulnerabilidades (NVD) fornece pontuações CVSS para quase todas as vulnerabilidades conhecidas e divulgadas publicamente. No momento, o NVD fornece apenas pontuações Base com base nas características inerentes de uma determinada vulnerabilidade. Os sistemas de pontuação atuais em vigor são CVSS v2 e CVSS v3. Existem várias diferenças entre os sistemas v2 e v3, principalmente mudanças nos grupos Base e Ambiental para considerar métricas adicionais. Mais informações sobre as diferenças entre os dois sistemas de pontuação podem ser encontradas aqui.

As classificações de pontuação do CVSS diferem ligeiramente entre V2 e V3, como pode ser visto nas tabelas a seguir:

| **CVSS V2.0 Ratings** |  |
| --- | --- |
| **Severity** | **Base Score Range** |
| Low | 0.0-3.9 |
| Medium | 4.0-6.9 |
| High | 7.0-10.0 |

| **CVSS V3.0 Ratings** |  |
| --- | --- |
| **Severity** | **Base Score Range** |
| None | 0.0 |
| Low | 0.1-3.9 |
| Medium | 4.0-6.9 |
| High | 7.0-8.9 |
| Critical | 9.0-10.0 |

O NVD não leva em consideração as métricas Temporal e Ambiental porque a primeira pode mudar ao longo do tempo devido a eventos externos. A última é uma métrica personalizada baseada no impacto potencial da vulnerabilidade em uma determinada organização. O NVD fornece um calculador CVSS v2 e um calculador CVSS v3 que as organizações podem usar para considerar o risco adicional dos dados Temporal e Ambiental únicos para elas. Os calculadores são muito interativos e podem ser usados para ajustar a pontuação CVSS ao nosso ambiente. Podemos mover sobre cada métrica para ler mais sobre ela e determinar exatamente como ela se aplica à nossa organização. Abaixo está um exemplo da visualização do calculador CVSS v3:

![[99 - Anexos/GDS Defence/attachments/19bb70c1-780f-4c77-9f23-5dc647f52749/Untitled.png]]

Brinque com o calculador CVSS e veja como as várias métricas podem ser ajustadas para chegar a uma determinada pontuação. Analise alguns CVEs e tente chegar à mesma pontuação CVSS. Como a pontuação CVSS muda quando você aplica métricas Temporal e Ambiental? Este guia prático é extremamente útil para entender V2 e V3 e como usar os calculadores para chegar a uma determinada pontuação.

Vulnerabilidades do Servidor do Back-end
Assim como as vulnerabilidades públicas para aplicações web, também devemos considerar a procura de vulnerabilidades para outros componentes do back-end, como o servidor do back-end ou o servidor web.

As vulnerabilidades mais críticas para os componentes do back-end são encontradas nos servidores web, pois são acessíveis publicamente sobre o protocolo TCP. Um exemplo de uma vulnerabilidade bem conhecida do servidor web é o Shell-Shock, que afetou os servidores web Apache lançados durante e antes de 2014 e utilizava solicitações HTTP para obter controle remoto sobre o servidor do back-end.

Quanto às vulnerabilidades no servidor do back-end ou no banco de dados, elas geralmente são utilizadas após obter acesso local ao servidor do back-end ou à rede do back-end, que pode ser obtido por meio de vulnerabilidades externas ou durante testes de penetração internos. Geralmente, são usadas para obter acesso privilegiado elevado no servidor do back-end ou na rede do back-end ou obter controle sobre outros servidores dentro da mesma rede.

Embora não sejam diretamente exploráveis externamente, essas vulnerabilidades ainda são críticas e precisam ser corrigidas para proteger toda a aplicação web de ser comprometida.
