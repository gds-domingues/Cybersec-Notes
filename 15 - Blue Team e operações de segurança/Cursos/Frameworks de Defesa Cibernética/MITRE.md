---
tipo: curso
notion_id: 1c3b843c69aa81d9b292d525339906cb
fonte_url: https://app.notion.com/p/1c3b843c69aa81d9b292d525339906cb
titulo_original: MITRE
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
- Frameworks de Defesa Cibernética
- Tópicos
tags_originais:
- Framwork
ultima_edicao_origem: '2025-03-27T17:47:12.837Z'
tags:
- area/blue-team-e-operacoes-de-seguranca
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/inteligencia-de-ameacas
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Frameworks de Defesa Cibernética/Tópicos/MITRE 1c3b843c69aa81d9b292d525339906cb.md
cobertura_conteudo: completa
responsavel: gds_area_15
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Validar fontes e versões atuais dos frameworks e consolidar as cópias duplicadas após reconciliar IDs e links.
notion_ids_associados:
- 1c3b843c69aa811e91d4e4e5234ce184
fontes_associadas:
- https://app.notion.com/p/1c3b843c69aa811e91d4e4e5234ce184
caminhos_notion_associados:
- GDS Defence / Cursos / 30 Dias de CyberSec / Frameworks defensivos
areas_de_origem:
- 18 - Inteligência de ameaças e OSINT
cursos_associados:
- 30 Dias de CyberSec
papel_estudo: aula
curso: Frameworks de Defesa Cibernética
modulo: Aulas e materiais
areas_relacionadas:
- area/inteligencia-de-ameacas-e-osint
---
# MITRE

