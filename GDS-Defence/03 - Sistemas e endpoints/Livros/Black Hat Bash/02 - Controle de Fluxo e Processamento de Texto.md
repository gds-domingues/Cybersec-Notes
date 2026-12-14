---
tipo: referência
notion_id: 1c3b843c69aa81528d20ccf650f0c6ec
fonte_url: https://app.notion.com/p/1c3b843c69aa81528d20ccf650f0c6ec
titulo_original: Controle de Fluxo e Processamento de Texto
caminho_original:
- GDS Defence
- Conteúdo
- 'Biblioteca '
- Biblioteca
- Black Hat Bash
- Nova base de dados
tags_originais: []
ultima_edicao_origem: '2025-03-27T17:39:22.933Z'
tags:
- area/sistemas-e-endpoints
- tipo/referencia
- origem/gds-defence
- estudo/capitulo
- tema/linguagens-e-algoritmos
- tecnologia/linux
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Biblioteca/Biblioteca/Black Hat Bash/Untitled/Controle de Fluxo e Processamento de Texto 1c3b843c69aa81528d20ccf650f0c6ec.md
cobertura_conteudo: completa
responsavel: gds_area_03
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
papel_estudo: capitulo
obra: Black Hat Bash
capitulo: 2
ordem_leitura: 4
---
# 02 - Controle de Fluxo e Processamento de Texto

[[03 - Sistemas e endpoints/Livros/Black Hat Bash/00 - Índice - Black Hat Bash|Black Hat Bash]]  ·  [[03 - Sistemas e endpoints/Livros/Black Hat Bash/01 - Básico de Bash|← Anterior]]

Capitulo: 2

### **Capítulo 2: Fluxo de Controle, Loops e Personalização no Bash**

Este capítulo explora conceitos avançados do **Bash**, permitindo criar scripts mais inteligentes. As principais áreas abordadas incluem:

- Testar condições e usar operadores de comparação.
- Implementar loops (while, until e for).
- Consolidar códigos em funções reutilizáveis.
- Enviar comandos para o plano de fundo.
- Personalizar o ambiente Bash para testes de penetração.

---

### **Operadores de Teste**

Os **operadores de teste** permitem executar comandos apenas quando certas condições são atendidas. Existem três principais categorias:

### **1. Operadores de Teste de Arquivos**

Esses operadores verificam propriedades de arquivos/diretórios. Exemplos comuns:

| Operador | Descrição |
| --- | --- |
| `-d` | Verifica se é um diretório. |
| `-r` | Verifica se o arquivo é legível. |
| `-x` | Verifica se o arquivo é executável. |
| `-f` | Verifica se é um arquivo regular. |
| `-s` | Verifica se o tamanho do arquivo é maior que zero. |

### **2. Operadores de Comparação de Strings**

Esses operadores comparam strings. Exemplos:

| Operador | Descrição |
| --- | --- |
| `=` | Verifica se duas strings são iguais. |
| `!=` | Verifica se duas strings são diferentes. |
| `<` | Verifica se uma string vem antes de outra (alfabeticamente). |
| `-z` | Verifica se a string é nula (vazia). |

### **3. Operadores de Comparação de Números**

Esses operadores comparam números inteiros:

| Operador | Descrição |
| --- | --- |
| `-eq` | Verifica se dois números são iguais. |
| `-ne` | Verifica se dois números são diferentes. |
| `-gt` | Verifica se um número é maior que outro. |
| `-lt` | Verifica se um número é menor que outro. |

Esses operadores são usados em condições como `if`, `elif` e loops para controlar o fluxo do script.

---

### **Condições com `if`**

A estrutura básica de uma condição `if` no Bash é:

```bash
if [[ condição ]]; then
  # Código executado se a condição for verdadeira.
else
  # Código executado se a condição for falsa.
f
```

- `if`: Inicia a condição.
- `then`: Marca o início do bloco de código a ser executado.
- `else`: (opcional) Bloco executado se a condição for falsa.
- `fi`: Finaliza a condição (inverso de `if`).

### **Exemplo 1: Verificando se um Arquivo Existe**

```bash
#!/bin/bash
FILENAME="arquivo.txt"

if [[ -f "${FILENAME}" ]]; then
  echo "${FILENAME} já existe."
else
  touch "${FILENAME}"
  echo "${FILENAME} foi criado."
fi
```

