---
tipo: curso
notion_id: 1c3b843c69aa81a7bb46c2f514cdb502
fonte_url: https://app.notion.com/p/1c3b843c69aa81a7bb46c2f514cdb502
titulo_original: Tipos de Dados e Variáveis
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
- 1c3b843c69aa81548b7cf4f50d870b4a
fontes_associadas:
- https://app.notion.com/p/1c3b843c69aa81548b7cf4f50d870b4a
caminhos_notion_associados:
- GDS Defence / Cursos / 30 Dias de CyberSec / Teoria e exercícios em Python
cursos_associados:
- 30 Dias de CyberSec
papel_estudo: aula
curso: Python Introdutório
modulo: Aulas e materiais
---
# Tipos de Dados e Variáveis

[[04 - Programação e automação/Cursos/Python Introdutório/00 - Curso - Python Introdutório#Aulas e materiais|Python Introdutório]]

Também em [[01 - Fundamentos de segurança/Cursos/30 Dias de CyberSec/00 - Curso - 30 Dias de CyberSec|30 Dias de CyberSec]]

Variáveis permitem que você armazene e atualize dados em um programa de computador. Você tem um nome de variável e armazena dados nesse nome.

```py
food = "ice cream"
money = 2000
```

No exemplo acima, temos 2 variáveis. A variável chamada <code>food</code> armazena a string (palavras) "ice cream", enquanto outra variável chamada <code>money</code> armazena um número (2000).

Variáveis são poderosas, pois você pode alterá-las ao longo do seu programa. No exemplo a seguir, a variável <code>age</code> é definida inicialmente como 30, e então aumentamos o valor dela em 1, fazendo com que o valor final de <code>age</code> seja 31. Sinta-se à vontade para copiar e colar o código no editor, executar e ver o resultado.

```py
age = 30
age = age + 1
print(age)
```

Observe que, na linha 2, temos uma forma de atualizar uma variável. À esquerda, temos o nome da variável já criada, <code>age</code>, seguido pelo operador <code>=</code>. À direita, temos o valor para o qual estamos definindo a variável; no nosso caso, a variável <code>age</code> (que está atualmente definida como 30) está sendo aumentada em 1.

Vamos falar sobre Tipos de Dados, que se refere ao tipo de dado que está sendo armazenado em uma variável. Você pode armazenar texto, números e outros tipos. Os tipos de dados mais comuns são:

- <b>String</b> - Usado para combinações de caracteres, como letras ou símbolos.
- <b>Integer</b> - Números inteiros.
- <b>Float</b> - Números que contêm pontos decimais ou para representar frações.
- <b>Boolean</b> - Usado para dados restritos às opções <code>True</code> ou <code>False</code>.
- <b>List</b> - Série de diferentes tipos de dados armazenados em uma coleção.

---

<b>Explicação Didática:</b>

1. <b>Definindo Variáveis:</b> Em Python, você pode dar um nome a um pedaço de dado com o qual quer trabalhar, como <code>food</code> ou <code>money</code>. Esse nome permite acessar e modificar o dado ao longo do programa.
2. <b>Atualizando Variáveis:</b> O exemplo <code>age = age + 1</code> mostra como atualizar o valor de uma variável com base em seu valor anterior. Esse tipo de operação é útil para manter contagens, atualizar valores automaticamente e gerenciar dados.
3. <b>Tipos de Dados Importantes:</b>
   - <b>String</b>: Texto, como nomes ou qualquer sequência de caracteres.
   - <b>Integer</b>: Números inteiros, úteis para contagens e cálculos inteiros.
   - <b>Float</b>: Números com decimais, para valores fracionários ou medidas mais precisas.
   - <b>Boolean</b>: Valores <code>True</code> ou <code>False</code>, usados para decisões e condições no programa.
   - <b>List</b>: Uma coleção que pode armazenar múltiplos valores, permitindo que você agrupe dados relacionados em um só lugar.

Compreender variáveis e tipos de dados é essencial para manipular e estruturar informações em qualquer programa Python.

### Tipos de Dados

- <b>String</b>: Representa o texto (como "Title" e "Seen By").
- <b>Float</b>: Números decimais, utilizados em "Rating".
- <b>Integer</b>: Números inteiros, utilizados em "Times Viewed".
- <b>Boolean</b>: Valores True ou False, em "Favorite".
- <b>List</b>: Conjunto de valores separados por vírgula, em "Seen By".

<table>
<tr>
<td>
<b>Title</b>
</td>
<td>
<b>Rating</b>
</td>
<td>
<b>Times Viewed</b>
</td>
<td>
<b>Favorite</b>
</td>
<td>
<b>Seen By</b>
</td>
</tr>
<tr>
<td>
Star Wars
</td>
<td>
9.8
</td>
<td>
13
</td>
<td>
True
</td>
<td>
Alice, Bob
</td>
</tr>
<tr>
<td>
Matrix
</td>
<td>
8.5
</td>
<td>
23
</td>
<td>
False
</td>
<td>
Charlie
</td>
</tr>
<tr>
<td>
Indiana Jones
</td>
<td>
6.1
</td>
<td>
3
</td>
<td>
False
</td>
<td>
Daniel, Evie
</td>
</tr>
</table>

Exercício

<b>Trabalhando com Variáveis e Tipos de Dados</b>

<b>Objetivo:</b> Pratique a criação, atualização e exibição de variáveis em Python.

1. Crie três variáveis com os seguintes dados:
   - Uma variável <code>nome</code> para armazenar o nome de uma pessoa (como uma string).
   - Uma variável <code>idade</code> para armazenar a idade da pessoa (como um número inteiro).
   - Uma variável <code>altura</code> para armazenar a altura da pessoa em metros (como um número decimal ou float).
2. Aumente a idade da pessoa em 1 ano e atualize a variável <code>idade</code>.
3. Crie uma variável <code>is_adult</code> que armazena um valor booleano (<code>True</code> ou <code>False</code>) dependendo se a pessoa tem 18 anos ou mais.
4. Exiba todas as variáveis com a função <code>print()</code>, mostrando uma mensagem clara para cada dado, como no exemplo:
   ```txt
   Nome: Maria
   Idade: 21
   Altura: 1.68
   É adulto: True
   ```

<b>Dicas:</b>

- Use o operador <code>+</code> para atualizar a variável <code>idade</code>.
- Para definir <code>is_adult</code>, utilize uma expressão condicional para verificar se a idade é maior ou igual a 18.

Esse exercício revisa a criação de variáveis, operações com tipos de dados e condicionais para tipos booleanos, consolidando o aprendizado em 10 minutos ou menos.

[Original no Notion](https://app.notion.com/p/1c3b843c69aa81a7bb46c2f514cdb502)
