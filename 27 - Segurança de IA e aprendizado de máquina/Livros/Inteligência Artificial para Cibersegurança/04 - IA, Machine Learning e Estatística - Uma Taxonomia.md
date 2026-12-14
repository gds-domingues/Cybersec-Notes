---
tipo: referência
notion_id: 1c3b843c69aa81ea9bbbf8aee3b50541
fonte_url: https://app.notion.com/p/1c3b843c69aa81ea9bbbf8aee3b50541
titulo_original: IA, Machine Learning e Estatística - Uma Taxonomia
caminho_original:
- GDS Defence
- Conteúdo
- 'Biblioteca '
- Biblioteca
- Inteligência Artificial para Cibersegurança
- Capítulos
tags_originais: []
ultima_edicao_origem: '2025-03-27T17:39:22.966Z'
tags:
- area/seguranca-de-ia-e-aprendizado-de-maquina
- tipo/referencia
- origem/gds-defence
- tema/aprendizado-de-maquina
- estudo/capitulo
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Biblioteca/Biblioteca/Inteligência Artificial para Cibersegurança/Capítulos/IA, Machine Learning e Estatística - Uma Taxonomia 1c3b843c69aa81ea9bbbf8aee3b50541.md
cobertura_conteudo: completa
responsavel: gds_area_27
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar tecnicamente conceitos, resultados e referências; cotejar a síntese com a fonte primária identificada para confirmar escopo e fidelidade.
papel_estudo: capitulo
obra: Inteligência Artificial para Cibersegurança
capitulo: 4
ordem_leitura: 8
---
# 04 - IA, Machine Learning e Estatística - Uma Taxonomia

[[27 - Segurança de IA e aprendizado de máquina/Livros/Inteligência Artificial para Cibersegurança/00 - Índice - Inteligência Artificial para Cibersegurança|Inteligência Artificial para Cibersegurança]]  ·  [[27 - Segurança de IA e aprendizado de máquina/Livros/Inteligência Artificial para Cibersegurança/03 - Análise de Dados em Cibersegurança|← Anterior]]  ·  [[27 - Segurança de IA e aprendizado de máquina/Livros/Inteligência Artificial para Cibersegurança/05 - Problemas e Métodos de IA|Próximo →]]

Capítulo: 4

Na literatura atual e em artigos da mídia, frequentemente há uma representação equivocada dos significados dos termos *artificial intelligence* (AI) e *machine learning* (ML). Esses termos são frequentemente usados de forma intercambiável e como sinônimos. No entanto, neste capítulo, diferenciamos AI de ML. Definimos AI como uma capacidade, enquanto ML é definido como um conjunto de técnicas que nos permitem alcançar alguma forma de AI. Para muitos leitores e praticantes, pode ser interessante reiterar a diferença entre ML e estatística, mais especificamente, *statistical machine learning*. Embora não seja necessário dominar os detalhes técnicos de todas essas definições, acreditamos que você pode se beneficiar muito ao entender os aspectos-chave dessas disciplinas, o que certamente ajudará no restante do livro.

Neste capítulo, abordaremos os seguintes tópicos:

- Uma breve introdução à história da AI
- A relação com a estatística (*statistical machine learning*)
- ML — Taxonomia
- *Deep learning* e seus avanços recentes
- As limitações do ML e suas preocupações de segurança

**Requisitos técnicos**

Embora não haja requisitos rigorosos para habilidades técnicas, é geralmente benéfico ter um entendimento básico de conceitos modernos de engenharia. Capítulos anteriores devem prepará-lo com o conhecimento necessário para acompanhar este capítulo.

---

**Uma breve introdução à história da AI**

Na literatura clássica sobre AI, existem amplamente oito definições de AI, que podemos categorizar em quatro grupos com base nas propriedades atribuídas aos sistemas de AI:

- Pensar como um humano
- Agir como um humano
- Pensar de forma racional
- Agir de forma racional

