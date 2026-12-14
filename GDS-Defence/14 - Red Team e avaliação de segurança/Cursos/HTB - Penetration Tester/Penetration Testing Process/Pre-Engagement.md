---
tipo: curso
notion_id: 1c3b843c69aa8168b36ce1ce00354b1b
fonte_url: https://app.notion.com/p/1c3b843c69aa8168b36ce1ce00354b1b
titulo_original: Pre-Engagement
caminho_original:
- GDS Defence
- Cursos
- Penetration Tester Course (HTB)
- Nova base de dados
- Penetration Testing Process
- Tópicos
tags_originais: []
ultima_edicao_origem: '2025-03-27T17:48:04.934Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/avaliacoes-e-escopo
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Penetration Tester Course (HTB)/Untitled/Penetration Testing Process/Tópicos/Pre-Engagement 1c3b843c69aa8168b36ce1ce00354b1b.md
cobertura_conteudo: completa
responsavel: gds_area_14
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
papel_estudo: aula
curso: Penetration Tester Course (HTB)
modulo: Penetration Testing Process
---
# Pre-Engagement

[[14 - Red Team e avaliação de segurança/Cursos/HTB - Penetration Tester/00 - Curso - Penetration Tester Course (HTB)#Penetration Testing Process|Penetration Tester Course (HTB)]]

Categoria: Assessment Specific Stages
Perguntas: Sim

**Pré-engajamento** é a etapa de preparação para o teste de penetração real. Durante essa fase, muitas perguntas são feitas, e alguns acordos contratuais são estabelecidos. O cliente nos informa sobre o que deseja testar, e explicamos em detalhes como tornar o teste o mais eficiente possível.

![[99 - Anexos/GDS Defence/attachments/eaf49ac0-ed93-4aac-959b-65353b8d347d/image.png]]

O processo completo de pré-engajamento consiste em três componentes essenciais:

1. Questionário de Escopo
2. Reunião de Pré-Engajamento
3. Reunião de Kick-Off

Antes que qualquer um desses componentes possa ser discutido em detalhes, um Acordo de Confidencialidade (NDA) deve ser assinado por todas as partes envolvidas. Existem vários tipos de NDA:

| Tipo | Descrição |
| --- | --- |
| **NDA Unilateral** | Esse tipo de NDA obriga apenas uma parte a manter a confidencialidade, permitindo que a outra parte compartilhe a informação recebida com terceiros. |
| **NDA Bilateral** | Nesse tipo, ambas as partes são obrigadas a manter as informações adquiridas confidenciais. Esse é o tipo de NDA mais comum e protege o trabalho dos *penetration testers*. |
| **NDA Multilateral** | O NDA Multilateral é um compromisso de confidencialidade por mais de duas partes. Se conduzirmos um teste de penetração para uma rede cooperativa, todas as partes responsáveis e envolvidas devem assinar esse documento. |

Exceções podem ser feitas em casos urgentes, onde avançamos para a reunião de *kick-off*, que também pode ocorrer via conferência online. É essencial saber quem, dentro da empresa, tem permissão para nos contratar para um teste de penetração, pois não podemos aceitar tal pedido de qualquer pessoa. Imagine, por exemplo, que um funcionário de uma empresa nos contrate sob o pretexto de verificar a segurança da rede corporativa. No entanto, após a conclusão da avaliação, descobrimos que o funcionário queria prejudicar sua própria empresa e não tinha autorização para contratar esse serviço. Isso nos colocaria em uma situação crítica do ponto de vista legal.

Abaixo está uma lista de exemplos (não exaustiva) de membros de empresas que podem estar autorizados a nos contratar para testes de penetração. Isso pode variar conforme a empresa, com organizações maiores não envolvendo diretamente executivos do nível C, delegando a responsabilidade para gerentes sênior de TI, Auditoria ou Segurança da Informação, ou similar.

Cargo

---

Chief Executive Officer (CEO)

---

Chief Technical Officer (CTO)

---

Chief Information Security Officer (CISO)

---

Chief Security Officer (CSO)

---

Chief Risk Officer (CRO)

---

Chief Information Officer (CIO)

---

VP de Auditoria Interna

---

Gerente de Auditoria

---

VP ou Diretor de TI/Segurança da Informação

---

É vital determinar desde o início quem tem autoridade para assinar o contrato, documentos de Regras de Engajamento e quem será o ponto de contato principal e secundário, suporte técnico e contato para escalonamento de qualquer problema.

Essa etapa também exige a preparação de vários documentos antes que o teste de penetração possa ser conduzido, os quais devem ser assinados por nosso cliente e por nós, de forma que a declaração de consentimento possa ser apresentada por escrito, caso seja necessário. Caso contrário, o teste de penetração pode violar o **Computer Misuse Act**. Esses documentos incluem, mas não se limitam a:

| Documento | Momento para Criação |
| --- | --- |
| **1. Acordo de Confidencialidade (NDA)** | Após o Contato Inicial |
| **2. Questionário de Escopo** | Antes da Reunião de Pré-Engajamento |
| **3. Documento de Escopo** | Durante a Reunião de Pré-Engajamento |
| **4. Proposta de Teste de Penetração (Contrato/Escopo de Trabalho - SoW)** | Durante a Reunião de Pré-Engajamento |
| **5. Regras de Engajamento (RoE)** | Antes da Reunião de Kick-Off |
| **6. Acordo de Contratação (Avaliações Físicas)** | Antes da Reunião de Kick-Off |
| **7. Relatórios** | Durante e após o Teste de Penetração |

**Nota Importante**: Esses documentos devem ser revisados e adaptados por um advogado após serem preparados.

### Questionário de Escopo

Após o contato inicial com o cliente, geralmente enviamos um **Questionário de Escopo** para entender melhor os serviços que ele busca. Esse questionário deve explicar claramente nossos serviços e pode pedir ao cliente para escolher um ou mais itens da seguinte lista:

- ☐ Avaliação de Vulnerabilidade Interna
- ☐ Avaliação de Vulnerabilidade Externa
- ☐ Teste de Penetração Interno
- ☐ Teste de Penetração Externo
- ☐ Avaliação de Segurança Sem Fio
- ☐ Avaliação de Segurança de Aplicação
- ☐ Avaliação de Segurança Física
- ☐ Avaliação de Engenharia Social
- ☐ Avaliação de *Red Team*
- ☐ Avaliação de Segurança de Aplicação Web

Para cada um desses, o questionário deve permitir ao cliente ser mais específico sobre a avaliação necessária. Eles precisam de uma avaliação de aplicação web ou móvel? Revisão de código seguro? O teste de penetração interno deve ser *black box* e semi-evasivo? Eles querem apenas uma avaliação de *phishing* na Avaliação de Engenharia Social, ou também chamadas de *vishing*?

Além do tipo de avaliação, nome do cliente, endereço e informações de contato de pessoal-chave, algumas outras informações importantes incluem:

- Quantos *hosts* ativos esperados?
- Quantos IPs/faixas CIDR estão no escopo?
- Quantos domínios/subdomínios estão no escopo?
- Quantas SSIDs de rede sem fio estão no escopo?
- Quantas aplicações web/móveis? Se o teste for autenticado, quantos papéis (usuário padrão, admin, etc.)?
- Para uma avaliação de *phishing*, quantos usuários serão alvo? O cliente fornecerá uma lista ou precisaremos reuni-la via *OSINT*?
- Se o cliente estiver solicitando uma Avaliação Física, quantas localizações? Se vários sites estão no escopo, eles estão geograficamente dispersos?
- Qual é o objetivo da Avaliação de *Red Team*? Alguma atividade (como ataques de *phishing* ou segurança física) está fora do escopo?
- É desejada uma Avaliação de Segurança do Active Directory separada?
- O teste de rede será realizado a partir de um usuário anônimo na rede ou de um usuário de domínio padrão?
- Precisamos contornar o Controle de Acesso à Rede (NAC)?

Essa informação nos ajuda a garantir a alocação dos recursos corretos e a entrega da avaliação conforme as expectativas do cliente, além de fornecer uma proposta precisa com um cronograma de projeto e custos ajustados ao escopo.

### Reunião de Pré-Engajamento

Uma vez que temos uma ideia inicial dos requisitos do cliente, avançamos para a **Reunião de Pré-Engajamento**. Esta reunião discute todos os componentes relevantes e essenciais antes do teste de penetração. As informações coletadas aqui, junto com o Questionário de Escopo, servem como insumos para a Proposta de Teste de Penetração, também conhecida como Contrato ou Escopo de Trabalho (SoW). Podemos pensar nesse processo como uma consulta com o médico antes de exames planejados. Esta fase normalmente ocorre por e-mail e durante uma chamada de conferência online ou reunião presencial.

### Checklist do Contrato

| Item | Descrição |
| --- | --- |
| **☐ NDA** | Acordo de Confidencialidade entre cliente e contratante, cobrindo todas as informações relacionadas ao projeto. Deve ser assinado antes da reunião de *kick-off*. |
| **☐ Objetivos** | Metas que precisam ser alcançadas durante o projeto. Definimos objetivos principais e detalhados. |
| **☐ Escopo** | Componentes individuais a serem testados, como domínios, IPs, *hosts*, contas específicas, etc. |
| **☐ Tipo de Teste** | Escolha do tipo de teste de penetração, com recomendação e justificativa. |
| **☐ Metodologias** | Exemplos incluem: OSSTMM, OWASP, análises autenticadas e não autenticadas, etc. |
| **☐ Locais de Teste** | Externo: Remoto (VPN segura); Interno: Interno ou Remoto (VPN segura). |
| **☐ Estimativa de Tempo** | Estimativas de início e fim do teste, janelas de tempo para ataques específicos (Exploração/Pós-Exploração). |
| **☐ Terceiros** | Determinação de provedores terceirizados. |
| **☐ Teste Evasivo** | Teste de evasão, verificação de técnicas de ataque, dependendo das preferências do cliente. |
| **☐ Riscos** | Informação sobre riscos envolvidos e potenciais consequências. |
| **☐ Limitações e Restrições do Escopo** | Componentes críticos para o funcionamento adequado do cliente que devem ser evitados. |
| **☐ Tratamento da Informação** | Regras específicas, como HIPAA, PCI. |
| **☐ Informação de Contato** | Lista de contatos e prioridade de escalonamento. |

O elemento mais importante desta reunião é a apresentação detalhada do teste de penetração ao cliente e seu foco. Como sabemos, cada infraestrutura é única, e cada cliente tem preferências específicas sobre quais aspectos são mais importantes. Descobrir essas prioridades é uma parte essencial desta reunião.

Podemos pensar nisso como fazer um pedido em um restaurante. Se queremos um bife malpassado e o chef nos serve um bem passado por acreditar que é melhor, não será o que esperávamos. Portanto, devemos priorizar os desejos do cliente e "servir o bife" conforme solicitado.

Com base no Checklist do Contrato e nas informações compartilhadas no escopo, a Proposta de Teste de Penetração (Contrato) e as Regras de Engajamento (RoE) associadas são criadas.

### Regras de Engajamento - Checklist

| Item | Conteúdo |
| --- | --- |
| **☐ Introdução** | Descrição do documento. |
| **☐ Contratante** | Nome da empresa, nome completo do contratante, cargo. |
| **☐ Testadores de Penetração** | Nome da empresa, nome completo dos testadores. |
| **☐ Informações de Contato** | Endereços de correspondência, e-mails e telefones das partes e dos testadores de penetração. |
| **☐ Propósito** | Descrição do objetivo do teste de penetração. |
| **☐ Objetivos** | Descrição dos objetivos a serem alcançados. |
| **☐ Escopo** | Todos os IPs, nomes de domínio, URLs ou faixas CIDR. |
| **☐ Linhas de Comunicação** | Conferências online, ligações, reuniões presenciais ou via e-mail. |
| **☐ Estimativa de Tempo** | Datas de início e término. |
| **☐ Horário para Teste** | Horários do dia para a execução dos testes. |
| **☐ Tipo de Teste de Penetração** | Teste de Penetração Externo/Interno, Avaliações de Vulnerabilidade, Engenharia Social. |
| **☐ Locais do Teste** | Descrição de como a conexão com a rede do cliente será estabelecida. |
| **☐ Metodologias** | OSSTMM, PTES, OWASP e outras. |
| **☐ Objetivos/Flags** | Usuários, arquivos específicos, informações específicas e outros. |
| **☐ Tratamento de Evidências** | Criptografia, protocolos seguros. |
| **☐ Backups de Sistema** | Arquivos de configuração, bancos de dados e outros. |
| **☐ Manuseio de Informação** | Criptografia de dados segura. |
| **☐ Tratamento de Incidentes e Relatórios** | Casos para contato, interrupções de teste, tipo de relatórios. |
| **☐ Reuniões de Status** | Frequência das reuniões, datas, horários e partes envolvidas. |
| **☐ Relatórios** | Tipo, leitores-alvo, foco. |
| **☐ Reteste** | Datas de início e fim do reteste. |
| **☐ Isenções e Limitações de Responsabilidade** | Danos ao sistema, perda de dados. |
| **☐ Permissão para Teste** | Contrato assinado, acordo de contratação. |

### Reunião de Kick-Off

A reunião de *kick-off* geralmente ocorre em um horário agendado e presencialmente após a assinatura de todos os documentos contratuais. Essa reunião geralmente inclui o(s) ponto(s) de contato do cliente (Auditoria Interna, Segurança da Informação, TI, Governança & Risco, etc.), equipe de suporte técnico do cliente (desenvolvedores, administradores de sistema, engenheiros de rede), e a equipe de teste de penetração (gerente de prática, testadores de penetração, às vezes um gerente de projetos ou um representante de conta de vendas). Discutimos a natureza do teste de penetração e como ele será realizado. Geralmente, testes de *Denial of Service* (DoS) não são executados. Explicamos que, se for identificada uma vulnerabilidade crítica, as atividades de teste de penetração serão pausadas, um relatório de notificação de vulnerabilidade será gerado e os contatos de emergência serão acionados.

Devemos também informar nossos clientes sobre os riscos potenciais durante um teste de penetração. Por exemplo, mencionamos que o teste pode gerar muitos registros e alarmes nos aplicativos de segurança deles. Além disso, se métodos como força bruta forem usados, podemos bloquear alguns usuários temporariamente. Os clientes devem nos contatar imediatamente caso o teste cause algum impacto negativo em sua rede.

Explicar o processo de teste de penetração dá a todos os envolvidos uma ideia clara de como será conduzido o teste, demonstrando nossa abordagem profissional. Devemos estar atentos ao nosso público e adaptar a explicação para que até mesmo os menos técnicos possam compreender o processo.

### Acordo de Contratação

Se o teste de penetração incluir avaliação física, um **Acordo de Contratação Adicional** é necessário, pois não se trata apenas de um ambiente virtual, mas também de uma invasão física, onde leis completamente diferentes se aplicam. Caso encontremos funcionários com alta conscientização de segurança e sejamos pegos durante tentativas de engenharia social ou ataque físico, os funcionários podem acionar a polícia. Este acordo adicional funciona como nosso "cartão de saída da prisão" nessas situações.

### Checklist para Avaliações Físicas

Item

---

☐ Introdução

---

☐ Contratante

---

☐ Propósito

---

☐ Objetivo

---

☐ Testadores de Penetração

---

☐ Informações de Contato

---

☐ Endereços Físicos

---

☐ Nome do Edifício

---

☐ Andares

---

☐ Identificações de Salas

---

☐ Componentes Físicos

---

☐ Cronograma

---

☐ Notarização

---

☐ Permissão para Teste

---

### Preparação

Depois que todos os pontos acima forem trabalhados e as informações necessárias obtidas, planejamos nossa abordagem e preparamos tudo. Embora os resultados do teste de penetração ainda sejam desconhecidos, podemos preparar nossas VMs, VPSs e outras ferramentas/sistemas para todos os cenários e situações. Mais informações sobre como configurar esses sistemas podem ser encontradas no módulo de **Configuração**.

Essa preparação robusta e atenção aos detalhes antes do teste assegura que os processos de avaliação sejam executados de maneira profissional, eficaz e alinhada com as necessidades e expectativas dos clientes.

## Perguntas

How many documents must be prepared in total for a penetration test?

- R:
    
    7
