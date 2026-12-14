---
tipo: curso
notion_id: 1c3b843c69aa81adaee4edd9eec2d63b
fonte_url: https://app.notion.com/p/1c3b843c69aa81adaee4edd9eec2d63b
titulo_original: Loops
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
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Python Introdutório/Teoria e exercícios em Python/Loops 1c3b843c69aa81adaee4edd9eec2d63b.md
cobertura_conteudo: completa
responsavel: gds_area_04
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
notion_ids_associados:
- 1c3b843c69aa8183ad1aeeb9b8e49624
fontes_associadas:
- https://app.notion.com/p/1c3b843c69aa8183ad1aeeb9b8e49624
caminhos_notion_associados:
- GDS Defence / Cursos / 30 Dias de CyberSec / Teoria e exercícios em Python
cursos_associados:
- 30 Dias de CyberSec
papel_estudo: aula
curso: Python Introdutório
modulo: Aulas e materiais
---
# Loops

[[04 - Programação e automação/Cursos/Python Introdutório/00 - Curso - Python Introdutório#Aulas e materiais|Python Introdutório]]

Também em [[01 - Fundamentos de segurança/Cursos/30 Dias de CyberSec/00 - Curso - 30 Dias de CyberSec|30 Dias de CyberSec]]

Em programação, loops permitem que programas repitam ações várias vezes. Existem dois tipos de loops: `for` e `while`.

### Loops While

Vamos começar vendo como estruturamos um loop `while`. Podemos fazer com que o loop execute indefinidamente ou (similar a uma declaração `if`) definir quantas vezes o loop deve executar com base em uma condição.

```python
i = 1
while i <= 10:
    print(i)
    i = i + 1
```

Este loop `while` irá executar 10 vezes, exibindo o valor da variável `i` a cada vez que itera (repete). Vamos detalhar o funcionamento:

- A variável `i` é definida como 1.
- A declaração `while` especifica onde o início do loop deve ocorrer.
- A cada vez que o loop é executado, ele começa no topo (exibindo o valor de `i`).
- Em seguida, ele vai para a próxima linha dentro do loop, que aumenta o valor de `i` em 1.
- Então (como não há mais código para o programa executar), ele volta ao início do loop, reiniciando o processo.
- O programa continuará a executar o loop até que o valor da variável `i` seja maior que 10.

### Loops For

Um loop `for` é usado para iterar sobre uma sequência, como uma lista. Listas são usadas para armazenar vários itens em uma única variável e são criadas usando colchetes (veja abaixo). Vamos aprender com o exemplo a seguir:

```python
websites = ["facebook.com", "google.com", "amazon.com"]
for site in websites:
    print(site)
```

Este loop `for` no bloco de código acima será executado 3 vezes, exibindo cada site da lista. Vamos detalhar:

- A variável de lista chamada `websites` armazena 3 elementos.
- O loop itera por cada elemento, exibindo o elemento.
- O programa para de executar o loop quando ele passa por todos os elementos da lista.

Para um cenário do mundo real, você poderia criar um programa que verifica se um site está online ou se um item está em estoque. Você passaria pela lista de sites, adicionaria funcionalidades dentro do loop para verificar o site e exibir os resultados. A sala "Python para Pentesters" mostra como usar Python para enumerar um alvo, criar um keylogger, escanear uma rede e muito mais.

Em Python, também podemos iterar por um intervalo de números usando a função `range`. Abaixo está um exemplo de código Python que imprimirá os números de 0 a 4. Em programação, 0 é frequentemente o número inicial, então contar até 5 é de 0 a 4 (mas contém 5 números: 0, 1, 2, 3 e 4).

```python
for i in range(5):
    print(i)
```

---

**Explicação Didática:**

1. **Loop While:** Um loop `while` executa enquanto a condição especificada é verdadeira. É ideal para quando não sabemos o número exato de repetições, mas temos uma condição de parada. Exemplo: `while i <= 10` executa até que `i` seja maior que 10.
2. **Loop For com Listas:** Um loop `for` é ideal para iterar sobre coleções, como listas. Ele percorre cada elemento da lista, permitindo que você acesse e manipule cada item individualmente.
3. **Função Range com For:** A função `range` permite criar uma sequência de números, útil para contar. `range(5)` gera os números de 0 a 4, permitindo que o loop `for` itere exatamente cinco vezes.

Com esses conceitos, você pode criar loops flexíveis e poderosos para automatizar tarefas repetitivas.

# Exercício

**Analisador de Notas dos Alunos**

**Objetivo:** Crie um programa que permita ao usuário inserir notas de alunos e, em seguida, use loops `while` e `for` para analisar essas notas. Este exercício reforça o uso de loops e estruturas condicionais em Python.

### Instruções:

1. **Solicite as Notas dos Alunos:**
    - Use um loop `while` para pedir ao usuário que insira notas de alunos (entre 0 e 10).
    - Armazene cada nota em uma lista chamada `notas`.
    - O loop deve parar quando o usuário digitar `1`.
    - Verifique se a nota está no intervalo válido (0 a 10) antes de adicioná-la à lista. Se não estiver, exiba uma mensagem de erro e peça outra entrada.
2. **Calcule e Exiba Resultados:**
    - Após o usuário inserir todas as notas, use um loop `for` para calcular a média das notas.
    - Exiba a média das notas.
    - Usando outro loop `for`, conte quantas notas estão acima da média e quantas estão abaixo.
3. **Exemplo de Saída Esperada:**
    
    ```
    plaintext
    Copy code
    Digite uma nota (ou -1 para sair): 8
    Digite uma nota (ou -1 para sair): 6
    Digite uma nota (ou -1 para sair): 9
    Digite uma nota (ou -1 para sair): 7
    Digite uma nota (ou -1 para sair): -1
    
    Média das notas: 7.5
    Notas acima da média: 2
    Notas abaixo da média: 2
    
    ```
    

### Dicas:

- Utilize a função `input()` para coletar as notas do usuário.
- Use `while` para continuar pedindo notas até que `1` seja digitado.
- Valide as notas com uma condição `if` para garantir que estejam entre 0 e 10 antes de adicioná-las à lista `notas`.
- Use `for` e `sum()` para calcular a média das notas.
- Crie variáveis para contar notas acima e abaixo da média e incremente-as dentro de um loop `for`.

Esse exercício permite a prática de `while` e `for` com validações, listas e cálculos, consolidando o uso de loops e condições em um tempo estimado de 30 minutos.
