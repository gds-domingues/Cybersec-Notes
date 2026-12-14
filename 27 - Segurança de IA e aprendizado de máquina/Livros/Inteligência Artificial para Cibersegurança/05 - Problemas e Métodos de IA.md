---
tipo: referência
notion_id: 1c3b843c69aa81d1a61fc0ee45dd4d73
fonte_url: https://app.notion.com/p/1c3b843c69aa81d1a61fc0ee45dd4d73
titulo_original: Problemas e Métodos de IA
caminho_original:
- GDS Defence
- Conteúdo
- 'Biblioteca '
- Biblioteca
- Inteligência Artificial para Cibersegurança
- Capítulos
tags_originais: []
ultima_edicao_origem: '2025-03-27T17:39:22.967Z'
tags:
- area/seguranca-de-ia-e-aprendizado-de-maquina
- tipo/referencia
- origem/gds-defence
- estudo/capitulo
- tema/aprendizado-de-maquina
estado_importacao: parcial
cobertura_conteudo: completa
responsavel: gds_area_27
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar tecnicamente conceitos, resultados e referências; cotejar a síntese com a fonte primária identificada para confirmar escopo e fidelidade.
aliases:
- Problemas e Métodos de IA - f3a4e09ab4
notion_ids_consolidados:
- 1c3b843c69aa81d1a61fc0ee45dd4d73
- 1c3b843c69aa8115b4b6eaf3a4e09ab4
fontes_notion_consolidadas:
- https://app.notion.com/p/1c3b843c69aa81d1a61fc0ee45dd4d73
- https://app.notion.com/p/1c3b843c69aa8115b4b6eaf3a4e09ab4
fontes_exportacao_consolidadas: []
notas_consolidadas:
- 27 - Segurança de IA e aprendizado de máquina/Livros/Inteligência Artificial para Cibersegurança/05 - Problemas e Métodos de IA.md
- 27 - Segurança de IA e aprendizado de máquina/Problemas e Métodos de IA - f3a4e09ab4.md
papel_estudo: capitulo
obra: Inteligência Artificial para Cibersegurança
capitulo: 5
ordem_leitura: 10
---
# 05 - Problemas e Métodos de IA

[[27 - Segurança de IA e aprendizado de máquina/Livros/Inteligência Artificial para Cibersegurança/00 - Índice - Inteligência Artificial para Cibersegurança|Inteligência Artificial para Cibersegurança]]  ·  [[27 - Segurança de IA e aprendizado de máquina/Livros/Inteligência Artificial para Cibersegurança/04 - IA, Machine Learning e Estatística - Uma Taxonomia|← Anterior]]

Nos capítulos anteriores, você aprendeu algumas definições básicas e taxonomias relacionadas à inteligência artificial (IA). Este capítulo irá aprofundar essa base e apresentar métodos concretos de IA aplicados à <i>cybersecurity</i>. O conhecimento deste capítulo ajudará você a entender como diferentes métodos funcionam e em que tipos de problemas eles podem ser aplicados. Além disso, você aprenderá as vantagens e desvantagens de aplicar esses métodos em condições específicas.

---

Começaremos examinando as principais categorias de métodos de <i>machine learning</i> (ML) e descrevendo métodos relevantes para este livro:

- Métodos de aprendizado supervisionado
- Métodos de aprendizado não supervisionado
- Métodos de aprendizado semi-supervisionado
- Detecção de anomalias

Mostraremos exemplos de vários métodos, incluindo:

- Aprendizado supervisionado: <i>random forest</i> e redes neurais
- Aprendizado não supervisionado: <i>K-means</i>, <i>DBScan</i> e <i>t-SNE</i>
- Aprendizado semi-supervisionado

Também descreveremos a detecção de anomalias e apresentaremos redes neurais convolucionais (<i>convolutional neural networks</i> - CNNs), <i>deep learning</i> e redes adversárias generativas (<i>generative adversarial networks</i> - GANs), todos métodos populares no momento desta escrita. A detecção de anomalias será tratada como um tópico separado, pois pode ser tanto supervisionada quanto não supervisionada, e frequentemente utiliza métodos distintos que não são aplicados em outros cenários.

---

<b>Métodos de aprendizado supervisionado</b>

Nesta seção, descreveremos métodos concretos de aprendizado supervisionado que podem ser aplicados em cenários de <i>cybersecurity</i>. Explicaremos onde podem ser aplicados, como funcionam e quais são suas vantagens e desvantagens.

Os métodos de aprendizado supervisionado são usados para resolver problemas onde temos dados de entrada (X) e saídas-alvo (Y). Isso significa que os dados de treinamento e validação precisam ser rotulados com suas saídas associadas. Em <i>cybersecurity</i>, um exemplo seria dados rotulados como tráfego de rede malicioso ou benigno. O objetivo é treinar o modelo de aprendizado de máquina para encontrar o padrão que produz a saída desejada.

Em termos matemáticos, buscamos uma função (f) com um conjunto de parâmetros (W), onde Y=f(X, W). Por exemplo, um caso simples seria uma função linear, Y=WX. Dependendo das nossas suposições, podemos usar diferentes tipos de funções, como lineares, polinomiais, senoides, entre outras. Durante o treinamento, os parâmetros da função são otimizados para produzir saídas próximas das saídas-alvo do treinamento.

A figura a seguir ilustra um modelo linear ajustado aos dados de entrada e às saídas-alvo do treinamento:


<b>Na figura anterior, estamos buscando um modelo que possa encontrar a linha que descreve o padrão criado pelos pontos de dados.</b>

Diversos tipos de modelos podem abordar um problema de aprendizado supervisionado. Dependendo da complexidade dos padrões, podemos aplicar métodos mais complexos, que são mais poderosos, mas também mais demandantes computacionalmente e difíceis de otimizar, ou métodos mais simples, que são mais fáceis de usar, mas se aplicam apenas a problemas de aprendizado supervisionado mais simples.

---

<b>Regressão logística</b>

Um dos métodos de aprendizado supervisionado frequentemente usados para classificação é a <b>regressão logística</b>. Em problemas de classificação, atribuímos rótulos discretos aos dados como saída associada. Por exemplo, ao classificar tráfego de rede, podemos rotular os dados de ataque como 1 e os dados benignos como 0. A regressão logística é semelhante à regressão linear, mas em vez de prever valores contínuos, ela atribui rótulos discretos.

Para adaptar o método à classificação, adicionamos uma função logística que converte o resultado da função linear em um valor entre 0 e 1. Isso permite que o método seja usado para classificação, estabelecendo um limite (threshold) para discretizar os valores em 0 ou 1.

