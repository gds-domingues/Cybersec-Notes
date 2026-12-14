---
tipo: curso
notion_id: 1c3b843c69aa81ecbb91f949c44442a1
fonte_url: https://app.notion.com/p/1c3b843c69aa81ecbb91f949c44442a1
titulo_original: Diamond Model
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
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Frameworks de Defesa Cibernética/Tópicos/Diamond Model 1c3b843c69aa81ecbb91f949c44442a1.md
cobertura_conteudo: completa
responsavel: gds_area_15
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica e cotejar a unidade com a fonte original, atualizando versões de ferramentas, frameworks ou normas quando aplicável.
notion_ids_associados:
- 1c3b843c69aa8183b2afd140eb48a3e4
fontes_associadas:
- https://app.notion.com/p/1c3b843c69aa8183b2afd140eb48a3e4
caminhos_notion_associados:
- GDS Defence / Cursos / 30 Dias de CyberSec / Frameworks defensivos
observacoes_de_origem:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
areas_de_origem:
- 22 - Governança, riscos e conformidade
- 06 - Identidade e acesso
cursos_associados:
- 30 Dias de CyberSec
papel_estudo: aula
curso: Frameworks de Defesa Cibernética
modulo: Aulas e materiais
areas_relacionadas:
- area/governanca-riscos-e-conformidade
---
# Diamond Model

