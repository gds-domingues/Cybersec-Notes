---
tipo: curso
notion_id: 1c3b843c69aa8174a09cf7c861ea09b8
fonte_url: https://app.notion.com/p/1c3b843c69aa8174a09cf7c861ea09b8
titulo_original: Introdução ao If Statements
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
- 1c3b843c69aa81649a04c563e36c4543
fontes_associadas:
- https://app.notion.com/p/1c3b843c69aa81649a04c563e36c4543
caminhos_notion_associados:
- GDS Defence / Cursos / 30 Dias de CyberSec / Teoria e exercícios em Python
cursos_associados:
- 30 Dias de CyberSec
papel_estudo: aula
curso: Python Introdutório
modulo: Aulas e materiais
---
# Introdução ao If Statements

[[04 - Programação e automação/Cursos/Python Introdutório/00 - Curso - Python Introdutório#Aulas e materiais|Python Introdutório]]

Também em [[01 - Fundamentos de segurança/Cursos/30 Dias de CyberSec/00 - Curso - 30 Dias de CyberSec|30 Dias de CyberSec]]

Usar "declarações if" permite que programas tomem decisões. Elas permitem que um programa escolha uma ação com base em uma condição. Abaixo está um exemplo de como uma declaração if pode ser usada para determinar qual seção de código (qual comando print) será executada.

```py
if age < 17:
    print('Você NÃO tem idade suficiente para dirigir')
else:
    print('Você tem idade suficiente para dirigir')
```

No exemplo, se você tiver menos de 17 anos, o programa exibirá o texto "Você NÃO tem idade suficiente para dirigir"; caso contrário, o programa exibirá "Você tem idade suficiente para dirigir". Dependendo de uma condição (neste exemplo, a variável <code>age</code>), o programa executará diferentes seções de código.

Alguns componentes importantes que podemos observar no exemplo acima:

- A palavra-chave <code>if</code> indica o início da declaração if, seguida por uma condição.
- A declaração if só será executada se a condição (ou conjunto de condições) for verdadeira. No exemplo, a condição é <code>age < 17</code>; se isso for verdadeiro (idade menor que 17), o código dentro da declaração if será executado.
- Conforme o exemplo, se a condição não for atendida, o programa pode executar o código da parte <code>else</code> da declaração if.
- Dois pontos <code>:</code> marcam o fim da declaração if.
- Observe a indentação. Tudo após os dois pontos e que estiver indentado é considerado parte da declaração if e será executado se a condição for verdadeira.

As declarações if são essenciais na programação e serão algo que você usará com frequência.

---

<b>Explicação Didática:</b>

1. <b>Estrutura Básica do If-Else:</b>
   - O <code>if</code> é seguido por uma condição. Se essa condição for verdadeira, o código indentado logo abaixo do <code>if</code> é executado.
   - O <code>else</code> representa o "caso contrário", ou seja, o código a ser executado quando a condição no <code>if</code> é falsa.
2. <b>Componentes Importantes:</b>
   - <b>Dois Pontos </b><b><code>:</code></b> no final do <code>if</code> e <code>else</code> indicam o início de um bloco de código associado.
   - <b>Indentação</b>: Tudo que está indentado após <code>if</code> ou <code>else</code> faz parte daquele bloco específico e será executado se as condições forem atendidas.
3. <b>Exemplo Prático:</b>
   - O exemplo verifica a idade de uma pessoa e decide se ela pode ou não dirigir, de acordo com a condição <code>age < 17</code>.

Esses conceitos são essenciais para controlar o fluxo de um programa e permitir que ele tome decisões baseadas em condições específicas.

Exercício

<b>Sistema de Classificação de Idade</b>

<b>Objetivo:</b> Crie um programa que classifique uma pessoa em diferentes categorias com base na idade. Este exercício reforça o uso de declarações <code>if</code>, <code>elif</code> e <code>else</code>, além da lógica condicional em Python.

### Instruções:

1. <b>Solicite a Idade do Usuário:</b> O programa deve começar pedindo ao usuário que insira sua idade. A idade deve ser armazenada em uma variável chamada <code>idade</code>.
2. <b>Classifique a Idade em Categorias:</b> Use uma estrutura <code>if</code>, <code>elif</code>, e <code>else</code> para determinar em qual categoria a pessoa se encaixa com base na idade fornecida. As categorias são as seguintes:
   - <b>Criança:</b> Idade entre 0 e 12 anos.
   - <b>Adolescente:</b> Idade entre 13 e 17 anos.
   - <b>Adulto:</b> Idade entre 18 e 64 anos.
   - <b>Idoso:</b> Idade de 65 anos ou mais.
   - <b>Erro:</b> Caso a idade seja menor que 0 ou um valor inválido.
3. <b>Exiba a Categoria:</b> Com base na idade inserida, o programa deve exibir uma mensagem indicando em qual categoria a pessoa se encontra.
4. <b>Exemplo de Saída:</b>
   ```txt
   Digite sua idade: 25
   Você é classificado como Adulto.
   ```
5. <b>Validação de Entrada:</b> Adicione uma verificação para garantir que o usuário insira um número inteiro positivo. Caso contrário, exiba uma mensagem de erro e encerre o programa. Você pode usar uma condição <code>if</code> para verificar se o valor de <code>idade</code> é negativo ou não numérico.
6. <b>Exemplo de Saída com Erro:</b>
   ```txt
   Digite sua idade: -5
   Idade inválida. Por favor, insira uma idade positiva.
   ```

### Dicas:

- Use o comando <code>input()</code> para capturar a idade do usuário.
- Converta a entrada para um número inteiro usando <code>int()</code> e trate erros de entrada, se necessário.
- Utilize <code>if</code>, <code>elif</code>, e <code>else</code> para classificar as diferentes faixas etárias.
- Experimente diferentes idades para testar todas as condições e verifique se o programa lida corretamente com entradas inválidas.

Esse exercício deverá reforçar a compreensão de estrutura condicional e permitir uma prática mais extensa, com um tempo estimado de 30 minutos para ser concluído.

[Original no Notion](https://app.notion.com/p/1c3b843c69aa8174a09cf7c861ea09b8)
