---
tipo: curso
notion_id: 1c3b843c69aa81ff8cc6e3e259998148
fonte_url: https://app.notion.com/p/1c3b843c69aa81ff8cc6e3e259998148
titulo_original: Linux Reference Guide
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
- Google Cybersecurity Certificate
- 'Tools of the Trade: Linux and SQL IV'
- Module III
tags_originais: []
ultima_edicao_origem: '2025-03-27T17:39:00.847Z'
tags:
- area/engenharia-de-deteccao-e-threat-hunting
- tipo/curso
- origem/gds-defence
- tecnologia/linux
- estudo/aula
- tema/sistemas-operacionais
estado_importacao: integral
cobertura_conteudo: completa
responsavel: gds_area_16
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
areas_de_origem:
- 03 - Sistemas e endpoints
papel_estudo: aula
curso: Google Cybersecurity Certificate
modulo: 04 - Linux e SQL · Módulo III
areas_relacionadas:
- area/sistemas-e-endpoints
---
# Linux Reference Guide

[[16 - Engenharia de detecção e threat hunting/Cursos/Google Cybersecurity/00 - Curso - Google Cybersecurity Certificate#04 - Linux e SQL · Módulo III|Google Cybersecurity Certificate]]  ·  [[03 - Sistemas e endpoints/Mapa - Sistemas e endpoints|Sistemas e endpoints]]

1. <b>Comandos para Navegação:</b>
   - <b>cd (Change Directory):</b>
     - Navega entre diretórios.
     - <b><code>cd reports</code></b>: Navega do diretório de trabalho atual para seu subdiretório chamado reports.
     - <b><code>cd /home/analyst/reports</code></b>: Navega para o diretório reports; o caminho completo é necessário quando reports não é um subdiretório do diretório de trabalho atual.
     - <b><code>cd ..</code></b>: Navega para o diretório que está um nível acima do diretório de trabalho atual.
   - <b>ls (List):</b>
     - Exibe os nomes de arquivos e diretórios.
     - <b><code>ls</code></b>: Exibe os nomes de arquivos e diretórios no diretório de trabalho atual.
     - <b><code>ls /home/analyst/reports</code></b>: Exibe os nomes de arquivos e diretórios no diretório reports; fornecer um argumento que especifica o caminho para um diretório é necessário para exibir o conteúdo de um diretório que não seja o diretório de trabalho atual do usuário.
     - <b><code>ls -a</code></b>: Exibe arquivos ocultos ao exibir os nomes de arquivos e diretórios dentro do diretório de trabalho atual.
     - <b><code>ls -l</code></b>: Exibe permissões para arquivos e diretórios no diretório de trabalho atual; também exibe outras informações adicionais, incluindo nome do proprietário, grupo, tamanho do arquivo e o horário da última modificação.
     - <b><code>ls -la</code></b>: Exibe permissões para arquivos e diretórios no diretório de trabalho atual, incluindo arquivos ocultos; também exibe outras informações adicionais, como nome do proprietário, grupo, tamanho do arquivo e o horário da última modificação.
   - <b>pwd (Print Working Directory):</b>
     - Imprime o diretório de trabalho na tela.
     - <b><code>pwd</code></b>: Imprime o diretório de trabalho na tela, por exemplo, /home/analyst.
   - <b>whoami:</b>
     - Retorna o nome de usuário do usuário atual.
     - <b><code>whoami</code></b>: Retorna o nome de usuário do usuário atual, como analyst ou fgarcia.
2. <b>Leitura de Arquivos:</b>
   - <b>cat:</b>
     - Exibe o conteúdo de um arquivo.
     - <b><code>cat updates.txt</code></b>: Exibe o conteúdo do arquivo updates.txt.
   - <b>head:</b>
     - Exibe apenas o início de um arquivo, por padrão 10 linhas.
     - <b><code>head updates.txt</code></b>: Exibe apenas as primeiras 10 linhas do arquivo updates.txt.
     - <b><code>head -n 5 updates.txt</code></b>: Exibe apenas as primeiras cinco linhas do arquivo updates.txt; a opção -n permite que os usuários especifiquem o número de linhas a serem retornadas.
   - <b>less:</b>
     - Retorna o conteúdo de um arquivo uma página de cada vez.
     - <b><code>less updates.txt</code></b>: Retorna o conteúdo de updates.txt uma página de cada vez; o comando less altera a janela do terminal para um display que permite que os usuários se movam facilmente para frente e para trás através do conteúdo.
   - <b>tail:</b>
     - Exibe apenas o final de um arquivo, por padrão, 10 linhas.
     - <b><code>tail updates.txt</code></b>: Exibe apenas as últimas 10 linhas do arquivo updates.txt.
     - <b><code>tail -n 5 updates.txt</code></b>: Retorna apenas as últimas cinco linhas do arquivo updates.txt; a opção -n permite que os usuários especifiquem o número de linhas a serem retornadas.
3. <b>Gerenciamento do Sistema de Arquivos:</b>
   - <b>cp (Copy):</b>
     - Copia um arquivo ou diretório para uma nova localização.
     - <b><code>cp permissions.txt /home/analyst/logs</code></b>: Copia o arquivo permissions.txt do diretório de trabalho atual para o diretório logs.
   - <b>mkdir (Make Directory):</b>
     - Cria um novo diretório.
     - <b><code>mkdir network</code></b>: Cria um novo diretório chamado network no diretório de trabalho atual.
     - <b><code>mkdir /home/analyst/logs network</code></b>: Cria um novo diretório chamado network no diretório logs; o caminho completo é necessário quando logs não é um subdiretório do diretório atual.
   - <b>mv (Move):</b>
     - Move um arquivo ou diretório para uma nova localização; o arquivo também é removido da localização anterior.
     - <b><code>mv permissions.txt /home/analyst/logs</code></b>: Move o arquivo permissions.txt do diretório de trabalho atual para o diretório logs.
     - <b><code>mv permissions.txt perm.txt</code></b>: Move o arquivo permissions.txt do diretório de trabalho atual para o novo nome de arquivo perm.txt no diretório de trabalho atual; isso resulta em renomear o arquivo permissions.txt como perm.txt.
   - <b>nano:</b>
     - Abre ou cria um arquivo no editor de linha de comando nano.
     - <b><code>nano permissions.txt</code></b>: Abre o arquivo permissions.txt existente no editor de arquivos nano, ou cria o arquivo permissions.txt no editor de arquivos nano se ele ainda não existir no diretório de trabalho atual.
   - <b>rm (Remove):</b>
     - Remove ou exclui um arquivo.
     - <b><code>rm permissions.txt</code></b>: Remove o arquivo permissions.txt do diretório de trabalho atual.
     - <b><code>rm home/analyst/reports/permissions.txt</code></b>: Remove o arquivo permissions.txt do diretório reports; o caminho completo é necessário se o diretório de trabalho atual do usuário não for reports.
   - <b>rmdir:</b>
     - Remove ou exclui um diretório; só remove diretórios se estiverem vazios.
     - <b><code>rmdir network</code></b>: Remove o subdiretório vazio network do diretório de trabalho atual do sistema de arquivos.
     - <b><code>rmdir /home/analyst/logs/network</code></b>: Remove o diretório network vazio do sistema de arquivos; o caminho completo é necessário quando network não é um subdiretório do diretório atual.
   - <b>touch:</b>
     - Cria um novo arquivo.
     - <b><code>touch permissions.txt</code></b>: Cria um novo arquivo chamado permissions.txt no diretório de trabalho atual.
     - <b><code>touch /home/analyst/reports/permissions.txt</code></b>: Cria um novo arquivo chamado permissions.txt no diretório reports; o caminho completo é necessário se o usuário quiser criar permissions.txt em qualquer diretório que não seja o diretório de trabalho atual.
4. <b>Filtragem de Conteúdo:</b>
   - <b>find:</b>
     - Procura por diretórios e arquivos que atendem a critérios específicos.
     - <b><code>find /home/analyst/projects</code></b>: Procura por todos os arquivos a partir do diretório projects.
     - <b><code>find /home/analyst/projects -name "*log*"</code></b>: Procura por todos os arquivos no diretório projects que contenham a palavra log no nome do arquivo; a opção -name procura por uma string específica e diferencia maiúsculas de minúsculas; o \* wildcard representa zero ou mais caracteres desconhecidos.
     - <b><code>find /home/analyst/projects -iname "*log*"</code></b>: Procura por todos os arquivos no diretório projects que contenham a palavra log no nome do arquivo; a opção -iname procura por uma string específica e não diferencia maiúsculas de minúsculas; o \* wildcard representa zero ou mais caracteres desconhecidos.
     - <b><code>find /home/analyst/projects -mtime -3</code></b>: Procura por todos os arquivos no diretório projects que foram modificados nos últimos três dias; a opção -mtime baseia sua busca em arquivos ou diretórios que foram modificados em dias.
     - <b><code>find /home/analyst/projects -mmin -15</code></b>: Procura por todos os arquivos no diretório projects que foram modificados nos últimos 15 minutos; a opção -mmin baseia sua busca em arquivos ou diretórios que foram modificados em minutos.
   - <b>grep:</b>
     - Procura em um arquivo especificado e retorna todas as linhas no arquivo que contêm uma string específica.
     - <b><code>grep OS updates.txt</code></b>: Procura no arquivo updates.txt e retorna todas as linhas que contêm a string OS.
   - <b>\| (Piping):</b>
     - Envia a saída padrão de um comando como entrada padrão para outro comando para processamento adicional; acessado usando o caractere de pipe (\|).
     - <b><code>ls /home/analyst/reports | grep users</code></b>: Redireciona a saída padrão de ls /home/analyst/reports para ser a entrada padrão para o comando grep users, significando que grep users identifica arquivos e subdiretórios no diretório /home/analyst/reports que contenham a string users em seus nomes de arquivo.
5. <b>Gerenciamento de Usuários e Suas Permissões:</b>
   - <b>chmod (Change Mode):</b>
     - Altera as permissões de arquivos e diretórios.
     - <b><code>chmod u+rwx,g+rwx,o+rwx login_sessions.txt</code></b>: Altera as permissões do usuário (u), grupo (g) e outros (o) para adicionar (+) permissões de leitura (r), gravação (w) e execução (x) para o arquivo login\_sessions.txt.
     - <b><code>chmod g-rw bonuses.txt</code></b>: Altera as permissões do grupo (g) para remover (-) as permissões de leitura (r) e gravação (w) para o arquivo bonuses.txt.
     - <b><code>chmod u=r,g=r,o=r login_sessions.txt</code></b>: Altera as permissões do usuário (u), grupo (g) e outros (o) para atribuir (=) permissões de leitura (r) para o arquivo login\_sessions.txt.
   - <b>chown (Change Owner):</b>
     - Altera a propriedade de um arquivo ou diretório; usado com sudo.
     - <b><code>sudo chown fgarcia access.txt</code></b>: Altera o proprietário do usuário do arquivo access.txt para fgarcia.
     - <b><code>sudo chown :security access.txt</code></b>: Altera o proprietário do grupo do arquivo access.txt para security; dois-pontos (:) devem ser inseridos antes do nome do grupo.
   - <b>groupdel:</b>
     - Exclui um grupo do sistema; usado com sudo.
     - <b><code>sudo groupdel accounting</code></b>: Exclui accounting como um grupo.
   - <b>sudo (Superuser Do):</b>
     - Concede temporariamente permissões elevadas a usuários específicos; os usuários devem estar em um arquivo sudoers para ter acesso ao sudo.
     - <b><code>sudo useradd fgarcia</code></b>: Concede permissões elevadas ao usuário que está executando este comando, permitindo que esse usuário use o comando useradd para adicionar fgarcia como um novo usuário ao sistema.
   - <b>useradd:</b>
     - Adiciona um usuário ao sistema; usado com sudo.
     - <b><code>sudo useradd fgarcia</code></b>: Adiciona fgarcia como um novo usuário ao sistema.
     - <b><code>sudo useradd -g security fgarcia</code></b>: Adiciona fgarcia como um novo usuário e usa a opção -g para definir seu grupo primário como security.
     - <b><code>sudo useradd -G finance,admin fgarcia</code></b>: Adiciona fgarcia como um novo usuário e usa a opção -G para adicioná-lo aos grupos suplementares de finance e admin.
   - <b>userdel:</b>
     - Exclui um usuário do sistema; usado com sudo.
     - <b><code>sudo userdel fgarcia</code></b>: Exclui fgarcia como um usuário.
     - <b><code>sudo userdel -r fgarcia</code></b>: Exclui fgarcia como um usuário e exclui todos os arquivos em seu diretório home.

     

     <b>Gerenciar Usuários no Linux</b>
     

     1. <b>Adicionar Usuário:</b>
        - <b><code>useradd</code></b><b>:</b> Adiciona um usuário ao sistema; utilizado com sudo.
          - <b><code>sudo useradd fgarcia</code></b>: Adiciona fgarcia como novo usuário ao sistema.
          - <b><code>sudo useradd -g security fgarcia</code></b>: Adiciona fgarcia como novo usuário e utiliza a opção -g para definir seu grupo principal como security.
          - <b><code>sudo useradd -G finance,admin fgarcia</code></b>: Adiciona fgarcia como novo usuário e utiliza a opção -G para adicioná-lo aos grupos suplementares finance e admin.
     2. <b>Remover Usuário:</b>
        - <b><code>userdel</code></b><b>:</b> Exclui um usuário do sistema; utilizado com sudo.
          - <b><code>sudo userdel fgarcia</code></b>: Exclui fgarcia como usuário.
          - <b><code>sudo userdel -r fgarcia</code></b>: Exclui fgarcia como usuário e remove todos os arquivos em seu diretório home.
     3. <b>Modificar Conta de Usuário:</b>
        - <b><code>usermod</code></b><b>:</b> Modifica contas de usuário existentes; utilizado com sudo.
          - <b><code>sudo usermod -g executive fgarcia</code></b>: Utiliza a opção -g para alterar o grupo principal do usuário fgarcia para executive.
          - <b><code>sudo usermod -G accounting fgarcia</code></b>: Utiliza a opção -G para substituir quaisquer grupos suplementares em que fgarcia está pelo grupo suplementar accounting, removendo todos os outros grupos suplementares.
          - <b><code>sudo usermod -a -G marketing fgarcia</code></b>: Utiliza as opções -a -G para adicionar o usuário fgarcia ao grupo suplementar marketing, sem remover fgarcia de outros grupos suplementares.
          - <b><code>sudo usermod -d /home/garcia_f fgarcia</code></b>: Utiliza a opção -d para alterar o diretório home do usuário fgarcia para /home/garcia\_f.
          - <b><code>sudo usermod -L fgarcia</code></b>: Utiliza a opção -L para bloquear a conta do usuário fgarcia, impedindo o login.
          - <b><code>sudo usermod -l garcia_f fgarcia</code></b>: Utiliza a opção -l para alterar o nome de login do usuário fgarcia para garcia\_f.

     

     <b>Obter Ajuda no Linux</b>
     

     1. <b>Comandos de Ajuda:</b>
        - <b><code>apropos</code></b><b>:</b> Busca descrições de página manual para uma string especificada.
          - <b><code>apropos password</code></b>: Retorna as páginas man de comandos que contêm a palavra-chave password.
          - <b><code>apropos -a graph editor</code></b>: Retorna as páginas man de comandos que contêm as palavras-chave graph e editor; a opção -a especifica retornar apenas comandos que contenham todas as strings especificadas.
        - <b><code>man</code></b><b>:</b> Exibe informações sobre outros comandos e como eles funcionam; a saída é chamada de "man page" (página manual).
          - <b><code>man chown</code></b>: Exibe informações detalhadas sobre o comando chown e como ele funciona.
        - <b><code>whatis</code></b><b>:</b> Exibe uma descrição de um comando em uma única linha.
          - <b><code>whatis nano</code></b>: Exibe a descrição de nano em uma única linha.

[Original no Notion](https://app.notion.com/p/1c3b843c69aa81ff8cc6e3e259998148)