[[15 - Blue Team e operações de segurança/Cursos/Frameworks de Defesa Cibernética/00 - Curso - Frameworks de Defesa Cibernética#Aulas e materiais|Frameworks de Defesa Cibernética]]  ·  [[22 - Governança, riscos e conformidade/Mapa - Governança, riscos e conformidade|Governança, riscos e conformidade]]

Também em [[01 - Fundamentos de segurança/Cursos/30 Dias de CyberSec/00 - Curso - 30 Dias de CyberSec|30 Dias de CyberSec]]

Tags: Framwork

# Introdução

O Modelo de Diamante de Análise de Intrusão foi desenvolvido por profissionais de cibersegurança - Sergio Caltagirone, Andrew Pendergast e Christopher Betz em 2013.

Como descrito por seus criadores, o Modelo de Diamante é composto por quatro características principais: adversário, infraestrutura, capacidade e vítima, estabelecendo o elemento atômico fundamental de qualquer atividade de intrusão. Você também pode ter notado dois componentes ou eixos adicionais do Modelo de Diamante - Social, Político e Tecnológico; falaremos um pouco mais sobre eles mais tarde neste ambiente. Por que é chamado de "Modelo de Diamante"? As quatro características principais estão conectadas nas bordas, representando suas relações subjacentes e organizadas na forma de um diamante.

O Modelo de Diamante carrega os conceitos essenciais de análise de intrusão e operações do adversário, enquanto permite a flexibilidade para expandir e abranger novas ideias e conceitos. O modelo oferece várias oportunidades para integrar inteligência em tempo real para defesa de rede, automatizando a correlação entre eventos, classificando eventos com confiança em campanhas de adversários e prevendo operações de adversários enquanto se planejam e jogam estratégias de mitigação.

Por que você deve aprender sobre o Modelo de Diamante?

O Modelo de Diamante pode ajudá-lo a identificar os elementos de uma intrusão. Ao final deste ambiente, você criará um Modelo de Diamante para eventos como uma violação, intrusão, ataque ou incidente. Você também será capaz de analisar uma Ameaça Persistente Avançada (APT).

O Modelo de Diamante também pode ajudar a explicar a outras pessoas que não são técnicas o que aconteceu durante um evento ou qualquer informação valiosa sobre o ator de ameaça malicioso.

# Adversary

Um **adversário** também é conhecido como atacante, inimigo, ator de ameaça cibernética ou hacker. O adversário é a pessoa que está por trás do ciberataque. Os ciberataques podem ser uma instrução ou uma violação.

De acordo com os criadores do Modelo de Diamante, um adversário é um ator ou organização responsável por utilizar uma capacidade contra a vítima para alcançar sua intenção. O conhecimento do adversário pode ser, em geral, misterioso, e essa característica principal provavelmente estará vazia para a maioria dos eventos – pelo menos no momento da descoberta.

É essencial conhecer a distinção entre o operador do adversário e o cliente do adversário, pois isso ajudará a entender a intenção, atribuição, adaptabilidade e persistência, ajudando a moldar a relação entre um par de adversário e vítima.

É difícil identificar um adversário nas primeiras etapas de um ciberataque. Utilizar dados coletados de um incidente ou violação, assinaturas e outras informações relevantes pode ajudar a determinar quem o adversário pode ser.

**Operador do Adversário** é o “hacker” ou as pessoas que conduzem a atividade de intrusão.

**Cliente do Adversário** é a entidade que se beneficia da atividade realizada na intrusão. Pode ser a mesma pessoa que está por trás do operador do adversário ou pode ser uma pessoa ou grupo separado.

Como exemplo, um cliente do adversário poderia controlar diferentes operadores simultaneamente. Cada operador pode ter suas próprias capacidades e infraestrutura.

# Victim

**Victim** – is a target of the adversary. A victim can be an organization, person, target email address, IP address, domain, etc. It's essential to understand the difference between the victim persona and the victim assets because they serve different analytic functions.

A victim can be an opportunity for the attackers to get a foothold on the organization they are trying to attack. There is always a victim in every cyberattack. For example, the spear-phishing email (a well-crafted email targeting a specific person of interest) was sent to the company, and someone (victim) clicked on the link. In this case, the victim is the selected target of interest for an adversary.

**Victim Personae** are the people and organizations being targeted and whose assets are being attacked and exploited. These can be organization names, people’s names, industries, job roles, interests, etc.

**Victim Assets** are the attack surface and include the set of systems, networks, email addresses, hosts, IP addresses, social networking accounts, etc., to which the adversary will direct their capabilities.

# Capability

**Capacidade** – também conhecida como as habilidades, ferramentas e técnicas utilizadas pelo adversário no evento. A capacidade destaca as táticas, técnicas e procedimentos (TTPs) do adversário.

A capacidade pode incluir todas as técnicas utilizadas para atacar as vítimas, desde os métodos menos sofisticados, como adivinhação manual de senhas, até as técnicas mais sofisticadas, como desenvolvimento de malware ou uma ferramenta maliciosa.

**Capacidade de Capacidade** refere-se a todas as vulnerabilidades e exposições que uma capacidade individual pode explorar.

**Arsenal do Adversário** é um conjunto de capacidades que pertencem a um adversário. As capacidades combinadas de um arsenal de um adversário constituem seu arsenal.

Um adversário deve possuir as capacidades necessárias. As capacidades podem incluir habilidades de desenvolvimento de malware e e-mails de phishing ou, pelo menos, acesso a capacidades, como a aquisição de malware ou ransomware como serviço.

# Infrastructure

**Infraestrutura** – também conhecida como software ou hardware. A infraestrutura são as interconexões físicas ou lógicas que o adversário utiliza para entregar uma capacidade ou manter o controle das capacidades. Por exemplo, um centro de comando e controle (C2) e os resultados obtidos da vítima (exfiltração de dados).

A infraestrutura também pode incluir endereços IP, nomes de domínio, endereços de e-mail ou até mesmo um dispositivo USB malicioso encontrado na rua que está sendo conectado a uma estação de trabalho.

**Infraestrutura Tipo 1** é a infraestrutura controlada ou possuída pelo adversário.

**Infraestrutura Tipo 2** é a infraestrutura controlada por um intermediário. Às vezes, o intermediário pode estar ciente ou não disso. Esta é a infraestrutura que uma vítima verá como sendo do adversário. A Infraestrutura Tipo 2 tem o propósito de ofuscar a origem e a atribuição da atividade. A Infraestrutura Tipo 2 inclui servidores de preparação de malware, nomes de domínio maliciosos, contas de e-mail comprometidas, etc.

**Provedores de Serviços** são organizações que fornecem serviços considerados críticos para a disponibilidade das Infraestruturas Tipo 1 e Tipo 2, por exemplo, Provedores de Serviços de Internet, registradores de domínio e provedores de webmail.

# Event Meta Features

Seis possíveis meta-características podem ser adicionadas ao Modelo de Diamante. As meta-características não são obrigatórias, mas podem adicionar informações ou inteligência valiosas ao Modelo de Diamante.

**Timestamp** - é a data e hora do evento. Cada evento pode ser registrado com a data e hora em que ocorreu, como 2021-09-12 02:10:12.136. O timestamp pode incluir quando o evento começou e terminou. Timestamps são essenciais para ajudar a determinar padrões e agrupar a atividade maliciosa. Por exemplo, se a intrusão ou violação aconteceu às 3 da manhã nos Estados Unidos, pode ser possível que o ataque tenha sido realizado a partir de um país específico com um fuso horário diferente e horários comerciais padrão.

**Fase** - estas são as fases de uma intrusão, ataque ou violação. De acordo com os criadores do Modelo de Diamante e a Axiom 4, "Toda atividade maliciosa contém duas ou mais fases que devem ser executadas com sucesso em sucessão para alcançar o resultado desejado." Atividades maliciosas não ocorrem como eventos isolados, mas sim como uma sequência de eventos. Um ótimo exemplo pode ser a Cyber Kill Chain desenvolvida pela Lockheed Martin. Você pode encontrar mais informações sobre a Cyber Kill Chain visitando o ambiente Cyber Kill Chain no TryHackMe.

As fases podem ser:

1. Reconhecimento
2. Armazenamento
3. Entrega
4. Exploração
5. Instalação
6. Comando e Controle
7. Ações sobre o Objetivo

Por exemplo, um atacante precisa fazer alguma pesquisa para descobrir o alvo ou a vítima. Em seguida, eles tentariam explorar o alvo, estabelecer um centro de comando e controle e, por último, exfiltrar as informações sensíveis.

**Resultado** - Embora os resultados e as pós-condições das operações de um adversário nem sempre sejam conhecidos ou tenham um alto valor de confiança quando conhecidos, é útil capturá-los. É crucial capturar os resultados e as pós-condições das operações de um adversário, mas às vezes eles podem não ser conhecidos. Os resultados do evento podem ser rotulados como "sucesso", "falha" ou "desconhecido". Os resultados do evento também podem estar relacionados ao triângulo CIA (confidencialidade, integridade e disponibilidade), como Confidencialidade Comprometida, Integridade Comprometida e Disponibilidade Comprometida. Outra abordagem pode ser documentar todas as pós-condições resultantes do evento, por exemplo, informações coletadas na fase de reconhecimento ou senhas/dados sensíveis bem-sucedidos de exfiltração.

**Direção** - Esta meta-característica ajuda a descrever eventos baseados em host e baseados em rede e representa a direção do ataque de intrusão. O Modelo de Diamante de Análise de Intrusão define sete valores potenciais para esta meta-característica: Victim-to-Infrastructure, Infrastructure-to-Victim, Infrastructure-to-Infrastructure, Adversary-to-Infrastructure, Infrastructure-to-Adversary, Bidirecional ou Desconhecido.

**Metodologia** - Esta meta-característica permitirá a um analista descrever a classificação geral da intrusão, por exemplo, phishing, DDoS, violação, varredura de portas, etc.

**Recursos** - De acordo com o Modelo de Diamante, cada evento de intrusão precisa de um ou mais recursos externos para ser satisfeito e ter sucesso. Exemplos de recursos podem incluir: software (por exemplo, sistemas operacionais, software de virtualização ou framework Metasploit), conhecimento (por exemplo, como usar o Metasploit para executar o ataque e rodar o exploit), informação (por exemplo, um nome de usuário/senha para se fazer passar por outra pessoa), hardware (por exemplo, servidores, estações de trabalho, roteadores), fundos (por exemplo, dinheiro para comprar domínios), instalações (por exemplo, eletricidade ou abrigo), acesso (por exemplo, um caminho de rede do host de origem para a vítima e vice-versa, acesso à rede de um Provedor de Serviços de Internet (ISP)).

# Social-Political Component

O componente sociopolítico descreve as necessidades e intenções do adversário, por exemplo, ganho financeiro, aceitação na comunidade hacker, hacktivismo ou espionagem.

O cenário pode ser que a vítima fornece um “produto”, por exemplo, recursos computacionais e largura de banda como um zumbi em uma botnet para fins de mineração de criptomoedas (produzindo novas criptomoedas ao resolver equações criptográficas por meio do uso de computadores), enquanto o adversário consome seu produto ou obtém ganho financeiro.

# Technology Component

Tecnologia – a meta-característica ou componente de tecnologia destaca a relação entre as características principais: capacidade e infraestrutura. A capacidade e a infraestrutura descrevem como o adversário opera e se comunica. Um cenário pode ser um ataque de watering-hole, que é uma metodologia onde o adversário compromete sites legítimos que acredita que suas vítimas alvo visitarão.

# Conclusão

Esperamos que você tenha gostado deste ambiente e que aplique os conceitos do Modelo de Diamante para interromper atividades de ameaça, trazendo informações valiosas para sua equipe e executivos da empresa (C-Suite), uma audiência, cliente ou consumidor que não seja técnico.

O Modelo de Diamante é um método científico para melhorar a eficiência e a precisão da análise de intrusões. Com isso em seu arsenal, você terá oportunidades de aproveitar a inteligência em tempo real para a defesa de rede e prever as operações do adversário.

# Perguntas

1. O que é o Modelo de Diamante de Análise de Intrusão e quem o desenvolveu?
2. Quais são as quatro características principais do Modelo de Diamante?
3. Como o Modelo de Diamante pode ajudar na análise de intrusões e operações de adversários?
4. Qual é a diferença entre o operador do adversário e o cliente do adversário no contexto do Modelo de Diamante?
5. O que são "victim personae" e "victim assets" no Modelo de Diamante?
6. Como o Modelo de Diamante define "capacidade" e qual é sua relação com as TTPs do adversário?
7. Quais são as diferenças entre Infraestrutura Tipo 1 e Infraestrutura Tipo 2?
8. Quais são as seis meta-características que podem ser adicionadas ao Modelo de Diamante?
9. Como o componente sociopolítico se relaciona com o Modelo de Diamante?
10. Qual é o propósito do componente de tecnologia no Modelo de Diamante?