Os sistemas de AI devem ser capazes de realizar funções que os humanos conseguem realizar, mas também agir e pensar de forma racional, exibindo, assim, um comportamento inteligente. Por outro lado, ML é um conjunto de técnicas que capacita a AI. As técnicas de ML baseiam-se no desenvolvimento de métodos e sistemas que utilizam dados para aprender como executar tarefas que demonstrem AI. Além do ML, muitos outros métodos contribuem para a AI, como *expert systems* e lógica fuzzy.

Apresentamos uma ilustração muito simples dessa relação na Figura 4.1. De forma alguma essa é uma visão abrangente, mas queremos garantir que você esteja ciente de que AI é um conceito de alto nível que contém muitos outros domínios. Este livro foca nas técnicas de ML dentro de AI e em como elas são aplicadas à *cybersecurity*. Vamos começar introduzindo brevemente a história da AI e, em seguida, apresentar um sistema de taxonomia para navegar pelo assunto de ML.

![[99 - Anexos/GDS Defence/attachments/db357858-434d-4d82-b80a-cbba2a28a7bc/image.png]]

**A história moderna da AI pode ser rastreada até a conferência de Dartmouth em 1956, onde um grupo de pesquisadores líderes nesse campo cunhou o termo “artificial intelligence”.** Antes do workshop, Alan Turing escreveu uma tese em 1950 que estabeleceu as bases para o nascimento da AI. A tese de Turing explorou a ideia de se máquinas poderiam ser feitas para “pensar” como humanos, e ele propôs um teste (agora conhecido como teste de Turing) para determinar se uma máquina poderia exibir um comportamento inteligente indistinguível do de um humano. Essa ideia foi uma grande inspiração para os pesquisadores que participaram da conferência de Dartmouth e preparou o terreno para o desenvolvimento da AI como um campo de estudo. Ao longo dos anos, o campo da AI cresceu exponencialmente e, hoje, é um campo em rápida evolução e altamente promissor para o futuro. Embora a definição formal de AI possa ser um tanto controversa, geralmente envolve o desenvolvimento de algoritmos e abordagens que simulam processos de pensamento e tomada de decisão humanos para criar máquinas inteligentes. O objetivo da AI moderna é criar *software* ou *hardware* capazes de pensar, aprender e raciocinar como humanos, e que possam realizar uma ampla gama de tarefas em diversos domínios.

Durante os primeiros dias da pesquisa em AI, o foco estava em *symbolic processing* e *logic programming*. *Symbolic processing* representa o conhecimento em termos de símbolos e regras e utiliza raciocínio lógico para manipular esses símbolos e resolver problemas. *Logic programming*, por outro lado, envolve definir um conjunto de regras lógicas e usá-las para derivar novos conhecimentos a partir de conhecimentos existentes. Embora *symbolic processing* e *logic programming* tenham sido bem-sucedidos na resolução de certos tipos de problemas, eles apresentavam limitações. Uma das principais limitações de *symbolic processing* era sua incapacidade de lidar com incertezas e informações incompletas. Isso levou ao desenvolvimento do raciocínio probabilístico, que é a base de muitos algoritmos modernos de ML. Outra limitação era a incapacidade de aprender com a experiência, o que levou ao desenvolvimento de *connectionism* e redes neurais, que mais tarde formaram a essência do *deep learning* (DL). Apesar dessas limitações, *symbolic processing* e *logic programming* continuam sendo áreas importantes na pesquisa inicial de AI e ainda são utilizados em várias aplicações.