A função logística pode ser definida pela equação:

$$
f(x) = \frac{1}{1 + e^{-\frac{x - \mu}{s}}}
$$

Aqui:

- <b>x</b> é a entrada;
- <b>μ</b> e <b>s</b> são os parâmetros do modelo que precisam ser ajustados durante o treinamento.

A equação também pode ser reescrita de forma equivalente para simplificação ou adaptação ao contexto do problema.

<b>Método de Regressão Logística</b>

Na figura apresentada anteriormente, buscamos um modelo que possa encontrar a linha que descreve o padrão criado pelos pontos de dados.

Diversos tipos de modelos podem ser utilizados para resolver problemas de aprendizado supervisionado. Dependendo da complexidade dos padrões, podemos aplicar métodos mais complexos, que são mais poderosos, mas também mais exigentes em termos computacionais e difíceis de otimizar, ou métodos mais simples, que são mais fáceis de usar, mas aplicáveis apenas a problemas supervisionados simples.

Vamos começar analisando um método simples chamado <b>regressão logística</b>, amplamente utilizado para problemas de classificação. Esses são problemas em que temos dados de entrada aos quais queremos atribuir um rótulo de uma lista predefinida. Em termos de <i>cybersecurity</i>, isso pode envolver rotular comportamentos como maliciosos ou benignos ou classificar dados de entrada como pertencentes a um usuário para autenticação biométrica.

---

### <b>Regressão Logística</b>

Um dos métodos de aprendizado supervisionado frequentemente usados para classificação é a <b>regressão logística</b>. Em problemas de classificação, atribuimos rótulos discretos aos dados como saída associada. Por exemplo, ao classificar tráfego de rede, podemos rotular dados de ataque como 1 e dados benignos como 0. É semelhante à regressão linear, mas, em vez de prever valores contínuos, atribuímos rótulos discretos.

Para adaptar a função à classificação, adicionamos uma parte que converte o resultado da função linear em um valor entre 0 e 1. Isso permite o uso posterior para classificação, definindo um limiar para discretizar os valores em 0 ou 1.

A função logística é definida como:

$$
f(x)=11+e−(w0+w1x)f(x) = \frac{1}{1 + e^{-(w_0 + w_1x)}}
$$

$$
f(x)=1+e−(w0+w1x)1
$$

Aqui:

- w0w\_0w0 e w1 são os parâmetros do modelo.
  

  w1w\_1
  

- xxx é a entrada.

---

Para ajustar o modelo, é necessário encontrar os parâmetros w0w\_0w0 e w1w\_1w1 que aproximem f(x)f(x)f(x) o máximo possível dos rótulos de saída para cada entrada xxx do conjunto de treinamento. Na prática, criamos uma função de perda que é otimizada usando um procedimento de gradiente descendente. Uma função de perda comum usada na regressão logística é a <b>entropia cruzada</b> (<i>cross-entropy</i>), definida como:

$$
L=y⋅log⁡(f(xi))+(1−y)⋅log⁡(1−f(xi))L = y \cdot \log(f(x_i)) + (1 - y) \cdot \log(1 - f(x_i))
$$

$$
L=y⋅log(f(xi))+(1−y)⋅log(1−f(xi))
$$

Quanto mais próximo o valor da função estiver das saídas desejadas, menor será o valor da função de perda. O gradiente dessa função ajuda a encontrar a direção de mudança mais rápida para o valor ideal — no nosso caso, o mínimo. Alterando iterativamente os parâmetros w0w\_0w0 e w1w\_1w1 na direção do gradiente negativo, encontramos os valores que minimizam a entropia cruzada e, assim, definimos a função f(x)f(x)f(x) que representa o classificador ideal para o conjunto de treinamento.

Embora a regressão logística seja uma boa solução para problemas simples de classificação, por ser um modelo simples, pode ter dificuldades em lidar com padrões mais complexos. A próxima seção apresentará o <b>random forest</b>, um método mais robusto que pode oferecer melhores resultados em problemas de classificação mais difíceis.

---

### <b>Random Forest</b>

Outra abordagem para classificação é baseada em <b>árvores de decisão</b>. Árvores de decisão são frequentemente usadas na vida real para tomar decisões considerando iterativamente diferentes fatores. Por exemplo, ao decidir se vamos sair de férias, consideramos nosso status financeiro, os dias disponíveis, previsões meteorológicas e assim por diante.

Essa abordagem pode ser traduzida para a classificação baseada em aprendizado de máquina, onde o processo de classificação é orientado por limiares para diferentes valores de características. A questão é como definir os limiares e a ordem das características para cada decisão.

Algoritmos como <b>ID3</b> e <b>CART</b> ajudam a otimizar árvores de decisão para classificar os dados de maneira eficiente. A figura mencionada anteriormente ilustra uma árvore de decisão com duas variáveis (x1x\_1x1 e x2x\_2x2), onde o caminho na árvore e a decisão final dependem dos valores dessas variáveis.


<b>Random Forest na Prática</b>

Na prática, uma única árvore de decisão geralmente não nos aproxima da solução globalmente ótima para classificação devido ao tamanho do espaço de busca. Por isso, na maioria dos casos, utilizamos um grande número de árvores de decisão e combinamos seus resultados. Essas árvores de decisão são construídas usando um subconjunto de dados e um subconjunto aleatório de características.

Os resultados dessas árvores são combinados da seguinte forma:

- <b>Regressão:</b> Fazemos a média dos resultados.
- <b>Classificação:</b> Usamos a votação majoritária (<i>majority voting</i>), ou seja, para a mesma entrada, consideramos o resultado produzido pela maioria das árvores de decisão.

Essa abordagem de combinar várias árvores de decisão é chamada de <b>random forest</b>. Mais amplamente, a técnica de combinar diferentes classificadores individuais em um único modelo é conhecida como <b>ensemble learning</b>. O <i>ensemble learning</i> também é frequentemente aplicado com outros classificadores além das árvores de decisão.

O <i>ensemble learning</i> geralmente produz soluções superiores em comparação ao treinamento de um único classificador, pois torna o modelo mais robusto. No entanto, essa abordagem aumenta o custo computacional, pois exige mais poder de processamento e tempo para treinar um grande conjunto de classificadores.

A figura mencionada ilustra um exemplo de <b>random forest</b>, onde as saídas de várias árvores de decisão são combinadas para obter o resultado final.


<b>Máquinas de Vetores de Suporte (SVM)</b>

