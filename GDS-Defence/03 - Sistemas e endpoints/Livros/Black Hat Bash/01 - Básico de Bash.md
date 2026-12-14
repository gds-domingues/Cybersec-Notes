---
tipo: referência
notion_id: 1c3b843c69aa81afb112e4aaa78e6f4d
fonte_url: https://app.notion.com/p/1c3b843c69aa81afb112e4aaa78e6f4d
titulo_original: Básico de Bash
caminho_original:
- GDS Defence
- Conteúdo
- 'Biblioteca '
- Biblioteca
- Black Hat Bash
- Nova base de dados
tags_originais: []
ultima_edicao_origem: '2025-03-27T17:39:22.934Z'
tags:
- area/sistemas-e-endpoints
- tipo/referencia
- origem/gds-defence
- tecnologia/linux
- estudo/capitulo
- tema/linguagens-e-algoritmos
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Biblioteca/Biblioteca/Black Hat Bash/Untitled/Básico de Bash 1c3b843c69aa81afb112e4aaa78e6f4d.md
cobertura_conteudo: completa
responsavel: gds_area_03
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
papel_estudo: capitulo
obra: Black Hat Bash
capitulo: 1
ordem_leitura: 2
---
# 01 - Básico de Bash

[[03 - Sistemas e endpoints/Livros/Black Hat Bash/00 - Índice - Black Hat Bash|Black Hat Bash]]  ·  [[03 - Sistemas e endpoints/Livros/Black Hat Bash/00 - Introdução|← Anterior]]  ·  [[03 - Sistemas e endpoints/Livros/Black Hat Bash/02 - Controle de Fluxo e Processamento de Texto|Próximo →]]

Capitulo: 1

### **Introdução ao Bash**

O **Bash** é um interpretador de linguagem de comando que fornece um ambiente para execução de comandos e aplicações. Para profissionais de segurança, como testadores de penetração, o **Bash** é uma ferramenta essencial, pois permite a automação de tarefas e a criação de scripts personalizados.

Este capítulo cobre:

1. **Configuração do ambiente Bash**.
2. **Comandos úteis do Linux para scripts futuros**.
3. **Fundamentos da sintaxe do Bash**:
    - Variáveis.
    - Arrays.
    - Streams.
    - Argumentos.
    - Operadores.

---

### **Configuração do Ambiente**

Antes de começar, você precisará de:

- **Um shell Bash**: acessível em qualquer sistema operacional principal.
- **Um editor de texto**: para escrever scripts Bash.

### **Acessando o Shell Bash**

1. **Linux e macOS**:
    - No Linux: Abra o terminal com `ALT + CTRL + T`.
    - No macOS: Use o **Launchpad** para abrir o terminal.
    
    **Nota:** No Kali Linux e macOS, o shell padrão é o **Z Shell**. Para alternar para o Bash, execute `exec bash`. Para tornar o Bash o shell padrão, use o comando:
    
    ```bash
    chsh -s /bin/bash
    ```
    