Apesar dos sucessos iniciais, o primeiro *AI winter* ocorreu no final dos anos 1970 e início dos anos 1980. Este foi um período de redução no financiamento e no interesse pela pesquisa em AI devido à falta de progresso significativo no campo. Contudo, com a introdução de *connectionism* e *expert systems*, a pesquisa em AI experimentou um ressurgimento nos anos 1980, levando ao segundo *boom* da AI. *Connectionism* envolve o uso de redes neurais artificiais (*artificial neural networks* - ANNs) para simular o funcionamento do cérebro humano, enquanto os *expert systems* são programas de computador projetados para imitar a capacidade de tomada de decisão de um especialista humano em um campo específico. Com o desenvolvimento dramático de dispositivos de computação pessoal, o segundo *AI winter* ocorreu no final dos anos 1980 e início dos anos 1990. Naquela época, máquinas PC e Mac dominavam o mercado, o que tornava os *expert systems* e outros sistemas comerciais de AI menos práticos. Após o final dos anos 1990, houve uma mudança em direção às redes neurais e ao raciocínio probabilístico, introduzido por Jude Pearl. Esses avanços abriram caminho para o surgimento do ML e do DL, que são o foco principal deste capítulo. ML é um método de ensinar computadores a aprender a partir de dados, sem serem explicitamente programados. Por outro lado, DL é um subconjunto do ML que envolve o treinamento de redes neurais profundas em camadas para resolver tarefas mais complexas. À medida que ML e DL avançaram, mais ferramentas matemáticas foram formalmente introduzidas nesta área. Essas ferramentas incluem teoria das probabilidades, álgebra linear, cálculo, otimização e teoria da informação. Os algoritmos de aprendizado utilizam essas ferramentas matemáticas para identificar padrões e relações nos dados e criar modelos que podem ser usados para predição e tomada de decisão.

A figura a seguir resume a linha do tempo do desenvolvimento do campo da AI.

![[99 - Anexos/GDS Defence/attachments/d9d79063-666e-4355-aff2-eab7669a7148/image.png]]

**Nos últimos anos, ML e DL revolucionaram o campo da AI, levando a avanços significativos em visão computacional, reconhecimento de fala, processamento de linguagem natural e outras áreas.** Por exemplo, algoritmos de ML têm sido usados para desenvolver carros autônomos, prever comportamentos de consumidores e melhorar resultados na área da saúde. No setor financeiro, ML está sendo utilizado para detectar fraudes, prever tendências de mercado e otimizar portfólios de investimento. Além disso, no campo da *cybersecurity*, AI está sendo empregada para combater ameaças adversárias ao simular diversas técnicas defensivas, normalmente realizadas por especialistas em segurança. Contudo, ainda existem desafios a serem enfrentados, incluindo implicações éticas e sociais.

À medida que AI se torna mais avançada e onipresente, surgem questões éticas importantes relacionadas à privacidade, segurança, viés e responsabilidade. É fundamental que indivíduos, organizações e governos considerem essas questões e trabalhem juntos para garantir que AI seja desenvolvida e utilizada de maneira responsável e ética. Note que AI também é vulnerável a certos ataques adversários que alteram o comportamento de sistemas de AI para produzir resultados prejudiciais. Portanto, é essencial considerar essas vulnerabilidades e desenvolver estratégias para mitigá-las. Isso inclui criar sistemas de AI robustos e seguros, bem como métodos para detectar e responder a ataques adversários.

**Em conclusão**, a história da AI tem sido caracterizada por uma série de avanços e descobertas em várias tecnologias e abordagens. Os avanços recentes em AI estão intimamente associados ao aumento do poder computacional e à disponibilidade de tecnologias de *big data*. Esses fatores permitiram que algoritmos de AI processassem e analisassem grandes volumes de dados de forma rápida e eficiente, levando a melhorias significativas no desempenho dos sistemas de AI. Além disso, à medida que o poder computacional continua a crescer e as tecnologias de *big data* se tornam mais sofisticadas, podemos esperar desenvolvimentos ainda mais empolgantes no campo da AI nos próximos anos. Embora desafios e retrocessos tenham surgido ao longo do caminho, o campo da AI está progredindo rapidamente e apresenta grande potencial para o futuro. Com pesquisa contínua, inovação e colaboração, podemos criar máquinas inteligentes capazes de nos ajudar a resolver alguns dos problemas mais desafiadores do mundo e melhorar nossas vidas de forma extraordinária.

---

**A relação com a teoria do aprendizado estatístico**

Vimos uma breve história do desenvolvimento da AI e a ascensão moderna do ML como a abordagem mais promissora para muitas aplicações. Aparentemente, essa mudança tecnológica não é um evento isolado; ela está ocorrendo juntamente com o avanço de tecnologias computacionais, como computação de alto desempenho (*high-performance computing*) e tecnologia de *big data*. A base matemática dos algoritmos de ML utiliza amplamente a implementação de estatísticas modernas. Durante muito tempo, estatísticos acreditavam que cientistas da computação estavam "reinventando a roda", enquanto esses cientistas buscavam uma realização mais prática de métodos baseados em estatísticas. A verdade é que a estatística estuda as propriedades dos processos de geração de dados. Por outro lado, ML é um paradigma relativamente novo que faz quase o oposto: ele estuda o processo de geração de dados a partir de algumas observações. Em outras palavras, estatística e ML estão intimamente relacionados e se complementam.

