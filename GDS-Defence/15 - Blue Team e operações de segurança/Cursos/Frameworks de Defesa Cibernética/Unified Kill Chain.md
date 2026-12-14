---
tipo: curso
notion_id: 1c3b843c69aa8156befbc3e337cc4063
fonte_url: https://app.notion.com/p/1c3b843c69aa8156befbc3e337cc4063
titulo_original: Unified Kill Chain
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
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Frameworks de Defesa Cibernética/Tópicos/Unified Kill Chain 1c3b843c69aa8156befbc3e337cc4063.md
cobertura_conteudo: completa
responsavel: gds_area_15
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica e cotejar a unidade com a fonte original, atualizando versões de ferramentas, frameworks ou normas quando aplicável.
notion_ids_associados:
- 1c3b843c69aa81e6934acdd60e4f2a3f
fontes_associadas:
- https://app.notion.com/p/1c3b843c69aa81e6934acdd60e4f2a3f
caminhos_notion_associados:
- GDS Defence / Cursos / 30 Dias de CyberSec / Frameworks defensivos
observacoes_de_origem:
- Validar a fonte e a versão do framework e revisar a precisão das fases e relações com outros modelos de kill chain.
areas_de_origem:
- 22 - Governança, riscos e conformidade
- 13 - Inteligência de vulnerabilidades
cursos_associados:
- 30 Dias de CyberSec
papel_estudo: aula
curso: Frameworks de Defesa Cibernética
modulo: Aulas e materiais
areas_relacionadas:
- area/governanca-riscos-e-conformidade
---
# Unified Kill Chain

