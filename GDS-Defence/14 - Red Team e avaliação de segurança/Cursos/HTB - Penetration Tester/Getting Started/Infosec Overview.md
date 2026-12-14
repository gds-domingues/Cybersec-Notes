---
tipo: curso
notion_id: 1c3b843c69aa817aabb2cb778a30986c
fonte_url: https://app.notion.com/p/1c3b843c69aa817aabb2cb778a30986c
titulo_original: Infosec Overview
caminho_original:
- GDS Defence
- Cursos
- Penetration Tester Course (HTB)
- Nova base de dados
- Getting Started
- Tópicos
tags_originais: []
ultima_edicao_origem: '2025-03-27T17:47:35.555Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/avaliacoes-e-escopo
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Penetration Tester Course (HTB)/Untitled/Getting Started/Tópicos/Infosec Overview 1c3b843c69aa817aabb2cb778a30986c.md
cobertura_conteudo: completa
responsavel: gds_area_14
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
papel_estudo: aula
curso: Penetration Tester Course (HTB)
modulo: Getting Started
---
# Infosec Overview

[[14 - Red Team e avaliação de segurança/Cursos/HTB - Penetration Tester/00 - Curso - Penetration Tester Course (HTB)#Getting Started|Penetration Tester Course (HTB)]]

Capítulo: 1
Tema: Introdução

### Visão Geral de Segurança da Informação (Infosec)

Segurança da informação (infosec) é um campo vasto. Nos últimos anos, esse campo cresceu e evoluiu significativamente. Ele oferece muitas especializações, incluindo, mas não se limitando a:

- Segurança de redes e infraestrutura
- Segurança de aplicações
- Testes de segurança
- Auditoria de sistemas
- Planejamento de continuidade de negócios
- Forense digital
- Detecção e resposta a incidentes

Resumidamente, infosec é a prática de proteger dados contra acesso não autorizado, alterações, uso ilegal, interrupção, entre outros. Profissionais de infosec também tomam ações para reduzir o impacto de incidentes desse tipo.

Os dados podem ser eletrônicos ou físicos e tangíveis (por exemplo, plantas de design) ou intangíveis (conhecimento). Um conceito comum que surge frequentemente na carreira de infosec é a proteção da "confidencialidade, integridade e disponibilidade dos dados", também conhecido como a tríade CIA.

### Processo de Gestão de Riscos

A proteção de dados deve focar na implementação de políticas eficientes e eficazes sem afetar negativamente as operações de negócios e a produtividade da organização. Para alcançar isso, as organizações seguem um processo chamado **processo de gestão de riscos**. Esse processo envolve as seguintes cinco etapas:

| Etapa | Explicação |
| --- | --- |
| **Identificar o Risco** | Identificar os riscos a que o negócio está exposto, como riscos legais, ambientais, de mercado, regulatórios e outros tipos de riscos. |
| **Analisar o Risco** | Analisar os riscos para determinar seu impacto e probabilidade. Os riscos devem ser mapeados para as diversas políticas, procedimentos e processos de negócios da organização. |
| **Avaliar o Risco** | Avaliar, classificar e priorizar os riscos. A organização deve decidir se vai aceitar (inevitáveis), evitar (mudança de planos), controlar (mitigar) ou transferir o risco (segurar). |
| **Lidar com o Risco** | Eliminar ou conter os riscos da melhor forma possível. Isso é feito ao interagir diretamente com as partes interessadas no sistema ou processo associado ao risco. |
| **Monitorar o Risco** | Todos os riscos devem ser constantemente monitorados. Eles devem ser acompanhados para detectar qualquer mudança na situação que possa alterar seu impacto, como de baixo para médio ou alto impacto. |

Como mencionado, o princípio fundamental da infosec é a **garantia da informação**, ou seja, manter a **CIA** dos dados e garantir que eles não sejam comprometidos de nenhuma maneira, caso ocorra um incidente. Um incidente pode ser um desastre natural, falha no sistema ou incidente de segurança.

### Red Team vs. Blue Team

Em infosec, costumamos ouvir os termos **red team** e **blue team**. Simplificando, o **red team** desempenha o papel de atacantes, enquanto o **blue team** desempenha o papel de defensores.

Os membros do red team geralmente desempenham o papel de adversários, tentando invadir a organização para identificar possíveis fraquezas que atacantes reais poderiam explorar para quebrar as defesas da organização. As tarefas mais comuns do red team incluem testes de penetração, engenharia social e outras técnicas ofensivas semelhantes.

Por outro lado, o **blue team** compõe a maioria das funções de infosec. Eles são responsáveis por fortalecer as defesas da organização ao analisar os riscos, desenvolver políticas, responder a ameaças e incidentes e usar ferramentas de segurança de forma eficaz, além de outras tarefas relacionadas.

### Papel dos Testadores de Penetração

Um **avaliador de segurança** (testador de penetração de rede, testador de penetração de aplicações web, red teamer, etc.) ajuda a organização a identificar riscos em suas redes externas e internas. Esses riscos podem incluir vulnerabilidades de rede ou de aplicativos web, exposição de dados sensíveis, configurações incorretas ou problemas que podem prejudicar a reputação da organização. Um bom testador pode trabalhar com o cliente para identificar os riscos, fornecer informações sobre como reproduzi-los e orientar sobre como mitigá-los ou resolvê-los.

As avaliações podem assumir várias formas, desde um teste de penetração de "caixa branca" em todos os sistemas e aplicativos envolvidos, para identificar o maior número possível de vulnerabilidades, até uma avaliação de phishing para verificar o nível de conscientização em segurança dos funcionários, ou uma avaliação de red team focada em um cenário que simule um ator de ameaça do mundo real.

É importante entender a visão mais ampla dos riscos que uma organização enfrenta e seu ambiente para avaliar e classificar com precisão as vulnerabilidades descobertas durante os testes. Um conhecimento profundo do processo de gestão de riscos é crucial para qualquer pessoa que esteja começando na área de segurança da informação.

### Foco Prático

Este módulo enfoca como começar na área de infosec e testes de penetração de uma perspectiva prática, especificamente escolhendo e navegando por uma distribuição de pentest, aprendendo sobre tecnologias comuns e ferramentas essenciais, entendendo os níveis e os fundamentos dos testes de penetração, invadindo nossa primeira caixa no Hack The Box, aprendendo a encontrar e pedir ajuda de maneira eficaz, lidando com problemas comuns e navegando na plataforma Hack The Box.

Embora este módulo use a plataforma **Hack The Box** e máquinas vulneráveis propositalmente como exemplos, as habilidades fundamentais apresentadas se aplicam a qualquer ambiente.
