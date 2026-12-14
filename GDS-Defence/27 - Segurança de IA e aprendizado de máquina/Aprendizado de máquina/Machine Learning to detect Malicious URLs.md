---
tipo: projeto
notion_id: 1c3b843c69aa810b85d5c33aea03ddb7
fonte_url: https://app.notion.com/p/1c3b843c69aa810b85d5c33aea03ddb7
titulo_original: 'Machine Learning to detect Malicious URLs '
caminho_original:
- GDS Defence
- Conteúdo
- Projetos
- Projetos
tags_originais:
- Python tool
ultima_edicao_origem: '2025-03-27T17:38:26.283Z'
tags:
- area/seguranca-de-ia-e-aprendizado-de-maquina
- tipo/projeto
- github/revisado
- github/codigo
- origem/github
- github/repositorio
- tema/fraude-e-abuso
- github/em-colecao
- origem/gds-defence
- tema/aprendizado-de-maquina
- tecnologia/python
estado_importacao: integral
cobertura_conteudo: completa
responsavel: gds_area_27
estado_pendencia: sem_pendencias_identificadas
pendencias: []
github_id: '750879336'
github_repositorio: ML-URL
github_conta: gds-domingues
github_url: https://github.com/gds-domingues/ML-URL
github_fork: false
github_visibilidade: publico
github_branch: main
github_commit: 7717b36613db3537b93fa4a3ff821a7627d6e1b6
github_data_commit: '2024-08-19'
github_consulta: '2026-12-13'
github_licenca: MIT
github_linguagem: Python
github_vinculo: versao_distinta
github_tema: Aprendizado de máquina
github_recuperado: false
github_colecoes:
- Cybersec-Tools
- Cybersec-Notes
aliases:
- ML-URL
codigo_github_projeto: ML-URL
codigo_github_arquivos:
- ML-URL.py
codigo_github_estado: sanitizado
codigo_github_revisao: 7717b36613db3537b93fa4a3ff821a7627d6e1b6
codigo_github_data: '2026-12-13'
github_codigo: sanitizado
github_verificado_em: '2026-12-13'
github_associacao_revisada: true
---
# Machine Learning to detect Malicious URLs

<!-- github-gds -->
## Projeto no GitHub

O estudo usa aprendizado de máquina para classificar URLs. Uma métrica divulgada no projeto só ganha contexto com a origem dos dados, a distribuição das classes e a definição do conjunto de avaliação.