[[15 - Blue Team e operações de segurança/Cursos/Frameworks de Defesa Cibernética/00 - Curso - Frameworks de Defesa Cibernética#Aulas e materiais|Frameworks de Defesa Cibernética]]  ·  [[18 - Inteligência de ameaças e OSINT/Mapa - Inteligência de ameaças e OSINT|Inteligência de ameaças e OSINT]]

Também em [[01 - Fundamentos de segurança/Cursos/30 Dias de CyberSec/00 - Curso - 30 Dias de CyberSec|30 Dias de CyberSec]]

Tags: Framwork

# Introdução

Para aqueles que são novos no campo da cibersegurança, você provavelmente nunca ouviu falar da MITRE. Aqueles de nós que já estamos por aqui podem associar a MITRE apenas à lista de CVEs (Vulnerabilidades e Exposições Comuns), que é um recurso que você provavelmente verifica ao procurar por um exploit para uma vulnerabilidade específica. No entanto, a MITRE pesquisa em muitas áreas além da cibersegurança, visando a "segurança, estabilidade e bem-estar de nossa nação." Essas áreas incluem inteligência artificial, informática em saúde, segurança espacial, entre outras.

Do site Mitre.org: "Na MITRE, resolvemos problemas para um mundo mais seguro. Através de nossos centros de P&D financiados pelo governo e parcerias público-privadas, trabalhamos em todo o governo para enfrentar os desafios à segurança, estabilidade e bem-estar de nossa nação."

Neste ambiente, focaremos em outros projetos/pesquisas que a MITRE Corporation, uma organização sem fins lucrativos baseada nos EUA, criou para a comunidade de cibersegurança, especificamente:

- **Framework ATT&CK® (Táticas, Técnicas e Conhecimento Comum de Ameaças)**
- **CAR (Repositório de Análises Cibernéticas)**
- **ENGAGE (desculpe, não é um acrônimo elaborado)**
- **D3FEND (Detecção, Negação e Interrupção: Estrutura para Fortalecer a Defesa em Rede)**
- **AEP (Planos de Emulação ATT&CK)**

# Basic Terminology

Antes de mergulharmos no assunto, vamos discutir brevemente alguns termos que você ouvirá frequentemente ao lidar com o framework, inteligência de ameaças, etc.

**APT** é um acrônimo para Ameaça Persistente Avançada. Isso pode ser considerado um time/grupo (grupo de ameaça) ou até mesmo um país (grupo de estado-nação) que realiza ataques de longo prazo contra organizações e/ou países. O termo "avançado" pode ser enganoso, pois tende a nos fazer acreditar que cada grupo APT possui alguma superarma, ou seja, um exploit de zero-day, que utilizam. Essa não é a realidade. Como veremos mais adiante, as técnicas que esses grupos APT usam são bastante comuns e podem ser detectadas com as implementações corretas em vigor. Você pode visualizar a lista atual de grupos APT da FireEye aqui.

**TTP** é um acrônimo para Táticas, Técnicas e Procedimentos, mas o que cada um desses termos significa?

- **Tática** é o objetivo ou meta do adversário.
- **Técnica** é como o adversário alcança o objetivo ou meta.
- **Procedimento** é como a técnica é executada.

Se isso não estiver muito claro agora, não se preocupe. Esperamos que, à medida que você progredir por cada seção, os TTPs façam mais sentido.

# ATT&CK® Framework

O que é o framework ATT&CK®? De acordo com o site, "MITRE ATT&CK® é uma base de conhecimento acessível globalmente sobre táticas e técnicas de adversários, baseada em observações do mundo real." Em 2013, a MITRE começou a abordar a necessidade de registrar e documentar TTPs (Táticas, Técnicas e Procedimentos) comuns que grupos APT (Ameaças Persistentes Avançadas) usavam contra redes empresariais do Windows. Isso começou com um projeto interno conhecido como FMX (Fort Meade Experiment). Dentro deste projeto, profissionais de segurança selecionados foram encarregados de emular TTPs adversariais contra uma rede, e dados foram coletados a partir dos ataques a essa rede. Os dados reunidos ajudaram a construir as primeiras partes do que conhecemos hoje como o framework ATT&CK®.

O framework ATT&CK® cresceu e se expandiu ao longo dos anos. Uma expansão notável foi que o framework inicialmente focava exclusivamente na plataforma Windows, mas se expandiu para cobrir outras plataformas, como macOS e Linux. O framework é amplamente contribuído por muitas fontes, como pesquisadores de segurança e relatórios de inteligência de ameaças. Vale ressaltar que essa não é apenas uma ferramenta para equipes de defesa (blue teamers); a ferramenta também é útil para equipes de ataque (red teamers).

Se você ainda não fez isso, navegue até o site do ATT&CK®.

Dirija sua atenção para a parte inferior da página para visualizar a Matriz ATT&CK® para Empresas. Na parte superior da matriz, há 14 categorias. Cada categoria contém as técnicas que um adversário pode usar para executar a tática. As categorias cobrem as sete etapas do Ciclo de Vida de um Ataque Cibernético (crédito à Lockheed Martin pelo Cyber Kill Chain).

![](https://assets.tryhackme.com/additional/mitrev2/t3-attackv11.png)

(ATT&CK Matrix v11.2)

Sob Acesso Inicial, há 9 técnicas. Algumas das técnicas possuem sub-técnicas, como Phishing.

![](https://assets.tryhackme.com/additional/mitre/attack2.png)

Se clicarmos na barra cinza à direita, uma nova camada aparece listando as sub-técnicas.

![](https://assets.tryhackme.com/additional/mitre/attack3.png)

Para entender melhor essa técnica e suas sub-técnicas associadas, clique em Phishing.

Fomos direcionados a uma página dedicada à técnica conhecida como Phishing e todas as informações relacionadas à técnica, como uma breve descrição, Exemplos de Procedimentos e Mitigações.

![](https://assets.tryhackme.com/additional/mitre/attack4.png)

Você também pode usar o recurso de Busca para recuperar todas as informações associadas a uma técnica, sub-técnica e/ou grupo específicos.

![](https://assets.tryhackme.com/additional/mitre/attack5.png)

Por último, os mesmos dados podem ser visualizados por meio do MITRE ATT&CK® Navigator: "O ATT&CK® Navigator foi projetado para fornecer navegação básica e anotação das matrizes ATT&CK®, algo que as pessoas já estão fazendo hoje em ferramentas como o Excel. Nós o projetamos para ser simples e genérico - você pode usar o Navigator para visualizar sua cobertura defensiva, seu planejamento de equipe vermelha/azul, a frequência de técnicas detectadas ou qualquer outra coisa que você queira fazer."

Você pode acessar a visualização do Navigator ao visitar uma página de grupo ou ferramenta. O botão de Camadas do ATT&CK® Navigator estará disponível.

![](https://assets.tryhackme.com/additional/mitre/attack8.png)

No submenu, selecione "view.”

![](https://assets.tryhackme.com/additional/mitrev2/t3-attack-navigator.png)

Vamos nos familiarizar com essa ferramenta. Clique aqui para visualizar o ATT&CK® Navigator para Carbanak.

No canto superior esquerdo, há 3 conjuntos de controles: controles de seleção, controles de camada e controles de técnica. Eu encorajo você a inspecionar cada uma das opções em cada controle para se familiarizar com elas. O ponto de interrogação à direita fornecerá informações adicionais sobre o navigator.

![](https://assets.tryhackme.com/additional/mitrev2/t3-attack-navigator2.png)

Para resumir, podemos usar a Matriz ATT&CK para mapear um grupo de ameaça às suas táticas e técnicas. Existem vários métodos pelos quais a busca pode ser iniciada.

As perguntas abaixo ajudarão você a se familiarizar mais com o ATT&CK®. É recomendável começar a responder as perguntas a partir da página de Phishing. Observe que este link é para a versão 8 da Matriz ATT&CK.

# CAR Knowledge Base

A definição oficial do CAR é: "O Repositório de Análises Cibernéticas da MITRE (CAR) é uma base de conhecimento de análises desenvolvidas pela MITRE com base no modelo de adversário MITRE ATT&CK®. O CAR define um modelo de dados que é utilizado em suas representações em pseudocódigo, mas também inclui implementações direcionadas a ferramentas específicas (por exemplo, Splunk, EQL) em suas análises. Em relação à cobertura, o CAR é focado em fornecer um conjunto de análises validadas e bem explicadas, particularmente no que diz respeito à sua teoria de operação e justificativa."

Em vez de tentar explicar ainda mais o que é o CAR, vamos nos aprofundar. Com nosso conhecimento recém-adquirido da seção anterior, devemos nos sentir confortáveis e entender as informações que o CAR nos fornece.

Vamos começar nossa jornada revisando **CAR-2020-09-001: Tarefa Agendada - Acesso a Arquivos**.

Ao visitar a página, somos apresentados a uma breve descrição das análises e referências ao ATT&CK (técnica, sub-técnica e tática).

![](https://assets.tryhackme.com/additional/mitre/car1.png)

![](https://assets.tryhackme.com/additional/mitre/car2.png)

Estamos também fornecidos com um pseudocódigo e uma consulta sobre como pesquisar essa análise específica no Splunk. O pseudocódigo é uma maneira simples e legível por humanos de descrever um conjunto de instruções ou algoritmos que um programa ou sistema realizará.

![](https://assets.tryhackme.com/additional/mitre/car3.png)

Note a referência ao **Sysmon**. Se você não está familiarizado com o Sysmon, confira o ambiente do Sysmon.

Para tirar o máximo proveito do CAR, podemos visualizar a **Lista Completa de Análises** ou a camada do **CAR ATT&CK® Navigator** para ver todas as análises.

Full Analytic List

![](https://assets.tryhackme.com/additional/mitre/car4.png)

Na visualização da Lista Completa de Análises, podemos ver quais implementações estão disponíveis para qualquer análise dada em um único relance, junto com a plataforma de sistema operacional à qual se aplica.

CAR ATTACK Navigator

![](https://assets.tryhackme.com/additional/mitrev2/t4-car-navigator.png)

*(As técnicas destacadas em roxo são as análises atualmente no CAR)*

Vamos olhar para outra análise para ver uma implementação diferente: **CAR-2014-11-004: Sessões Remotas do PowerShell**.

Sob Implementações, é fornecido um pseudocódigo e uma versão EQL do pseudocódigo. **EQL** (pronunciado como "igual") é um acrônimo para **Event Query Language**. O EQL pode ser utilizado para consultar, analisar e organizar dados de eventos do Sysmon. Você pode ler mais sobre isso aqui.

![](https://assets.tryhackme.com/additional/mitrev2/t4-eql-pseudo.png)

Para resumir, o CAR é um excelente lugar para encontrar análises que nos levam além dos resumos de Mitigação e Detecção no framework ATT&CK®. Esta ferramenta não é um substituto para o ATT&CK®, mas um recurso adicional.

# MITRE Engage

# MITRE D3FEND

**D3FEND**

O que é esse recurso da MITRE? De acordo com o site do D3FEND, este recurso é "um gráfico de conhecimento de contramedidas de cibersegurança."

O D3FEND ainda está em beta e é financiado pela Diretoria de Cibersegurança da NSA.

**D3FEND** significa **Detecção, Negação e Interrupção: Estrutura para Fortalecer a Defesa em Rede**.

No momento da redação deste texto, existem 408 artefatos na matriz D3FEND. Veja a imagem abaixo.

![[99 - Anexos/GDS Defence/attachments/2d763862-bac0-48c7-b1ba-65af39ae0125/image.png]]

Vamos dar uma olhada rápida em um dos artefatos do D3FEND, como o **Arquivo Decoy**.

Como você pode ver, são fornecidas informações sobre qual é a técnica (definição), como a técnica funciona (como funciona), aspectos a considerar ao implementar a técnica (considerações) e como utilizar a técnica (exemplo).

Note que, assim como outros recursos da MITRE, você pode filtrar com base na matriz ATT&CK.

Como esse recurso está em beta e mudará significativamente nas futuras versões, não vamos passar muito tempo no D3FEND.

O objetivo desta tarefa é tornar você ciente desse recurso da MITRE e, esperançosamente, você o acompanhará à medida que ele amadurecer no futuro.

# ATT&CK® Emulation Plans

Se essas ferramentas fornecidas a nós pela MITRE não forem suficientes, sob a MITRE ENGENUITY, temos o CTID, a Biblioteca de Emulação de Adversários e os Planos de Emulação ATT&CK®.

### CTID

A MITRE formou uma organização chamada **Centro de Defesa Informada por Ameaças (CTID)**. Esta organização consiste em várias empresas e fornecedores de todo o mundo. Seu objetivo é conduzir pesquisas sobre ameaças cibernéticas e suas TTPs e compartilhar essa pesquisa para melhorar a defesa cibernética para todos.

Algumas das empresas e fornecedores que são participantes do CTID:

- AttackIQ (fundador)
- Verizon
- Microsoft (fundador)
- Red Canary (fundador)
- Splunk

De acordo com o site, "Juntamente com as organizações participantes, cultivamos soluções para um mundo mais seguro e avançamos na defesa informada por ameaças com software de código aberto, metodologias e frameworks. Ao expandir a base de conhecimento do MITRE ATT&CK, nosso trabalho amplia a compreensão global dos adversários cibernéticos e suas táticas, com o lançamento público de conjuntos de dados críticos para uma melhor compreensão do comportamento adversarial e seus movimentos."

### Biblioteca de Emulação de Adversários e Planos de Emulação ATT&CK®

A **Biblioteca de Emulação de Adversários** é uma biblioteca pública que torna os planos de emulação de adversários um recurso gratuito para equipes de defesa (blue teamers) e ataque (red teamers). A biblioteca e as emulações são uma contribuição do CTID. Existem vários Planos de Emulação ATT&CK® atualmente disponíveis: APT3, APT29 e FIN6. Os planos de emulação são um guia passo a passo sobre como imitar um grupo de ameaça específico. Se algum membro da C-Suite perguntar: "como nos sairíamos se a APT29 nos atacasse?" Isso pode ser facilmente respondido consultando os resultados da execução do plano de emulação.

# ATT&CK® and Threat Intelligence

**Inteligência de Ameaças (TI)** ou **Inteligência de Ameaças Cibernéticas (CTI)** é a informação, ou TTPs, atribuídas ao adversário. Ao utilizar a inteligência de ameaças, nós, como defensores, podemos tomar decisões mais informadas em relação à estratégia defensiva. Grandes corporações podem ter uma equipe interna cujo objetivo principal é reunir inteligência de ameaças para outras equipes dentro da organização, além de usar a inteligência de ameaças já disponível. Parte dessa inteligência pode ser de código aberto ou através de uma assinatura com um fornecedor, como a CrowdStrike. Em contraste, muitos defensores desempenham múltiplas funções dentro de algumas organizações, precisando tirar tempo de suas outras tarefas para se concentrar na inteligência de ameaças. Para atender a esse último grupo, trabalharemos em um cenário de uso do ATT&CK® para inteligência de ameaças. O objetivo da inteligência de ameaças é tornar a informação acionável.

### Cenário:

Você é um analista de segurança que trabalha no setor de aviação. Sua organização está movendo sua infraestrutura para a nuvem. Seu objetivo é usar a Matriz ATT&CK® para reunir inteligência de ameaças sobre grupos APT que possam direcionar seus ataques para este setor específico e usar técnicas que atinjam suas áreas de preocupação. Você está verificando se há lacunas na cobertura.

Depois de selecionar um grupo, revise as informações do grupo selecionado e suas táticas, técnicas, etc.

### Passos a seguir:

1. **Acesse a Matriz ATT&CK®** e selecione um grupo APT que tenha histórico de ataques ao setor de aviação.
2. **Revise as informações** do grupo selecionado, incluindo suas táticas e técnicas associadas. Isso ajudará a identificar quais técnicas são mais relevantes para sua organização.
3. **Identifique lacunas na cobertura**: Compare as técnicas utilizadas pelo grupo APT com as defesas atualmente em vigor na sua organização para ver se há áreas onde a proteção pode ser aprimorada.
4. **Ação a partir da inteligência**: Use a informação obtida para informar sua equipe sobre as ameaças potenciais e sugerir melhorias na estratégia de defesa.

Ao final deste processo, você deverá ser capaz de utilizar a inteligência de ameaças para fortalecer a postura de segurança da sua organização, especialmente enquanto realiza a transição para a nuvem.

# Conclusão

Neste ambiente, exploramos ferramentas/recursos que a MITRE forneceu à comunidade de segurança. O objetivo do ambiente era expor você a esses recursos e oferecer um conhecimento fundamental sobre suas aplicações. Muitos fornecedores de produtos de segurança e equipes de segurança em todo o mundo consideram essas contribuições da MITRE inestimáveis em seus esforços diários para combater ameaças. Quanto mais informações tivermos como defensores, melhor estaremos equipados para reagir. Alguns de vocês podem estar pensando em fazer a transição para se tornarem analistas de SOC, engenheiros de detecção, analistas de ameaças cibernéticas, etc. Esses ferramentas/recursos são essenciais para o seu conhecimento.

Como mencionado anteriormente, no entanto, isso não é apenas para defensores. Para os red teamers, esses ferramentas/recursos também são úteis. Seu objetivo é imitar o adversário e tentar contornar todos os controles em vigor dentro do ambiente. Com esses recursos, como red teamer, você pode efetivamente imitar um verdadeiro adversário e comunicar suas descobertas em uma linguagem comum que ambas as partes possam entender. Em resumo, isso é conhecido como **purple teaming**.

# Perguntas

1. O que é a MITRE e quais são suas principais áreas de atuação além da cibersegurança?
2. Quais são os cinco projetos/pesquisas da MITRE Corporation focados na comunidade de cibersegurança mencionados no texto?
3. O que significa APT e por que o termo "avançado" pode ser enganoso nesse contexto?
4. Explique o que são TTPs no contexto de cibersegurança.
5. Como o framework ATT&CK® da MITRE foi desenvolvido e qual é seu propósito principal?
6. O que é o CAR (Repositório de Análises Cibernéticas) e como ele se relaciona com o framework ATT&CK®?
7. Descreva o que é o MITRE D3FEND e qual é seu objetivo principal.
8. O que são os Planos de Emulação ATT&CK® e qual é sua utilidade para equipes de defesa e ataque?
9. Como o ATT&CK® pode ser utilizado para inteligência de ameaças e tomada de decisões em segurança cibernética?
10. O que é "purple teaming" e como os recursos da MITRE podem ser úteis tanto para equipes de defesa quanto de ataque?
