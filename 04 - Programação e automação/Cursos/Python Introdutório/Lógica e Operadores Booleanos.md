---
tipo: curso
notion_id: 1c3b843c69aa8168b9adfea482565639
fonte_url: https://app.notion.com/p/1c3b843c69aa8168b9adfea482565639
titulo_original: Lógica e Operadores Booleanos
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
- 1c3b843c69aa81fa965ed8375c55a2d0
fontes_associadas:
- https://app.notion.com/p/1c3b843c69aa81fa965ed8375c55a2d0
caminhos_notion_associados:
- GDS Defence / Cursos / 30 Dias de CyberSec / Teoria e exercícios em Python
cursos_associados:
- 30 Dias de CyberSec
papel_estudo: aula
curso: Python Introdutório
modulo: Aulas e materiais
---
# Lógica e Operadores Booleanos

[[04 - Programação e automação/Cursos/Python Introdutório/00 - Curso - Python Introdutório#Aulas e materiais|Python Introdutório]]

Também em [[01 - Fundamentos de segurança/Cursos/30 Dias de CyberSec/00 - Curso - 30 Dias de CyberSec|30 Dias de CyberSec]]

Operadores lógicos permitem fazer atribuições e comparações, sendo utilizados em testes condicionais (como em declarações <code>if</code>).

<table>
<tr>
<td>
<b>Operação Lógica</b>
</td>
<td>
<b>Operador</b>
</td>
<td>
<b>Exemplo</b>
</td>
</tr>
<tr>
<td>
Equivalência
</td>
<td>
<code>==</code>
</td>
<td>
<code>if x == 5</code>
</td>
</tr>
<tr>
<td>
Menor que
</td>
<td>
<code><</code>
</td>
<td>
<code>if x < 5</code>
</td>
</tr>
<tr>
<td>
Menor ou igual a
</td>
<td>
<code><=</code>
</td>
<td>
<code>if x <= 5</code>
</td>
</tr>
<tr>
<td>
Maior que
</td>
<td>
<code>></code>
</td>
<td>
<code>if x > 5</code>
</td>
</tr>
<tr>
<td>
Maior ou igual a
</td>
<td>
<code>>=</code>
</td>
<td>
<code>if x >= 5</code>
</td>
</tr>
</table>

Operadores booleanos são usados para conectar e comparar relações entre afirmações. Assim como em uma declaração <code>if</code>, as condições podem ser verdadeiras ou falsas.

<table>
<tr>
<td>
<b>Operação Booleana</b>
</td>
<td>
<b>Operador</b>
</td>
<td>
<b>Exemplo</b>
</td>
</tr>
<tr>
<td>
Ambas as condições devem ser verdadeiras
</td>
<td>
<code>AND</code>
</td>
<td>
<code>if x >= 5 AND x <= 100</code>
</td>
</tr>
<tr>
<td>
Apenas uma condição precisa ser verdadeira
</td>
<td>
<code>OR</code>
</td>
<td>
<code>if x == 1 OR x == 10</code>
</td>
</tr>
<tr>
<td>
Se uma condição é o oposto de um argumento
</td>
<td>
<code>NOT</code>
</td>
<td>
<code>if NOT y</code>
</td>
</tr>
</table>

Vamos ver alguns exemplos de código Python:

```py
a = 1
if a == 1 or a > 10:
    print("a é 1 ou está acima de 10")

name = "bob"
hungry = True
if name == "bob" and hungry == True:
    print("bob está com fome")
elif name == "bob" and not hungry:
    print("bob não está com fome")
else: # Se todas as outras condições if não forem atendidas
    print("Não sei quem é ou se está com fome")
```

---

<b>Explicação Didática:</b>

1. <b>Operadores Lógicos:</b> São usados para comparar valores. Operadores como <code>==</code>, <code><</code>, <code><=</code>, <code>></code>, <code>>=</code> ajudam a verificar a relação entre variáveis e valores. Por exemplo, <code>if x == 5</code> verifica se <code>x</code> é igual a 5.
2. <b>Operadores Booleanos:</b> Permitem combinar condições:
   - <b>AND:</b> Ambas as condições devem ser verdadeiras para que a expressão seja <code>True</code>. Exemplo: <code>if x >= 5 and x <= 100</code> verifica se <code>x</code> está entre 5 e 100.
   - <b>OR:</b> Apenas uma condição precisa ser verdadeira para que a expressão seja <code>True</code>. Exemplo: <code>if x == 1 or x == 10</code> retorna <code>True</code> se <code>x</code> for 1 ou 10.
   - <b>NOT:</b> Inverte o valor lógico. Exemplo: <code>if not hungry</code> é verdadeiro quando <code>hungry</code> é <code>False</code>.
3. <b>Estrutura Condicional:</b> O código Python exemplifica o uso de operadores booleanos em uma estrutura <code>if-elif-else</code>, permitindo testar várias condições e definir diferentes resultados para cada caso.

Exercício

<b>Testando Operadores Lógicos e Booleanos</b>

<b>Objetivo:</b> Crie um programa que solicite ao usuário dois números e uma palavra, e então use operadores lógicos e booleanos para verificar condições e exibir mensagens.

1. Solicite ao usuário que insira um número e armazene-o na variável <code>x</code>.
2. Solicite ao usuário que insira outro número e armazene-o na variável <code>y</code>.
3. Solicite ao usuário que insira uma palavra e armazene-a na variável <code>palavra</code>.

Com esses dados, verifique as seguintes condições e exiba mensagens apropriadas:

- Se <code>x</code> for maior que 10 <b>e</b> <code>y</code> for menor que 20, exiba a mensagem: <code>"x é maior que 10 e y é menor que 20"</code>.
- Se <code>x</code> for igual a <code>y</code> <b>ou</b> <code>palavra</code> for igual a <code>"Python"</code>, exiba: <code>"x é igual a y ou a palavra é Python"</code>.
- Se <code>x</code> for diferente de <code>y</code>, <b>e</b> <code>palavra</code> <b>não</b> for igual a <code>"Python"</code>, exiba: <code>"x e y são diferentes, e a palavra não é Python"</code>.

<b>Exemplo de Saída Esperada:</b>

```txt
Digite um número para x: 15
Digite um número para y: 18
Digite uma palavra: código

x é maior que 10 e y é menor que 20
x e y são diferentes, e a palavra não é Python
```

Esse exercício permite que você pratique operadores lógicos e booleanos de forma rápida, aplicando o que foi aprendido para criar condições e exibir resultados específicos.

[Original no Notion](https://app.notion.com/p/1c3b843c69aa8168b9adfea482565639)
