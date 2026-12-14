---
tipo: curso
notion_id: 1c3b843c69aa812a8dcfcb3213ba4112
fonte_url: https://app.notion.com/p/1c3b843c69aa812a8dcfcb3213ba4112
titulo_original: Week 2 (EN-US)
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
- Harvard CS50P
- Support Materials
tags_originais: []
ultima_edicao_origem: '2025-03-27T17:39:00.316Z'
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
papel_estudo: aula
curso: Harvard CS50P
modulo: Aulas e materiais
---
# Week 2 (EN-US)

[[04 - Programação e automação/Cursos/Harvard CS50P/00 - Curso - Harvard CS50P#Aulas e materiais|Harvard CS50P]]

### <b>Understanding Exceptions in Python</b>

<b>Exceptions</b> in Python are occurrences that interrupt the normal flow of execution in a program. They occur when something goes wrong during the execution of code. There are different types of exceptions, each indicating a specific kind of error.

### <b>Syntax Errors - a Common Exception</b>

<b>Syntax errors</b> occur when the code is improperly written or formatted, making it invalid Python code. For instance, forgetting a closing quote or parenthesis will result in a syntax error. When you run code with syntax errors, the Python interpreter stops and highlights the issue in your code, prompting you to fix it before proceeding.

### <b>Runtime Errors - Handling Unexpected Behavior</b>

<b>Runtime errors</b> occur during the execution of a program due to unexpected behavior or input. For example, if your code expects a numerical input but receives a string instead, a <b>ValueError</b> is raised. This error indicates that the value provided cannot be converted to the expected type.

### <b>Illustrating Runtime Errors with User Input</b>

Consider a scenario where your code expects a numeric input from the user. If the user mistakenly inputs a character or leaves the input blank, the program might encounter a ValueError. For instance, in code asking for 'x':

```py
try:
    x = int(input("What's x? "))
except ValueError:
    print("x is not an integer")
```

### <b>Handling Errors Using </b><b><code>try</code></b><b>, </b><b><code>except</code></b><b>, and </b><b><code>else</code></b><b> Blocks</b>

To prevent abrupt program termination due to runtime errors, Python provides the <code>try</code>, <code>except</code>, and <code>else</code> blocks.

- <b><code>try</code></b><b> and </b><b><code>except</code></b><b> Blocks</b>:
  - <code>try</code> block contains the code that might raise an exception.
  - <code>except</code> block catches the exception, allowing the program to handle the error gracefully.
- <b><code>else</code></b><b> Block</b>:
  - The <code>else</code> block executes if no exceptions occur within the <code>try</code> block.

### <b>Improving User Interaction</b>

Enhancing user interactions involves guiding users toward the correct input. You can create loops that continuously prompt users until valid input is provided. For example:

```py
while True:
    try:
        x = int(input("What's x? "))
    except ValueError:
        print("x is not an integer")
    else:
        break
```

### <b>Refining Functions for Error Handling</b>

To encapsulate error-prone operations within functions, you can refine your code:

```py
def get_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("x is not an integer")

x = get_int("What's x? ")
print(f"x is {x}")
```

### <b>Adjusting Behavior with </b><b><code>pass</code></b><b> and Enhanced Functionality</b>

- <b><code>pass</code></b><b> Statement</b>:
  - Use <code>pass</code> to ignore exceptions or errors without halting the program.
  - It allows the program to continue without notifying the user of an error.
- <b>Enhancing </b><b><code>get_int</code></b><b> Functionality</b>:
  - By passing a prompt argument, the <code>get_int</code> function becomes more versatile and reusable across different contexts.

### <b>Final Remarks</b>

Errors are an inherent part of programming. By using <code>try</code>, <code>except</code>, and other strategies learned, you can effectively manage and handle these errors, ensuring smoother program execution. Learning to handle exceptions gracefully enhances the robustness of your code, providing better user experiences and preventing unexpected terminations.

---

This revised explanation delves deeper into each aspect of exceptions, runtime errors, their resolution methods (<code>try</code>, <code>except</code>, <code>else</code>, <code>pass</code>), and offers more diverse examples to better illustrate their application in Python programming.

[Original no Notion](https://app.notion.com/p/1c3b843c69aa812a8dcfcb3213ba4112)