![[99 - Anexos/GDS Defence/attachments/b44083ad-02c1-42df-b6b3-3bfa3dd2bddd/image.png]]

**Vamos elaborar um pouco mais sobre as diferenças-chave.** No mundo real, existem inúmeros processos de geração de dados que geram amostras para formar certas populações. Estatísticos geralmente estão interessados em estabelecer uma linguagem matemática para descrever as propriedades dessas populações. Por exemplo, expectativa, variância e correlação são exemplos de estatísticas descritivas que descrevem propriedades do processo de geração de dados. Por meio da verificação formal dessas propriedades, podemos testar diferentes hipóteses e derivar resultados de interesse. Por outro lado, ML se concentra em aprender ou estimar o processo de geração de dados a partir de observações e utilizá-lo para a realização de várias tarefas.

Um interesse comum entre estatística e ML é a inferência, ou inferência estatística; isto é, dado um processo de geração de dados, tiramos conclusões a partir dele com um certo nível de raciocínio. O segredo para a inferência está em entender por que obtemos certos resultados, em vez de apenas estimar os valores dos resultados. Isso levou à proeminência de uma área chamada *statistical learning theory* ou *computational learning theory* na era moderna da computação. A ideia central dessa área é quão proximamente podemos aproximar a "verdade fundamental", o que se traduz no conceito mencionado anteriormente de processo de geração de dados. Em outras palavras, quão precisamente podemos construir um modelo ou função que proporcione inferências promissoras.

Nos anos 1990 e 2000, o aprendizado estatístico se tornou o paradigma central do ML. Nos próximos capítulos, você aprenderá sobre algoritmos que se enquadram nessa categoria, como regressão logística e *support vector machines* (SVMs). Embora *deep learning* (DL) tenha começado a superar o aprendizado estatístico em quase todas as linhas de pesquisa em AI, o aprendizado estatístico ainda encontra amplas aplicações na indústria graças à sua fundamentação teórica sólida, que ainda não foi completamente estabelecida na comunidade de DL.

Pode ser desafiador para os leitores compreender completamente as diferenças entre eles; no entanto, é útil analisá-los em conjunto para esclarecer algumas confusões comuns nas comunidades de AI e ML. A seguir, veremos uma descrição sistemática de AI e ML que ajudará você a entender os capítulos do restante do livro.

---

**ML – classificando taxonomia**

Nesta seção, fornecemos uma taxonomia de ML e o esquema básico de um sistema de ML. Existem várias maneiras de definir a taxonomia de ML. De modo geral, podemos defini-la com base nos seguintes critérios:

1. **Como o modelo de ML é treinado?**
2. **Qual é o objetivo do aprendizado?**
3. **O que esperar durante a inferência do modelo?**
4. **Modalidade do modelo**

Essa é uma classificação geral de ML amplamente aceita pela comunidade. É importante notar que podem existir outras taxonomias disponíveis. No entanto, essa deve ser suficiente para navegar entre os diferentes algoritmos de ML.

---

**Pelo esquema de aprendizado**

Dependendo de como treinamos um modelo, podemos categorizá-lo em uma das quatro categorias principais: aprendizado supervisionado (*supervised learning*), aprendizado não supervisionado (*unsupervised learning*), aprendizado semi-supervisionado (*semi-supervised learning*) e aprendizado por reforço (*reinforcement learning*), cada um com seu próprio conjunto único de algoritmos e aplicações.

![[99 - Anexos/GDS Defence/attachments/5b82131d-e64d-4d38-a041-ff6502094c08/image.png]]

### **Aprendizado supervisionado**