---

### **Operadores Lógicos em Condições**

Você pode usar **AND (`&&`)** e **OR (`||`)** para testar múltiplas condições.

### **Exemplo com `AND`**

```bash
if [[ -f "arquivo.txt" ]] && [[ -s "arquivo.txt" ]]; then
  echo "O arquivo existe e não está vazio."
fi
```

### **Exemplo com `OR`**

```bash
if [[ -f "arquivo.txt" ]] || [[ -d "diretorio" ]]; then
  echo "É um arquivo ou um diretório."
fi
```

---

### **Funções**

As funções permitem encapsular blocos de código para reutilização. A definição básica de uma função é:

```bash
nome_da_funcao() {
  # Comandos
}
```

### **Exemplo: Verificar se o Usuário é Root**

```bash
#!/bin/bash

verificar_usuario_root() {
  if [[ "${EUID}" -eq 0 ]]; then
    return 0
  else
    return 1
  fi
}

if verificar_usuario_root; then
  echo "Usuário é root."
else
  echo "Usuário não é root."
fi
```

---

### **Loops no Bash**

Os loops permitem repetir comandos até que uma condição seja atendida.

### **1. `while`**

Executa enquanto a condição for verdadeira.

```bash
while [[ condição ]]; do
  # Comandos
done
```

**Exemplo: Monitorar um Arquivo**

```bash
#!/bin/bash
ARQUIVO="sinal.txt"

while [[ ! -f "${ARQUIVO}" ]]; do
  echo "O arquivo ${ARQUIVO} ainda não existe..."
  sleep 2
done

echo "Arquivo encontrado!"
```

### **2. `until`**

Executa até que a condição seja verdadeira.

```bash
until [[ condição ]]; do
  # Comandos
done
```

**Exemplo: Verificar Tamanho do Arquivo**

```bash
#!/bin/bash
ARQUIVO="saida.txt"

touch "${ARQUIVO}"
until [[ -s "${ARQUIVO}" ]]; do
  echo "${ARQUIVO} está vazio."
  sleep 2
done

echo "${ARQUIVO} agora tem conteúdo!"
```

### **3. `for`**

Itera sobre uma sequência de valores.

```bash
for var in lista; do
  # Comandos
done
```

**Exemplo: Iterar sobre Argumentos**

```bash
#!/bin/bash
for arg in "$@"; do
  echo "Processando ${arg}"
done
```

### **Usando `for` com Comandos**

Um loop `for` também pode iterar sobre a saída de comandos.

**Exemplo: Iterar Sobre Arquivos no Diretório Atual**

```bash
#!/bin/bash
for file in $(ls .); do
  echo "Arquivo: ${file}"
done
```

Neste exemplo, o comando `ls .` lista todos os arquivos no diretório atual. O loop `for` atribui cada nome de arquivo à variável `file` e imprime o nome.

---

### **Controlando Loops**

Os comandos `break` e `continue` ajudam a controlar o fluxo de loops.

### **1. `break`**

Interrompe a execução de um loop imediatamente.

**Exemplo: Interrompendo um Loop Infinito**

```bash
#!/bin/bash
while true; do
  echo "Dentro do loop"
  break
done
echo "Fora do loop"
```

### **2. `continue`**

Pula para a próxima iteração do loop, ignorando o restante do código na iteração atual.

**Exemplo: Ignorar um Arquivo Específico**

```bash
#!/bin/bash
for file in example_file*; do
  if [[ "${file}" == "example_file1" ]]; then
    echo "Ignorando ${file}"
    continue
  fi
  echo "Processando ${file}"
done
```

---

### **Declarações `case`**

O comando `case` é usado para verificar múltiplas condições de maneira mais organizada que várias declarações `if`.

### **Estrutura Básica**

```bash
case expressão in
  padrão1)
    # Comandos para o caso 1
    ;;
  padrão2)
    # Comandos para o caso 2
    ;;
  *)
    # Comandos para casos não correspondentes
    ;;
esac
```

### **Exemplo: Identificar a Rede de um IP**

