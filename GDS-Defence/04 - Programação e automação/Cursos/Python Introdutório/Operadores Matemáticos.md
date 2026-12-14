---
tipo: curso
notion_id: 1c3b843c69aa81f28896e0aa595d58a5
fonte_url: https://app.notion.com/p/1c3b843c69aa81f28896e0aa595d58a5
titulo_original: Operadores Matemáticos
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
- 1c3b843c69aa81d9acc0d845fb148136
fontes_associadas:
- https://app.notion.com/p/1c3b843c69aa81d9acc0d845fb148136
caminhos_notion_associados:
- GDS Defence / Cursos / 30 Dias de CyberSec / Teoria e exercícios em Python
cursos_associados:
- 30 Dias de CyberSec
papel_estudo: aula
curso: Python Introdutório
modulo: Aulas e materiais
---
# Operadores Matemáticos

[[04 - Programação e automação/Cursos/Python Introdutório/00 - Curso - Python Introdutório#Aulas e materiais|Python Introdutório]]

Também em [[01 - Fundamentos de segurança/Cursos/30 Dias de CyberSec/00 - Curso - 30 Dias de CyberSec|30 Dias de CyberSec]]

Agora, vamos abordar os operadores matemáticos e como eles podem ser aplicados em Python. Assim como uma calculadora, temos operações como adição, subtração, multiplicação e divisão; com Python, podemos programar nossa própria calculadora. Afinal, programar é apenas escrever regras para o computador seguir, dado certos dados de entrada e condições. A tabela abaixo mostra as diferentes operações.

<table>
<tr>
<td>
Operador
</td>
<td>
Símbolo
</td>
<td>
Exemplo
</td>
</tr>
<tr>
<td>
Adição
</td>
<td>
+
</td>
<td>
1 + 1 = 2
</td>
</tr>
<tr>
<td>
Subtração
</td>
<td>
-
</td>
<td>
5 - 1 = 4
</td>
</tr>
<tr>
<td>
Multiplicação
</td>
<td>
\*
</td>
<td>
10 \* 10 = 100
</td>
</tr>
<tr>
<td>
Divisão
</td>
<td>
/
</td>
<td>
10 / 2 = 5
</td>
</tr>
<tr>
<td>
Módulo
</td>
<td>
%
</td>
<td>
10 % 2 = 0
</td>
</tr>
<tr>
<td>
Exponenciação
</td>
<td>
\*\*
</td>
<td>
5 \*\* 2 = 25 (5²)
</td>
</tr>
</table>

Agora que conhecemos os operadores matemáticos básicos, vamos passar para os operadores de comparação; eles têm um papel importante em Python e serão ainda mais explorados quando abordarmos loops e instruções condicionais (if). Esses operadores são usados para avaliar uma condição específica do programa em um determinado estado.

<table>
<tr>
<td>
Operador
</td>
<td>
Símbolo
</td>
</tr>
<tr>
<td>
Maior que
</td>
<td>
>
</td>
</tr>
<tr>
<td>
Menor que
</td>
<td>
\<
</td>
</tr>
<tr>
<td>
Igual a
</td>
<td>
==
</td>
</tr>
<tr>
<td>
Diferente de
</td>
<td>
!=
</td>
</tr>
<tr>
<td>
Maior ou igual a
</td>
<td>
>=
</td>
</tr>
<tr>
<td>
Menor ou igual a
</td>
<td>
\<=
</td>
</tr>
</table>

---

<b>Explicação Didática:</b>

1. <b>Operadores Matemáticos em Python:</b> Esses operadores funcionam como em uma calculadora, mas em vez de clicar em botões, você escreve o código que executa a operação.
   - <b>Exemplo de uso</b>: <code>3 + 2</code> para somar, <code>4 * 5</code> para multiplicar, etc.
   - <b>Operador de módulo (%)</b>: Usado para encontrar o resto da divisão. Por exemplo, <code>10 % 3</code> resulta em <code>1</code>, pois 10 dividido por 3 tem um resto de 1.
2. <b>Operadores de Comparação:</b> Estes são usados para comparar valores, resultando em um valor booleano (<code>True</code> ou <code>False</code>), fundamental para tomadas de decisão e fluxos de controle.
   - <b>Exemplo de uso</b>: <code>5 > 3</code> resulta em <code>True</code>, indicando que 5 é maior que 3.
   - Operadores como <code>==</code> e <code>!=</code> são especialmente úteis em verificações de igualdade e desigualdade.

Esses conceitos são fundamentais e formarão a base para expressões condicionais e estruturas de repetição em Python, permitindo que você crie scripts que se adaptem a diferentes cenários.

Exercício

<b>Comparação e Operações Matemáticas</b>

<b>Objetivo:</b> Escreva um programa que solicite ao usuário três números e realize as seguintes operações e verificações:

1. Calcule a média dos três números e exiba o resultado.
2. Verifique se a média é maior que o primeiro número inserido e exiba uma mensagem indicando se é "maior" ou "menor".
3. Verifique se a média é um número par ou ímpar, usando o operador de módulo (<code>%</code>), e exiba o resultado.

<b>Exemplo de Saída Esperada:</b>

```txt
Digite o primeiro número: 10
Digite o segundo número: 15
Digite o terceiro número: 20

Média dos três números: 15.0
A média é maior que o primeiro número.
A média é um número ímpar.
```

---

<b>Dicas para Resolver o Exercício:</b>

1. Use o operador <code>+</code> para somar os números e <code>/</code> para calcular a média.
2. Use o operador <code>></code> para comparar a média com o primeiro número.
3. Use o operador <code>%</code> para verificar se a média é par (<code>média % 2 == 0</code>) ou ímpar (<code>média % 2 != 0</code>).

[Original no Notion](https://app.notion.com/p/1c3b843c69aa81f28896e0aa595d58a5)