[[15 - Blue Team e operações de segurança/Cursos/Frameworks de Defesa Cibernética/00 - Curso - Frameworks de Defesa Cibernética#Aulas e materiais|Frameworks de Defesa Cibernética]]  ·  [[22 - Governança, riscos e conformidade/Mapa - Governança, riscos e conformidade|Governança, riscos e conformidade]]

Também em [[01 - Fundamentos de segurança/Cursos/30 Dias de CyberSec/00 - Curso - 30 Dias de CyberSec|30 Dias de CyberSec]]

Tags: Framwork

# Introdução

Compreender os comportamentos, objetivos e metodologias de uma ameaça cibernética é um passo vital para estabelecer uma defesa sólida de cibersegurança (conhecida como postura de cibersegurança).

Nesta sala, você será apresentado ao framework UKC (Unified Kill Chain), que é usado para ajudar a entender como ocorrem os ataques cibernéticos.

**Objetivos de Aprendizagem:**

- Compreender por que frameworks como o UKC são importantes e úteis para estabelecer uma boa postura de cibersegurança.
- Usar o UKC para entender a motivação, metodologias e táticas de um atacante.
- Compreender as várias fases do UKC.
- Descobrir que o UKC é um framework usado para complementar outros frameworks, como o MITRE.

# What is a "Kill Chain”

Originário do meio militar, o termo "Kill Chain" é usado para explicar as várias etapas de um ataque. No campo da cibersegurança, uma "Kill Chain" descreve a metodologia/caminho que atacantes, como hackers ou APTs, usam para abordar e invadir um alvo.

Por exemplo, um atacante realizando uma varredura, explorando uma vulnerabilidade web e escalando privilégios constitui uma "Kill Chain". Explicaremos essas etapas com muito mais detalhes posteriormente nesta sala.

O objetivo é entender a "Kill Chain" de um atacante para que medidas defensivas possam ser implementadas para proteger preventivamente um sistema ou interromper a tentativa de um atacante.

# What is "Threat Modelling”

A modelagem de ameaças, no contexto da cibersegurança, é uma série de etapas para melhorar a segurança de um sistema. A modelagem de ameaças envolve identificar riscos e, essencialmente, se resume a:

- Identificar quais sistemas e aplicações precisam ser protegidos e qual função eles desempenham no ambiente. Por exemplo, o sistema é crítico para as operações normais? Ele armazena informações sensíveis, como dados de pagamento ou endereços?
- Avaliar quais vulnerabilidades e fraquezas esses sistemas e aplicações podem ter e como poderiam ser explorados potencialmente.
- Criar um plano de ação para proteger esses sistemas e aplicações das vulnerabilidades identificadas.
- Estabelecer políticas para evitar que essas vulnerabilidades ocorram novamente, quando possível (por exemplo, implementar um ciclo de vida de desenvolvimento de software (SDLC) para uma aplicação ou treinar funcionários sobre conscientização de phishing).

A modelagem de ameaças é um procedimento importante para reduzir o risco dentro de um sistema ou aplicação, pois cria uma visão geral dos ativos de TI da organização (um ativo em TI é uma peça de software ou hardware) e dos procedimentos para resolver vulnerabilidades.

O UKC pode incentivar a modelagem de ameaças, pois o framework UKC ajuda a identificar possíveis superfícies de ataque e como esses sistemas podem ser explorados.

STRIDE, DREAD e CVSS (entre outros) são frameworks especificamente utilizados na modelagem de ameaças.

# Introducing the Unified Kill Chain

Dando continuidade à tarefa anterior, o Unified Kill Chain de Paul Pols, publicado em 2017, visa complementar (não competir com) outros frameworks de kill chain em cibersegurança, como o da Lockheed Martin e o MITRE ATT&CK.

O UKC afirma que há 18 fases em um ataque, abrangendo desde o reconhecimento até a exfiltração de dados e o entendimento das motivações do atacante. Essas fases foram agrupadas nesta sala em algumas áreas de foco para brevidade, que serão detalhadas nas próximas tarefas.

Alguns dos grandes benefícios do UKC em comparação com frameworks tradicionais de kill chain em cibersegurança incluem o fato de que ele é moderno e extremamente detalhado (lembrete: o UKC possui oficialmente 18 fases, enquanto outros frameworks podem ter apenas algumas).

**Benefícios do Framework Unified Kill Chain (UKC) | Comparação com Outros Frameworks**

- **Moderno** (lançado em 2017, atualizado em 2022).
    - Outros frameworks, como o MITRE, foram lançados em 2013, quando o cenário de cibersegurança era muito diferente.
- **Extremamente detalhado** (18 fases).
    - Outros frameworks geralmente têm um número reduzido de fases.
- **Cobre todo o ataque** - desde o reconhecimento, exploração, pós-exploração e inclui a identificação das motivações do atacante.
    - Outros frameworks cobrem uma quantidade limitada de fases.
- **Apresenta um cenário de ataque mais realista**. Várias fases podem ocorrer repetidamente. Por exemplo, após explorar uma máquina, um atacante iniciará o reconhecimento para pivotar para outro sistema.
    - Outros frameworks não consideram que um atacante pode ir e voltar entre as diversas fases durante um ataque.

# Phase: In (Initial Foothold)

O principal foco dessa série de fases é para que um atacante obtenha acesso a um sistema ou ambiente de rede.

Um atacante usará várias táticas para investigar o sistema em busca de possíveis vulnerabilidades que possam ser exploradas para ganhar uma posição inicial. Por exemplo, uma tática comum é o uso de reconhecimento contra o sistema para descobrir vetores de ataque potenciais (como aplicativos e serviços).

Essa série de fases também permite que o atacante crie uma forma de persistência (como arquivos ou um processo que permite ao atacante se conectar à máquina a qualquer momento). Por fim, o UKC leva em conta que os atacantes frequentemente combinam as táticas listadas acima.

Vamos explorar as diferentes fases dessa seção do UKC nas seções abaixo:

- **Reconhecimento (Tática MITRE TA0043)**

Essa fase do UKC descreve as técnicas que um adversário utiliza para coletar informações sobre o alvo. Isso pode ser feito por meio de reconhecimento passivo e ativo. As informações coletadas durante essa fase são usadas nas etapas posteriores do UKC (como a posição inicial).

Informações obtidas nesta fase podem incluir:

- Descobrir quais sistemas e serviços estão ativos no alvo (útil nas fases de weaponização e exploração).
- Encontrar listas de contatos ou de funcionários que possam ser usados em engenharia social ou ataques de phishing.
- Procurar credenciais que possam ser úteis em etapas posteriores, como pivotamento ou acesso inicial.
- Entender a topologia da rede e outros sistemas em rede que possam ser usados para pivotar.
- **Weaponização (Tática MITRE TA0001)**

Essa fase descreve a preparação da infraestrutura necessária para o ataque, como a configuração de um servidor de comando e controle ou um sistema capaz de capturar shells reversos e entregar payloads.

- **Engenharia Social (Tática MITRE TA0001)**

Nessa fase, o adversário utiliza técnicas para manipular funcionários a realizar ações que ajudem no ataque. Exemplos incluem:

- Fazer com que um usuário abra um anexo malicioso.
- Imitar uma página da web para que o usuário insira suas credenciais.
- Fazer uma ligação ou visita ao alvo, fingindo ser um funcionário para obter acesso a informações ou áreas restritas.
- **Exploração (Tática MITRE TA0002)**

Descreve como o atacante aproveita vulnerabilidades presentes no sistema. A exploração é o abuso de vulnerabilidades para executar código. Exemplos:

- Carregar e executar um shell reverso em uma aplicação web.
- Manipular um script automatizado no sistema para executar código.
- Explorar uma vulnerabilidade em uma aplicação web para executar código no sistema.
- **Persistência (Tática MITRE TA0003)**

Essa fase descreve as técnicas usadas para manter o acesso a um sistema em que o adversário já obteve uma posição inicial. Exemplos:

- Criar um serviço no sistema para permitir que o atacante recupere o acesso.
- Adicionar o sistema a um servidor de Comando e Controle, permitindo a execução remota de comandos.
- Deixar outras formas de backdoor que executam um shell reverso quando um administrador se conecta.
- **Evasão de Defesa (Tática MITRE TA0005)**

Essa fase é essencial para entender as técnicas que um adversário usa para evadir as defesas do sistema ou da rede. Exemplos:

- Firewalls de aplicações web.
- Firewalls de rede.
- Sistemas antivírus no alvo.
- Sistemas de detecção de intrusões.

Essa fase é valiosa para análise de ataques, ajudando a formar uma resposta e fornecer informações para aprimorar os sistemas de defesa no futuro.

- **Comando e Controle (Tática MITRE TA0011)**

Combina os esforços do adversário durante a fase de weaponização para estabelecer comunicação entre o invasor e o sistema alvo. O adversário pode:

- Executar comandos.
- Roubar dados, credenciais e outras informações.
- Usar o servidor controlado para pivotar em outros sistemas na rede.
- **Pivotamento (Tática MITRE TA0008)**

"Pivotamento" é a técnica usada pelo adversário para acessar outros sistemas dentro de uma rede que, de outra forma, não seriam acessíveis (por exemplo, não estão expostos à internet). Isso pode permitir que o adversário ganhe acesso a um servidor web público para atacar outros sistemas na mesma rede (mas que não são acessíveis pela internet).

# Phase: Through (Network Propagation)

Essa fase ocorre após o estabelecimento bem-sucedido de uma posição inicial na rede alvo. Um atacante buscaria obter acesso e privilégios adicionais a sistemas e dados para cumprir seus objetivos. O atacante configuraria uma base em um dos sistemas para atuar como ponto de pivô, usando-o para coletar informações sobre a rede interna.

**Pivotamento (Tática MITRE TA0008)**

Uma vez que o atacante tem acesso ao sistema, ele o usaria como local de preparação e um túnel entre suas operações de comando e a rede da vítima. Esse sistema também serviria como ponto de distribuição para todo malware e backdoors nas fases posteriores.

**Descoberta (Tática MITRE TA0007)**

O adversário obteria informações sobre o sistema e a rede a que está conectado. Nessa etapa, construiria uma base de conhecimento com contas de usuários ativas, permissões concedidas, aplicativos e softwares em uso, atividades de navegação, arquivos, diretórios e compartilhamentos de rede e configurações do sistema.

**Escalonamento de Privilégios (Tática MITRE TA0004)**

Após coletar informações, o adversário tentaria obter permissões mais elevadas dentro do sistema de pivô. Ele utilizaria as informações sobre contas e vulnerabilidades e configurações incorretas para elevar seu acesso a um dos seguintes níveis superiores:

- SYSTEM/ ROOT.
- Administrador local.
- Uma conta de usuário com acesso semelhante ao de um administrador.
- Uma conta de usuário com acesso ou funções específicas.

**Execução (Tática MITRE TA0002)**

Aqui, o adversário implanta seu código malicioso usando o sistema de pivô como host. Trojans remotos, scripts de C2, links maliciosos e tarefas agendadas são implantados e criados para facilitar uma presença recorrente no sistema e manter sua persistência.

**Acesso a Credenciais (Tática MITRE TA0006)**

Em conjunto com a fase de Escalonamento de Privilégios, o adversário tentaria roubar nomes de contas e senhas por meio de métodos como keylogging e dumping de credenciais. Isso os torna mais difíceis de detectar durante o ataque, pois estariam usando credenciais legítimas.

**Movimento Lateral (Tática MITRE TA0008)**

Com as credenciais e privilégios elevados, o adversário buscaria se mover pela rede e acessar outros sistemas-alvo para atingir seu objetivo principal. Quanto mais furtiva for a técnica usada, melhor.

# Phase: Out (Action on Objectives)

Essa fase encerra a trajetória do ataque de um adversário em um ambiente, onde ele tem acesso a ativos críticos e pode cumprir seus objetivos. Esses objetivos geralmente visam comprometer a confidencialidade, integridade e disponibilidade (triângulo CIA).

As táticas empregadas pelo atacante incluem:

- **Coleta (Tática MITRE TA0009)**
    
    Após todo o processo de busca por acesso e ativos, o adversário buscará reunir todos os dados valiosos de interesse. Isso compromete a confidencialidade dos dados e leva à próxima fase do ataque – Exfiltração. As principais fontes-alvo incluem discos, navegadores, áudio, vídeo e e-mail.
    
- **Exfiltração (Tática MITRE TA0010)**
    
    Para aumentar o comprometimento, o adversário tentará roubar dados, que serão empacotados com medidas de criptografia e compressão para evitar detecção. O canal de C2 e o túnel implantados nas fases anteriores serão úteis neste processo.
    
- **Impacto (Tática MITRE TA0040)**
    
    Se o adversário quiser comprometer a integridade e disponibilidade dos ativos de dados, ele manipulará, interromperá ou destruirá esses ativos. O objetivo seria interromper processos de negócios e operacionais, podendo envolver a remoção de acesso a contas, apagamento de discos e criptografia de dados, como ransomware, desfiguração de sites e ataques de negação de serviço (DoS).
    

**Objetivos**

Com todo o poder e acesso aos sistemas e à rede, o adversário buscará alcançar seu objetivo estratégico para o ataque.

Por exemplo, se o ataque tiver motivação financeira, ele pode buscar criptografar arquivos e sistemas com ransomware e pedir um pagamento para liberar os dados. Em outras instâncias, o atacante pode buscar prejudicar a reputação da empresa, liberando informações privadas e confidenciais ao público.

# Conclusão

Parabéns por concluir a sala do Unified Kill Chain. Espero que agora você compreenda a importância dos frameworks como o UKC na identificação de riscos e na mitigação de ataques potenciais, ao reconstruir as várias etapas que um atacante seguiu.

Como mencionado nesta sala, o UKC é uma extensão moderna de outros frameworks, como o "Cyber Kill Chain" da Lockheed Martin.

# Perguntas

1. O que é o Unified Kill Chain (UKC) e qual é seu principal objetivo na cibersegurança?
2. Quantas fases o UKC afirma que existem em um ataque cibernético e como elas são agrupadas?
3. Quais são os principais benefícios do UKC em comparação com outros frameworks de kill chain tradicionais?
4. O que é a fase "In" do UKC e quais são seus principais objetivos?
5. Descreva brevemente as etapas de Reconhecimento, Weaponização e Engenharia Social na fase "In" do UKC.
6. O que é a fase "Through" do UKC e quais são suas principais atividades?
7. Como o "Pivotamento" é utilizado na fase "Through" e qual é sua importância?
8. Quais são os principais objetivos da fase "Out" no UKC?
9. Explique as táticas de Coleta, Exfiltração e Impacto na fase "Out" do UKC.
10. Como o UKC se relaciona com outros frameworks de cibersegurança, como o MITRE ATT&CK?
