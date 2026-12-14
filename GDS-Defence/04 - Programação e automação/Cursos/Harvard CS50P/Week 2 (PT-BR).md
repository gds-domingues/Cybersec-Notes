---
tipo: curso
notion_id: 1c3b843c69aa813ea83fef423e73ae62
fonte_url: https://app.notion.com/p/1c3b843c69aa813ea83fef423e73ae62
titulo_original: Week 2 (PT-BR)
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
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
papel_estudo: aula
curso: Harvard CS50P
modulo: Aulas e materiais
---
# Week 2 (PT-BR)

[[04 - Programação e automação/Cursos/Harvard CS50P/00 - Curso - Harvard CS50P#Aulas e materiais|Harvard CS50P]]

### <b>Entendendo Exceções em Python</b>

<b>Exceções</b> em Python são ocorrências que interrompem o fluxo normal de execução em um programa. Elas ocorrem quando algo dá errado durante a execução do código. Existem diferentes tipos de exceções, cada uma indicando um tipo específico de erro.

### <b>Erros de Sintaxe - Uma Exceção Comum</b>

<b>Erros de sintaxe</b> ocorrem quando o código é escrito ou formatado de maneira inadequada, tornando-o código Python inválido. Por exemplo, esquecer uma aspa de fechamento ou um parêntese resultará em um erro de sintaxe. Ao executar código com erros de sintaxe, o interpretador Python para e destaca o problema no seu código, solicitando que você o corrija antes de prosseguir.

### <b>Erros de Tempo de Execução - Lidando com Comportamentos Inesperados</b>

<b>Erros de tempo de execução</b> ocorrem durante a execução de um programa devido a comportamentos ou entradas inesperadas. Por exemplo, se o seu código espera uma entrada numérica, mas recebe uma string, um <b>ValueError</b> é gerado. Esse erro indica que o valor fornecido não pode ser convertido para o tipo esperado.

### <b>Ilustrando Erros de Tempo de Execução com Entrada do Usuário</b>

Considere um cenário em que o seu código espera uma entrada numérica do usuário. Se o usuário inserir acidentalmente um caractere ou deixar a entrada em branco, o programa pode encontrar um ValueError. Por exemplo, em um código que solicita 'x':

```py
try:
    x = int(input("Qual é o valor de x? "))
except ValueError:
    print("x não é um número inteiro")
```

### <b>Manuseando Erros Usando Blocos </b><b><code>try</code></b><b>, </b><b><code>except</code></b><b> e </b><b><code>else</code></b>

Para evitar a interrupção abrupta do programa devido a erros de tempo de execução, o Python fornece os blocos <code>try</code>, <code>except</code> e <code>else</code>.

- <b>Blocos </b><b><code>try</code></b><b> e </b><b><code>except</code></b>:
  - O bloco <code>try</code> contém o código que pode gerar uma exceção.
  - O bloco <code>except</code> captura a exceção, permitindo que o programa lide com o erro de forma controlada.
- <b>Bloco </b><b><code>else</code></b>:
  - O bloco <code>else</code> é executado se nenhuma exceção ocorrer dentro do bloco <code>try</code>.

### <b>Melhorando a Interação com o Usuário</b>

Melhorar as interações com os usuários envolve orientá-los para a entrada correta. Você pode criar loops que continuamente solicitam aos usuários até que uma entrada válida seja fornecida. Por exemplo:

```py
while True:
    try:
        x = int(input("Qual é o valor de x? "))
    except ValueError:
        print("x não é um número inteiro")
    else:
        break
```

### <b>Refinando Funções para o Tratamento de Erros</b>

Para encapsular operações propensas a erros dentro de funções, você pode refinar seu código:

```py
def get_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("x não é um número inteiro")

x = get_int("Qual é o valor de x? ")
print(f"x é {x}")
```

### <b>Ajustando Comportamento com </b><b><code>pass</code></b><b> e Funcionalidade Aprimorada das Funções</b>

- <b>Declaração </b><b><code>pass</code></b>:
  - Use <code>pass</code> para ignorar exceções ou erros sem interromper o programa.
  - Isso permite que o programa continue sem notificar o usuário sobre um erro.
- <b>Aprimorando a Funcionalidade da Função </b><b><code>get_int</code></b>:
  - Ao passar um argumento de prompt, a função <code>get_int</code> se torna mais versátil e reutilizável em diferentes contextos.

### <b>Considerações Finais</b>

Erros são uma parte inerente da programação. Ao usar <code>try</code>, <code>except</code> e outras estratégias aprendidas, você pode gerenciar e lidar efetivamente com esses erros, garantindo uma execução mais suave do programa. Aprender a lidar com exceções de forma elegante melhora a robustez do seu código, oferecendo uma melhor experiência ao usuário e evitando terminações inesperadas.

---

Essa explicação revisada se aprofunda em cada aspecto das exceções, erros de tempo de execução, seus métodos de resolução (<code>try</code>, <code>except</code>, <code>else</code>, <code>pass</code>) e oferece exemplos mais diversos para melhor ilustrar sua aplicação na programação em Python.

[Original no Notion](https://app.notion.com/p/1c3b843c69aa813ea83fef423e73ae62)
