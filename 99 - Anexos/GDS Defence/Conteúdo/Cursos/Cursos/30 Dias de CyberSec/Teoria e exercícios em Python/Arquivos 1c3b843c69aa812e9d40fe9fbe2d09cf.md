# Arquivos

Multi-select: Arquivos Externos

Em Python, você pode ler e escrever arquivos. Vimos que, em cibersegurança, é comum escrever um script e importar ou exportá-lo de um arquivo; seja para armazenar a saída do seu script ou para importar uma lista com centenas de sites de um arquivo para enumerar. Vamos direto a um exemplo:

```python
f = open("nome_do_arquivo", "r")
print(f.read())
```

Para abrir o arquivo, usamos a função embutida `open()`, e o parâmetro `"r"` significa "read" (ler) e é usado quando estamos lendo o conteúdo do arquivo. A variável tem o método `read()` para ler o conteúdo do arquivo. Você também pode usar o método `readlines()` e iterar sobre cada linha do arquivo, o que é útil se você tiver uma lista onde cada item está em uma nova linha. No exemplo acima, o arquivo está na mesma pasta que o script Python; se estivesse em outro local, você precisaria especificar o caminho completo do arquivo.

Você também pode criar e escrever em arquivos. Se estiver escrevendo em um arquivo existente, primeiro você o abre e usa `"a"` na função `open()` após o nome do arquivo (o que significa "append" ou adicionar). Se estiver escrevendo em um arquivo novo, você usa `"w"` (write) em vez de `"a"`. Veja os exemplos abaixo para esclarecer:

```python
f = open("demofile1.txt", "a") # Adiciona a um arquivo existente
f.write("O arquivo incluirá mais texto..")
f.close()

f = open("demofile2.txt", "w") # Criando e escrevendo em um novo arquivo
f.write("Arquivo demofile2 criado, com este conteúdo!")
f.close()
```

Observe que usamos o método `close()` após escrever em um arquivo; isso fecha o arquivo para que nenhuma outra escrita possa ocorrer (dentro do programa).

---

**Explicação Didática:**

1. **Lendo Arquivos:**
    - A função `open("nome_do_arquivo", "r")` abre um arquivo em modo de leitura (`"r"`).
    - O método `read()` lê todo o conteúdo do arquivo de uma vez.
    - O método `readlines()` lê cada linha do arquivo, criando uma lista onde cada linha é um elemento. Isso é útil para processar arquivos linha por linha.
2. **Escrevendo em Arquivos:**
    - Para adicionar conteúdo a um arquivo existente, use o modo `"a"` (append). Esse modo não sobrescreve o conteúdo, apenas adiciona ao final.
    - Para criar um novo arquivo ou sobrescrever um arquivo existente, use o modo `"w"` (write).
    - Após escrever, é importante fechar o arquivo com `close()` para liberar o recurso e garantir que todos os dados sejam salvos.
3. **Caminho do Arquivo:**
    - Se o arquivo estiver em uma pasta diferente do script, use o caminho completo, como `open("/caminho/completo/do/arquivo", "r")`.

Essas operações são úteis para manipular dados em arquivos, permitindo que um programa salve informações e as recupere posteriormente.

# Exercício

Crie um programa que:

1. Abra um arquivo chamado `lista_de_sites.txt` em modo de leitura (`"r"`) e exiba cada linha do arquivo, que contém uma lista de sites (um site por linha).
2. Adicione um novo site ao arquivo usando o modo `"a"`. Peça ao usuário que insira o site e adicione-o ao final do arquivo.
3. Abra o arquivo novamente e leia todo o conteúdo, exibindo-o na tela para confirmar que o novo site foi adicionado.

**Exemplo de Saída Esperada:**

```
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

Esse exercício reforça o uso de leitura, escrita e manipulação de arquivos em Python, permitindo a prática das operações `r` e `a` com o arquivo `lista_de_sites.txt`.