```bash
#!/bin/bash
IP_ADDRESS="${1}"

case ${IP_ADDRESS} in
  192.168.*)
    echo "Rede: 192.168.x.x"
    ;;
  10.0.*)
    echo "Rede: 10.0.x.x"
    ;;
  *)
    echo "Rede desconhecida"
    ;;
esac
```

Ao executar o script com um IP, ele identificará a rede correspondente.

---

### **Processamento de Texto e Parsing**

Manipular e analisar texto são tarefas comuns no Bash, especialmente durante testes de penetração.

### **1. Filtrando com `grep`**

O comando `grep` é usado para localizar padrões em um arquivo ou fluxo.

**Exemplo: Encontrar Linhas com um IP**

```bash
grep "35.237.4.214" log.txt
```

**Outras Opções do `grep`**:

- **Procurar múltiplos padrões**:
    
    ```bash
    grep -e "35.237.4.214" -e "13.66.139.0" log.txt
    ```
    
- **Ignorar diferenciação de maiúsculas/minúsculas**:
    
    ```bash
    grep -i "mozilla" log.txt
    ```
    
- **Excluir linhas com um padrão**:
    
    ```bash
    grep -v "35.237.4.214" log.txt
    ```
    

### **2. Extraindo Dados com `awk`**

O comando `awk` é usado para processar e extrair campos específicos de um arquivo.

**Exemplo: Extrair Endereços IP (Primeiro Campo)**

```bash
awk '{print $1}' log.txt
```

**Outros Usos do `awk`**:

- Extrair múltiplos campos:
    
    ```bash
    awk '{print $1, $3}' log.txt
    ```
    
- Modificar o delimitador:
    
    ```bash
    awk -F',' '{print $1}' arquivo.csv
    ```
    

### **3. Editando Streams com `sed`**

O comando `sed` edita textos e streams de maneira flexível.

**Exemplo: Substituir Texto**

```bash
sed 's/Mozilla/Godzilla/g' log.txt
```

**Outras Funções do `sed`**:

- Remover linhas específicas:
    
    ```bash
    sed '1d' log.txt  # Remove a primeira linha
    sed '$d' log.txt  # Remove a última linha
    ```
    
- Salvar alterações em um novo arquivo:
    
    ```bash
    sed 's/Mozilla/Godzilla/g' log.txt > novo_log.txt
    ```
    

---

### **Gerenciamento de Processos**

Você pode gerenciar comandos que precisam rodar em **plano de fundo** ou **continuar após logout**.

### **Enviar um Comando para o Plano de Fundo**

```bash
sleep 100 &
```

- Use `jobs` para listar processos em segundo plano.
- Use `fg %1` para trazer o processo de volta ao plano de **primeiro plano**.

### **Manter um Processo Após Logout**

Use o comando `nohup`:

```bash
nohup ./meu_script.sh &
```

---

### **Personalizações do Bash para Pentesters**

O Bash pode ser ajustado para otimizar fluxos de trabalho de testes de penetração.

### **1. Adicionando Scripts ao `PATH`**

Coloque seus scripts em diretórios como `/usr/local/bin` para que possam ser executados diretamente sem especificar o caminho completo.

### **2. Criando Aliases**

Crie apelidos para comandos longos.

**Exemplo: Alias para o Nmap**

```bash
alias quicknmap="nmap -vv -T4 -p- -sV --max-retries 5 localhost"
```

### **3. Customizando o `.bashrc`**

Adicione variáveis e aliases ao arquivo `~/.bashrc` para que sejam carregados em cada nova sessão.

---

### **Exercício 2: Script de Ping**

Escreva um script que:

1. Aceite dois argumentos: um nome e um domínio.
2. Exiba um erro e saia se os argumentos estiverem ausentes.
3. Realize um `ping` no domínio e registre:
    - O nome e domínio fornecidos.
    - O resultado do ping (sucesso ou falha).
    - A data e hora atuais.
4. Salve as informações em um arquivo CSV.

---

**Resumo**
Neste capítulo, aprendemos a:

- Usar condições, loops e funções no Bash.
- Processar e analisar texto com `grep`, `awk` e `sed`.
- Gerenciar processos e personalizar o ambiente para testes de penetração.

### Resolução completa do **Exercício 2: Script de Ping**

### **Requisitos**

O script deve:

