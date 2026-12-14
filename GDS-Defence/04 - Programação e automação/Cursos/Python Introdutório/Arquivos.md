---
tipo: curso
notion_id: 1c3b843c69aa81418baaff7d6374db22
fonte_url: https://app.notion.com/p/1c3b843c69aa81418baaff7d6374db22
titulo_original: Arquivos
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
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
notion_ids_associados:
- 1c3b843c69aa812e9d40fe9fbe2d09cf
fontes_associadas:
- https://app.notion.com/p/1c3b843c69aa812e9d40fe9fbe2d09cf
caminhos_notion_associados:
- GDS Defence / Cursos / 30 Dias de CyberSec / Teoria e exercícios em Python
cursos_associados:
- 30 Dias de CyberSec
papel_estudo: aula
curso: Python Introdutório
modulo: Aulas e materiais
---
# Arquivos

[[04 - Programação e automação/Cursos/Python Introdutório/00 - Curso - Python Introdutório#Aulas e materiais|Python Introdutório]]

Também em [[01 - Fundamentos de segurança/Cursos/30 Dias de CyberSec/00 - Curso - 30 Dias de CyberSec|30 Dias de CyberSec]]

Em Python, você pode ler e escrever arquivos. Vimos que, em cibersegurança, é comum escrever um script e importar ou exportá-lo de um arquivo; seja para armazenar a saída do seu script ou para importar uma lista com centenas de sites de um arquivo para enumerar. Vamos direto a um exemplo:

```py
f = open("nome_do_arquivo", "r")
print(f.read())
```

Para abrir o arquivo, usamos a função embutida <code>open()</code>, e o parâmetro <code>"r"</code> significa "read" (ler) e é usado quando estamos lendo o conteúdo do arquivo. A variável tem o método <code>read()</code> para ler o conteúdo do arquivo. Você também pode usar o método <code>readlines()</code> e iterar sobre cada linha do arquivo, o que é útil se você tiver uma lista onde cada item está em uma nova linha. No exemplo acima, o arquivo está na mesma pasta que o script Python; se estivesse em outro local, você precisaria especificar o caminho completo do arquivo.

Você também pode criar e escrever em arquivos. Se estiver escrevendo em um arquivo existente, primeiro você o abre e usa <code>"a"</code> na função <code>open()</code> após o nome do arquivo (o que significa "append" ou adicionar). Se estiver escrevendo em um arquivo novo, você usa <code>"w"</code> (write) em vez de <code>"a"</code>. Veja os exemplos abaixo para esclarecer:

```py
f = open("demofile1.txt", "a") # Adiciona a um arquivo existente
f.write("O arquivo incluirá mais texto..")
f.close()

f = open("demofile2.txt", "w") # Criando e escrevendo em um novo arquivo
f.write("Arquivo demofile2 criado, com este conteúdo!")
f.close()
```

Observe que usamos o método <code>close()</code> após escrever em um arquivo; isso fecha o arquivo para que nenhuma outra escrita possa ocorrer (dentro do programa).

---

<b>Explicação Didática:</b>

1. <b>Lendo Arquivos:</b>
   - A função <code>open("nome_do_arquivo", "r")</code> abre um arquivo em modo de leitura (<code>"r"</code>).
   - O método <code>read()</code> lê todo o conteúdo do arquivo de uma vez.
   - O método <code>readlines()</code> lê cada linha do arquivo, criando uma lista onde cada linha é um elemento. Isso é útil para processar arquivos linha por linha.
2. <b>Escrevendo em Arquivos:</b>
   - Para adicionar conteúdo a um arquivo existente, use o modo <code>"a"</code> (append). Esse modo não sobrescreve o conteúdo, apenas adiciona ao final.
   - Para criar um novo arquivo ou sobrescrever um arquivo existente, use o modo <code>"w"</code> (write).
   - Após escrever, é importante fechar o arquivo com <code>close()</code> para liberar o recurso e garantir que todos os dados sejam salvos.
3. <b>Caminho do Arquivo:</b>
   - Se o arquivo estiver em uma pasta diferente do script, use o caminho completo, como <code>open("/caminho/completo/do/arquivo", "r")</code>.

Essas operações são úteis para manipular dados em arquivos, permitindo que um programa salve informações e as recupere posteriormente.

Exercício

Crie um programa que:

1. Abra um arquivo chamado <code>lista_de_sites.txt</code> em modo de leitura (<code>"r"</code>) e exiba cada linha do arquivo, que contém uma lista de sites (um site por linha).
2. Adicione um novo site ao arquivo usando o modo <code>"a"</code>. Peça ao usuário que insira o site e adicione-o ao final do arquivo.
3. Abra o arquivo novamente e leia todo o conteúdo, exibindo-o na tela para confirmar que o novo site foi adicionado.

<b>Exemplo de Saída Esperada:</b>

```txt
Conteúdo atual de lista_de_sites.txt:
facebook.com
google.com
amazon.com

Digite um novo site para adicionar à lista: twitter.com

Conteúdo atualizado de lista_de_sites.txt:
facebook.com
google.com
amazon.com
twitter.com
```

Esse exercício reforça o uso de leitura, escrita e manipulação de arquivos em Python, permitindo a prática das operações <code>r</code> e <code>a</code> com o arquivo <code>lista_de_sites.txt</code>.

[Original no Notion](https://app.notion.com/p/1c3b843c69aa81418baaff7d6374db22)
