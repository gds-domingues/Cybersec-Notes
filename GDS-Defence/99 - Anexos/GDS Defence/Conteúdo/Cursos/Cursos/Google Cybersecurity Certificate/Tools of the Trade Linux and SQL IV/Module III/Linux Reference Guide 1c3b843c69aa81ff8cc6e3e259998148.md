# Linux Reference Guide

1. **Comandos para Navegação:**
    - **cd (Change Directory):**
        - Navega entre diretórios.
        - **`cd reports`**: Navega do diretório de trabalho atual para seu subdiretório chamado reports.
        - **`cd /home/analyst/reports`**: Navega para o diretório reports; o caminho completo é necessário quando reports não é um subdiretório do diretório de trabalho atual.
        - **`cd ..`**: Navega para o diretório que está um nível acima do diretório de trabalho atual.
    - **ls (List):**
        - Exibe os nomes de arquivos e diretórios.
        - **`ls`**: Exibe os nomes de arquivos e diretórios no diretório de trabalho atual.
        - **`ls /home/analyst/reports`**: Exibe os nomes de arquivos e diretórios no diretório reports; fornecer um argumento que especifica o caminho para um diretório é necessário para exibir o conteúdo de um diretório que não seja o diretório de trabalho atual do usuário.
        - **`ls -a`**: Exibe arquivos ocultos ao exibir os nomes de arquivos e diretórios dentro do diretório de trabalho atual.
        - **`ls -l`**: Exibe permissões para arquivos e diretórios no diretório de trabalho atual; também exibe outras informações adicionais, incluindo nome do proprietário, grupo, tamanho do arquivo e o horário da última modificação.
        - **`ls -la`**: Exibe permissões para arquivos e diretórios no diretório de trabalho atual, incluindo arquivos ocultos; também exibe outras informações adicionais, como nome do proprietário, grupo, tamanho do arquivo e o horário da última modificação.
    - **pwd (Print Working Directory):**
        - Imprime o diretório de trabalho na tela.
        - **`pwd`**: Imprime o diretório de trabalho na tela, por exemplo, /home/analyst.
    - **whoami:**
        - Retorna o nome de usuário do usuário atual.
        - **`whoami`**: Retorna o nome de usuário do usuário atual, como analyst ou fgarcia.
2. **Leitura de Arquivos:**
    - **cat:**
        - Exibe o conteúdo de um arquivo.
        - **`cat updates.txt`**: Exibe o conteúdo do arquivo updates.txt.
    - **head:**
        - Exibe apenas o início de um arquivo, por padrão 10 linhas.
        - **`head updates.txt`**: Exibe apenas as primeiras 10 linhas do arquivo updates.txt.
        - **`head -n 5 updates.txt`**: Exibe apenas as primeiras cinco linhas do arquivo updates.txt; a opção -n permite que os usuários especifiquem o número de linhas a serem retornadas.
    - **less:**
        - Retorna o conteúdo de um arquivo uma página de cada vez.
        - **`less updates.txt`**: Retorna o conteúdo de updates.txt uma página de cada vez; o comando less altera a janela do terminal para um display que permite que os usuários se movam facilmente para frente e para trás através do conteúdo.
    - **tail:**
        - Exibe apenas o final de um arquivo, por padrão, 10 linhas.
        - **`tail updates.txt`**: Exibe apenas as últimas 10 linhas do arquivo updates.txt.
        - **`tail -n 5 updates.txt`**: Retorna apenas as últimas cinco linhas do arquivo updates.txt; a opção -n permite que os usuários especifiquem o número de linhas a serem retornadas.
