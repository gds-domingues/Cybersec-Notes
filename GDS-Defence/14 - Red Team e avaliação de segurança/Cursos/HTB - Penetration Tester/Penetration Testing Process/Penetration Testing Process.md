---
tipo: curso
notion_id: 1c3b843c69aa818b971bea031016d992
fonte_url: https://app.notion.com/p/1c3b843c69aa818b971bea031016d992
titulo_original: Penetration Testing Process
caminho_original:
- GDS Defence
- Cursos
- Penetration Tester Course (HTB)
- Nova base de dados
- Penetration Testing Process
- Tópicos
tags_originais: []
ultima_edicao_origem: '2025-03-27T17:48:04.932Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- tema/avaliacoes-e-escopo
- estudo/aula
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Penetration Tester Course (HTB)/Untitled/Penetration Testing Process/Tópicos/Penetration Testing Process 1c3b843c69aa818b971bea031016d992.md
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
# Penetration Testing Process

[[14 - Red Team e avaliação de segurança/Cursos/HTB - Penetration Tester/00 - Curso - Penetration Tester Course (HTB)#Penetration Testing Process|Penetration Tester Course (HTB)]]

Categoria: Background & Preparation
Perguntas: Não

Nas ciências sociais, um processo é considerado uma sequência direcionada de eventos. Em um contexto operacional e organizacional, os processos são denominados mais precisamente como processos de trabalho, negócios, produção ou criação de valor. Em sistemas computacionais, processos referem-se a programas em execução, geralmente partes do software de sistema.

É também essencial distinguir entre processos determinísticos e estocásticos. Um processo determinístico é aquele em que cada estado é causalmente dependente de estados e eventos anteriores, sendo determinado por eles. Um processo estocástico, por outro lado, é aquele em que um estado ocorre a partir de outros estados apenas com certa probabilidade, onde apenas condições estatísticas podem ser assumidas. Para nós, várias das definições acima se sobrepõem. Utilizamos a definição de processo de teste de penetração das ciências sociais para representar uma sequência de eventos ligados a processos determinísticos, uma vez que todos os nossos passos são baseados nos eventos e resultados que podemos descobrir ou provocar.

Um processo de teste de penetração é definido por etapas e eventos sucessivos realizados pelo *penetration tester* para encontrar um caminho até o objetivo pré-definido.

Os processos descrevem uma sequência específica de operações dentro de um período determinado que leva ao resultado desejado. É importante observar que os processos não representam uma receita fixa ou um guia passo a passo. Portanto, nossos processos de teste de penetração devem ser abrangentes e flexíveis, pois cada cliente possui uma infraestrutura, expectativas e necessidades únicas.

### Estágios do Teste de Penetração

A maneira mais eficaz de representar e definir esses processos é através de estágios interdependentes. Muitas vezes, encontramos esses processos representados como um ciclo. Se um único componente desse ciclo não for aplicável, o processo completo é interrompido e, estritamente falando, falha. Se reiniciarmos o processo com informações adquiridas, já é uma nova abordagem, sem desfazer o processo anterior.

O problema é que, nessas representações, frequentemente não há um ponto de apoio para expandir nosso processo de teste de penetração. Como discutimos, não existe um guia passo a passo, mas sim etapas que permitem que os passos e abordagens individuais sejam variados e adaptados de forma flexível aos resultados e informações que recebemos. Podemos desenvolver nosso próprio *playbook* com técnicas para diferentes estágios de um teste de penetração, mas cada ambiente é único, e precisamos nos adaptar constantemente.

![[99 - Anexos/GDS Defence/attachments/37ade798-7072-4f53-a4b8-ea2063747223/image.png]]

Exploraremos cada um desses estágios com mais detalhes nas seções seguintes e analisaremos um plano de estudo opcional, mostrando como cada estágio se baseia no anterior e pode ser iterativo. Primeiramente, vejamos os componentes amplos do processo de teste de penetração e discutamos os módulos individuais e sua importância.

Este plano de estudo opcional é baseado em conjuntos de módulos para cada estágio, recomendados para serem concluídos antes de passar para o próximo. Trabalharemos em diferentes fases na maioria dos módulos, realizando etapas como Coleta de Informações, Movimento Lateral e *Pillaging* repetidamente. A separação dos módulos foi projetada para focar no tópico específico, exigindo conhecimento específico que não deve ser ignorado. Lacunas em qualquer um desses conhecimentos podem levar a dificuldades ou mal-entendidos no curso do estudo.

Assim, o processo de teste de penetração com seus estágios se apresenta da seguinte forma:

### Pré-Engajamento

Pré-engajamento envolve educar o cliente e ajustar o contrato. Todos os testes necessários e seus componentes são definidos e registrados contratualmente. Em uma reunião presencial ou chamada de conferência, várias disposições são feitas, como:

- Acordo de Confidencialidade (*Non-Disclosure Agreement*)
- Objetivos
- Escopo
- Estimativa de Tempo
- Regras de Engajamento

### Coleta de Informações

A coleta de informações descreve como obtemos dados sobre os componentes necessários de várias formas. Pesquisamos informações sobre a empresa-alvo e o software e hardware em uso para identificar possíveis brechas de segurança que possam ser exploradas para obter acesso inicial.

### Avaliação de Vulnerabilidades

Ao chegar na fase de Avaliação de Vulnerabilidades, analisamos os resultados da etapa de Coleta de Informações, buscando vulnerabilidades conhecidas nos sistemas, aplicativos e suas versões para descobrir possíveis vetores de ataque. A avaliação de vulnerabilidades envolve a análise de possíveis falhas, tanto manualmente quanto através de ferramentas automatizadas, para determinar o nível de ameaça e a suscetibilidade da infraestrutura de rede da empresa a ataques cibernéticos.

### Exploração

Na fase de Exploração, utilizamos os resultados obtidos para testar e executar ataques contra os vetores potenciais, visando obter acesso inicial aos sistemas-alvo.

### Pós-Exploração

Nesta fase do teste de penetração, já temos acesso ao sistema explorado e garantimos que continuaremos a ter acesso, mesmo que modificações sejam feitas. Podemos tentar escalar nossos privilégios para obter os direitos mais altos e buscar dados sensíveis, como credenciais ou outros dados que o cliente deseja proteger (*pillaging*). Às vezes, realizamos a pós-exploração para demonstrar ao cliente o impacto do nosso acesso, enquanto em outras, fazemos isso como entrada para o processo de Movimento Lateral descrito a seguir.

### Movimento Lateral

Movimento lateral descreve a movimentação dentro da rede interna da empresa-alvo para acessar outros *hosts* em mesmo nível ou nível mais alto de privilégio. É um processo iterativo combinado com atividades de pós-exploração até atingirmos nosso objetivo. Por exemplo, ganhamos um ponto de apoio em um servidor web, escalamos privilégios e encontramos uma senha no registro. Realizamos uma enumeração adicional e vemos que essa senha permite o acesso a um servidor de banco de dados como usuário administrador local. A partir daí, podemos buscar dados sensíveis no banco de dados e encontrar outras credenciais para avançar ainda mais na rede. Nesta fase, utilizamos várias técnicas baseadas nas informações encontradas no *host* ou servidor explorado.

### Prova de Conceito

Nesta etapa, documentamos, passo a passo, os métodos que utilizamos para comprometer a rede ou alcançar algum nível de acesso. Nosso objetivo é mostrar como foi possível conectar múltiplas fraquezas para alcançar nosso objetivo, ajudando o cliente a priorizar os esforços de remediação. Documentar bem nossos passos é fundamental para que o cliente compreenda o que conseguimos fazer, facilitando seus esforços de remediação. Sempre que possível, podemos criar scripts para automatizar as etapas realizadas, facilitando a reprodução dos resultados para o cliente.

### Pós-Engajamento

Durante o pós-engajamento, preparamos documentação detalhada para que os administradores e a gerência da empresa entendam a gravidade das vulnerabilidades encontradas. Nessa fase, também limpamos todos os rastros de nossas ações nos *hosts* e servidores. Criamos os entregáveis para o cliente, realizamos uma reunião para revisão do relatório e, às vezes, entregamos uma apresentação executiva para os diretores ou conselho administrativo. Por fim, arquivamos nossos dados de teste conforme as obrigações contratuais e políticas da empresa, retendo-os por um período determinado ou até realizarmos uma avaliação pós-remediação (reteste) para verificar as correções do cliente.

### Importância

É fundamental internalizar esse procedimento e usá-lo como base para todos os nossos compromissos técnicos. Cada componente de cada estágio permite que entendamos onde precisamos melhorar e onde estão as principais dificuldades e lacunas de conhecimento. Por exemplo, podemos pensar em um site como um alvo a ser estudado.

### Estágios e Descrições:

1. **Pré-Engajamento:** Criar todos os documentos necessários, discutir os objetivos da avaliação e esclarecer dúvidas.
2. **Coleta de Informações:** Investigar o site existente da empresa que estamos avaliando, identificando as tecnologias em uso e entendendo o funcionamento da aplicação.
3. **Avaliação de Vulnerabilidades:** Procurar vulnerabilidades conhecidas e investigar funcionalidades que possam permitir ações não intencionais.
4. **Exploração:** Preparar código de exploração, ferramentas e ambiente para testar vulnerabilidades no servidor web.
5. **Pós-Exploração:** Após explorar o alvo com sucesso, coletar informações adicionais e examinar o servidor internamente, buscando escalar privilégios se necessário.
6. **Movimento Lateral:** Se houver outros servidores e *hosts* no escopo, mover-se pela rede usando as informações coletadas para acessar novos sistemas.
7. **Prova de Conceito:** Criar uma prova de conceito para demonstrar a existência das vulnerabilidades, automatizando etapas individuais quando possível.
8. **Pós-Engajamento:** Finalizar e apresentar a documentação ao cliente, realizar uma reunião de revisão do relatório e fornecer suporte adicional para a equipe de remediação, se necessário.
