---
tipo: curso
notion_id: 1c3b843c69aa814da921f3327970bb7a
fonte_url: https://app.notion.com/p/1c3b843c69aa814da921f3327970bb7a
titulo_original: Red Team Fundamentals
caminho_original:
- GDS Defence
- Cursos
- Red Team
- Tópicos
tags_originais: []
ultima_edicao_origem: '2025-03-27T17:47:12.851Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- tema/avaliacoes-e-escopo
- estudo/aula
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Red Team/Tópicos/Red Team Fundamentals 1c3b843c69aa814da921f3327970bb7a.md
cobertura_conteudo: completa
responsavel: gds_area_14
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
papel_estudo: aula
curso: Red Team
modulo: Aulas e materiais
---
# Red Team Fundamentals

[[14 - Red Team e avaliação de segurança/Cursos/Red Team/00 - Curso - Red Team#Aulas e materiais|Red Team]]

Descrição: Aprenda sobre os fundamentos de uma operação de Red Team, os principais componentes e partes interessadas envolvidas, e como o Red Teaming difere de outras atividades de segurança cibernética.
Select: Fundamentos de Red Team

# Fundamentos de Red Team

## Introduction

**A cibersegurança é uma corrida constante entre hackers de "chapéu branco" (white hat) e hackers de "chapéu preto" (black hat).** À medida que as ameaças no mundo digital evoluem, a necessidade de serviços especializados que permitam às empresas se prepararem para ataques reais também aumenta.

Enquanto serviços de segurança convencionais, como avaliações de vulnerabilidades e testes de penetração, podem fornecer uma excelente visão geral da postura técnica de segurança de uma empresa, eles podem deixar de lado outros aspectos que um atacante real poderia explorar. Nesse sentido, podemos dizer que testes de penetração convencionais são bons para identificar vulnerabilidades, permitindo que você tome medidas proativas, mas podem não ensinar como responder a um ataque real em andamento, feito por um adversário motivado.

### Objetivos do ambiente:

1. Aprender os fundamentos de *Red Team* (engajamentos de simulação de ataques).
2. Identificar os principais componentes e partes interessadas envolvidas em um *Red Team*.
3. Compreender as principais diferenças entre o *Red Team* e outros tipos de serviços de cibersegurança.

### Pré-requisitos para o ambiente:

Antes de começar, é necessário ter familiaridade com técnicas gerais de hacking. Embora não seja estritamente obrigatório, é recomendado completar o percurso de aprendizado "Jr. Penetration Tester" (TryHackMe) para uma melhor preparação.

### Responda as perguntas abaixo

- [ ]  Clique para continuar para próxima tarefa

## Vulnerability Assessment and Penetration Tests Limitations

### Avaliações de Vulnerabilidades

Essa é a forma mais simples de avaliação de segurança, e seu principal objetivo é identificar o maior número possível de vulnerabilidades em diversos sistemas da rede. Para alcançar esse objetivo de forma eficaz, concessões podem ser feitas. Por exemplo, o sistema do atacante pode ser incluído em uma lista de permissões (*allowlist*) nas soluções de segurança disponíveis para evitar interferências no processo de descoberta de vulnerabilidades. Isso faz sentido, já que o objetivo é analisar cada host da rede e avaliar sua postura de segurança de forma individual, fornecendo o máximo de informações para que a empresa foque seus esforços de correção.

Em resumo, uma avaliação de vulnerabilidades se concentra em escanear hosts para encontrar vulnerabilidades como entidades individuais, permitindo que deficiências de segurança sejam identificadas e medidas eficazes sejam implementadas para proteger a rede de maneira prioritária. A maior parte desse trabalho pode ser realizada com ferramentas automatizadas e por operadores que não necessitam de muito conhecimento técnico.

Como exemplo, ao realizar uma avaliação de vulnerabilidades em uma rede, você tentaria escanear o maior número possível de hosts, mas não tentaria explorar nenhuma vulnerabilidade de fato.

![[99 - Anexos/GDS Defence/attachments/2129f599-95ce-4b1f-b495-766d7c3142cc/image.png]]

---

### Testes de Penetração

Além de escanear cada host em busca de vulnerabilidades, muitas vezes é necessário entender como elas impactam a rede como um todo. Os testes de penetração acrescentam à avaliação de vulnerabilidades a exploração das falhas encontradas, permitindo que o pentester avalie o impacto de um atacante na rede, realizando etapas adicionais como:

1. **Tentativa de exploração das vulnerabilidades encontradas**: Isso é importante, pois, às vezes, uma vulnerabilidade pode existir, mas controles compensatórios podem impedir sua exploração. Além disso, é possível testar se as falhas detectadas podem ser usadas para comprometer um determinado host.
2. **Realização de tarefas pós-exploração**: Isso permite descobrir se é possível extrair informações úteis dos hosts comprometidos ou utilizá-los para acessar outros hosts que antes não eram acessíveis.

Os testes de penetração geralmente começam com a varredura de vulnerabilidades, assim como uma avaliação de vulnerabilidades, mas fornecem mais informações sobre como um atacante poderia encadear essas vulnerabilidades para alcançar objetivos específicos. Embora o foco permaneça na identificação de vulnerabilidades e na implementação de medidas de proteção, o teste de penetração considera a rede como um ecossistema completo e como um atacante poderia se beneficiar das interações entre seus componentes.

![[99 - Anexos/GDS Defence/attachments/02cfeb94-f11d-4202-b443-f4e9d60ee10b/image.png]]

Se realizássemos um teste de penetração usando a mesma rede mencionada antes, além de escanear todos os hosts em busca de vulnerabilidades, tentaríamos confirmar se elas podem ser exploradas para demonstrar o impacto que um atacante poderia causar.

---

### Ameaças Persistentes Avançadas e por que Testes de Penetração Convencionais não São Suficientes

Enquanto as abordagens de segurança convencionais mencionadas cobrem a detecção da maioria das vulnerabilidades técnicas, há limitações nesses processos e no quanto eles podem efetivamente preparar uma empresa contra um atacante real. Algumas limitações incluem:

![[99 - Anexos/GDS Defence/attachments/de8bb5c5-669c-480d-b8f9-e5c08573ab28/image.png]]

- **Testes de penetração são barulhentos**: Normalmente, os pentesters não se esforçam para permanecer indetectáveis. Ao contrário de atacantes reais, eles não se importam em ser facilmente detectados, pois seu objetivo é encontrar o maior número possível de vulnerabilidades.
- **Vias de ataque não técnicas podem ser ignoradas**: Vetores de ataque como engenharia social ou intrusões físicas geralmente não são testados.
- **Relaxamento de mecanismos de segurança**: Em alguns testes de penetração, certos mecanismos de segurança podem ser temporariamente desativados para otimizar a eficiência do teste.

Por outro lado, atacantes reais não seguem códigos éticos e têm poucas restrições. Atualmente, as principais ameaças são conhecidas como **Ameaças Persistentes Avançadas (APT)**, grupos altamente organizados e habilidosos, muitas vezes patrocinados por nações ou grupos criminosos. Eles têm como alvo infraestruturas críticas, instituições financeiras e governos, e são chamados de persistentes porque suas operações podem permanecer indetectáveis por longos períodos.

Se uma empresa for alvo de uma APT, ela estaria preparada para responder de forma eficaz? Ela conseguiria detectar os métodos usados para ganhar e manter acesso se o atacante já estivesse na rede por meses? E se o acesso inicial tivesse sido obtido porque alguém da contabilidade abriu um anexo suspeito? Os testes de penetração anteriores preparariam a empresa para isso?

---

### Para oferecer uma abordagem mais realista à segurança, surgiram os engajamentos de *Red Team*.

---

### Responda as perguntas abaixo:

1. Would vulnerability assessments prepare us to **detect** a real attacker on our networks? (Yay/Nay)
    
    **Resposta**: Nay
    
    **Explicação:** 
    
    As avaliações de vulnerabilidades se concentram apenas em identificar falhas técnicas em sistemas individuais, mas não fornecem uma preparação adequada para detectar ou responder a um atacante real, que pode usar métodos mais sofisticados e furtivos.
    
2. During a penetration test, are you concerned about being detected by the client? (Yay/Nay)
    
    **Resposta**: Nay
    
    **Explicação:** 
    
    Nos testes de penetração, o objetivo é encontrar o maior número de vulnerabilidades no menor tempo possível, então os pentesters não se preocupam em evitar a detecção, ao contrário dos atacantes reais que agem de forma furtiva.
    
3. Highly organised groups of skilled attackers are nowadays referred to as …
    
    **Resposta**:  **Advanced Persistent Threats (APT)**
    
    **Explicação:**
    
    Esses grupos são formados por atacantes altamente qualificados, frequentemente patrocinados por governos ou grupos criminosos, e são chamados de "persistentes" porque podem permanecer ocultos em redes comprometidas por longos períodos.
    

## Red Team Engagements

### Engajamentos de Red Team

Para lidar com as ameaças emergentes, os engajamentos de *Red Team* foram projetados para mudar o foco dos testes de penetração regulares para um processo que permite avaliar claramente a capacidade da equipe de defesa (*blue team*) de detectar e responder a um ator de ameaça real. Eles não substituem os testes de penetração tradicionais, mas os complementam, concentrando-se na detecção e resposta, em vez da prevenção.

O termo *Red Teaming* vem do mundo militar. Em exercícios militares, um grupo assume o papel de *red team* para simular técnicas de ataque, testando a capacidade da equipe defensiva (*blue team*) de reagir às estratégias conhecidas dos adversários. No mundo da cibersegurança, os engajamentos de *Red Team* consistem em emular as Táticas, Técnicas e Procedimentos (TTPs) de um atacante real, para que possamos medir como a equipe defensiva responde e, assim, melhorar os controles de segurança existentes.

---

### Como Funciona um Engajamento de Red Team

Cada engajamento de *Red Team* começa com a definição de objetivos claros, frequentemente referidos como “**crown jewels**” ou “flags”. Esses objetivos podem variar de comprometer um host crítico a roubar informações sensíveis. Geralmente, a equipe defensiva (*blue team*) não é informada sobre o exercício para evitar que suas análises sejam influenciadas. O *Red Team* fará tudo o que for necessário para alcançar seus objetivos, permanecendo indetectável e contornando mecanismos de segurança como firewalls, antivírus, EDR, IPS, entre outros.

Diferente dos testes de penetração, o *Red Team* não verifica todos os hosts da rede em busca de vulnerabilidades, pois um atacante real precisaria apenas encontrar um caminho para atingir seu objetivo, evitando interações barulhentas que poderiam ser detectadas pela equipe defensiva.

Por exemplo, em um engajamento onde o objetivo é comprometer o servidor de intranet, o *Red Team* planeja uma estratégia para atingir esse objetivo, interagindo o mínimo possível com outros hosts. Ao mesmo tempo, é avaliada a capacidade da equipe defensiva de detectar e responder adequadamente ao ataque.

---

### O Objetivo do Engajamento

O objetivo final desses exercícios nunca deve ser o *Red Team* “vencer” a equipe defensiva, mas sim simular TTPs suficientes para que a equipe defensiva aprenda a reagir adequadamente a uma ameaça real em andamento. Se necessário, eles podem ajustar ou adicionar controles de segurança para melhorar suas capacidades de detecção.

Os engajamentos de *Red Team* superam os testes de penetração tradicionais ao considerar várias superfícies de ataque, como:

![[99 - Anexos/GDS Defence/attachments/a395bac9-eecc-48e9-9e48-c824edca3f50/image.png]]

1. **Infraestrutura Técnica**: Assim como em um teste de penetração, o *Red Team* busca vulnerabilidades técnicas, com ênfase maior em furtividade e evasão.
2. **Engenharia Social**: Atacar pessoas com campanhas de *phishing*, ligações telefônicas ou redes sociais para enganá-las e obter informações confidenciais.
3. **Intrusão Física**: Usar técnicas como arrombamento de fechaduras, clonagem de RFID ou exploração de falhas em dispositivos de controle de acesso eletrônico para acessar áreas restritas.

---

### Formas de Executar um Engajamento de Red Team

Dependendo dos recursos disponíveis, um engajamento de *Red Team* pode ser realizado de diferentes maneiras:

1. **Engajamento Completo**: Simular todo o fluxo de trabalho de um atacante, desde a primeira invasão até a conquista dos objetivos finais.
2. **Brecha Assumida**: Começar assumindo que o atacante já controlou alguns ativos, tentando alcançar os objetivos a partir desse ponto. Por exemplo, o *Red Team* pode receber acesso a credenciais de um usuário ou a uma estação de trabalho na rede interna.
3. **Exercício de Mesa**: Simulação teórica, onde os cenários são discutidos entre as equipes de *Red* e *Blue* para avaliar como responderiam a determinadas ameaças. Ideal para situações onde simulações ao vivo seriam complicadas.

### Responda as perguntas abaixo

**The goals of a red team engagement will often be referred to as flags or…**

**Resposta:** crown jewels

**Explicação:** 
O termo *crown jewels* (jóias da coroa) refere-se aos ativos mais críticos e valiosos de uma organização. Durante um engajamento de *Red Team*, o objetivo principal é comprometer esses ativos, como servidores importantes ou dados confidenciais, porque é isso que um atacante real visaria em um ataque bem-sucedido. Esses objetivos podem ser chamados de *flags* (bandeiras) ou *crown jewels*, dependendo da nomenclatura adotada.

**During a red team engagement, common methods used by attackers are emulated against the target. Such methods are usually called TTPs. What does TTP stand for?**

**Resposta:** Tactics, techniques and procedures
**Explicação:**
TTPs são as Táticas, Técnicas e Procedimentos que um atacante utiliza durante um ataque. Essas táticas são as abordagens gerais usadas para atingir objetivos (como movimentação lateral ou evasão de detecção), as técnicas são as formas específicas de executar essas táticas, e os procedimentos são os passos práticos utilizados. Nos engajamentos de *Red Team*, essas práticas são simuladas para testar a resposta da equipe defensiva (*Blue Team*) em situações realistas.

**The main objective of a red team engagement is to detect as many vulnerabilities in as many hosts as possible (Yay/Nay)**

**Resposta:** Nay

**Explicação:** 
O objetivo principal de um engajamento de *Red Team* não é encontrar o maior número possível de vulnerabilidades, como acontece em testes de penetração ou avaliações de vulnerabilidades. Em vez disso, o *Red Team* foca em simular o comportamento de um atacante real, tentando alcançar um objetivo específico (*crown jewels*), muitas vezes sem escanear ou interagir com todos os hosts. A ênfase está em furtividade e em testar a capacidade da equipe de defesa em detectar e responder a um ataque real, não em detectar todas as falhas técnicas.