3. **Gerenciamento do Sistema de Arquivos:**
    - **cp (Copy):**
        - Copia um arquivo ou diretório para uma nova localização.
        - **`cp permissions.txt /home/analyst/logs`**: Copia o arquivo permissions.txt do diretório de trabalho atual para o diretório logs.
    - **mkdir (Make Directory):**
        - Cria um novo diretório.
        - **`mkdir network`**: Cria um novo diretório chamado network no diretório de trabalho atual.
        - **`mkdir /home/analyst/logs network`**: Cria um novo diretório chamado network no diretório logs; o caminho completo é necessário quando logs não é um subdiretório do diretório atual.
    - **mv (Move):**
        - Move um arquivo ou diretório para uma nova localização; o arquivo também é removido da localização anterior.
        - **`mv permissions.txt /home/analyst/logs`**: Move o arquivo permissions.txt do diretório de trabalho atual para o diretório logs.
        - **`mv permissions.txt perm.txt`**: Move o arquivo permissions.txt do diretório de trabalho atual para o novo nome de arquivo perm.txt no diretório de trabalho atual; isso resulta em renomear o arquivo permissions.txt como perm.txt.
    - **nano:**
        - Abre ou cria um arquivo no editor de linha de comando nano.
        - **`nano permissions.txt`**: Abre o arquivo permissions.txt existente no editor de arquivos nano, ou cria o arquivo permissions.txt no editor de arquivos nano se ele ainda não existir no diretório de trabalho atual.
    - **rm (Remove):**
        - Remove ou exclui um arquivo.
        - **`rm permissions.txt`**: Remove o arquivo permissions.txt do diretório de trabalho atual.
        - **`rm home/analyst/reports/permissions.txt`**: Remove o arquivo permissions.txt do diretório reports; o caminho completo é necessário se o diretório de trabalho atual do usuário não for reports.
    - **rmdir:**
        - Remove ou exclui um diretório; só remove diretórios se estiverem vazios.
        - **`rmdir network`**: Remove o subdiretório vazio network do diretório de trabalho atual do sistema de arquivos.
        - **`rmdir /home/analyst/logs/network`**: Remove o diretório network vazio do sistema de arquivos; o caminho completo é necessário quando network não é um subdiretório do diretório atual.
    - **touch:**
        - Cria um novo arquivo.
        - **`touch permissions.txt`**: Cria um novo arquivo chamado permissions.txt no diretório de trabalho atual.
        - **`touch /home/analyst/reports/permissions.txt`**: Cria um novo arquivo chamado permissions.txt no diretório reports; o caminho completo é necessário se o usuário quiser criar permissions.txt em qualquer diretório que não seja o diretório de trabalho atual.
4. **Filtragem de Conteúdo:**
    - **find:**
        - Procura por diretórios e arquivos que atendem a critérios específicos.
        - **`find /home/analyst/projects`**: Procura por todos os arquivos a partir do diretório projects.
        - **`find /home/analyst/projects -name "*log*"`**: Procura por todos os arquivos no diretório projects que contenham a palavra log no nome do arquivo; a opção -name procura por uma string específica e diferencia maiúsculas de minúsculas; o * wildcard representa zero ou mais caracteres desconhecidos.
        - **`find /home/analyst/projects -iname "*log*"`**: Procura por todos os arquivos no diretório projects que contenham a palavra log no nome do arquivo; a opção -iname procura por uma string específica e não diferencia maiúsculas de minúsculas; o * wildcard representa zero ou mais caracteres desconhecidos.
        - **`find /home/analyst/projects -mtime -3`**: Procura por todos os arquivos no diretório projects que foram modificados nos últimos três dias; a opção -mtime baseia sua busca em arquivos ou diretórios que foram modificados em dias.
        - **`find /home/analyst/projects -mmin -15`**: Procura por todos os arquivos no diretório projects que foram modificados nos últimos 15 minutos; a opção -mmin baseia sua busca em arquivos ou diretórios que foram modificados em minutos.
    - **grep:**
        - Procura em um arquivo especificado e retorna todas as linhas no arquivo que contêm uma string específica.
        - **`grep OS updates.txt`**: Procura no arquivo updates.txt e retorna todas as linhas que contêm a string OS.
    - **| (Piping):**
        - Envia a saída padrão de um comando como entrada padrão para outro comando para processamento adicional; acessado usando o caractere de pipe (|).
        - **`ls /home/analyst/reports | grep users`**: Redireciona a saída padrão de ls /home/analyst/reports para ser a entrada padrão para o comando grep users, significando que grep users identifica arquivos e subdiretórios no diretório /home/analyst/reports que contenham a string users em seus nomes de arquivo.
