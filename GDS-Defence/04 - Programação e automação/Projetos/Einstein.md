---
tipo: projeto
notion_id: 1c3b843c69aa81bbb369e23ef3d04583
fonte_url: https://app.notion.com/p/1c3b843c69aa81bbb369e23ef3d04583
titulo_original: Einstein
caminho_original:
- GDS Defence
- Conteúdo
- Projetos
- Projetos
- Exercises Harvard CS50P
- Exercises Harvard CS50P
tags_originais:
- basics
ultima_edicao_origem: '2025-03-27T17:39:22.973Z'
tags:
- area/programacao-e-automacao
- tipo/projeto
- origem/github
- github/codigo
- origem/gds-defence
- tecnologia/python
estado_importacao: integral
cobertura_conteudo: completa
responsavel: gds_area_04
estado_pendencia: sem_pendencias_identificadas
pendencias: []
codigo_github_projeto: CS50P-Solutions
codigo_github_arquivos:
- pset0/einstein/einstein.py
codigo_github_estado: integral
codigo_github_revisao: 242fba96774a197a81a024ab85bdfc992dc92de3
codigo_github_data: '2026-12-13'
---
# Einstein

<!-- gds-git:fontes -->
## Código do GitHub

[[04 - Programação e automação/Python/Exercises Harvard CS50P|CS50P-Solutions]] · [[90 - Manutenção/Sincronização GitHub e Obsidian|Histórico de importação]]

### einstein.py

[`pset0/einstein/einstein.py`](https://github.com/gds-domingues/CS50P-Solutions/blob/242fba96774a197a81a024ab85bdfc992dc92de3/pset0/einstein/einstein.py) · `c90df8b48176`

```python
# Define the speed of light constant in meters per second
c = int(300000000)

# Get user input for mass (m) and convert it to an integer
m = int(input('m: '))

# Calculate the energy (E) using the formula E = m * c^2
E = m * c * c

# Print the calculated energy (E)
print('E: ', E)

"""
This code calculates the energy (E) using Einstein's mass-energy equivalence formula, 
where c is the speed of light constant and m is the mass input by the user. 
The comments explain each step in the process.
"""
```

^gh-6bba3fb945d744

### Material anterior da nota
<!-- fim-gds-git:fontes -->

Even if you haven’t studied physics (recently or ever!), you might have heard that , wherein E represents energy (measured in Joules), M represents mass (measured in kilograms), and C represents the speed of light (measured approximately as 300000000 meters per second), per [Albert Einstein](https://en.wikipedia.org/wiki/Albert_Einstein) et al. Essentially, the formula means that mass and energy are equivalent.

In a file called <code>einstein.py</code>, implement a program in Python that prompts the user for mass as an integer (in kilograms) and then outputs the equivalent number of Joules as an integer. Assume that the user will input an integer.

- Recall that <code>input</code> returns a <code>str</code>, per [docs.python.org/3/library/functions.html#input](https://docs.python.org/3/library/functions.html#input).
- Recall that <code>int</code> can convert a <code>str</code> to an <code>int</code>, per [docs.python.org/3/library/functions.html#int](https://docs.python.org/3/library/functions.html#int).
- Recall that Python comes with several built-in functions, per [docs.python.org/3/library/functions.html](https://docs.python.org/3/library/functions.html).

Solved code below:

```py
c = int(300000000)
m = int(input('m: '))
E = m * c * c
print('E: ', E)
```

Explanation:

1. <b><code>c = int(300000000)</code></b>: Assigns the integer value <code>300,000,000</code> to the variable <code>c</code>. This appears to be a constant value representing the speed of light in meters per second (approximately).
2. <b><code>m = int(input('m: '))</code></b>: Prompts the user to enter a value and assigns it to the variable <code>m</code> after converting it into an integer. The prompt 'm: ' is displayed to instruct the user.
3. <b><code>E = m * c * c</code></b>: Calculates the value of <code>E</code> using the formula <code>E = m * c^2</code>. Here, <code>m</code> is the user input (presumably representing mass), and <code>c</code> is the speed of light. This multiplication signifies Einstein's famous mass-energy equivalence formula, E = mc\^2, where <code>E</code> represents energy.
4. <b><code>print('E: ', E)</code></b>: Prints the calculated value of <code>E</code>. The output will display 'E: ' followed by the value of <code>E</code> calculated based on the user input <code>m</code> and the speed of light <code>c</code>.

This code snippet computes the energy equivalent (<code>E</code>) based on the mass (<code>m</code>) provided by the user and the constant speed of light (<code>c</code>). It essentially applies Einstein's mass-energy equivalence formula to calculate the energy corresponding to the given mass.

## Propriedades no Notion

- **.py/file** — ["notion-file-block://1c3b843c-69aa-81bb-b369-e23ef3d04583/a4f191c6-de68-438a-94d0-6dd2eb10eb72?space_id=027a468d-21f6-409a-8d5a-7c010e8bd2ce&name=einstein.py"]
- **Bloqueado por** — ["https://app.notion.com/p/1c3b843c69aa81c4bf75f9b52f2760c8"]
- **Bloqueando** — ["https://app.notion.com/p/1c3b843c69aa8188bb87cf2f5877946d"]
- **Exercise Number** — 4
- **Problem Set** — 0
- **Status** — Done
- **Tags** — ["basics"]
- **date:Deadline:is_datetime** — 0
- **date:Deadline:start** — 2023-11-02
- **userDefined:URL** — https://cs50.harvard.edu/python/2022/psets/0/einstein/

Área: [[Mapa - Programação e automação]]. [Original no Notion](https://app.notion.com/p/1c3b843c69aa81bbb369e23ef3d04583)
