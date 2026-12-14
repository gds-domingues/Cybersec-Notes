# Capítulo 5

Tags: Controlando Permissões de Arquivos e Diretórios
Capítulo: 5

### Capítulo 5: Controlando Permissões de Arquivos e Diretórios

Controlar as permissões de arquivos e diretórios é crucial em um sistema Linux para garantir a segurança de seus arquivos e impedir acessos indesejados. No Linux, cada arquivo e diretório tem um proprietário, e esse proprietário controla quem pode ler, escrever ou executar o arquivo. Vamos ver como definir e modificar essas permissões neste capítulo.

### Visualizando Permissões de Arquivos

Use o comando `ls -l` para visualizar as permissões de um arquivo ou diretório. A saída será algo assim:

```bash
kali > ls -l /etc/passwd
-rw-r--r-- 1 root root 2522 Apr 16 12:34 /etc/passwd
```

Isso indica as permissões para o arquivo `passwd`, como mostrado na **Figura 5-1**.

**Figura 5-1**: Permissões exibidas com o comando `ls -l`.

### Entendendo as Permissões

As permissões no Linux são representadas por uma combinação de letras e números. Elas seguem o padrão: **rwxr-xr-x**. Vamos decompô-las:

- **r**: Permissão de leitura (read).
- **w**: Permissão de escrita (write).
- **x**: Permissão de execução (execute).

Essas permissões são divididas em três grupos:

1. **Proprietário**: As primeiras três letras.
2. **Grupo**: As três letras do meio.
3. **Outros**: As três últimas letras.

### Modificando Permissões com chmod

Para modificar as permissões de um arquivo ou diretório, usamos o comando `chmod`. Por exemplo, para adicionar permissão de execução a um arquivo para o proprietário, usamos:

```bash
kali > chmod u+x script.sh
```

Isso concederá ao proprietário a permissão de execução para o arquivo `script.sh`. A saída será atualizada como visto na **Figura 5-2**.

**Figura 5-2**: Modificação de permissões com o comando `chmod`.

### Mudando o Proprietário de um Arquivo

Use o comando `chown` para mudar o proprietário de um arquivo ou diretório:

```bash
kali > chown novo_proprietario arquivo.txt
```