5. **Gerenciamento de Usuários e Suas Permissões:**
    - **chmod (Change Mode):**
        - Altera as permissões de arquivos e diretórios.
        - **`chmod u+rwx,g+rwx,o+rwx login_sessions.txt`**: Altera as permissões do usuário (u), grupo (g) e outros (o) para adicionar (+) permissões de leitura (r), gravação (w) e execução (x) para o arquivo login_sessions.txt.
        - **`chmod g-rw bonuses.txt`**: Altera as permissões do grupo (g) para remover (-) as permissões de leitura (r) e gravação (w) para o arquivo bonuses.txt.
        - **`chmod u=r,g=r,o=r login_sessions.txt`**: Altera as permissões do usuário (u), grupo (g) e outros (o) para atribuir (=) permissões de leitura (r) para o arquivo login_sessions.txt.
    - **chown (Change Owner):**
        - Altera a propriedade de um arquivo ou diretório; usado com sudo.
        - **`sudo chown fgarcia access.txt`**: Altera o proprietário do usuário do arquivo access.txt para fgarcia.
        - **`sudo chown :security access.txt`**: Altera o proprietário do grupo do arquivo access.txt para security; dois-pontos (:) devem ser inseridos antes do nome do grupo.
    - **groupdel:**
        - Exclui um grupo do sistema; usado com sudo.
        - **`sudo groupdel accounting`**: Exclui accounting como um grupo.
    - **sudo (Superuser Do):**
        - Concede temporariamente permissões elevadas a usuários específicos; os usuários devem estar em um arquivo sudoers para ter acesso ao sudo.
        - **`sudo useradd fgarcia`**: Concede permissões elevadas ao usuário que está executando este comando, permitindo que esse usuário use o comando useradd para adicionar fgarcia como um novo usuário ao sistema.
    - **useradd:**
        - Adiciona um usuário ao sistema; usado com sudo.
        - **`sudo useradd fgarcia`**: Adiciona fgarcia como um novo usuário ao sistema.
        - **`sudo useradd -g security fgarcia`**: Adiciona fgarcia como um novo usuário e usa a opção -g para definir seu grupo primário como security.
        - **`sudo useradd -G finance,admin fgarcia`**: Adiciona fgarcia como um novo usuário e usa a opção -G para adicioná-lo aos grupos suplementares de finance e admin.
    - **userdel:**
        - Exclui um usuário do sistema; usado com sudo.
        - **`sudo userdel fgarcia`**: Exclui fgarcia como um usuário.
        - **`sudo userdel -r fgarcia`**: Exclui fgarcia como um usuário e exclui todos os arquivos em seu diretório home.
        
        **Gerenciar Usuários no Linux**
        
        1. **Adicionar Usuário:**
            - **`useradd`:** Adiciona um usuário ao sistema; utilizado com sudo.
                - **`sudo useradd fgarcia`**: Adiciona fgarcia como novo usuário ao sistema.
                - **`sudo useradd -g security fgarcia`**: Adiciona fgarcia como novo usuário e utiliza a opção -g para definir seu grupo principal como security.
                - **`sudo useradd -G finance,admin fgarcia`**: Adiciona fgarcia como novo usuário e utiliza a opção -G para adicioná-lo aos grupos suplementares finance e admin.
        2. **Remover Usuário:**
            - **`userdel`:** Exclui um usuário do sistema; utilizado com sudo.
                - **`sudo userdel fgarcia`**: Exclui fgarcia como usuário.
                - **`sudo userdel -r fgarcia`**: Exclui fgarcia como usuário e remove todos os arquivos em seu diretório home.
        3. **Modificar Conta de Usuário:**
            - **`usermod`:** Modifica contas de usuário existentes; utilizado com sudo.
                - **`sudo usermod -g executive fgarcia`**: Utiliza a opção -g para alterar o grupo principal do usuário fgarcia para executive.
                - **`sudo usermod -G accounting fgarcia`**: Utiliza a opção -G para substituir quaisquer grupos suplementares em que fgarcia está pelo grupo suplementar accounting, removendo todos os outros grupos suplementares.
                - **`sudo usermod -a -G marketing fgarcia`**: Utiliza as opções -a -G para adicionar o usuário fgarcia ao grupo suplementar marketing, sem remover fgarcia de outros grupos suplementares.
                - **`sudo usermod -d /home/garcia_f fgarcia`**: Utiliza a opção -d para alterar o diretório home do usuário fgarcia para /home/garcia_f.
                - **`sudo usermod -L fgarcia`**: Utiliza a opção -L para bloquear a conta do usuário fgarcia, impedindo o login.
                - **`sudo usermod -l garcia_f fgarcia`**: Utiliza a opção -l para alterar o nome de login do usuário fgarcia para garcia_f.
        
        **Obter Ajuda no Linux**
        
        1. **Comandos de Ajuda:**
            - **`apropos`:** Busca descrições de página manual para uma string especificada.
                - **`apropos password`**: Retorna as páginas man de comandos que contêm a palavra-chave password.
                - **`apropos -a graph editor`**: Retorna as páginas man de comandos que contêm as palavras-chave graph e editor; a opção -a especifica retornar apenas comandos que contenham todas as strings especificadas.
            - **`man`:** Exibe informações sobre outros comandos e como eles funcionam; a saída é chamada de "man page" (página manual).
                - **`man chown`**: Exibe informações detalhadas sobre o comando chown e como ele funciona.
            - **`whatis`:** Exibe uma descrição de um comando em uma única linha.
                - **`whatis nano`**: Exibe a descrição de nano em uma única linha.