2. **Windows**:
    - Use o **Windows Subsystem for Linux (WSL)**, que permite executar distribuições Linux.
        - Siga as instruções de instalação da página oficial: [Instalar WSL](https://learn.microsoft.com/en-us/windows/wsl/install).
    - Alternativa: **Cygwin**, que emula um ambiente Linux.
        - Instale pelo link: [Cygwin Install](https://www.cygwin.com/install.html).
        - Salve os scripts no diretório: `C:\cygwin64\home\[seu_usuario]`.

### **Instalando um Editor de Texto**

Escolha um editor com destaque de sintaxe:

- **Baseado em terminal**: `vi` ou `nano` (úteis em testes de penetração).
- **Baseado em GUI**: **Sublime Text** (ative o destaque para Bash na aba inferior direita).

---

### **Explorando o Shell**

Com o Bash configurado, você pode:

1. Testar comandos diretamente no terminal.
2. Avaliar como eles funcionam antes de incluí-los em scripts.

### **Verificando o Bash**

Execute no terminal:

```css
bash --version
```

Esse comando retorna a versão do Bash instalada no sistema.

---

### **Variáveis de Ambiente**

O Bash carrega um conjunto de **variáveis de ambiente** em cada sessão. Essas variáveis são usadas por programas para descobrir informações como:

- O usuário executando o script.
- O diretório inicial.
- O shell padrão.

### **Listando Variáveis de Ambiente**

Para ver as variáveis disponíveis, use:

```bash
env
```

### **Exibindo Variáveis Específicas**

Exemplo:

```bash
echo ${SHELL}
```

Saída: `/bin/bash`.

---

### **Executando Comandos Linux**

Os scripts Bash utilizam comandos Linux comuns. Aqui estão alguns comandos essenciais para navegar e modificar arquivos:

- **cd**: muda o diretório atual.
- **ls**: lista o conteúdo do diretório.
- **chmod**: altera permissões de arquivos.
- **mkdir**: cria diretórios.
- **touch**: cria arquivos.

### **Ajuda de Comandos**

Para entender um comando, use:

```css
man [comando]
```

Exemplo:

```bash
man ls
```

Isso abre a página de manual, detalhando opções e argumentos do comando.

### **Argumentos de Comandos**

Comandos podem aceitar **argumentos** para personalizar sua execução:

- **Forma curta**: `l` (exemplo: `ls -l`).
- **Forma longa**: `-help` (exemplo: `ls --help`).

Você também pode combinar argumentos:

```bash
ls -la
```

---

### **Blocos Básicos de Scripts Bash**

Os scripts Bash são compostos por comandos organizados em um único arquivo.

### **Exemplo Simples**

Criação de um diretório, um arquivo e listagem de conteúdo:

```bash
#!/bin/bash

mkdir mydirectory
touch mydirectory/myfile
ls -l mydirectory
```

Saída esperada:

```css
-rw-r--r-- 1 user user 0 [data] myfile
```

### **Aprimorando Scripts Bash**

Scripts básicos podem ser melhorados para lidar com verificações e evitar erros durante a execução. Elementos como variáveis, condições e loops ajudam a criar programas mais sofisticados.

---

### **Variáveis**

Variáveis em Bash armazenam valores que podem ser utilizados durante o script. Elas podem ser usadas para armazenar **strings**, **números**, ou até a saída de comandos.

### **Regras para Nomear Variáveis**

- Devem conter caracteres alfanuméricos ou **_**.
- Não podem começar com números.
- Não podem conter espaços.

### **Atribuindo e Usando Variáveis**

Exemplo de atribuição e uso:

```bash
book="Black Hat Bash"
echo "O nome do livro é ${book}"
```

Saída:

```mathematica
O nome do livro é Black Hat Bash
```

### **Substituição de Comandos**

Você pode atribuir a saída de um comando a uma variável:

```bash
root_directory=$(ls -ld /)
echo "${root_directory}"
```

Saída:

```sql
drwxr-xr-x 1 user user 0 [data] /
```

### **Removendo Variáveis**

Para remover uma variável:

```bash
unset book
echo "${book}"  # Nenhuma saída
```

---

### **Escopo de Variáveis**

As variáveis podem ser:

- **Globais**: acessíveis por todo o script.
- **Locais**: acessíveis apenas dentro de uma função.

Exemplo:

```bash
#!/bin/bash

PUBLISHER="No Starch Press"

print_name() {
    local name="Black Hat Bash"
    echo "${name} por ${PUBLISHER}"
}

print_name
echo "A variável ${name} não será exibida porque é local."
```

Saída:

```bash
Black Hat Bash por No Starch Press
A variável  não será exibida porque é local.
```

---

### **Operadores Aritméticos**

Bash suporta operadores como soma, subtração e multiplicação.

### **Métodos de Operação**

1. **Usando `let`:**
    
    ```bash
    let result="4 * 5"
    echo ${result}
    ```
    
    Saída: `20`
    
2. **Usando Parênteses Duplos:**
    
    ```bash
    result=$((5 * 5))
    echo ${result}
    ```
    
    Saída: `25`
    
3. **Usando `expr`:**
    
    ```bash
    result=$(expr 5 + 505)
    echo ${result}
    ```
    
    Saída: `510`
    

---

### **Arrays**

Arrays são coleções de elementos indexados.

### **Criando e Acessando Arrays**

Exemplo:

```bash
IP_ADDRESSES=(192.168.1.1 192.168.1.2 192.168.1.3)
echo "${IP_ADDRESSES[*]}"  # Todos os elementos
echo "${IP_ADDRESSES[0]}"  # Primeiro elemento
```

Saída:

```
192.168.1.1 192.168.1.2 192.168.1.3
192.168.1.1
```

### **Modificando Arrays**

- **Removendo um elemento:**
    
    ```bash
    unset IP_ADDRESSES[1]
    ```
    
- **Substituindo um valor:**
    
    ```bash
    IP_ADDRESSES[0]="192.168.1.10"
    ```
    

---

### **Streams**

Bash utiliza três tipos de **streams**:

1. **Entrada padrão (stdin)**: dados enviados para o programa.
2. **Saída padrão (stdout)**: dados exibidos pelo programa.
3. **Erro padrão (stderr)**: erros gerados pelo programa.

### **Redirecionando Streams**

- Enviar saída para um arquivo:
    
    ```bash
    echo "Hello World!" > output.txt
    ```
    
- Anexar saída a um arquivo:
    
    ```bash
    echo "Goodbye!" >> output.txt
    ```
    
- Redirecionar stdout e stderr para arquivos separados:
    
    ```bash
    ls -l / 1> stdout.txt 2> stderr.txt
    ```
    

### **Pipes**

Um **pipe** (`|`) conecta a saída de um comando à entrada de outro:

```bash
ls -l / | grep "bin"
```

Saída:

```python
lrwxrwxrwx   1 root root          7 [data] bin -> usr/bin
```

---

### **Argumentos Posicionais**

Bash aceita argumentos que podem ser passados na linha de comando. Esses argumentos são acessados por variáveis especiais:

- `$0`: Nome do script.
- `$1`, `$2`: Primeiro e segundo argumentos.
- `$@`: Todos os argumentos.
- `$#`: Número total de argumentos.

### **Exemplo de Uso**

Script para executar **ping** em um endereço:

```bash
#!/bin/bash
TARGET="${1}"
echo "Pingando o alvo: ${TARGET}"
ping "${TARGET}"
```

Execute o script com:

```bash
./ping_script.sh 192.168.1.1
```

### **Prompt de Entrada (Input Prompting)**

Alguns scripts não recebem argumentos ao serem executados, mas podem solicitar informações do usuário de maneira interativa, utilizando o comando `read`. Isso é útil, por exemplo, para capturar dados durante a execução.

### **Exemplo**

Um script que solicita o nome e sobrenome do usuário:

```bash
#!/bin/bash

echo "Qual é o seu primeiro nome?"
read -r firstname

echo "Qual é o seu sobrenome?"
read -r lastname

echo "Seu nome é ${firstname} e seu sobrenome é ${lastname}"

```

**Execução**:

```bash
bash
CopyEdit
$ ./input_prompting.sh
Qual é o seu primeiro nome?
Gabriel
Qual é o seu sobrenome?
Domingues
Seu nome é Gabriel e seu sobrenome é Domingues

```

---

### **Códigos de Saída (Exit Codes)**

Os comandos Bash retornam **códigos de saída** que indicam se a execução foi bem-sucedida:

- **0**: Sucesso.
- **1**: Falha genérica.
- **126**: Comando encontrado, mas não executável.
- **127**: Comando não encontrado.

### **Verificando Códigos de Saída**

Exemplo:

```bash
#!/bin/bash

ls -l > /dev/null
echo "O código de saída do comando ls foi: $?"

lzl 2> /dev/null
echo "O código de saída do comando inexistente foi: $?"
```

**Execução**:

```bash
$ ./exit_codes.sh
O código de saída do comando ls foi: 0
O código de saída do comando inexistente foi: 127
```

### **Definindo um Código de Saída**

Você pode definir um código de saída para o script usando o comando `exit`:

```bash
#!/bin/bash
echo "Saindo com código 223"
exit 223
```

**Execução**:

```bash
$ ./set_exit_code.sh
Saindo com código 223
$ echo $?
223
```

---

### **Redirecionadores (Redirection Operators)**

Os streams padrão (stdout, stderr e stdin) podem ser redirecionados.

### **Principais Operadores**

- `>`: Redireciona a saída padrão para um arquivo (sobrescreve).
- `>>`: Redireciona a saída padrão para um arquivo (anexa).
- `&>`: Redireciona stdout e stderr para um arquivo.
- `|`: Envia a saída de um comando como entrada de outro.

### **Exemplos**

1. Redirecionar saída padrão para um arquivo:
    
    ```bash
    echo "Hello World!" > output.txt
    ```
    
2. Redirecionar saída e erros para um arquivo:
    
    ```bash
    ls /nonexistent &> errors.log
    ```
    
3. Usar `pipe` para conectar comandos:
    
    ```bash
    ls -l | grep "file"
    ```
    
4. Usar **heredoc** (`<<`) para múltiplas linhas:
    
    ```bash
    cat << EOF
    Linha 1
    Linha 2
    EOF
    ```
    

---

### **Operadores de Controle**

Bash possui operadores que controlam a execução de comandos.

### **Principais Operadores**

- `&`: Envia um comando para o plano de fundo.
- `&&`: Executa o próximo comando somente se o anterior for bem-sucedido.
- `||`: Executa o próximo comando somente se o anterior falhar.
- `;`: Executa comandos em sequência, independentemente do status.
- `|`: Redireciona saída como entrada de outro comando.

### **Exemplo**

Enviar um comando para o plano de fundo:

```bash
#!/bin/bash

echo "Dormindo por 10 segundos..."
sleep 10 &
echo "Comando em execução em segundo plano."
```

Executar comandos condicionalmente:

```bash
ls existing_file && echo "Arquivo encontrado"
ls non_existing_file || echo "Arquivo não encontrado"
```

---

### **Resumo**

Você agora conhece os fundamentos de Bash, incluindo:

- Configuração do ambiente e execução de comandos.
- Uso de variáveis, arrays e argumentos posicionais.
- Redirecionamento e operadores de controle.
- Como criar scripts com entradas interativas e tratamento de saída.

### **Exercício 1: Registrando Seu Nome e a Data**

O objetivo deste exercício é criar um script Bash que realize as seguintes ações:

1. **Aceitar dois argumentos na linha de comando** e atribuí-los a variáveis:
    - O primeiro argumento será o **primeiro nome**.
    - O segundo argumento será o **sobrenome**.
2. **Criar um novo arquivo chamado `output.txt`.**
3. **Escrever a data atual no arquivo `output.txt`**:
    - Use o comando `date`.
    - (Bônus: Formate a data no formato **DD-MM-YYYY**).
4. **Escrever seu nome completo no arquivo `output.txt`.**
5. **Criar uma cópia de backup do arquivo `output.txt`,** chamada `backup.txt`.
6. **Exibir o conteúdo de `output.txt` no terminal.**

---

### **Solução**

Segue o exemplo de como o script pode ser implementado:

```bash
#!/bin/bash

# Verifica se dois argumentos foram passados
if [ "$#" -ne 2 ]; then
    echo "Uso: $0 <primeiro_nome> <sobrenome>"
    exit 1
fi

# Atribui os argumentos a variáveis
primeiro_nome="$1"
sobrenome="$2"

# Cria o arquivo e escreve a data atual
date +"%d-%m-%Y" > output.txt

# Adiciona o nome completo ao arquivo
echo "${primeiro_nome} ${sobrenome}" >> output.txt

# Cria uma cópia de backup
cp output.txt backup.txt

# Exibe o conteúdo de output.txt no terminal
cat output.txt
```

---

### **Execução**

Salve o script como `registrar_nome.sh` e execute-o no terminal com os argumentos desejados:

```bash
$ chmod u+x registrar_nome.sh
$ ./registrar_nome.sh Gabriel Domingues
```

**Saída esperada no terminal:**

```bash
22-01-2025
Gabriel Domingues
```

---

### **Explicação do Código**

1. **Verificação de argumentos**:
    - O script verifica se dois argumentos foram fornecidos. Caso contrário, exibe uma mensagem de uso e sai com um código de erro.
2. **Uso do comando `date`**:
    - O comando `date +"%d-%m-%Y"` formata a data como **DD-MM-YYYY**.
3. **Escrita no arquivo `output.txt`**:
    - A data e o nome completo são adicionados ao arquivo.
4. **Criação de backup**:
    - O comando `cp` cria uma cópia chamada `backup.txt`.
5. **Exibição do conteúdo**:
    - O comando `cat` exibe o conteúdo de `output.txt` diretamente no terminal.
