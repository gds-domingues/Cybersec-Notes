---
tipo: curso
notion_id: 1c3b843c69aa81aa9daec657dcaba4e1
fonte_url: https://app.notion.com/p/1c3b843c69aa81aa9daec657dcaba4e1
titulo_original: Principle of least privilege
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
- tema/autorizacao
- estudo/aula
estado_importacao: integral
cobertura_conteudo: completa
responsavel: gds_area_16
estado_pendencia: sem_pendencias_identificadas
pendencias: []
areas_de_origem:
- 06 - Identidade e acesso
papel_estudo: aula
curso: Google Cybersecurity Certificate
modulo: 05 - Ativos e ameaças · Módulo II
areas_relacionadas:
- area/identidade-e-acesso
---
# Principle of least privilege

[[16 - Engenharia de detecção e threat hunting/Cursos/Google Cybersecurity/00 - Curso - Google Cybersecurity Certificate#05 - Ativos e ameaças · Módulo II|Google Cybersecurity Certificate]]  ·  [[06 - Identidade e acesso/Mapa - Identidade e acesso|Identidade e acesso]]

<b>Princípio do Menor Privilégio: Reforçando a Segurança de Dados Sensíveis</b>

Controles de segurança são essenciais para manter dados sensíveis privados e seguros. Um dos controles mais comuns é o princípio do menor privilégio, também conhecido como PoLP ou menor privilégio. O princípio do menor privilégio é um conceito de segurança no qual um usuário recebe apenas o nível mínimo de acesso e autorização necessário para concluir uma tarefa ou função.

Menor privilégio é um controle fundamental de segurança que apoia a tríade de confidencialidade, integridade e disponibilidade (CIA) das informações. Nesta leitura, você aprenderá como o princípio do menor privilégio reduz o risco, como é comumente implementado e por que deve ser auditado regularmente.

---

<b>Reduzindo o Risco através da Limitação de Acesso</b>

Toda empresa precisa planejar o risco de roubo, uso indevido ou abuso de dados. A implementação do princípio do menor privilégio pode reduzir significativamente o risco de incidentes custosos, como violações de dados, ao:

- Limitar o acesso a informações sensíveis
- Reduzir as chances de modificação, adulteração ou perda acidental de dados
- Apoiar o monitoramento e administração do sistema

Menor privilégio reduz consideravelmente a probabilidade de um ataque bem-sucedido, conectando recursos específicos a usuários específicos e estabelecendo limites sobre o que eles podem fazer. É um controle de segurança importante que deve ser aplicado a qualquer ativo. Definir claramente quem ou o que são seus usuários é geralmente o primeiro passo para implementar o menor privilégio de maneira eficaz.

<i>Nota: Menor privilégio está intimamente relacionado a outro princípio fundamental de segurança, a separação de deveres — um conceito de segurança que divide tarefas e responsabilidades entre diferentes usuários para evitar dar a um único usuário controle completo sobre funções críticas do negócio. Você aprenderá mais sobre a separação de deveres em uma leitura diferente sobre gerenciamento de identidade e acesso.</i>

---

<b>Determinando Acesso e Autorização</b>

Para implementar o menor privilégio, o acesso e a autorização devem ser determinados primeiro. Existem duas perguntas a serem feitas para fazer isso:

1. <i>Quem é o usuário?</i>
2. <i>Quanto acesso eles precisam a um recurso específico?</i>

Determinar quem é o usuário geralmente é direto. Um usuário pode se referir a uma pessoa, como um cliente, um funcionário ou um fornecedor. Também pode se referir a um dispositivo ou software conectado à rede de negócios. Em geral, cada usuário deve ter sua própria conta. As contas geralmente são armazenadas e gerenciadas dentro do serviço de diretório de uma organização.

<b>Tipos Comuns de Contas de Usuário:</b>

- <i>Contas de Convidado:</i> Fornecidas a usuários externos que precisam acessar uma rede interna, como clientes, clientes, contratados ou parceiros de negócios.
- <i>Contas de Usuário:</i> Atribuídas a funcionários com base em suas funções.
- <i>Contas de Serviço:</i> Concedidas a aplicativos ou software que precisa interagir com outros softwares na rede.
- <i>Contas Privilegiadas:</i> Possuem permissões elevadas ou acesso administrativo.

É uma prática recomendada determinar um nível básico de acesso para cada tipo de conta antes de implementar o menor privilégio. No entanto, o nível apropriado de acesso pode mudar de um momento para o outro. Por exemplo, um representante de suporte ao cliente só deve ter acesso às suas informações enquanto estiver ajudando você. Seu acesso aos dados deve se tornar inacessível quando o agente de suporte começa a ajudar outro cliente e não está mais ativamente ajudando você. O menor privilégio só pode reduzir o risco se as contas de usuário forem monitoradas de maneira rotineira e consistente.

<i>Pro dica: Senhas desempenham um papel importante ao implementar o princípio do menor privilégio. Mesmo que as contas de usuário sejam atribuídas adequadamente, uma senha insegura pode comprometer seus sistemas.</i>

---

<b>Auditoria de Privilégios de Conta</b>

Configurar as contas de usuário certas e atribuir a elas os privilégios apropriados é uma etapa importante para implementar o menor privilégio. Auditar periodicamente essas contas é uma parte fundamental para manter os sistemas da empresa seguros.

Existem três abordagens comuns para auditar contas de usuário:

1. <b>Auditorias de Uso:</b> Ao conduzir uma auditoria de uso, a equipe de segurança revisará quais recursos cada conta está acessando e o que o usuário está fazendo com o recurso. As auditorias de uso podem ajudar a determinar se os usuários estão agindo de acordo com as políticas de segurança da organização. Elas também podem ajudar a identificar se um usuário tem permissões que podem ser revogadas porque não estão mais sendo usadas.
2. <b>Auditorias de Privilégios:</b> Os usuários tendem a acumular mais privilégios de acesso do que precisam ao longo do tempo, um problema conhecido como "privilege creep" (acúmulo de privilégios). Isso pode ocorrer se um funcionário recebe uma promoção ou muda de equipe e suas responsabilidades mudam. As auditorias de privilégios avaliam se a função de um usuário está alinhada com os recursos aos quais eles têm acesso.
3. <b>Auditorias de Alterações de Conta:</b> Os serviços de diretório de conta mantêm registros e logs associados a cada usuário. As alterações em uma conta geralmente são salvas e podem ser usadas para auditar o diretório em busca de atividades suspeitas, como várias tentativas de alterar a senha de uma conta. Realizar auditorias de alterações de conta ajuda a garantir que todas as alterações de conta sejam feitas por usuários autorizados.

<i>Nota: A maioria dos serviços de diretório pode ser configurada para alertar os administradores do sistema sobre atividades suspeitas.</i>

---

<b>Principais Conclusões</b>

O princípio do menor privilégio é um controle de segurança que pode reduzir o risco de acesso não autorizado a informações e recursos sensíveis. Configurar e configurar contas de usuário com os níveis certos de acesso e autorização é um passo importante para implementar o menor privilégio. Auditar contas de usuário e revogar direitos de acesso desnecessários é uma prática importante que ajuda a manter a confidencialidade, integridade e disponibilidade da informação.

[Original no Notion](https://app.notion.com/p/1c3b843c69aa81aa9daec657dcaba4e1)