1. **Aceitar dois argumentos**:
    - O primeiro argumento será o **nome** (exemplo: `meu_site`).
    - O segundo será o **domínio** (exemplo: `nostarch.com`).
2. **Lançar erro** e sair com o código correto caso os argumentos estejam ausentes.
3. Realizar um **ping** no domínio e verificar se foi bem-sucedido.
4. Salvar os seguintes dados em um arquivo CSV:
    - O nome fornecido.
    - O domínio fornecido.
    - O resultado do ping (**success** ou **failure**).
    - A data e hora atuais.

---

### **Solução**

```bash
#!/bin/bash

# Verifica se os argumentos foram fornecidos
if [[ $# -ne 2 ]]; then
  echo "Erro: Você deve fornecer dois argumentos: <nome> <domínio>"
  exit 1
fi

# Atribui os argumentos a variáveis
NAME="$1"
DOMAIN="$2"

# Arquivo de saída CSV
OUTPUT_FILE="ping_results.csv"

# Realiza o ping e verifica o resultado
if ping -c 1 "$DOMAIN" &> /dev/null; then
  RESULT="success"
else
  RESULT="failure"
fi

# Obtém a data e hora atuais
CURRENT_DATE=$(date +"%Y-%m-%d %H:%M:%S")

# Escreve o cabeçalho no CSV se o arquivo ainda não existir
if [[ ! -f $OUTPUT_FILE ]]; then
  echo "Name,Domain,Result,Date" > "$OUTPUT_FILE"
fi

# Adiciona os dados ao arquivo CSV
echo "$NAME,$DOMAIN,$RESULT,$CURRENT_DATE" >> "$OUTPUT_FILE"

# Exibe uma mensagem de conclusão
echo "Resultado salvo no arquivo $OUTPUT_FILE"
```

---

### **Explicação do Código**

### **1. Verificando Argumentos**

O script verifica se **dois argumentos** foram fornecidos:

```bash
if [[ $# -ne 2 ]]; then
  echo "Erro: Você deve fornecer dois argumentos: <nome> <domínio>"
  exit 1
fi
```

Se nenhum argumento for passado, exibe um erro e sai com o código de erro `1`.

---

### **2. Realizando o Ping**

O comando `ping -c 1` tenta enviar **1 pacote ICMP** para o domínio:

```bash
if ping -c 1 "$DOMAIN" &> /dev/null; then
  RESULT="success"
else
  RESULT="failure"
fi
```

O `&> /dev/null` descarta a saída padrão e os erros do `ping`, deixando o script mais limpo.

---

### **3. Data Atual**

Obtém a data e hora no formato **YYYY-MM-DD HH:MM:SS**:

```bash
CURRENT_DATE=$(date +"%Y-%m-%d %H:%M:%S")
```

---

### **4. Criando ou Atualizando o Arquivo CSV**

Se o arquivo CSV ainda não existir, o script cria o cabeçalho:

```bash
if [[ ! -f $OUTPUT_FILE ]]; then
  echo "Name,Domain,Result,Date" > "$OUTPUT_FILE"
fi
```

Em seguida, ele adiciona os dados do ping ao arquivo:

```bash
echo "$NAME,$DOMAIN,$RESULT,$CURRENT_DATE" >> "$OUTPUT_FILE"
```

---

### **5. Mensagem Final**

Por fim, o script exibe uma mensagem indicando onde os resultados foram salvos:

```bash
echo "Resultado salvo no arquivo $OUTPUT_FILE"
```

---

### **Execução do Script**

1. Salve o código em um arquivo, por exemplo, `ping_script.sh`.
2. Torne o script executável:
    
    ```bash
    chmod u+x ping_script.sh
    ```
    
3. Execute o script com dois argumentos:
    
    ```bash
    ./ping_script.sh meu_site nostarch.com
    ```
    

**Exemplo de Saída no Terminal**:

```bash
Resultado salvo no arquivo ping_results.csv
```

**Conteúdo do Arquivo `ping_results.csv`**:

```
Name,Domain,Result,Date
meu_site,nostarch.com,success,2025-01-23 15:30:45
```

---

### **Notas Adicionais**

- O arquivo CSV será criado na primeira execução, e os dados serão **anexados** a cada execução posterior.
- Você pode personalizar o script para adicionar mais verificações, como testar a validade do domínio fornecido.