Outro algoritmo tradicionalmente popular para classificação é o <b>Support Vector Machine</b> (SVM). Esse método baseia-se em identificar uma <b>fronteira de separação ideal</b> dentro do conjunto de dados. Essa fronteira é posicionada estrategicamente para <b>maximizar a distância</b> entre os pontos das classes distintas e a própria fronteira. Esse mecanismo ajuda a garantir uma boa generalização no conjunto de teste.

Podemos imaginar a fronteira de classificação como uma linha em um espaço bidimensional (2D) ou como um hiperplano em um espaço n-dimensional.

A figura mencionada ilustra a fronteira de classificação definida durante o treinamento de um SVM, junto com duas classes separadas por essa fronteira. A fronteira é ajustada para criar a maior distância possível entre ela e a linha pontilhada, que representa os pontos mais próximos das diferentes classes.

O conceito de maximizar essa margem é a principal característica que diferencia os SVMs de outros classificadores, permitindo um desempenho robusto em diversas aplicações, especialmente em conjuntos de dados de alta dimensionalidade.


<b>SVM (Máquinas de Vetores de Suporte)</b>

Os pontos mais próximos da fronteira de separação são chamados de <b>vetores de suporte</b> (<i>support vectors</i>) e determinam a posição da fronteira.

---

### <b>Processo de Treinamento</b>

Matematicamente, o processo de treinamento pode ser definido como:

$$
minw,b,ζ12∥w∥2+C∑i=1nζi\text{min}_{w, b, \zeta} \quad \frac{1}{2} \| w \|^2 + C \sum_{i=1}^{n} \zeta_i
$$

$$
minw,b,ζ21∥w∥2+Ci=1∑nζi
$$

$$
yi(wTxi−b)≥1−ζiy_i (w^T x_i - b) \geq 1 - \zeta_i
$$

$$
yi(wTxi−b)≥1−ζi
$$

<ul>
<li>
www representa o vetor que define a margem. Quanto menor o valor de ∥w∥, maior será a margem entre as classes.

$$
∥w∥\| w \|
$$
</li>
<li>
 são variáveis de folga que permitem que pontos estejam dentro da margem em casos de dados não separáveis linearmente.
</li>
</ul>

$$
ζi\zeta_iζi
$$

- yiy\_iyi é a classe-alvo que o modelo deve prever.

A primeira expressão minimiza o valor de www e as penalidades associadas a ζi\\zeta\_iζi, enquanto a segunda expressão garante a separação adequada das classes.

---

### <b>Kernel Trick (Truque do Kernel)</b>

Se os dados das diferentes classes não forem linearmente separáveis, podemos transformá-los para um espaço de características diferente onde possam ser separados. Isso é chamado de <b>truque do kernel</b> (<i>kernel trick</i>).

Um dos kernels mais usados é o <b>kernel Gaussiano</b>, que utiliza a função de base radial Gaussiana (<i>Gaussian Radial Basis Function</i> - RBF):

$$
k(xi,xj)=exp⁡(−γ∥xi−xj∥2)k(x_i, x_j) = \exp(-\gamma \| x_i - x_j \|^2)
$$

$$
k(xi,xj)=exp(−γ∥xi−xj∥2)
$$

Aqui,  controla a largura da função Gaussiana e afeta a flexibilidade do modelo. Esse truque expande as capacidades do SVM, permitindo a separação de classes não lineares.

---

### <b>Redes Neurais</b>

As <b>redes neurais</b> podem ser utilizadas tanto em aprendizado supervisionado quanto não supervisionado, mas são mais conhecidas por sua aplicação em aprendizado supervisionado, especialmente em classificação.

Inspiradas no funcionamento das redes neurais biológicas, essas redes possuem múltiplas unidades (neurônios) conectadas. O modelo transforma as entradas através dessas conexões para produzir um resultado final.

Uma arquitetura comum de rede neural é chamada de <b>Perceptron Multicamadas</b> (<i>Multilayer Perceptron</i> - MLP), na qual várias camadas de neurônios são conectadas em sequência para resolver problemas complexos. A figura mencionada ilustra essa arquitetura, destacando a interação entre as camadas de entrada, ocultas e de saída.


<b>Perceptron Multicamadas (MLP)</b>

Em um <b>MLP</b>, as entradas passam por múltiplas camadas de transformações parametrizadas que, ao final, produzem uma saída que deve seguir o padrão com base no conjunto de treinamento. Cada conexão, representada pelas setas na figura, é parametrizada por um <b>peso</b> (<i>weight</i>) e um <b>viés</b> (<i>bias</i>).

Na arquitetura típica de um MLP:

- A entrada de uma unidade (representada por um círculo) é multiplicada por um peso.
- Uma função de ativação é aplicada ao resultado, e um viés é somado ao produto.

Esse processo resulta em uma transformação linear. Para lidar com dependências não lineares entre entrada e saída, utilizamos uma <b>função de ativação não linear</b>.

---

### <b>Função de Ativação Sigmoide</b>

Um exemplo comum de função de ativação é a <b>sigmoide</b>, usada para modelar padrões não lineares. Sua fórmula é:

$$
f(x)=11+e−xf(x) = \frac{1}{1 + e^{-x}}
$$

$$
f(x)=1+e−x1
$$

Essa função transforma valores de entrada para o intervalo (0, 1), o que é útil em problemas de classificação binária.

---

### <b>Visualização da Função Sigmoide</b>

A sigmoide tem uma curva em forma de "S", que suaviza as transições entre os valores de entrada. A figura mencionada mostra a forma da função de ativação sigmoide, destacando sua característica de compressão dos valores de entrada em um intervalo limitado.


<b>Função Sigmoide e Classificação Binária</b>

No gráfico mencionado, é possível observar que valores menores de xxx produzem f(x) próximo de 0, enquanto valores maiores de x resultam em f(x) próximo de 1. Isso faz com que a função sigmoide limite os valores da saída ao intervalo entre 0 e 1.

- Quando x=0, f(x)=0.5.
  

  x=0x = 0
  

  

  f(x)=0.5f(x) = 0.5
  

- A função sigmoide é ideal para classificação binária na última camada de transformação, pois pode atuar como função de decisão:
  - Para valores superiores a 0.5, o exemplo de dado é classificado como pertencente à classe 1.
  - Para valores inferiores a 0.5, o exemplo é classificado como pertencente à classe 0.

---

<b>Deep Learning (DL)</b>