Os algoritmos de aprendizado supervisionado são treinados com dados rotulados (*labeled data*) e são normalmente utilizados para tarefas de classificação (*classification*) e regressão (*regression*). Os rótulos são considerados a "verdade fundamental" (*ground truth*) que guia o modelo a aprender um padrão significativo entre muitos pares de entrada e saída. Exemplos de algoritmos de aprendizado supervisionado incluem árvores de decisão (*decision trees*) e *support vector machines* (SVMs).

Uma árvore de decisão é um modelo que utiliza uma estrutura em forma de árvore para representar decisões e suas possíveis consequências. Suas variantes, como *random forest* e XGBoost, são algoritmos populares para várias aplicações, especialmente quando os dados estão em formato tabular.

Por outro lado, SVMs são uma família de algoritmos de aprendizado que podem ser usados para classificação, regressão e até detecção de anomalias (*anomaly detection*). A ideia principal por trás das SVMs é encontrar um hiperplano que melhor separe os dados em diferentes classes. Elas também são amplamente utilizadas em muitas aplicações.

![[99 - Anexos/GDS Defence/attachments/3c6a0db5-cfc7-4d3e-b2d5-89dc916b8d5c/image.png]]

### **Aprendizado não supervisionado**

Os algoritmos de aprendizado não supervisionado são treinados com dados não rotulados (*unlabeled data*) e são tipicamente usados para tarefas de agrupamento (*clustering*) e redução de dimensionalidade (*dimensionality reduction*). Isso significa que os dados não fornecem uma "verdade fundamental" (*ground truth*), e não há orientação explícita sobre como treinar o modelo. A maioria dos algoritmos de aprendizado não supervisionado envolve a definição de critérios que podem ser usados como objetivo de aprendizado, como a densidade de probabilidade da entrada ou a distância geométrica entre pares de pontos de dados.

Exemplos de algoritmos de aprendizado não supervisionado incluem o agrupamento *K-means*, a Análise de Componentes Principais (PCA) e *autoencoders*. O *K-means clustering* é um algoritmo que particiona os dados em K grupos com base na similaridade geométrica. O PCA é um algoritmo popular que reduz a dimensionalidade dos dados enquanto preserva sua variância. É amplamente usado em visualização de dados, extração de características ou como uma etapa inicial para outros modelos mais complexos. Já as redes adversárias generativas (*Generative Adversarial Networks* - GANs) consistem em um gerador (*generator*) e um discriminador (*discriminator*), que trabalham contra si mesmos para aprender a gerar dados indistinguíveis da "verdade fundamental". Vale notar que a principal diferença entre aprendizado supervisionado e não supervisionado é a presença ou ausência de *ground truth* nos dados de treinamento.

![[99 - Anexos/GDS Defence/attachments/b597f792-f940-4593-9237-91829e3efa5e/image.png]]

**Baseado nos objetivos de aprendizado**

Além dos esquemas de aprendizado, os algoritmos de *machine learning* (ML) podem ser categorizados com base em seus objetivos de aprendizado. A seguir, apresentamos a taxonomia baseada nos objetivos amplamente reconhecidos, que abrangem a maioria das tarefas práticas de aprendizado.

---

**Classificação**

O objetivo da classificação é atribuir pontos de dados de entrada a uma das várias classes predefinidas. Aqui estão alguns exemplos de uso:

- Reconhecimento de dígitos manuscritos (classificação de imagens em um dos 10 dígitos).
- Classificação de *malware* em famílias de *malware*.
- Atribuição de ataques a diferentes agentes de ameaça (*threat actors*).
- Detecção de *spam* (classificação de e-mails como *spam* ou não *spam*).

---

**Regressão**

Quando o objetivo é prever uma variável de saída contínua com base em uma ou mais variáveis de entrada, a tarefa é denominada regressão. Exemplos incluem:

- Previsão de preços de imóveis com base em localização, tamanho e tendências de mercado.
- Estimativa da pontuação de vulnerabilidade de software com base em propriedades do código.
- Previsão do número de ciberataques com base na postura de segurança da organização.

---

**Agrupamento**

O objetivo do agrupamento (*clustering*) é agrupar pontos de dados semelhantes com base em sua similaridade ou distância. Exemplos incluem:

