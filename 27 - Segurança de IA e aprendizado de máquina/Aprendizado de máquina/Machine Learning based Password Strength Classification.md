---
tipo: projeto
notion_id: 1c3b843c69aa8123bf1ac7975b3c81a1
fonte_url: https://app.notion.com/p/1c3b843c69aa8123bf1ac7975b3c81a1
titulo_original: Machine Learning based Password Strength Classification
caminho_original:
- GDS Defence
- Conteúdo
- Projetos
- Projetos
tags_originais:
- Python tool
ultima_edicao_origem: '2025-03-27T17:38:26.282Z'
tags:
- area/seguranca-de-ia-e-aprendizado-de-maquina
- tipo/projeto
- github/revisado
- github/codigo
- origem/github
- github/repositorio
- tema/autenticacao
- github/em-colecao
- origem/gds-defence
- tema/aprendizado-de-maquina
- tecnologia/python
estado_importacao: integral
cobertura_conteudo: completa
responsavel: gds_area_27
estado_pendencia: sem_pendencias_identificadas
pendencias: []
github_id: '750869033'
github_repositorio: Password-Strength
github_conta: gds-domingues
github_url: https://github.com/gds-domingues/Password-Strength
github_fork: false
github_visibilidade: publico
github_branch: main
github_commit: b9d69327ac5c8cbc27ade0f930cd45d239d716c6
github_data_commit: '2024-02-01'
github_consulta: '2026-12-13'
github_licenca: MIT
github_linguagem: Python
github_vinculo: codigo_equivalente
github_tema: Aprendizado de máquina
github_recuperado: false
github_colecoes:
- Cybersec-Tools
- Cybersec-Notes
aliases:
- Password-Strength
codigo_github_projeto: Password-Strength
codigo_github_arquivos:
- password-strenght.py
codigo_github_estado: existente
codigo_github_revisao: b9d69327ac5c8cbc27ade0f930cd45d239d716c6
codigo_github_data: '2026-12-13'
github_codigo: existente
github_verificado_em: '2026-12-13'
github_associacao_revisada: true
---
# Machine Learning based Password Strength Classification

<!-- github-gds -->
## Projeto no GitHub

O projeto estuda a classificação de força de senhas por aprendizado de máquina. A raiz identifica um conjunto de dados e uma implementação Python. A classificação é uma estimativa dependente dos dados de treinamento.

