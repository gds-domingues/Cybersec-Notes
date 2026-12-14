# Permission commands

**Anteriormente, você explorou as permissões de arquivo e os comandos que pode usar para exibi-las e modificá-las. Nesta leitura, você revisará esses conceitos e também se concentrará em um exemplo de como esses comandos trabalham juntos ao colocar o princípio do mínimo privilégio em prática.**

**Leitura de Permissões**

1. **Representação de Permissões no Linux:**
    - As permissões no Linux são representadas por uma cadeia de 10 caracteres.
2. **Tipos de Permissões:**
    - **Leitura (`read`):**
        - Para arquivos: capacidade de ler o conteúdo do arquivo.
        - Para diretórios: capacidade de ler todo o conteúdo no diretório, incluindo arquivos e subdiretórios.
    - **Escrita (`write`):**
        - Para arquivos: capacidade de fazer modificações no conteúdo do arquivo.
        - Para diretórios: capacidade de criar novos arquivos no diretório.
    - **Execução (`execute`):**
        - Para arquivos: capacidade de executar o arquivo se for um programa.
        - Para diretórios: capacidade de entrar no diretório e acessar seus arquivos.
3. **Proprietários de Permissões:**
    - **Usuário (`user`):**
        - O proprietário do arquivo.
    - **Grupo (`group`):**
        - Um grupo maior do qual o proprietário faz parte.
    - **Outros (`other`):**
        - Todos os outros usuários no sistema.
4. **Cadeia de 10 Caracteres:**
    - Cada caractere na cadeia de 10 caracteres fornece informações diferentes sobre essas permissões.
5. **Tabela de Descrição de Caracteres:**
    
    
    | **Caractere** | **Significado** |
    | --- | --- |
    | 1 | Tipo de arquivo |
    | 2-4 | Permissões do proprietário |
    | 5-7 | Permissões do grupo |
    | 8-10 | Permissões de outros |
    - **Tipo de Arquivo (`Type`):**
        - Representa se o item é um arquivo, diretório ou outro tipo.
    - **Permissões do Proprietário, Grupo e Outros:**
        - Cada grupo de três caracteres indica as permissões para o proprietário, grupo e outros, respectivamente.

| **Character** | **Example** | **Meaning** |
| --- | --- | --- |
| 1st | **d**rwxrwxrwx | file type
• **d** for directory
• **-** for a regular file |
| 2nd | d**r**wxrwxrwx | read permissions for the user
• **r** if the user has read permissions
• **-** if the user lacks read permissions |
| 3rd | dr**w**xrwxrwx | write permissions for the user
• **w** if the user has write permissions
• **-** if the user lacks write permissions |
| 4th | drw**x**rwxrwx | execute permissions for the user
• **x** if the user has execute permissions
• **-** if the user lacks execute permissions |
| 5th | drwx**r**wxrwx | read permissions for the group
• **r** if the group has read permissions
• **-** if the group lacks read permissions |
| 6th | drwxr**w**xrwx | write permissions for the group
• **w** if the group has write permissions
• **-** if the group lacks write permissions |
| 7th | drwxrw**x**rwx | execute permissions for the group
• **x** if the group has execute permissions
• **-** if the group lacks execute permissions |
| 8th | drwxrwx**r**wx | read permissions for other
• **r** if the other owner type has read permissions
• **-** if the other owner type lacks read permissions |
| 9th | drwxrwxr**w**x | write permissions for other
• **w** if the other owner type has write permissions
• **-** if the other owner type lacks write permissions |
| 10th | drwxrwxrw**x** | execute permissions for other
• **x** if the other owner type has execute permissions
• **-** if the other owner type lacks execute permissions |

**Explorando Permissões Existentes**

1. **Usando o Comando `ls`:**
    - O comando **`ls`** permite investigar quem possui permissões em arquivos e diretórios.
    - Anteriormente, aprendeu-se que o **`ls`** exibe os nomes dos arquivos nos diretórios no diretório de trabalho atual.