- Agrupamento de usuários da Netflix com base em seus hábitos de visualização.
- Agrupamento de *malware* para descobrir novos agrupamentos de *malware*.
- Agrupamento de mensagens de *phishing* para determinar grupos de tentativas semelhantes.

---

**Detecção de anomalias**

Em muitos casos de uso de *cybersecurity*, a detecção de anomalias desempenha um papel central. A detecção de anomalias busca identificar pontos de dados que são significativamente diferentes do restante, embora a minoria não seja necessariamente maliciosa. Exemplos incluem:

- Detectar falhas em sistemas de controle industrial.
- Determinação de sequestro de contas de usuários em aplicações web.
- Detecção de movimento lateral ou técnicas de comando e controle usadas por atacantes em redes empresariais.

A detecção de anomalias pode ser supervisionada, não supervisionada ou semi-supervisionada, dependendo do tipo de rótulos disponíveis e do método aplicado.

---

**Modelos generativos**

Os modelos generativos visam aprender a distribuição subjacente dos dados e gerar conteúdo que respeite as características dos dados originais. Exemplos incluem:

- Geração de texto conversacional em resposta a perguntas feitas por *chatbots*.
- Geração de imagens com base em descrições textuais.
- Geração de código *malware* com características específicas.

Modelos como *Variational Autoencoders* (VAEs), GANs e modelos de linguagem como GPT-4 são exemplos de modelos generativos.

---

**Baseado na modalidade do modelo**

A modalidade do modelo refere-se ao tipo de dados de entrada que um algoritmo de ML utiliza para fazer previsões ou decisões. Os dados de entrada podem incluir texto, imagem, áudio, vídeo ou uma combinação desses formatos (*multi-modal*).

---

**Modelos de dados sequenciais**

Os dados sequenciais apresentam dependências entre pontos de dados, como sequências de DNA, séries temporais ou texto.

**Dados de séries temporais**

Subconjunto de dados sequenciais em que os pontos têm uma dependência temporal, como medições meteorológicas ou sensores de veículos.

**Dados gráficos**

Estruturas de dados que representam conexões, como redes sociais ou gráficos de estrutura de websites, utilizadas para classificar nós, encontrar padrões ou detectar anomalias.

**Dados textuais**

Textos estruturados hierarquicamente em palavras, sentenças e documentos, amplamente utilizados em classificação de texto, reconhecimento de autores e detecção de *spam*.

**Dados de imagem**

Usados em classificação de imagens, geração de imagens e reconhecimento de objetos, empregando técnicas como redes neurais convolucionais (*CNNs*).

---

**Modelos de modalidade única**

Modelos que utilizam apenas um tipo de dados como entrada, como texto, imagem ou áudio.

**Modelos multimodais**

Modelos que utilizam múltiplas modalidades, como texto e imagem, para melhorar o desempenho em tarefas como legendas de imagens ou reconhecimento de fala.

---

**Perspectiva geral**

A taxonomia baseada na modalidade do modelo é relativamente recente, mas possui grande potencial para melhorar o desempenho de modelos de ML à medida que dados de diferentes modalidades se tornam mais disponíveis.

**Tabela para desambiguação de métodos clássicos de ML**

| **Método** | **Categoria** | **Dados** | **Propósito** |
| --- | --- | --- | --- |
| **Clustering** | Aprendizado não supervisionado | Não rotulados (*Unlabeled*) | Agrupamento de dados em um conjunto de clusters |
| **Estimativa de densidade** | Aprendizado não supervisionado | Não rotulados (*Unlabeled*) | Estimar a densidade de probabilidade com base nos dados |
| **Redução de dimensionalidade** | Aprendizado não supervisionado | Não rotulados (*Unlabeled*) | Reduzir a dimensionalidade dos dados (compressão) |
| **Classificação** | Aprendizado supervisionado | Rotulados com rótulos discretos | Classificar dados com base no modelo |
| **Regressão** | Aprendizado supervisionado | Rotulados com rótulos contínuos | Fazer previsões numéricas |
| **Detecção de anomalias** | Aprendizado supervisionado ou não supervisionado | Podem ser rotulados ou não rotulados | Detectar valores atípicos nos dados |

**DL e seus avanços recentes**