O <b>Deep Learning</b> é um paradigma de aprendizado de máquina que ganhou grande popularidade na última década. Ele se baseia na ideia de que criar uma rede neural com um grande número de camadas permite o aprendizado hierárquico das representações dos dados de entrada. Cada camada subsequente aprende características progressivamente mais sofisticadas, como passar de pixels brutos para a detecção de objetos em uma imagem.

Essa abordagem é inspirada em pesquisas de neurociência sobre o funcionamento do cérebro humano. No entanto, muitos métodos de DL são fundamentados em conhecimentos empíricos derivados de testes em configurações variadas de redes neurais profundas com conjuntos de dados em larga escala.

---

### <b>Características do Deep Learning</b>

As redes neurais profundas consistem em múltiplas camadas de transformação. No <b>Deep Learning</b>, a ideia é aumentar o número de camadas e usar diversos tipos de unidades e funções de ativação para maximizar a performance.

- <b>Camadas Convolucionais:</b>
  

  Além das camadas totalmente conectadas (<i>fully connected</i>) como no MLP, as camadas convolucionais são populares. Elas aplicam filtros convolucionais para capturar padrões localizados, sendo amplamente usadas em processamento de imagens e reconhecimento de fala.
  

- <b>Funções de Ativação Variadas:</b>
  

  Outra abordagem é variar as funções de ativação. Uma função popular é a <b>Rectifier Linear Unit (ReLU)</b>, que melhora a propagação do gradiente durante o treinamento.
  

---

<b>Função de Ativação ReLU</b>

A <b>ReLU</b> é definida como:

$$
f(x)={
\begin{cases}
0 & \text{se } x < 0 \\
x & \text{se } x \geq 0
\end{cases}}
$$