2. **Opções Adicionais do `ls` para Analistas de Segurança:**
    - **`ls -a`**: Exibe arquivos ocultos que começam com um ponto (.).
    - **`ls -l`**: Exibe permissões de arquivos e diretórios, além de outras informações como nome do proprietário, grupo, tamanho do arquivo e tempo da última modificação.
    - **`ls -la`**: Exibe permissões de arquivos e diretórios, incluindo arquivos ocultos; uma combinação das duas opções anteriores.

---

**Alterando Permissões**

1. **Princípio do Mínimo Privilégio:**
    - O princípio do mínimo privilégio envolve conceder apenas o acesso mínimo e autorização necessários para concluir uma tarefa ou função.
    - Usuários não devem ter privilégios além do necessário para evitar riscos de segurança.
2. **Comando `chmod`:**
    - O comando **`chmod`** ajuda a gerenciar essa autorização, alterando permissões em arquivos e diretórios.
    - Requer dois argumentos: o primeiro indica como alterar as permissões, e o segundo indica o arquivo ou diretório alvo.
3. **Uso do `chmod`:**
    - Exemplo: O seguinte comando adicionaria todas as permissões a **`login_sessions.txt`**:
        
        ```bash
        bashCopy code
        chmod u+rwx,g+rwx,o+rwx login_sessions.txt
        
        ```
        
    - Para remover todas as permissões, você poderia usar:
        
        ```bash
        bashCopy code
        chmod u-rwx,g-rwx,o-rwx login_sessions.txt
        
        ```
        
4. **Atribuição Direta com o Sinal de Igual (=):**
    - Usar o sinal de igual (=) no primeiro argumento do **`chmod`** atribui as permissões exatamente como especificado.
    - Exemplo: O seguinte comando definiria permissões de leitura para **`login_sessions.txt`** para usuário, grupo e outros:
        
        ```bash
        bashCopy code
        chmod u=r,g=r,o=r login_sessions.txt
        
        ```
        
    - Esse comando sobrescreve permissões existentes.
5. **Tabela de Descrição de Caracteres em `chmod`:**
    
    
    | **Caractere** | **Significado** |
    | --- | --- |
    | u | Proprietário (usuário) |
    | g | Grupo |
    | o | Outros |
    | + | Adicionar permissão |
    | - | Remover permissão |
    | = | Atribuir permissão exata |
    | r | Permissão de leitura |
    | w | Permissão de escrita |
    | x | Permissão de execução |
    
    **O Princípio do Mínimo Privilégio em Ação**
    
    1. **Cenário do Analista de Segurança:**
        - Como analista de segurança, você pode se deparar com uma situação como esta: Existe um arquivo chamado **`bonuses.txt`** dentro de um diretório chamado **`compensation`**. O proprietário deste arquivo é um membro do departamento de Recursos Humanos com o nome de usuário **`hrrep1`**. Foi decidido que **`hrrep1`** precisa de acesso a este arquivo. No entanto, como este arquivo contém informações confidenciais, mais ninguém no grupo **`hr`** precisa de acesso.
    2. **Verificação de Permissões com `ls -l`:**
        - Você executa **`ls -l`** para verificar as permissões dos arquivos no diretório **`compensation`** e descobre que as permissões para **`bonuses.txt`** são **`rw-rw----`**. As permissões de leitura e escrita do grupo não estão alinhadas com o princípio do mínimo privilégio.
    3. **Correção com `chmod`:**
        - Para remediar a situação, você utiliza **`chmod g-rw bonuses.txt`**. Agora, apenas o usuário que precisa acessar este arquivo para desempenhar suas responsabilidades de trabalho pode fazê-lo.
    
    ---
    
    **Principais Conclusões:**
    
    - A gestão de permissões de diretórios e arquivos pode ser parte do trabalho de um analista de segurança.
    - O uso de **`ls`** com as opções **`l`** e **`la`** permite investigar permissões de diretórios e arquivos.
    - O **`chmod`** possibilita a alteração das permissões do usuário, garantindo que estejam alinhadas com o princípio do mínimo privilégio.