[gds-domingues/Password-Strength](https://github.com/gds-domingues/Password-Strength) · [Documentação da revisão](https://github.com/gds-domingues/Password-Strength/blob/b9d69327ac5c8cbc27ade0f930cd45d239d716c6/README.md) · [Revisão b9d69327](https://github.com/gds-domingues/Password-Strength/commit/b9d69327ac5c8cbc27ade0f930cd45d239d716c6)

Ramo **main** · Commit de **01/02/2024** · Linguagem principal **Python** · Licença **MIT**.

**Revisão da associação em 13/12/2026** · O primeiro bloco já contém as mesmas linhas de implementação. Apenas a ordem das seis importações, comentários e formatação diferem. A cópia local foi mantida. [[90 - Manutenção/Sincronização GitHub e Obsidian|Ver critérios da comparação]].

Também aparece em [[00 - Início e mapas/Projetos/Ferramentas de Cibersegurança|Cybersec-Tools]] em `Password-Strength` e [[00 - Início e mapas/Projetos/Notas da Faculdade de Segurança da Informação|Cybersec-Notes]] em `Projetos/Password-Strength`. A comparação entre coleções considera os identificadores dos arquivos de código na data da consulta.

### Prática sugerida

Use somente categorias fictícias e discuta quando um rótulo do modelo poderia induzir uma decisão inadequada sobre uma conta.

**Entrega** · Uma ficha de limites do modelo com origem dos rótulos, custo de um erro e encaminhamento para revisão.

### Conexões para estudar

- **Leitura** · [[14 - Red Team e avaliação de segurança/Livros/Hacking for Dummies/07 - Senhas|Senhas]]
- **Complemento** · [[27 - Segurança de IA e aprendizado de máquina/Cursos/Inteligência Artificial para Cibersegurança/Problemas Comuns ao Aplicar IA em Cibersegurança|Problemas Comuns ao Aplicar IA em Cibersegurança]]
- **Projetos relacionados** · [[04 - Programação e automação/Python/Python Password Generator|Password_Generator]] · [[27 - Segurança de IA e aprendizado de máquina/Aprendizado de máquina/Machine Learning to detect Malicious URLs|ML-URL]]

[[00 - Início e mapas/Projetos|Índice de projetos]] · [[00 - Início e mapas/Projetos do GitHub.base|Base do GitHub]] · [[27 - Segurança de IA e aprendizado de máquina/Mapa - Segurança de IA e aprendizado de máquina|Mapa da área]] · [[27 - Segurança de IA e aprendizado de máquina/Aprendizado de máquina/Mapa mental - Aprendizado de máquina|Mapa da pasta]]
<!-- fim-github-gds -->

<!-- gds-git:fontes -->
## Código do GitHub

### password-strenght.py

[`password-strenght.py`](https://github.com/gds-domingues/Password-Strength/blob/b9d69327ac5c8cbc27ade0f930cd45d239d716c6/password-strenght.py) · `6c477b5e1f1e`

[[#^gh-1b257d3ade846a|Ver o bloco já presente nesta nota]]
<!-- fim-gds-git:fontes -->


This code is an example of a simple password strength classifier using the TF-IDF (Term Frequency-Inverse Document Frequency) vectorizer and logistic regression. It reads a file containing passwords and their corresponding labels, processes the data, and trains a logistic regression classifier to predict the strength of passwords.

```py
# Gabriel Domingues Silva
# gabriel.domingues.silva@usp.br
# github.com/gds-domingues

# Import Libraries
import numpy as np
import random
from sklearn.feature_extraction.text import TfidfVectorizer
import pandas as pd
from sklearn.cross_validation import train_test_split
from sklearn.linear_model import LogisticRegression

# Custom Tokenizer Function
def getTokens(inputString):
    # Tokenizes a string into individual characters
    tokens = []
    for i in inputString:
        tokens.append(i)
    return tokens

# File Path and Data Reading
filepath = 'file_path' # Replace with actual file path
data = pd.read_csv(filepath, ',', error_bad_lines=False)

# Convert Data to NumPy Array and Shuffle
data = pd.DataFrame(data)
passwords = np.array(data)
random.shuffle(passwords) # Shuffling randomly for robustness

# Extract Labels and Passwords
y = [d[1] for d in passwords] # Labels
allpasswords = [d[0] for d in passwords] # Actual passwords

# Vectorize Passwords using TF-IDF
vectorizer = TfidfVectorizer(tokenizer=getTokens) # Vectorizing
X = vectorizer.fit_transform(allpasswords)

# Split Data into Training and Testing Sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.20, random_state=42)

# Initialize and Train Logistic Regression Classifier
lgs = LogisticRegression(penalty='l2', multi_class='ovr') # Our logistic regression classifier
lgs.fit(X_train, y_train) # Training

# Evaluate Classifier on Test Data
print(lgs.score(X_test, y_test)) # Testing

# More Testing: Make Predictions on Example Passwords
X_predict = ['gdsdomingues','159357Asd%@','@ardnErtsx2g4','twitteristoxic','gggggggggg','pudim','heuheuheuheuheuheuhe','bolinha','mynameisgabriel','gabriel','123456','abc123']
X_predict = vectorizer.transform(X_predict)
y_Predict = lgs.predict(X_predict)
print(y_Predict)
```

^gh-1b257d3ade846a

Here's a breakdown of the code:

1. Data Collection Explanation:

The passwords utilized in our analysis were sourced from the 000webhost leak, publicly available on the internet. To assess the strength of these passwords, we employed a tool called PARS developed by Georgia Tech University. PARS integrates various commercial password meters. In the data collection process, I provided PARS with all the passwords, and in return, it generated new files for each commercial password strength meter. These files included the passwords along with an additional column indicating their strength based on the respective commercial password strength meters. Essentially, this approach allowed us to categorize passwords into different strength levels using established commercial criteria.

1. <b>Import Libraries:</b>
   - <b><code>numpy</code></b>: Numerical operations in Python.
   - <b><code>random</code></b>: Random number generation.
   - <b><code>TfidfVectorizer</code></b>: Used for vectorizing passwords using TF-IDF.
   - <b><code>pandas</code></b>: Data manipulation library.
   - <b><code>train_test_split</code></b>: Splitting data into training and testing sets.
   - <b><code>LogisticRegression</code></b>: Logistic regression classifier from scikit-learn.
2. <b>Custom Tokenizer Function:</b>

I'll leverage Tf-idf scores, but rather than considering the entire password as a unit, I'll treat each individual character as a distinct token. Additional metrics that I haven't incorporated could include factors such as password length, the frequency of special characters, the usage of digits, and similar attributes. Below is the custom tokenizer employed for this purpose.

```py
def getTokens(inputString):
    tokens = []
    for i in inputString:
        tokens.append(i)
    return tokens
```

A custom tokenizer function that tokenizes a string into individual characters.

1. <b>Read Data:</b>
   ```py
   filepath = 'file_path'
   data = pd.read_csv(filepath, ',', error_bad_lines=False)
   ```

   

   Reads a CSV file containing passwords and labels. The passwords are expected to be in one column and the labels in another.
   

2. <b>Shuffle Data:</b>
   ```py
   passwords = np.array(data)
   random.shuffle(passwords)
   ```

   

   Converts the data to a NumPy array and shuffles it randomly for robustness.
   

3. <b>Prepare Data for Training:</b>
   ```py
   y = [d[1] for d in passwords]
   allpasswords = [d[0] for d in passwords]
   ```

   

   Separates labels (<b><code>y</code></b>) and passwords (<b><code>allpasswords</code></b>) from the shuffled data.
   

4. <b>Vectorize Passwords:</b>
   ```py
   vectorizer = TfidfVectorizer(tokenizer=getTokens)
   X = vectorizer.fit_transform(allpasswords)
   ```

   

   That concludes the process. To establish our machine learning-based password strength checker, we simply need to implement our machine learning algorithm. Let's proceed. I opted for logistic regression with multi-class classification to ensure swift algorithm execution.
   

   

   Uses TF-IDF vectorization to convert passwords into numerical vectors.
   

5. <b>Split Data into Training and Testing Sets:</b>
   ```py
   X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.20, random_state=42)
   ```

   

   Splits the data into training and testing sets.
   

6. <b>Initialize and Train Logistic Regression Classifier:</b>
   ```py
   lgs = LogisticRegression(penalty='l2', multi_class='ovr')
   lgs.fit(X_train, y_train)
   ```

   

   Initializes a logistic regression classifier and trains it on the training data.
   

   

   The achieved accuracy stands at 81%, a commendable result, especially considering the relatively modest amount of data used. This implies that 80% of the time, our algorithm categorizes passwords in alignment with the consensus of three prominent commercial password classifiers. Let's examine how this algorithm categorizes our passwords.
   

7. <b>Evaluate Classifier on Test Data:</b>
   ```py
   print(lgs.score(X_test, y_test))
   ```

   

   Prints the accuracy of the logistic regression classifier on the test set.
   

8. <b>Make Predictions:</b>

```py
X_predict = ['gdsdomingues', '159357Asd@', '@ardnErtsx2g4', ...]
X_predict = vectorizer.transform(X_predict)
y_Predict = lgs.predict(X_predict)
print(y_Predict)
```

Makes predictions on a set of example passwords and prints the predicted labels.

Several key points are worth highlighting. The algorithm acquired its knowledge from existing algorithms, but I enhanced its robustness by amalgamating the outcomes of multiple algorithms. It doesn't merely mimic a rule-based algorithm; rather, it replicates a combination of various password strength checking algorithms observed in practical use. It's important to note that this project was undertaken during my leisure time and is not an exhaustive endeavor. It represents an idea that I wanted to bring to fruition to observe the outcomes and share them with others. I firmly believe that there's potential for further expansion, leading to a more meaningful and comprehensive strength checker or classifier.

## Propriedades no Notion

- **Tags** — ["Python tool"]

Área: [[Mapa - Segurança de IA e aprendizado de máquina]]. [Original no Notion](https://app.notion.com/p/1c3b843c69aa8123bf1ac7975b3c81a1)