f(x)=\{0xse x\<0se x≥0

Essa função é caracterizada por:

- Um comportamento constante para entradas menores que zero.
- Um crescimento linear para entradas maiores que zero.

O gráfico mencionado ilustra essa função, destacando sua simplicidade e eficiência em redes neurais profundas.


<b>Solução para o Problema de Gradientes Desvanecentes</b>

A função <b>ReLU</b> ajuda a resolver o problema conhecido como <b>vanishing gradients</b> (gradientes desvanecentes). Esse problema é característico de arquiteturas de aprendizado profundo, onde os gradientes às vezes se tornam muito pequenos durante a propagação pela rede neural. Isso impede a transmissão adequada de informações para atualizar os pesos da rede, já que o número de atualizações depende do tamanho do gradiente.

---

<b>Técnicas para Melhorar o Treinamento</b>

Além de mudar a função de ativação, podemos criar variações nas técnicas de treinamento para melhorar os resultados obtidos ao treinar redes neurais profundas. Uma dessas técnicas é o <b>dropout</b>.

### <b>Dropout</b>

O conceito de <b>dropout</b> consiste em usar apenas um subconjunto aleatório das unidades da rede durante o treinamento, ou seja, "desativar" (<i>drop out</i>) algumas unidades para introduzir mais variação e reduzir a chance de <b>overfitting</b> (ajuste excessivo ao conjunto de treinamento).

- Em cada iteração de treinamento, as unidades são ativadas com uma determinada probabilidade.
- Uma probabilidade menor significa que mais unidades serão desativadas durante a iteração.

---

<b>Exemplo Visual de Dropout</b>

A figura mencionada ilustra as conexões de um MLP durante o treinamento com <b>dropout</b>. Nesse exemplo, algumas unidades da rede são desativadas aleatoriamente, representando o impacto dessa técnica na estrutura da rede durante o treinamento. Isso aumenta a robustez do modelo, reduzindo o risco de superajuste.


<b>Período de Teste após o Treinamento</b>

Após o treinamento, durante o período de teste, todas as unidades da rede neural são ativadas, e utilizamos os pesos determinados durante o treinamento para realizar as previsões.

---

<b>Redes Neurais Convolucionais (CNNs)</b>

As <b>redes convolucionais</b> são amplamente utilizadas em arquiteturas contemporâneas de aprendizado profundo. Elas se baseiam no uso alternado de <b>camadas de convolução</b> e <b>camadas de pooling</b>, com fundamentos tanto biológicos quanto em pesquisas anteriores em áreas como o processamento de sinais naturais (imagens, fala, vídeos, etc.).

---

### <b>Camadas de Convolução</b>

As <b>camadas de convolução</b> utilizam uma matriz de filtro (ou kernel), aplicada a diferentes porções de uma imagem por meio de multiplicação matricial. Essa operação detecta padrões e transfere o conhecimento sobre eles para as camadas subsequentes da rede neural.

### Diferenças para Redes Neurais Feedforward:

- <b>Conexões Não Completas:</b> Diferentemente de redes <i>feedforward</i> (como MLP), as camadas de uma rede convolucional <b>não são totalmente conectadas</b>, ou seja, nem todas as unidades de camadas vizinhas estão conectadas.
- <b>Matriz de Transformação (Kernel):</b>
  - O kernel possui dimensões menores que o tamanho da camada.
  - Essa matriz é aplicada repetidamente em diferentes partes da camada da rede por meio de multiplicação matricial.

---

### <b>Vantagens das Redes Convolucionais</b>

1. <b>Interação Parcial (Sparse Interaction):</b>
   - Os mesmos parâmetros são compartilhados em diferentes partes da rede.
   - Isso melhora a eficiência, pois reduz o número de parâmetros a armazenar e operações a executar durante o treinamento.
2. <b>Invariância à Translação:</b>
   - A mesma transformação é aplicada em diferentes partes da rede, permitindo que padrões sejam detectados independentemente de sua posição na entrada.
   - Por exemplo, um objeto em qualquer lugar de uma imagem será detectado pela operação de convolução.

---

As CNNs são fundamentais para tarefas como reconhecimento de objetos em imagens, processamento de fala e análise de vídeos. Elas representam uma abordagem eficiente e eficaz para detectar padrões complexos em sinais naturais.


<b>Arquitetura Típica de Camadas em Redes Convolucionais</b>

Em uma série típica de camadas em uma rede convolucional:

1. <b>Camada de Convolução:</b>
   - Os resultados da camada de convolução são encaminhados para uma <b>função de ativação</b>, como ReLU, para introduzir não linearidades.
2. <b>Camada de Pooling:</b>
   - Em seguida, passam por uma camada de <b>pooling</b>, que reduz o tamanho da entrada por meio de agregações, como:
     - <b>Max-pooling:</b> Seleciona o valor máximo de uma região.
     - <b>Average pooling:</b> Calcula a média dos valores de uma região.
   - O pooling ajuda a reduzir a quantidade de características (features) e torna o modelo <b>invariante a pequenas traduções</b> na entrada.

---

### <b>Exemplo: AlexNet</b>

A figura mencionada ilustra a arquitetura do <b>AlexNet</b>, uma rede neural famosa que foi usada na competição <b>ImageNet Large Scale Visual Recognition Challenge</b>. Essa arquitetura destacou-se ao alcançar resultados de ponta em tarefas de reconhecimento visual.

### Características do AlexNet:

- Alternância de camadas de convolução, ativação e pooling.
- Profundidade considerável, permitindo a detecção de padrões hierárquicos em imagens.
- Uma das primeiras arquiteturas a demonstrar a eficiência do uso de GPUs para treinar redes convolucionais em larga escala.

Essa abordagem representou um marco no aprendizado profundo, popularizando o uso de redes convolucionais em visão computacional.


Aqui está a tabela explicando algumas das arquiteturas de redes neurais mais famosas que seguiram o AlexNet, destacando suas características principais:

<table>
<tr>
<td>
<b>Arquitetura</b>
</td>
<td>
<b>Ano</b>
</td>
<td>
<b>Principais Características</b>
</td>
<td>
<b>Contribuições</b>
</td>
</tr>
<tr>
<td>
<b>AlexNet</b>
</td>
<td>
2012
</td>
<td>
Alternância de camadas de convolução, ativação (ReLU), e pooling; uso de GPUs para treinamento em larga escala.
</td>
<td>
Popularizou o uso de GPUs e camadas convolucionais profundas, estabelecendo o padrão para arquiteturas de visão computacional.
</td>
</tr>
<tr>
<td>
<b>VGGNet</b>
</td>
<td>
2014
</td>
<td>
Redes muito profundas (16 a 19 camadas) com pequenos filtros de convolução 3×33 \\times 33×3.
</td>
<td>
Demonstrou que aumentar a profundidade pode melhorar a precisão; uso extensivo em benchmarks de visão computacional.
</td>
</tr>
<tr>
<td>
<b>GoogLeNet</b>
</td>
<td>
2014
</td>
<td>
Introduziu os módulos "Inception", que permitem conexões paralelas para maior eficiência computacional.
</td>
<td>
Reduziu o número de parâmetros e aumentou a eficiência da rede, mantendo alta precisão.
</td>
</tr>
<tr>
<td>
<b>ResNet</b>
</td>
<td>
2015
</td>
<td>
Introduziu conexões residuais (<i>skip connections</i>) para mitigar o problema de gradientes desvanecentes.
</td>
<td>
Permitiu o treinamento de redes extremamente profundas, como ResNet-50 e ResNet-101, sem perda de precisão devido à profundidade.
</td>
</tr>
<tr>
<td>
<b>DenseNet</b>
</td>
<td>
2016
</td>
<td>
Conexões densas entre todas as camadas para reutilizar características aprendidas em camadas anteriores.
</td>
<td>
Melhorou a eficiência no uso de parâmetros e promoveu o aprendizado de características mais detalhadas.
</td>
</tr>
<tr>
<td>
<b>EfficientNet</b>
</td>
<td>
2019
</td>
<td>
Utiliza escalonamento eficiente de profundidade, largura e resolução de entrada para otimizar o desempenho.
</td>
<td>
Proporciona um equilíbrio entre precisão e eficiência computacional em dispositivos com recursos limitados.
</td>
</tr>
</table>

Essas arquiteturas foram marcos no avanço das redes neurais profundas, cada uma introduzindo inovações que ajudaram a resolver problemas específicos, como eficiência computacional, aprendizado de características e treinamento de redes mais profundas.

<b>Redes Generativas Adversárias (GANs)</b>

As redes convolucionais são amplamente usadas em cenários de aprendizado discriminativo, como classificação. Contudo, os modelos generativos, especialmente as <b>GANs</b> (<i>Generative Adversarial Networks</i>), estão se tornando cada vez mais importantes. Em vez de produzir rótulos de saída, as GANs geram novos pontos de dados com base nos padrões detectados.

---

### <b>O Que é uma GAN?</b>

Uma <b>GAN</b> é um exemplo de rede neural usada para modelos generativos, diferenciando-se de modelos discriminativos, como MLPs e redes convolucionais. Embora modelos generativos sejam tipicamente não supervisionados, a configuração de uma GAN faz com que ela funcione mais como um modelo supervisionado.

O diferencial das GANs é que elas consistem em <b>duas redes</b>:

1. <b>Gerador (Generator):</b>
   - O objetivo do gerador é criar dados que se assemelhem à distribuição de dados do conjunto de treinamento.
2. <b>Discriminador (Discriminator):</b>
   - O objetivo do discriminador é prever se uma amostra de dados vem do conjunto de treinamento ou foi gerada pelo gerador.

---

### <b>Como Funciona o Treinamento de uma GAN?</b>

- Inicialmente, o gerador produz <b>ruído aleatório</b> e observa o feedback do discriminador.
- Ambos, gerador e discriminador, têm seus parâmetros ajustados de forma alternada usando um procedimento de <b>gradiente descendente</b>.
- O gerador melhora para enganar um discriminador cada vez mais sofisticado, criando dados que não podem ser distinguidos como gerados artificialmente.

---

### <b>Resultado Final</b>

Com o progresso do treinamento, o gerador aprende a produzir dados que se aproximam da distribuição do conjunto de treinamento. Isso significa que os dados gerados são praticamente indistinguíveis dos dados reais pelo discriminador.

A figura mencionada ilustra esse processo, destacando a relação entre o gerador e o discriminador em uma GAN. Essa abordagem é amplamente utilizada em aplicações como:

- <b>Geração de imagens realistas.</b>
- <b>Criação de estilos artísticos.</b>
- <b>Aprimoramento de imagens e reconstrução.</b>
- <b>Geração de dados sintéticos para treinamento.</b>


### <b>GANs: Objetivo e Otimização</b>

Aqui:

$$
G(z,Θg)G(z, \Theta_g)G(z,Θg)
$$

Função geradora dependente de parâmetros Θg, ajustados durante o treinamento.

$$
Θg\Theta_g
$$

$$
D(x,Θd)D(x, \Theta_d)D(x,Θd)
$$

Rede discriminadora que prevê a probabilidade de uma amostra ser real ou gerada.

---

### <b>Procedimento de Otimização</b>

Matematicamente, a GAN resolve um problema de minimização para o gerador e de maximização para o discriminador, como segue:

$$
min⁡Gmax⁡DV(D,G)=Ex∼pdata(x)[log⁡D(x)]+Ez∼pz(z)[log⁡(1−D(G(z)))]\min_G \max_D V(D, G) = \mathbb{E}_{x \sim p_{data}(x)}[\log D(x)] + \mathbb{E}_{z \sim p_z(z)}[\log(1 - D(G(z)))]
$$

$$
GminDmaxV(D,G)=Ex∼pdata(x)[logD(x)]+Ez∼pz(z)[log(1−D(G(z)))]
$$

- <b>Primeiro Termo:</b> O discriminador tenta diferenciar com sucesso imagens reais das geradas.
- <b>Segundo Termo:</b> O gerador tenta enganar o discriminador gerando imagens indistinguíveis das reais.

Isso cria um <b>jogo de soma zero</b>, onde o gerador e o discriminador competem para otimizar suas respectivas funções objetivo.

---

### <b>Atualização de Gradiente</b>

Para ajustar os parâmetros da rede neural, utilizamos o gradiente descendente para o gerador e o discriminador. As expressões para atualização dos gradientes são:

<b>Discriminador:</b>

$$
\nabla_{\Theta_d} \frac{1}{m} \sum_{i=1}^{m} \left[ \log D(x^{(i)}) + \log(1 - D(G(z^{(i)}))) \right]
$$

<b>Gerador:</b>

$$
∇Θg1m∑i=1mlog⁡(1−D(G(z(i))))\nabla_{\Theta_g} \frac{1}{m} \sum_{i=1}^{m} \log(1 - D(G(z^{(i)})))
$$

$$
∇Θgm1i=1∑mlog(1−D(G(z(i))))
$$

---

### <b>Aprendizado Não Supervisionado</b>

No aprendizado não supervisionado, o modelo é treinado para representar os dados de entrada sem rótulos-alvo disponíveis. Este método é útil em cenários de <b>cybersecurity</b> onde:

- Deseja-se descobrir padrões em dados não rotulados.
- Os dados contêm estruturas latentes que precisam ser reveladas.

Por exemplo:

- No <b>clustering</b>, os dados de entrada são representados pelos clusters descobertos pelo modelo.
- Os parâmetros do modelo determinam o mapeamento entre os dados de entrada e os IDs dos clusters.

A figura mencionada ilustra dados agrupados naturalmente em três clusters, destacando a estrutura subjacente nos dados de entrada.


<b>K-means e DBSCAN</b>

Na subseção a seguir, descreveremos o <b>K-means</b>, um dos métodos de aprendizado não supervisionado mais conhecidos.

---

### <b>K-means</b>

O <b>K-means</b> é um dos algoritmos mais utilizados para <b>clustering</b>. Esse método particiona os dados em KKK clusters, onde cada cluster é caracterizado pelo seu ponto central (<b>média</b>). Cada ponto de dado é classificado com base em sua proximidade ao ponto central mais próximo.

<b>Objetivo:</b> Encontrar uma partição onde a distância entre os pontos de um mesmo cluster e o centro do cluster seja mínima.

---

### <b>Procedimento de Treinamento</b>

O procedimento mais simples de treinamento é baseado na alternância entre dois passos:

1. <b>Atribuição de clusters aos pontos de treinamento:</b>
   - Cada ponto é atribuído ao cluster com a média mais próxima.
2. <b>Recalcular os centros dos clusters:</b>
   - A posição do centro de cada cluster é atualizada como a média de todos os pontos atribuídos a ele.

---

### <b>Dependência de KKK</b>

O resultado do método K-means depende muito do número de clusters KKK pré-definido.

- <b>Desvantagem:</b> É necessário conhecer K com antecedência ou otimizá-lo testando diferentes valores e observando os resultados. Isso pode ser problemático se for difícil estimar K ou se o processo for muito demorado.
  

  KK
  

  

  KK
  

- <b>Alternativa:</b> Métodos como o <b>DBSCAN</b> podem ser mais apropriados em alguns casos.

---

### <b>DBSCAN</b>

O <b>DBSCAN</b> (<i>Density-Based Spatial Clustering of Applications with Noise</i>) é um método de clustering baseado em densidade. Aqui, os clusters são identificados como regiões onde há alta densidade de dados.

<b>Vantagem:</b>

- Não é necessário informar o número de clusters K previamente.
  

  KK
  

<b>Hiperparâmetros Necessários:</b>

1. <b>minPts:</b> Número mínimo de pontos que constituem uma região de alta densidade.
2. <b>eps:</b> Distância máxima entre pontos dentro da mesma região de alta densidade (vizinhança).

---

### <b>Procedimento do DBSCAN</b>

1. <b>Encontrar pontos centrais (core points):</b>
   - Pontos onde pelo menos minPts estão dentro da distância eps.
     

     minPts\\text\{minPts\}
     

     

     eps\\text\{eps\}
     

2. <b>Expandir as vizinhanças:</b>
   - Adicionar pontos que estão a menos de eps de distância dos pontos já na vizinhança.
     

     eps\\text\{eps\}
     

   - Pontos na mesma vizinhança são considerados do mesmo cluster.
3. <b>Identificar outliers:</b>
   - Pontos que não pertencem a nenhuma vizinhança (fora da distância eps) são classificados como <b>outliers</b>.
     

     eps\\text\{eps\}
     

---

### <b>Detecção de Anomalias com DBSCAN</b>

Uma característica adicional do DBSCAN é que ele pode ser usado para <b>detecção de anomalias</b>, pois permite identificar pontos fora dos clusters definidos como <b>outliers</b>.

A figura mencionada ilustra os resultados do DBSCAN em um conjunto de dados, onde é possível identificar a existência de três clusters.


### <b>t-SNE</b>

O <b>t-SNE</b> (<i>t-distributed Stochastic Neighbor Embedding</i>) é um algoritmo de aprendizado não supervisionado amplamente utilizado para compactar dados e visualizar conjuntos de dados de alta dimensionalidade. Ele cria uma representação de menor dimensionalidade onde as distâncias relativas entre os pontos de dados originais são preservadas. Ou seja, pontos similares no conjunto de dados original (com distâncias pequenas) também devem ser similares na representação compactada.

---

### <b>Cálculo da Probabilidade Condicional</b>

Para alcançar essa compactação, o t-SNE utiliza uma probabilidade condicional definida pela equação:

$$
p_{j|i} = \frac{\exp\left(-\frac{\|x_i - x_j\|^2}{2\sigma_i^2}\right)}{\sum_{k \neq i} \exp\left(-\frac{\|x_i - x_k\|^2}{2\sigma_i^2}\right)}
$$

Essa probabilidade mede a similaridade entre dois pontos xix\_ixi e xjx\_jxj na dimensão original. Aqui:

- σi\\sigma\_iσi ajusta a escala local da vizinhança de xi.
  

  xix\_i
  

- A soma no denominador é feita sobre todos os outros pontos (k=i).
  

  k≠ik \\neq i
  

---

### <b>Representação em Dimensão Compactada</b>

Na representação de menor dimensionalidade, a similaridade entre os pontos é definida como:

$$
q_{j|i} = \frac{\left(1 + \|y_i - y_j\|^2\right)^{-1}}{\sum_{k \neq i} \left(1 + \|y_i - y_k\|^2\right)^{-1}}
$$

Aqui:

- yiy\_iyi e yj são as coordenadas dos pontos na representação compactada.
  

  yjy\_j
  

---

### <b>Objetivo do Treinamento</b>

O treinamento do t-SNE ajusta o mapeamento yiy\_iyi para minimizar a diferença entre as distribuições pj∣ip\_\{j\|i\}pj∣i e qj∣iq\_\{j\|i\}qj∣i. Essa diferença é medida pela divergência KL (<i>Kullback-Leibler</i>):

$$
C=∑i∑jpj∣ilog⁡pj∣iqj∣iC = \sum_i \sum_j p_{j|i} \log \frac{p_{j|i}}{q_{j|i}}C=∑i∑jpj∣ilogqj∣ipj∣i
$$

---

### <b>Características do t-SNE</b>

- <b>Visualização de Clusters:</b> O t-SNE é útil para identificar áreas de alta densidade e agrupar dados semelhantes.
- <b>Método Estocástico:</b> Como o algoritmo é estocástico, execuções repetidas podem produzir representações diferentes.
- <b>Aplicação:</b> Ideal para obter uma impressão inicial da estrutura de dados complexos.

---

### <b>Exemplo</b>

Um exemplo comum consiste em três grupos de pontos tridimensionais gerados aleatoriamente com distribuições Gaussianas centradas em 3, 5 e 10, e desvio padrão de 1. A compactação do t-SNE transforma esses grupos em uma representação bidimensional onde a proximidade relativa é mantida.



### <b>Semi-Supervised Learning Methods</b>

Semi-supervised learning é aplicado quando um conjunto de dados possui tanto exemplos rotulados quanto não rotulados. Isso ocorre frequentemente porque rotular dados é caro ou difícil. Nesse cenário, parte dos dados não possui rótulos, mas ainda assim queremos utilizá-los para gerar saídas que respeitem os rótulos disponíveis e, ao mesmo tempo, explorem padrões latentes descobertos nos dados não rotulados.

Esses métodos combinam estratégias de aprendizado supervisionado e não supervisionado, criando modelos mais precisos do que os obtidos utilizando apenas dados rotulados ou não rotulados. Para que essa combinação traga valor adicional, algumas suposições precisam ser verdadeiras:

1. <b>Assunção de Suavidade:</b> Se x1 e x2 são semelhantes, seus respectivos rótulos y1 e y2 também devem ser semelhantes.
   $$
   x1x_1
   x2x_2
   y1y_1
   y2y_2
   $$
2. <b>Separação de Baixa Densidade:</b> A fronteira de decisão deve estar em uma região de baixa densidade.
3. <b>Assunção de Variedade:</b> Os dados residem em uma variedade de baixa dimensionalidade.

Essas suposições indicam que os dados possuem uma estrutura subjacente que pode ser explorada pelo aprendizado não supervisionado, aumentando a precisão do modelo semi-supervisionado.

---

### <b>Label Propagation</b>

Um exemplo comum de método semi-supervisionado é o <b>label propagation</b>. A ideia é propagar rótulos de exemplos rotulados para não rotulados, utilizando medidas de similaridade entre os pontos. A matriz WWW contém as similaridades entre cada par de pontos wijw\_\{ij\}wij.

<b>Algoritmo:</b>

1. <b>Calcular a Matriz de Afinidade (WWW):</b>
   - Matriz de similaridade entre os pontos.
2. <b>Calcular a Matriz Diagonal (DDD):</b>Dii=j∑Wij
   $$
   Dii=∑jWijD_{ii} = \sum_j W_{ij}
   $$
3. <b>Inicializar Y(0)Y\^\{(0)\}Y(0):</b>
   - Contém rótulos dos exemplos rotulados e zeros para os não rotulados.
4. <b>Iterar até a Convergência: </b>
   $$
   Y(t+1)=D−1WY(t)Yl(t+1)=Yl
   $$

   $$
   Y(t+1)=D−1WY(t)Y^{(t+1)} = D^{-1}W Y^{(t)}
   $$

   $$
   Yl(t+1)=YlY_l^{(t+1)} = Y_l
   $$
5. <b>Classificar os Pontos Não Rotulados:</b>
   - Atribuir rótulos aos exemplos não rotulados de acordo com os rótulos propagados.

O processo é repetido até que os rótulos nos exemplos não rotulados satisfaçam a suposição de suavidade. Existem versões mais sofisticadas deste algoritmo, mas todas seguem uma abordagem semelhante.

---

### <b>Anomaly Detection</b>

Métodos de detecção de anomalias são usados para identificar outliers e padrões atípicos em conjuntos de dados que não seguem os padrões dominantes. Dependendo da presença de rótulos nos dados, esses métodos podem ser supervisionados ou não supervisionados.

1. <b>Anomalias como Classe Minoritária:</b>
   - Utilizar métodos de aprendizado supervisionado convencionais com técnicas adicionais para lidar com desbalanceamento, como undersampling ou oversampling.
2. <b>Anomalias Fora das Classes Existentes:</b>
   - Detectar anomalias observando a saída do classificador, onde as probabilidades das classes disponíveis não atingem valores altos o suficiente. Também é possível usar uma função de perda que permita identificar pontos fora dos padrões das classes treinadas.

---

### <b>Figura de Exemplos</b>

Uma figura mencionada ilustra um conjunto de dados com anomalias em comparação com as regiões de alta densidade dominantes, destacando os pontos que não se ajustam ao padrão dominante.


### <b>Isolation Forest</b>

O <b>Isolation Forest</b> é um exemplo de método não supervisionado para detecção de anomalias. Ele pode ser entendido como uma variante do método <b>Random Forest</b>, embora o Random Forest seja um método supervisionado.

---

### <b>Ideia Principal</b>

O método utiliza árvores binárias para isolar pontos de dados. O processo é o seguinte:

1. <b>Divisão Iterativa:</b>
   - Os pontos de dados são divididos iterativamente por atributos escolhidos aleatoriamente (q) e valores de corte também aleatórios (p).
     

     q \< p
     

     

     q ≥ p
     

2. <b>Construção de Múltiplas Árvores:</b>
   - Esse processo é repetido em subconjuntos aleatórios dos dados para construir várias árvores.
3. <b>Fase de Teste:</b>
   - Durante o teste, cada ponto é passado pelas árvores construídas.
   - Para pontos anômalos, espera-se que eles sejam isolados em menos divisões, em comparação com pontos normais.

---

### <b>Cálculo do Score de Anomalia</b>

O score de anomalia no Isolation Forest é baseado no número de divisões necessárias para isolar um ponto. Quanto menor o número de divisões, maior a probabilidade de o ponto ser uma anomalia.

Esse método é eficiente para detectar anomalias em grandes conjuntos de dados e é amplamente utilizado devido à sua simplicidade e escalabilidade.


### One-Class SVM

O <b>One-Class SVM</b> pode ser entendido como uma variante do SVM usada para cenários de detecção de anomalias. Nesse caso, temos apenas uma classe de dados normais e buscamos separá-los dos outliers com uma ampla margem.

Os dados normais são delimitados por uma hiperesfera com um centro específico (ccc) e um raio (rrr). Durante o treinamento, a otimização é direcionada a encontrar a menor hiperesfera que contenha a maioria dos pontos de dados. Dessa forma, a hiperesfera deve conter todos os pontos normais, enquanto apenas as anomalias ficam fora dela.

Isso pode ser codificado nas seguintes expressões matemáticas para otimização com restrições

$$
\min_{r, c, \zeta} \, r^2 + \frac{1}{\nu n} \sum_{i=1}^{n} \zeta_i
$$

$$
\|\Phi(x_i) - c\|^2 \leq r^2 + \zeta_i, \, \forall i = 1, 2, \dots, n
$$

Na primeira expressão, o raio (r) é minimizado, enquanto a segunda expressão contém a restrição que a maioria dos dados precisa satisfazer para estar dentro da hiperesfera com esse raio. O valor ν\\nuν determina a proporção de outliers que são aceitos no conjunto de treinamento, enquanto a constante ζi\\zeta\_iζi permite que os outliers fiquem fora da hiperesfera.

O gráfico a seguir contém um exemplo da hiperesfera definida pelo treinamento de um <b>One-Class SVM</b>, com as observações regulares dentro da esfera e os outliers fora dela:

Na primeira expressão, o raio (r) é minimizado, enquanto a segunda expressão contém a restrição que a maioria dos dados precisa satisfazer para estar dentro da hiperesfera com esse raio. O valor ν\\nuν determina a proporção de outliers que são aceitos no conjunto de treinamento, enquanto a constante $ ζi\zeta_iζi$ permite que os outliers fiquem fora da hiperesfera.

O gráfico a seguir contém um exemplo da hiperesfera definida pelo treinamento de um <b>One-Class SVM</b>, com as observações regulares dentro da esfera e os outliers fora dela:


### Resumo

Neste capítulo, descrevemos diversos problemas relacionados ao aprendizado não supervisionado, supervisionado, semi-supervisionado e à detecção de anomalias, apresentando métodos concretos usados para solucioná-los. É essencial entender esses métodos e os problemas que eles abordam para saber quando e como aplicá-los. Mesmo que raramente implementemos esses métodos do zero, compreender como eles funcionam ajudará a economizar tempo e recursos, evitando o uso de ferramentas inadequadas para determinada tarefa.

Além disso, esse conhecimento permitirá uma melhor interpretação dos resultados obtidos ao aplicar esses métodos, ajudando também na explicação desses resultados para os stakeholders do projeto.

No próximo capítulo, você aprenderá onde esses métodos se encaixam em um projeto de inteligência artificial, como o fluxo de trabalho funciona e como obter resultados otimizados utilizando as ferramentas disponíveis.

## Propriedades no Notion

- **Capítulo** — 5

[Original no Notion](https://app.notion.com/p/1c3b843c69aa81d1a61fc0ee45dd4d73)

## Anexos da exportação GDS Defense

![[ 99 - Anexos/GDS Defence/attachments/6918364e-e32e-47d3-bccf-0e378bc665ba/image.png]]
![[ 99 - Anexos/GDS Defence/attachments/7800d084-6bef-4263-9221-092147f87cba/image.png]]
![[ 99 - Anexos/GDS Defence/attachments/520437bf-8647-41cf-bec0-5aa212cfcec6/image.png]]
![[ 99 - Anexos/GDS Defence/attachments/89d97235-c55c-42bc-9c9c-f0217836ff1e/image.png]]
![[ 99 - Anexos/GDS Defence/attachments/afdaf54c-0bea-4893-a206-92e89af4c4ef/image.png]]
![[ 99 - Anexos/GDS Defence/attachments/7bcb9702-b951-45bf-a631-4fce30090626/image.png]]
![[ 99 - Anexos/GDS Defence/attachments/83361992-289b-4583-a000-399b04f2b24a/image.png]]
![[ 99 - Anexos/GDS Defence/attachments/b4dd38c8-6457-4604-9e80-51a907202de2/image.png]]
![[ 99 - Anexos/GDS Defence/attachments/c8df331d-ac10-4285-a09e-282f310ad66b/image.png]]
![[ 99 - Anexos/GDS Defence/attachments/90f61249-c934-4950-8ca2-194a194a9ebe/image.png]]
![[ 99 - Anexos/GDS Defence/attachments/da1a9db5-05a8-4b4b-8464-0973667c376f/image.png]]
![[ 99 - Anexos/GDS Defence/attachments/f8508e89-8bd2-436e-8ac4-cf6878f82e09/image.png]]
![[ 99 - Anexos/GDS Defence/attachments/4e1dbcba-36a2-43b4-9651-c1d591318922/image.png]]
![[ 99 - Anexos/GDS Defence/attachments/daa328f2-7439-4432-aab0-2bc639712f2a/image.png]]
![[ 99 - Anexos/GDS Defence/attachments/a6ccb1b9-0921-4c89-aa64-653158e5cd3e/image.png]]
![[ 99 - Anexos/GDS Defence/attachments/375e0159-a6ba-4dab-b5b5-a7ee33c49e33/image.png]]
![[ 99 - Anexos/GDS Defence/attachments/f40bf6ff-08b5-4c69-8090-3f408739b1a9/image.png]]
![[ 99 - Anexos/GDS Defence/attachments/666d47ae-0785-4b16-89de-2ebcb534a892/image.png]]