O *Deep Learning* (DL) é um subconjunto do ML que tem ganhado atenção significativa devido ao seu desempenho de ponta em tarefas complexas, como reconhecimento de imagens, tradução automática e reconhecimento de fala. Enquanto algoritmos tradicionais de ML são limitados na capacidade de aprender com grandes volumes de dados, os algoritmos de DL podem identificar padrões e relações complexas usando redes neurais profundas (*deep neural networks*), compostas por múltiplas camadas interconectadas capazes de reconhecer características cada vez mais abstratas.

A diferença fundamental entre DL e os algoritmos tradicionais de ML está na capacidade das redes neurais profundas de extrair características de alto nível a partir de dados brutos. Por exemplo:

- Em tarefas de reconhecimento de imagens, redes neurais profundas podem identificar bordas, formas e texturas em imagens processando os dados de pixels por meio de camadas convolucionais.
- Em processamento de linguagem natural (NLP), redes neurais podem gerar representações significativas de palavras e frases por meio de camadas de redes neurais recorrentes (*Recurrent Neural Networks - RNNs*).

O treinamento de DL utiliza o algoritmo de retropropagação (*backpropagation*), que ajusta os pesos e vieses das redes neurais com base no gradiente da função de custo. Ferramentas como *Autograd* automatizam o cálculo de gradientes, simplificando o desenvolvimento de modelos DL. Além disso, o sucesso do DL é impulsionado pela disponibilidade de poder computacional, como GPUs e computação em nuvem, e pelo uso de tecnologias de *big data* para armazenar e processar conjuntos de dados em grande escala.

Hoje, algoritmos de DL alcançam desempenhos impressionantes em várias áreas, como:

- **Visão computacional:** Redes neurais convolucionais (CNNs) têm alcançado níveis humanos em classificação de imagens, detecção de objetos e reconhecimento facial.
- **NLP:** Modelos baseados em transformadores, como GPT e BERT, têm revolucionado tarefas como modelagem de linguagem, tradução automática e classificação de textos.
- **Reconhecimento de fala:** Redes neurais profundas melhoraram significativamente a precisão e a velocidade, permitindo sistemas de reconhecimento de fala em tempo real.

Recentemente, a arquitetura de transformadores, introduzida no artigo *Attention Is All You Need* (2017), tornou-se padrão para muitas tarefas de NLP. Baseada no mecanismo de autoatenção (*self-attention*), essa arquitetura é altamente eficaz para tarefas como tradução automática e sumarização de texto.

---

**Limitações e preocupações de segurança do DL**

À medida que a AI se torna mais avançada, surgem preocupações relacionadas à sua segurança e impacto social, incluindo:

1. **Alucinações**: Modelos de AI podem gerar saídas que não correspondem à realidade, o que pode ser crítico em aplicações como saúde ou finanças.
2. **Vazamento de privacidade**: Modelos treinados em grandes volumes de dados podem expor informações sensíveis, como registros médicos ou senhas.
3. **Propriedade intelectual**: Questões sobre quem possui os direitos de trabalhos gerados por modelos e possíveis infrações de direitos autorais.
4. **Viés e equidade**: Modelos podem perpetuar ou amplificar preconceitos existentes nos dados, exigindo métodos para mitigá-los e garantir transparência.
5. **Ataques adversários**: Manipulação de entradas para enganar sistemas de AI, como modificar imagens para enganar sistemas de reconhecimento facial ou alterar dados de treinamento para desviar os resultados.

A mitigação dessas ameaças envolve técnicas como treinamento adversário, uso de conjuntos de modelos (*ensembles*) e o desenvolvimento de práticas éticas no uso da AI.

---

**Resumo**

Neste capítulo, revisamos:

- A evolução da AI, desde os primórdios até o ML e DL.
- Diferentes taxonomias de ML, incluindo aprendizado supervisionado, não supervisionado, semi-supervisionado e por reforço.
- Tipos de dados e a definição de modalidade do modelo.
- Avanços recentes em DL, suas aplicações e suas limitações.

O próximo capítulo aprofundará os métodos de ML e suas aplicações, oferecendo definições formais e detalhadas sobre as abordagens discutidas.