[gds-domingues/ML-URL](https://github.com/gds-domingues/ML-URL) · [Documentação da revisão](https://github.com/gds-domingues/ML-URL/blob/7717b36613db3537b93fa4a3ff821a7627d6e1b6/README.md) · [Revisão 7717b366](https://github.com/gds-domingues/ML-URL/commit/7717b36613db3537b93fa4a3ff821a7627d6e1b6)

Ramo **main** · Commit de **19/08/2024** · Linguagem principal **Python** · Licença **MIT**.

**Revisão da associação em 13/12/2026** · O primeiro bloco anterior omite importações e uma atribuição presentes no GitHub. A versão importada usa um caminho relativo e exemplos fictícios. [[90 - Manutenção/Sincronização GitHub e Obsidian|Ver critérios da comparação]].

Também aparece em [[00 - Início e mapas/Projetos/Ferramentas de Cibersegurança|Cybersec-Tools]] em `ML-URL` e [[00 - Início e mapas/Projetos/Notas da Faculdade de Segurança da Informação|Cybersec-Notes]] em `Projetos/ML-URL`. A comparação entre coleções considera os identificadores dos arquivos de código na data da consulta.

### Prática sugerida

Compare duas matrizes de confusão fictícias com a mesma acurácia e números diferentes de falsos negativos. Explique como muda a prioridade de revisão.

**Entrega** · Uma tabela com verdadeiros e falsos positivos e negativos, precisão, revocação e uma recomendação para revisão humana.

### Conexões para estudar

- **Leitura** · [[27 - Segurança de IA e aprendizado de máquina/Livros/Inteligência Artificial para Cibersegurança/03 - Análise de Dados em Cibersegurança|Análise de Dados em Cibersegurança]]
- **Complemento** · [[24 - Fatores humanos, fraude e abuso/Trabalhos acadêmicos/Engenharia social/TP3 - Autenticidade de mensagens e páginas de acesso|Autenticidade de mensagens e páginas de acesso]]
- **Projetos relacionados** · [[24 - Fatores humanos, fraude e abuso/Fraude e abuso/Phishing Domain Detection|Phishing_Domain_Detector]] · [[27 - Segurança de IA e aprendizado de máquina/Aprendizado de máquina/Detecção de Vulnerabilidades em Código com Machine Learning|MachineLearning-CodeAnalysis]]
- **Simulação fictícia** · [O e-mail da diretoria](https://gds-defence-labs.booships.chatgpt.site/#lab/fraude)

[[00 - Início e mapas/Projetos|Índice de projetos]] · [[00 - Início e mapas/Projetos do GitHub.base|Base do GitHub]] · [[27 - Segurança de IA e aprendizado de máquina/Mapa - Segurança de IA e aprendizado de máquina|Mapa da área]] · [[27 - Segurança de IA e aprendizado de máquina/Aprendizado de máquina/Mapa mental - Aprendizado de máquina|Mapa da pasta]]
<!-- fim-github-gds -->

<!-- gds-git:fontes -->
## Código do GitHub

### ML-URL.py

[`ML-URL.py`](https://github.com/gds-domingues/ML-URL/blob/7717b36613db3537b93fa4a3ff821a7627d6e1b6/ML-URL.py) · `3e56cf0a3c6f`

A versão de leitura omite identificadores pessoais e substitui o caminho local e os endereços de exemplo. O identificador acima pertence ao arquivo original.

```python

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
import pandas as pd
import numpy as np
import random

def getTokens(input):
    # Tokenize a URL by splitting on '/', '-', and '.' characters
    tokensBySlash = str(input.encode('utf-8')).split('/')
    allTokens = []

    # Further split tokens by '-'
    for i in tokensBySlash:
        tokens = str(i).split('-')
        tokensByDot = []

        # Further split tokens by '.'
        for j in range(0, len(tokens)):
            tempTokens = str(tokens[j]).split('.')
            tokensByDot = tokensByDot + tempTokens

        allTokens = allTokens + tokens + tokensByDot

    # Remove redundant tokens
    allTokens = list(set(allTokens))

    # Remove 'com' since it occurs frequently and may not provide useful information
    if 'com' in allTokens:
        allTokens.remove('com')

    return allTokens

# Path to the file containing all URLs
allurls = 'allurls.txt'  # Caminho local omitido.

# Read data from the CSV file
allurlscsv = pd.read_csv(allurls, ',', error_bad_lines=False)
allurlsdata = pd.DataFrame(allurlscsv)

# Convert data to a NumPy array and shuffle
allurlsdata = np.array(allurlsdata)
random.shuffle(allurlsdata)

# Extract features (X) and labels (y)
corpus = [d[0] for d in allurlsdata]
y = allurlsdata['label']  # Assuming the column name is 'label'

# Vectorize URLs using TF-IDF
vectorizer = TfidfVectorizer(tokenizer=getTokens)
X = vectorizer.fit_transform(corpus)

# Split data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Initialize and train Logistic Regression classifier
lgs = LogisticRegression()
lgs.fit(X_train, y_train)

# Print the accuracy score on the test set
print(lgs.score(X_test, y_test))  # Accuracy comes out to be 98%

# Test the classifier on new URLs
X_predict = ['example.org', 'exemplo.invalid']  # Exemplos fictícios.
X_predict = vectorizer.transform(X_predict)
y_Predict = lgs.predict(X_predict)

# Print the predicted values
print(y_Predict)
```

^gh-950b568ab8e431

### Material anterior da nota
<!-- fim-gds-git:fontes -->


Code:

```py
# Gabriel Domingues Silva
# gabriel.domingues.silva@usp.br
# github.com/gds-domingues

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

def getTokens(input):
    # Tokenize a URL by splitting on '/', '-', and '.' characters
    tokensBySlash = str(input.encode('utf-8')).split('/')
    allTokens = []

    # Further split tokens by '-'
    for i in tokensBySlash:
        tokens = str(i).split('-')
        tokensByDot = []

        # Further split tokens by '.'
        for j in range(0, len(tokens)):
            tempTokens = str(tokens[j]).split('.')
            tokensByDot = tokensByDot + tempTokens

        allTokens = allTokens + tokens + tokensByDot

    # Remove redundant tokens
    allTokens = list(set(allTokens))

    # Remove 'com' since it occurs frequently and may not provide useful information
    if 'com' in allTokens:
        allTokens.remove('com')

    return allTokens

# Path to the file containing all URLs
allurls = 'C:\\\\Users\\\\Gabriel D\\\\Desktop\\\\Url Classification Project\\\\Data to Use\\\\allurls.txt'

# Read data from the CSV file
allurlscsv = pd.read_csv(allurls, ',', error_bad_lines=False)
allurlsdata = pd.DataFrame(allurlscsv)

# Convert data to a NumPy array and shuffle
allurlsdata = np.array(allurlsdata)
random.shuffle(allurlsdata)

# Extract features (X) and labels (y)
corpus = [d[0] for d in allurlsdata]

# Vectorize URLs using TF-IDF
vectorizer = TfidfVectorizer(tokenizer=getTokens)
X = vectorizer.fit_transform(corpus)

# Split data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Initialize and train Logistic Regression classifier
lgs = LogisticRegression()
lgs.fit(X_train, y_train)

# Print the accuracy score on the test set
print(lgs.score(X_test, y_test))  # Accuracy comes out to be 98%

# Test the classifier on new URLs
X_predict = ['wikipedia.com', 'google.com/search=gdsdomingues', 'twitter.com', 'www.radsport-voggel.de/wp-admin/includes/log.exe', 'ahrenhei.without-transfer.ru/nethost.exe', 'www.itidea.it/centroesteticosothys/img/_notes/gum.exe']
X_predict = vectorizer.transform(X_predict)
y_Predict = lgs.predict(X_predict)

# Print the predicted values
print(y_Predict)
```

<b>Gathering Data Explanation:</b>

The initial step involved data collection. After exploring various websites that hosted malicious links, I developed a small crawler to systematically gather a substantial number of malicious links from different online sources. Simultaneously, I sought to acquire a set of clean URLs for comparison. Fortunately, I came across an existing dataset, eliminating the need for additional crawling. Although specific sources aren't mentioned here, the dataset will be provided at the end of this post for reference.

In total, I amassed approximately 400,000 URLs, with around 80,000 identified as malicious and the rest deemed clean. This compilation formed the basis of our dataset, paving the way for the subsequent stages.

<b>Analysis Approach:</b>

For the analysis, I opted for Logistic Regression due to its efficiency. The first phase involved tokenizing the URLs. Given the unique structure of URLs compared to conventional document text, I crafted a custom tokenizer function tailored to their characteristics. Consequently, some of the extracted tokens included terms like 'virus', 'exe', 'php', 'wp', 'dat', and so forth. This process laid the groundwork for further analysis.

```py
def getTokens(input):
    # Tokenize a URL by splitting on '/', '-', and '.' characters
    tokensBySlash = str(input.encode('utf-8')).split('/')
    allTokens = []

    # Further split tokens by '-'
    for i in tokensBySlash:
        tokens = str(i).split('-')
        tokensByDot = []

        # Further split tokens by '.'
        for j in range(0, len(tokens)):
            tempTokens = str(tokens[j]).split('.')
            tokensByDot = tokensByDot + tempTokens

        allTokens = allTokens + tokens + tokensByDot

    # Remove redundant tokens
    allTokens = list(set(allTokens))

    # Remove 'com' since it occurs frequently and may not provide useful information
    if 'com' in allTokens:
        allTokens.remove('com')

    return allTokens
```

The subsequent stage involves loading the gathered data and storing it in a list.

```py
allurls = 'C:\\Users\\Gabriel D\\Desktop\\Url Classification Project\\Data to Use\\allurls.txt'	#path to our all urls file
allurlscsv = pd.read_csv(allurls,',',error_bad_lines=False)	#reading file
allurlsdata = pd.DataFrame(allurlscsv)	#converting to a dataframe
 
allurlsdata = np.array(allurlsdata)	#converting it into an array
random.shuffle(allurlsdata)	#shuffling
```

With the data in our list, the next task is to vectorize the URLs. Instead of employing a bag-of-words classification, I opted for tf-idf scores. This decision was motivated by the recognition that certain words in URLs carry more significance than others, such as 'virus', '.exe', '.dat', etc. Now, let's transform the URLs into vector form using tf-idf scores.

```py
corpus = [d[0] for d in allurlsdata]	#all urls corresponding to a label (either good or bad)
vectorizer = TfidfVectorizer(tokenizer=getTokens)	#get a vector for each url but use our customized tokenizer
X = vectorizer.fit_transform(corpus) #get the X vector
```

With the vectors in hand, the next step involves converting them into both test and training data sets. We can then proceed to apply logistic regression for analysis.

```py
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)	#split into training and testing set 80/20 ratio

lgs = LogisticRegression()	#using logistic regression
lgs.fit(X_train, y_train)
print(lgs.score(X_test, y_test)) #pring the score. It comes out to be 98%
```

That concludes the process. As demonstrated, it's a straightforward yet highly effective approach. Achieving an accuracy of 98% is noteworthy, particularly in the realm of machine learning for malicious URL detection.

If you'd like to test some links to assess the model's prediction accuracy, we can certainly proceed with that. Let's go ahead and test some links.

```py
X_predict = ['wikipedia.com','google.com/search=gdsdomingues','twitter.com','www.radsport-voggel.de/wp-admin/includes/log.exe','ahrenhei.without-transfer.ru/nethost.exe','www.itidea.it/centroesteticosothys/img/_notes/gum.exe']
X_predict = vectorizer.transform(X_predict)
y_Predict = lgs.predict(X_predict)
print y_Predict #printing predicted values
```

## Propriedades no Notion

- **Tags** — ["Python tool"]

Área: [[Mapa - Segurança de IA e aprendizado de máquina]]. [Original no Notion](https://app.notion.com/p/1c3b843c69aa810b85d5c33aea03ddb7)
