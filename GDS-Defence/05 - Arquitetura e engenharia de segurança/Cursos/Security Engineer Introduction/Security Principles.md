---
tipo: curso
notion_id: 1c3b843c69aa810f89a1fd5753534dbd
fonte_url: https://app.notion.com/p/1c3b843c69aa810f89a1fd5753534dbd
titulo_original: Security Principles
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
- Security Engineer Introduction
- Introduction to Security Engineering
tags_originais: []
ultima_edicao_origem: '2025-03-27T17:39:00.305Z'
tags:
- area/arquitetura-e-engenharia-de-seguranca
- tipo/curso
- origem/gds-defence
- tema/principios-de-seguranca
- estudo/aula
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Security Engineer Introduction/Introduction to Security Engineering/Security Principles 1c3b843c69aa810f89a1fd5753534dbd.md
cobertura_conteudo: completa
responsavel: gds_area_05
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
notion_ids_associados:
- 1c3b843c69aa811f93c3f4a923afaf6b
- 1c3b843c69aa818ca94bc1ee3d06967d
fontes_associadas:
- https://app.notion.com/p/1c3b843c69aa811f93c3f4a923afaf6b
- https://app.notion.com/p/1c3b843c69aa818ca94bc1ee3d06967d
caminhos_notion_associados:
- GDS Defence / Conteúdo / Cursos / Cursos / Uma Semana de CyberSec / Dias / Básico de Engenharia de Segurança
- 'GDS Defence / Cursos / 30 Dias de CyberSec / Introduction to Security Engineering '
areas_de_origem:
- 01 - Fundamentos de segurança
cursos_associados:
- 30 Dias de CyberSec
- Uma Semana de CyberSec
papel_estudo: aula
curso: Security Engineer Introduction
modulo: Aulas e materiais
areas_relacionadas:
- area/fundamentos-de-seguranca
---
# Security Principles

