---
tipo: curso
notion_id: 1c3b843c69aa814dba7fd0c8dcfce02d
fonte_url: https://app.notion.com/p/1c3b843c69aa814dba7fd0c8dcfce02d
titulo_original: Funções
caminho_original:
- GDS Defence
- Cursos
- Python Introdutório
- Teoria e exercícios em Python
tags_originais: []
ultima_edicao_origem: '2025-03-27T17:45:32.033Z'
tags:
- area/programacao-e-automacao
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/linguagens-e-algoritmos
- tecnologia/python
estado_importacao: integral
cobertura_conteudo: completa
responsavel: gds_area_04
estado_pendencia: sem_pendencias_identificadas
pendencias: []
notion_ids_associados:
- 1c3b843c69aa81c0861cf5e72625ec01
fontes_associadas:
- https://app.notion.com/p/1c3b843c69aa81c0861cf5e72625ec01
caminhos_notion_associados:
- GDS Defence / Cursos / 30 Dias de CyberSec / Teoria e exercícios em Python
cursos_associados:
- 30 Dias de CyberSec
papel_estudo: aula
curso: Python Introdutório
modulo: Aulas e materiais
---
# Funções

[[04 - Programação e automação/Cursos/Python Introdutório/00 - Curso - Python Introdutório#Aulas e materiais|Python Introdutório]]

Também em [[01 - Fundamentos de segurança/Cursos/30 Dias de CyberSec/00 - Curso - 30 Dias de CyberSec|30 Dias de CyberSec]]

À medida que os programas começam a ficar maiores e mais complexos, parte do seu código pode se tornar repetitivo, com a necessidade de escrever o mesmo código para fazer os mesmos cálculos. É aqui que entram as funções. Uma função é um bloco de código que pode ser chamado em diferentes partes do seu programa.

Você pode ter uma função para calcular a distância entre dois pontos em um mapa ou para exibir texto formatado com base em certas condições. Usar funções elimina o código repetitivo, pois a função pode ser usada várias vezes ao longo de um programa.

```py
def sayHello(name):
    print("Olá " + name + "! Prazer em conhecê-lo.")

sayHello("ben") # A saída é: Olá Ben! Prazer em conhecê-lo.
```

Há alguns componentes importantes que podemos observar nesta função:

- A palavra-chave <code>def</code> indica o início de uma função.
- A função é seguida por um nome que o programador define (e é um parâmetro da função). No nosso exemplo, é <code>sayHello</code>.
- Após o nome da função, há um par de parênteses <code>()</code> que contém valores de entrada, dados que podemos passar para a função. No exemplo, é <code>name</code>.
- Dois pontos <code>:</code> marcam o final do cabeçalho da função.
- Na função, observe a indentação. Semelhante às instruções <code>if</code>, qualquer coisa após os dois pontos e que esteja indentada é considerada parte da função.

Uma função também pode retornar um resultado, veja o bloco de código abaixo:

```py
def calcCost(item):
    if item == "sweets":
        return 3.99
    elif item == "oranges":
        return 1.99
    else:
        return 0.99

spent = 10
spent = spent + calcCost("sweets")
print("Você gastou: " + str(spent))
```

Se chamarmos a função <code>calcCost</code> e passarmos "sweets" como o parâmetro <code>item</code>, a função retornará um número decimal (float). No código acima, usamos uma variável chamada <code>spent</code> e somamos o custo de "sweets" por meio da função <code>calcCost</code>; ao chamar <code>calcCost</code>, ela retornará o número <code>3.99</code>.

---

<b>Explicação Didática:</b>

1. <b>Definindo Funções:</b> A palavra-chave <code>def</code> inicia uma função, seguida pelo nome da função e parênteses que contêm parâmetros (se houver). Os dois pontos <code>:</code> indicam o início do bloco de código da função.
2. <b>Parâmetros e Argumentos:</b> Parâmetros são variáveis na definição da função que aceitam valores de entrada. No exemplo <code>sayHello(name)</code>, <code>name</code> é o parâmetro.
3. <b>Retorno de Valores:</b> Funções podem retornar valores usando a palavra-chave <code>return</code>. Isso permite que a função envie um resultado para o ponto onde foi chamada, como no exemplo <code>calcCost</code>, que retorna um custo com base no item.
4. <b>Utilidade das Funções:</b> Elas ajudam a organizar o código, reduzir repetição e aumentar a reutilização, permitindo que um mesmo bloco de código seja chamado diversas vezes com diferentes valores de entrada.

Exercício

Crie um programa que:

1. Defina uma função chamada <code>calcularDesconto(preco, desconto)</code> que receba dois parâmetros: <code>preco</code> e <code>desconto</code> (percentual). A função deve calcular e retornar o preço final após aplicar o desconto.
2. Defina uma função chamada <code>exibirMensagem(nome, valor)</code> que receba dois parâmetros: <code>nome</code> e <code>valor</code>. A função deve exibir uma mensagem personalizada, como <code>"Olá, [nome]! O valor final após o desconto é: R$ [valor]"</code>.
3. No código principal:
   - Solicite ao usuário o preço original de um produto.
   - Solicite o percentual de desconto a ser aplicado.
   - Use <code>calcularDesconto</code> para calcular o preço final.
   - Use <code>exibirMensagem</code> para mostrar uma mensagem ao usuário com o nome e o valor final.

<b>Exemplo de Saída Esperada:</b>

```txt
Digite o seu nome: Maria
Digite o preço do produto: 100
Digite o percentual de desconto: 20
Olá, Maria! O valor final após o desconto é: R$ 80.0
```

Esse exercício permitirá que você pratique a criação de funções com parâmetros e retorno de valores, bem como a exibição de mensagens personalizadas.

[Original no Notion](https://app.notion.com/p/1c3b843c69aa814dba7fd0c8dcfce02d)
