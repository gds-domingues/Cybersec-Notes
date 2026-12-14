# Introdução ao If Statements

Multi-select: Condicionais

Usar "declarações if" permite que programas tomem decisões. Elas permitem que um programa escolha uma ação com base em uma condição. Abaixo está um exemplo de como uma declaração if pode ser usada para determinar qual seção de código (qual comando print) será executada.

```python
if age < 17:
    print('Você NÃO tem idade suficiente para dirigir')
else:
    print('Você tem idade suficiente para dirigir')
```

No exemplo, se você tiver menos de 17 anos, o programa exibirá o texto "Você NÃO tem idade suficiente para dirigir"; caso contrário, o programa exibirá "Você tem idade suficiente para dirigir". Dependendo de uma condição (neste exemplo, a variável `age`), o programa executará diferentes seções de código.

Alguns componentes importantes que podemos observar no exemplo acima:

- A palavra-chave `if` indica o início da declaração if, seguida por uma condição.
- A declaração if só será executada se a condição (ou conjunto de condições) for verdadeira. No exemplo, a condição é `age < 17`; se isso for verdadeiro (idade menor que 17), o código dentro da declaração if será executado.
- Conforme o exemplo, se a condição não for atendida, o programa pode executar o código da parte `else` da declaração if.
- Dois pontos `:` marcam o fim da declaração if.
- Observe a indentação. Tudo após os dois pontos e que estiver indentado é considerado parte da declaração if e será executado se a condição for verdadeira.

As declarações if são essenciais na programação e serão algo que você usará com frequência.

---

**Explicação Didática:**

1. **Estrutura Básica do If-Else:**
    - O `if` é seguido por uma condição. Se essa condição for verdadeira, o código indentado logo abaixo do `if` é executado.
    - O `else` representa o "caso contrário", ou seja, o código a ser executado quando a condição no `if` é falsa.
2. **Componentes Importantes:**
    - **Dois Pontos `:`** no final do `if` e `else` indicam o início de um bloco de código associado.
    - **Indentação**: Tudo que está indentado após `if` ou `else` faz parte daquele bloco específico e será executado se as condições forem atendidas.
3. **Exemplo Prático:**
    - O exemplo verifica a idade de uma pessoa e decide se ela pode ou não dirigir, de acordo com a condição `age < 17`.

Esses conceitos são essenciais para controlar o fluxo de um programa e permitir que ele tome decisões baseadas em condições específicas.

# Exercício

**Sistema de Classificação de Idade**

**Objetivo:** Crie um programa que classifique uma pessoa em diferentes categorias com base na idade. Este exercício reforça o uso de declarações `if`, `elif` e `else`, além da lógica condicional em Python.

### Instruções:

1. **Solicite a Idade do Usuário:** O programa deve começar pedindo ao usuário que insira sua idade. A idade deve ser armazenada em uma variável chamada `idade`.
2. **Classifique a Idade em Categorias:** Use uma estrutura `if`, `elif`, e `else` para determinar em qual categoria a pessoa se encaixa com base na idade fornecida. As categorias são as seguintes:
    - **Criança:** Idade entre 0 e 12 anos.
    - **Adolescente:** Idade entre 13 e 17 anos.
    - **Adulto:** Idade entre 18 e 64 anos.
    - **Idoso:** Idade de 65 anos ou mais.
    - **Erro:** Caso a idade seja menor que 0 ou um valor inválido.
3. **Exiba a Categoria:** Com base na idade inserida, o programa deve exibir uma mensagem indicando em qual categoria a pessoa se encontra.
4. **Exemplo de Saída:**
    
    ```
    Digite sua idade: 25
    Você é classificado como Adulto.
    ```
    
5. **Validação de Entrada:** Adicione uma verificação para garantir que o usuário insira um número inteiro positivo. Caso contrário, exiba uma mensagem de erro e encerre o programa. Você pode usar uma condição `if` para verificar se o valor de `idade` é negativo ou não numérico.
6. **Exemplo de Saída com Erro:**
    
    ```
    Digite sua idade: -5
    Idade inválida. Por favor, insira uma idade positiva.
    ```
    

### Dicas:

- Use o comando `input()` para capturar a idade do usuário.
- Converta a entrada para um número inteiro usando `int()` e trate erros de entrada, se necessário.
- Utilize `if`, `elif`, e `else` para classificar as diferentes faixas etárias.
- Experimente diferentes idades para testar todas as condições e verifique se o programa lida corretamente com entradas inválidas.

Esse exercício deverá reforçar a compreensão de estrutura condicional e permitir uma prática mais extensa, com um tempo estimado de 30 minutos para ser concluído.