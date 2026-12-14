# Manage directories and files

**Criando e Modificando Diretórios**

---

**`mkdir` - Criar Diretório**

- O comando **`mkdir`** cria um novo diretório.
- **Uso:**
    - Pode fornecer o caminho absoluto (a partir da raiz) ou relativo (a partir do diretório atual).
    - Exemplo: **`mkdir /home/analyst/logs/network`** ou **`mkdir network`** (se já estiver em **`/home/analyst/logs`**).

**Dica Profissional:** Use **`ls`** para confirmar a adição do novo diretório.

---

**`rmdir` - Remover Diretório**

- O comando **`rmdir`** remove um diretório.
- **Exemplo:**
    - **`rmdir /home/analyst/logs/network`** remove esse diretório vazio.

**Nota:** O **`rmdir`** não pode excluir diretórios com arquivos ou subdiretórios dentro.

---

**Criando e Modificando Arquivos**

- **`touch` e `rm`:**
    - **`touch`** cria um novo arquivo sem conteúdo.
    - **`rm`** remove um arquivo.
    - **Uso:**
        - Exemplo: **`touch permissions.txt`** cria um novo arquivo em **`/home/analyst/reports`**.
        - **`rm permissions.txt`** remove o arquivo criado.
    
    **Dica Profissional:** Verifique com **`ls`** se **`permissions.txt`** foi criado ou removido.
    
- **`mv` e `cp`:**
    - **`mv`** move um arquivo ou diretório para uma nova localização.
    - **`cp`** copia um arquivo ou diretório para uma nova localização.
    - **Uso:**
        - Exemplo: **`mv permissions.txt /home/analyst/logs`** move o arquivo.
        - **`cp permissions.txt /home/analyst/logs`** copia o arquivo.
    
    **Nota:** **`mv`** também pode ser usado para renomear arquivos.
    

---

**Editor de Texto `nano`**

- **`nano`** é um editor de texto de linha de comando disponível por padrão em muitas distribuições Linux.
- **Uso:**
    - Para abrir um arquivo existente: **`nano nome_do_arquivo`**.
    - Para criar um novo arquivo: **`nano novo_arquivo.txt`**.
- **Salvar e Sair do `nano`:**
    - Use Ctrl + O para salvar e Ctrl + X para sair.

**Nota:** Vim e Emacs são outros editores de texto de linha de comando populares.

---

**Redirecionamento de Saída Padrão**

- Além do redirecionamento usando o caractere de pipe (**`|`**), você pode usar os operadores de maior (**`>`**) e dois maiores (**`>>`**) para redirecionar a saída padrão.
- **Com `echo`:**
    - **`>`** sobrescreve um arquivo existente.
    - **`>>`** adiciona conteúdo ao final do arquivo.
    - Exemplo: **`echo "última data de atualização" >> permissions.txt`** adiciona a string ao conteúdo do arquivo.

**Nota:** Ambos os operadores criarão um novo arquivo se não existir com o nome especificado.

---

**Principais Conclusões**

- Saber gerenciar o sistema de arquivos no Linux é uma habilidade importante para analistas de segurança.
- Comandos úteis incluem: **`mkdir`**, **`rmdir`**, **`touch`**, **`rm`**, **`mv`**, e **`cp`**.
- Para escrever em arquivos, analistas de segurança podem usar o editor de texto **`nano`** ou os operadores **`>`** e **`>>`**.