[[05 - Arquitetura e engenharia de segurança/Cursos/Security Engineer Introduction/00 - Curso - Security Engineer Introduction#Aulas e materiais|Security Engineer Introduction]]  ·  [[01 - Fundamentos de segurança/Mapa - Fundamentos de segurança|Fundamentos de segurança]]

Também em [[01 - Fundamentos de segurança/Cursos/30 Dias de CyberSec/00 - Curso - 30 Dias de CyberSec|30 Dias de CyberSec]] · [[01 - Fundamentos de segurança/Cursos/Uma Semana de CyberSec/00 - Curso - Uma Semana de CyberSec|Uma Semana de CyberSec]]

![[99 - Anexos/GDS Defence/attachments/7297ad84-6a4f-44fc-a44e-a78ee26c4ff6/Untitled.png]]

## Introduction

**Desvendando os Princípios de Segurança: Protegendo Contra Adversários Diversos**

A segurança tornou-se uma palavra da moda; toda empresa quer afirmar que seu produto ou serviço é seguro. Mas será que é mesmo?

Antes de começarmos a discutir os diferentes princípios de segurança, é vital conhecer o adversário contra o qual estamos protegendo nossos ativos. Estamos tentando impedir que uma criança acesse nosso laptop? Ou estamos protegendo um laptop que contém projetos técnicos no valor de milhões de dólares? Utilizar os mesmos mecanismos de proteção contra crianças e atores de espionagem industrial seria absurdo. Consequentemente, conhecer nosso adversário é crucial para aprender sobre seus ataques e começar a implementar controles de segurança apropriados.

**Entendendo o Adversário:**

- **Adversários Diversificados:**
    - Conhecendo o espectro de adversários, desde crianças curiosas até atores de espionagem industrial.

**Alcançando a Segurança Aprimorada:**

- **Impossibilidade de Segurança Perfeita:**
    - Reconhecendo que a segurança perfeita é impossível; nenhum sistema é 100% seguro.
    - Buscamos aprimorar nossa postura de segurança para dificultar o acesso dos adversários.

**Objetivo desta Sala:**

O objetivo desta sala é:

1. **Explicar as Funções de Segurança:**
    - Confidencialidade, Integridade e Disponibilidade (CIA).
2. **Apresentar o oposto da tríade de segurança, CIA:**
    - Divulgação, Alteração e Destruição/Negação (DAD).
3. **Introduzir Conceitos Fundamentais de Modelos de Segurança:**
    - Como o modelo Bell-LaPadula.
4. **Explicar Princípios de Segurança, como:**
    - Defesa em Profundidade, Zero Trust e Confiança, mas Verificar.
5. **Apresentar ISO/IEC 19249.**
6. **Explicar a Diferença entre Vulnerabilidade, Ameaça e Risco.**

## CIA

**Triângulo CIA**

Antes de descrevermos algo como seguro, precisamos entender melhor o que compõe a segurança. Ao avaliar a segurança de um sistema, é necessário pensar na tríade de segurança: confidencialidade, integridade e disponibilidade (CIA).

**Confidencialidade:**

- Garante que apenas as pessoas ou destinatários pretendidos possam acessar os dados.

**Integridade:**

- Visa garantir que os dados não possam ser alterados; além disso, podemos detectar qualquer alteração se ocorrer.

**Disponibilidade:**

- Visa garantir que o sistema ou serviço esteja disponível quando necessário.

Vamos considerar a tríade CIA ao fazer um pedido de compras online:

**Confidencialidade:**

- Durante as compras online, espera-se que o número do seu cartão de crédito seja divulgado apenas à entidade que processa o pagamento. Se houver dúvidas sobre a divulgação a uma parte não confiável, a transação provavelmente será interrompida.

**Integridade:**

- Se um intruso puder alterar o endereço de entrega que você enviou, o pacote será enviado para outra pessoa. Sem integridade de dados, você pode hesitar em fazer um pedido com esse vendedor.

**Disponibilidade:**

- Para fazer seu pedido online, você usará o site da loja ou seu aplicativo oficial. Se o serviço estiver indisponível, você não poderá navegar nos produtos nem fazer um pedido.

Vamos considerar a CIA em registros de pacientes e sistemas relacionados:

**Confidencialidade:**

- De acordo com várias leis em países modernos, os provedores de saúde devem garantir e manter a confidencialidade dos registros médicos.

**Integridade:**

- Se um registro de paciente for alterado acidentalmente ou de maneira maliciosa, pode resultar em um tratamento errado, levando a situações potencialmente letais.

**Disponibilidade:**

- Quando um paciente visita uma clínica para acompanhamento, o sistema deve estar disponível. Um sistema indisponível torna o diagnóstico médico mais desafiador e sujeito a erros.

A ênfase não precisa ser a mesma nas três funções de segurança. Por exemplo, um anúncio universitário, embora geralmente não seja confidencial, a integridade do documento é crítica.

**Além do CIA**

Indo um passo além da tríade CIA, podemos pensar em:

**Autenticidade:**

- Garante que o documento/arquivo/dados sejam da fonte declarada.

**Não Repúdio:**

- Garante que a fonte original não possa negar ser a fonte de um documento/arquivo/dados específico.

Esses dois requisitos são intimamente relacionados e são vitais para vários domínios, como compras, diagnóstico de pacientes e serviços bancários.

**Hexágono Parkeriano**

Em 1998, Donn Parker propôs o Hexágono Parkeriano, um conjunto de seis elementos de segurança:

- Disponibilidade
- Utilidade
- Integridade
- Autenticidade
- Confidencialidade
- Posse

Já cobrimos quatro desses elementos. Vamos discutir os dois restantes:

**Utilidade:**

- Foca na utilidade da informação, ou seja, sua capacidade de ser útil.

**Posse:**

- Requer proteção da informação contra tomada, cópia ou controle não autorizado.

## ***Answer the questions below***

Click on "View Site" and answer the five questions. What is the flag that you obtained at the end?

R: THM{CIA_TRIAD}

![[99 - Anexos/GDS Defence/attachments/394b754d-bee7-4893-a62e-8ad056deca2d/Untitled.png]]

![[99 - Anexos/GDS Defence/attachments/acff19ea-c091-4d62-97bd-b22c807d593c/Untitled.png]]

![[99 - Anexos/GDS Defence/attachments/1334aecc-d68a-450f-8ae6-bd7659a26d9b/Untitled.png]]

![[99 - Anexos/GDS Defence/attachments/4e412f1e-a073-443d-9147-29322b42a1f9/Untitled.png]]

![[99 - Anexos/GDS Defence/attachments/d66625e7-1c37-4f79-be63-6f19d4d7af3f/Untitled.png]]

## DAD

**Triângulo DAD e Proteção de Sistemas: Garantindo a Segurança Completa**

A segurança de um sistema pode ser atacada por meio de várias formas, seja pela divulgação de dados sigilosos, alteração de dados ou destruição dos mesmos.

**Ataques à Segurança:**

1. **Divulgação (Disclosure):**
    - Oposto da confidencialidade; divulgar dados confidenciais configura um ataque à confidencialidade.
2. **Alteração (Alteration):**
    - Oposto da integridade; a integridade de um cheque, por exemplo, é indispensável.
3. **Destruição/Negação (Destruction/Denial):**
    - Oposto da disponibilidade.

O oposto da Tríade CIA seria a Tríade DAD: Divulgação, Alteração e Destruição.

**Exemplo em Registros de Pacientes:**

1. **Divulgação:**
    - Em países modernos, os provedores de saúde devem manter a confidencialidade dos registros médicos. Um ataque de divulgação, onde os registros médicos são roubados e divulgados online, resultaria em perdas significativas para o provedor de saúde.
2. **Alteração:**
    - Se um atacante conseguir modificar registros médicos de pacientes, isso pode levar a administração de tratamento incorreto, tornando o ataque de alteração potencialmente fatal.
3. **Destruição/Negação:**
    - Se uma instituição médica que opera sem papel se tornar alvo de um ataque que torna os sistemas de banco de dados indisponíveis, a instituição ficará incapaz de operar corretamente. Isso pode levar à interrupção total da instalação durante o ataque de negação.

**Proteção Abrangente:**

- Proteger contra divulgação, alteração e destruição/negação é de extrema importância, equivalendo à manutenção de confidencialidade, integridade e disponibilidade.

**Equilíbrio nas Práticas de Segurança:**

- A implementação adequada dos princípios de segurança requer um equilíbrio entre confidencialidade, integridade e disponibilidade.

Ao extremar a proteção da confidencialidade e integridade, a disponibilidade pode ser prejudicada, e aumentar excessivamente a disponibilidade pode resultar na perda de confidencialidade e integridade. Encontrar esse equilíbrio é fundamental para práticas de segurança sólidas.

## ***Answer the questions below***

The attacker managed to gain access to customer records and dumped them online. What is this attack?

R: disclosure, “Oposto da confidencialidade; divulgar dados confidenciais configura um ataque à confidencialidade.”

A group of attackers were able to locate both the main and the backup power supply systems and switch them off. As a result, the whole network was shut down. What is this attack?

R: Destruction/Denial, “Se uma instituição médica que opera sem papel se tornar alvo de um ataque que torna os sistemas de banco de dados indisponíveis, a instituição ficará incapaz de operar corretamente. Isso pode levar à interrupção total da instalação durante o ataque de negação.”

## Fundamental Concepts of Security Models

**Modelos de Segurança: Fundamentais para Garantir Confidencialidade, Integridade e Disponibilidade**

Entendemos que a tríade de segurança é representada por Confidencialidade, Integridade e Disponibilidade (CIA). A pergunta que surge é: como podemos criar um sistema que assegure uma ou mais funções de segurança? A resposta está no uso de modelos de segurança. Nesta tarefa, apresentaremos três modelos de segurança fundamentais:

**1. Modelo Bell-LaPadula:**

- *Propriedade de Segurança Simples:*
    - "No read up"; um sujeito em um nível de segurança inferior não pode ler um objeto em um nível de segurança superior.
- *Propriedade de Segurança Star:*
    - "No write down"; um sujeito em um nível de segurança superior não pode escrever em um objeto em um nível de segurança inferior.
- *Propriedade de Segurança Discricionária:*
    - Usa uma matriz de acesso para permitir operações de leitura e gravação.

Limitações do Modelo Bell-LaPadula:

- Não foi projetado para lidar com compartilhamento de arquivos.

**2. Modelo Biba:**

- *Propriedade de Integridade Simples:*
    - "No read down"; um sujeito de integridade superior não deve ler de um objeto de integridade inferior.
- *Propriedade de Integridade Star:*
    - "No write up"; um sujeito de integridade inferior não deve escrever em um objeto de integridade superior.

Limitações do Modelo Biba:

- Não aborda ameaças internas (ameaças internas).

**3. Modelo Clark-Wilson:**

- Conceitos-chave:
    - *Item de Dados Restrito (CDI):*
        - Tipo de dado cuja integridade queremos preservar.
    - *Item de Dados Não Restrito (UDI):*
        - Todos os tipos de dados além do CDI, como entrada do usuário e do sistema.
    - *Procedimentos de Transformação (TPs):*
        - Operações programadas, como leitura e gravação, que devem manter a integridade dos CDIs.
    - *Procedimentos de Verificação de Integridade (IVPs):*
        - Verificam e garantem a validade dos CDIs.

Além desses modelos, existem muitos outros, como o modelo Brewer and Nash, Goguen-Meseguer, Sutherland, Graham-Denning e Harrison-Ruzzo-Ullman, que podem ser explorados pelo leitor.

## ***Answer the questions below***

Click on "View Site" and answer the four questions. What is the flag that you obtained at the end?

R: THM{SECURITY_MODELS}

![[99 - Anexos/GDS Defence/attachments/dc6ce210-2bb8-4dd8-bb93-2fb8714107dd/Untitled.png]]

![[99 - Anexos/GDS Defence/attachments/cb6e058a-dc41-4264-9cfe-c68690720c8d/Untitled.png]]

![[99 - Anexos/GDS Defence/attachments/e0949a5e-739f-4241-9160-5c6b65bb98e8/Untitled.png]]

![[99 - Anexos/GDS Defence/attachments/34f14519-769c-42fe-9ea7-93a4c5f82f32/Untitled.png]]

## Deference-in-Depth

**Defesa em Profundidade: Reforçando a Segurança por Meio de Múltiplos Níveis**

A Defesa em Profundidade refere-se à criação de um sistema de segurança com vários níveis, sendo também conhecida como Segurança Multinível.

### **Analogia de Segurança: Protegendo Itens Valiosos**

Imagine uma gaveta trancada onde você guarda documentos importantes e itens valiosos. A gaveta está trancada, mas você gostaria que o cadeado da gaveta não fosse a única coisa entre um ladrão e seus pertences caros. Ao pensar em segurança multinível, preferiríamos que a gaveta estivesse trancada, o quarto relevante estivesse trancado, a porta principal do apartamento estivesse trancada, o portão do prédio estivesse trancado e talvez até mesmo adicionar algumas câmeras de segurança ao longo do caminho.

### **Princípios da Defesa em Profundidade:**

1. **Camadas de Proteção:**
    - Implementar múltiplas camadas de segurança.
2. **Controle de Acesso:**
    - Gerenciar quem pode acessar diferentes níveis de recursos.
3. **Monitoramento Contínuo:**
    - Utilizar sistemas de vigilância para monitorar atividades suspeitas.
4. **Diversidade de Tecnologias:**
    - Empregar uma variedade de tecnologias para evitar vulnerabilidades únicas.

### **Benefícios da Abordagem Multinível:**

- **Resistência Adicional:**
    - Mesmo se uma camada for comprometida, outras permanecem como barreiras.
- **Dificulta Ataques:**
    - A complexidade extra desencoraja e dificulta os ataques.
- **Identificação Antecipada:**
    - Múltiplos pontos de monitoramento facilitam a detecção precoce de ameaças.

A implementação da Defesa em Profundidade não visa parar todos os possíveis ataques, mas sim bloquear a maioria deles e retardar os demais.

## ISO/IEC 19249

**ISO/IEC 19249:2017 - Princípios Arquiteturais e de Design para Produtos, Sistemas e Aplicações Seguras**

O ISO (International Organization for Standardization) e o IEC (International Electrotechnical Commission) criaram o ISO/IEC 19249:2017, focando em técnicas de segurança. Exploraremos brevemente esse padrão, abordando seus cinco princípios arquiteturais e cinco princípios de design para produtos, sistemas e aplicações seguras.

### **Princípios Arquiteturais (ISO/IEC 19249):**

1. **Separação de Domínio:**
    - Agrupamento de componentes relacionados como uma entidade única.
    - Exemplo: Níveis de privilégio em processadores x86.
2. **Camadas (Layering):**
    - Estruturação do sistema em múltiplos níveis ou camadas abstratas.
    - Exemplo: Modelo OSI com sete camadas em redes.
3. **Encapsulamento:**
    - Ocultação de implementações de baixo nível em programação orientada a objetos (OOP).
    - Exemplo: Uso de Interface de Programação de Aplicações (API) para acessar um banco de dados.
4. **Redundância:**
    - Garantia de disponibilidade e integridade por meio de duplicação.
    - Exemplo: Configuração RAID 5 com três discos.
5. **Virtualização:**
    - Compartilhamento de hardware entre múltiplos sistemas operacionais.
    - Exemplo: Virtualização em serviços de nuvem.

### **Princípios de Design (ISO/IEC 19249):**

1. **Princípio do Menor Privilégio:**
    - Concessão mínima de permissões necessárias para realizar uma tarefa.
    - Exemplo: Atribuir apenas direitos de leitura a um usuário que precisa visualizar um documento.
2. **Minimização da Superfície de Ataque:**
    - Redução de vulnerabilidades conhecidas e desconhecidas.
    - Exemplo: Desabilitar serviços desnecessários em um sistema Linux.
3. **Validação Centralizada de Parâmetros:**
    - Centralização da validação de entrada para prevenir exploração de vulnerabilidades.
    - Exemplo: Validar parâmetros em uma biblioteca ou sistema específico.
4. **Serviços de Segurança Gerais Centralizados:**
    - Centralização de todos os serviços de segurança.
    - Exemplo: Criação de um servidor centralizado para autenticação.
5. **Preparação para Tratamento de Erros e Exceções:**
    - Projeto do sistema considerando falhas seguras.
    - Exemplo: Bloquear todo o tráfego se um firewall falhar, evitando vazamento de informações.

Estes princípios fornecem diretrizes valiosas para criar ambientes seguros. Ao responder às perguntas seguintes, faça referência aos números correspondentes aos princípios mencionados no ISO/IEC 19249.

## ***Answer the questions below***

Which principle are you applying when you turn off an insecure server that is not critical to the business?

R: 2, “Estruturação do sistema em múltiplos níveis ou camadas abstratas”

Your company hired a new sales representative. Which principle are they applying when they tell you to give them access only to the company products and prices?

R: 1, “Concessão mínima de permissões necessárias para realizar uma tarefa.”

While reading the code of an ATM, you noticed a huge chunk of code to handle unexpected situations such as network disconnection and power failure. Which principle are they applying?

R: 5, “Projeto do sistema considerando falhas seguras.”

## Zero Trust versus Security Models

**Princípios de Confiança em Segurança da Informação**

A confiança é um tópico complexo na segurança da informação, sendo indispensável para o funcionamento cotidiano. Na prática, não podemos operar sem confiar em certas entidades. No contexto de fornecedores de laptops, por exemplo, a desconfiança pode levar à reconstrução do sistema ou até mesmo à interrupção total do uso do hardware. No âmbito empresarial, a confiança se torna ainda mais crucial, exigindo princípios de segurança orientadores. Dois desses princípios são particularmente relevantes quando tratamos de confiança:

### **Princípio Confie, mas Verifique:**

- Este princípio preconiza a necessidade de verificação mesmo quando há confiança em uma entidade ou em seu comportamento, seja um usuário ou um sistema.
- A verificação envolve a implementação de mecanismos de log adequados, exigindo a análise dos registros para garantir a normalidade.
- Ferramentas automatizadas, como proxies, sistemas de detecção e prevenção de intrusões, são essenciais para viabilizar a verificação, especialmente diante do volume de ações realizadas por uma única entidade.

### **Princípio de Confiança Zero:**

- Este princípio considera a confiança como uma vulnerabilidade, focando em ameaças internas.
- Ao tratar a confiança como uma vulnerabilidade, o Confiança Zero busca eliminá-la, adotando a abordagem "nunca confie, sempre verifique".
- Nenhuma entidade é automaticamente confiável; autenticação e autorização são requisitos fundamentais antes do acesso a qualquer recurso.
- A arquitetura Confiança Zero não confia na localização ou propriedade do dispositivo, ao contrário de modelos mais antigos que confiavam em redes internas ou dispositivos pertencentes à empresa.

### **Implementações práticas do Princípio Confiança Zero:**

- **Microsegmentação:** Design de rede onde um segmento pode ser tão pequeno quanto um único host, exigindo autenticação e verificações rigorosas de controle de acesso entre segmentos.

Há limitações na aplicação total do Confiança Zero, especialmente considerando seu possível impacto negativo nos negócios. No entanto, sua aplicação, na medida do possível, continua sendo uma prática valiosa em segurança da informação.

## Threat versus Risk

**Termos Cruciais em Segurança da Informação**

Em segurança da informação, é fundamental compreender três termos essenciais para evitar qualquer confusão.

### **Vulnerabilidade:**

- **Definição:** Vulnerável significa suscetível a ataques ou danos. Em segurança da informação, uma vulnerabilidade representa uma fraqueza no sistema.

### **Ameaça:**

- **Definição:** Uma ameaça refere-se a um perigo potencial associado a essa fraqueza ou vulnerabilidade.

### **Risco:**

- **Definição:** O risco está relacionado à probabilidade de um ator malicioso explorar uma vulnerabilidade e ao impacto resultante nos negócios.

Fora dos sistemas de informação, imagine uma sala de exposições com portas e janelas feitas de vidro comum, o que cria uma vulnerabilidade devido à natureza do vidro. Como resultado, existe a ameaça de que as portas e janelas de vidro possam ser quebradas. Os proprietários da sala de exposições devem contemplar o risco, ou seja, a probabilidade de uma porta ou janela de vidro ser quebrada e o impacto resultante nos negócios.

Considere outro exemplo diretamente relacionado aos sistemas de informação. Se você trabalha em um hospital que utiliza um determinado sistema de banco de dados para armazenar todos os registros médicos e descobre que esse sistema não apenas possui uma vulnerabilidade, mas também um código de exploração funcional de prova de conceito foi divulgado, indicando uma ameaça real, é crucial considerar o risco resultante e decidir os próximos passos.

Abordaremos detalhadamente ameaças e riscos em uma sala separada.

## Conclusion

**Princípios de Segurança: Recapitulação e Modelo de Responsabilidade Compartilhada**

Esta seção abordou diversos princípios e conceitos relacionados à segurança. Neste ponto, você deve estar bastante familiarizado com os conceitos de CIA e DAD, assim como termos como autenticidade, repúdio, vulnerabilidade, ameaça e risco. Exploramos três modelos de segurança e o ISO/IEC 19249. Também discutimos diferentes princípios de segurança, como defesa em profundidade, confiança mas verificação e confiança zero.

### **Modelo de Responsabilidade Compartilhada:**

Por fim, vale a pena mencionar o Modelo de Responsabilidade Compartilhada, especialmente com a crescente dependência de serviços em nuvem. Vários aspectos são necessários para garantir uma segurança adequada, abrangendo hardware, infraestrutura de rede, sistemas operacionais, aplicativos, etc. No entanto, os clientes que utilizam serviços em nuvem têm diferentes níveis de acesso, dependendo dos serviços em nuvem que utilizam.

- **IaaS (Infraestrutura como Serviço):**
    - Controle total (e responsabilidade) sobre o sistema operacional.
- **SaaS (Software como Serviço):**
    - Sem acesso direto ao sistema operacional subjacente.

Portanto, alcançar a segurança em um ambiente de nuvem requer que tanto o provedor de serviços em nuvem quanto o usuário desempenhem seus papéis. O Modelo de Responsabilidade Compartilhada é um framework de segurança em nuvem que garante que cada parte esteja ciente de suas responsabilidades.

Ao concluir a seção de Princípios de Segurança, sinta-se à vontade para prosseguir para a sala de Introdução à Criptografia.

![[99 - Anexos/GDS Defence/attachments/c84ec768-e012-4d7d-80a6-b212f6e19e72/Untitled.png]]
