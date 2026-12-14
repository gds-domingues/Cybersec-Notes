---
tipo: curso
notion_id: 1c3b843c69aa813d9780ea32488fcbf3
fonte_url: https://app.notion.com/p/1c3b843c69aa813d9780ea32488fcbf3
titulo_original: Permission commands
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
- 04 - Programação e automação
papel_estudo: aula
curso: Google Cybersecurity Certificate
modulo: 04 - Linux e SQL · Módulo III
areas_relacionadas:
- area/programacao-e-automacao
---
# Permission commands

[[16 - Engenharia de detecção e threat hunting/Cursos/Google Cybersecurity/00 - Curso - Google Cybersecurity Certificate#04 - Linux e SQL · Módulo III|Google Cybersecurity Certificate]]  ·  [[04 - Programação e automação/Mapa - Programação e automação|Programação e automação]]

<b>Anteriormente, você explorou as permissões de arquivo e os comandos que pode usar para exibi-las e modificá-las. Nesta leitura, você revisará esses conceitos e também se concentrará em um exemplo de como esses comandos trabalham juntos ao colocar o princípio do mínimo privilégio em prática.</b>

<b>Leitura de Permissões</b>

1. <b>Representação de Permissões no Linux:</b>
   - As permissões no Linux são representadas por uma cadeia de 10 caracteres.
2. <b>Tipos de Permissões:</b>
   - <b>Leitura (</b><b><code>read</code></b><b>):</b>
     - Para arquivos: capacidade de ler o conteúdo do arquivo.
     - Para diretórios: capacidade de ler todo o conteúdo no diretório, incluindo arquivos e subdiretórios.
   - <b>Escrita (</b><b><code>write</code></b><b>):</b>
     - Para arquivos: capacidade de fazer modificações no conteúdo do arquivo.
     - Para diretórios: capacidade de criar novos arquivos no diretório.
   - <b>Execução (</b><b><code>execute</code></b><b>):</b>
     - Para arquivos: capacidade de executar o arquivo se for um programa.
     - Para diretórios: capacidade de entrar no diretório e acessar seus arquivos.
3. <b>Proprietários de Permissões:</b>
   - <b>Usuário (</b><b><code>user</code></b><b>):</b>
     - O proprietário do arquivo.
   - <b>Grupo (</b><b><code>group</code></b><b>):</b>
     - Um grupo maior do qual o proprietário faz parte.
   - <b>Outros (</b><b><code>other</code></b><b>):</b>
     - Todos os outros usuários no sistema.
4. <b>Cadeia de 10 Caracteres:</b>
   - Cada caractere na cadeia de 10 caracteres fornece informações diferentes sobre essas permissões.
5. <b>Tabela de Descrição de Caracteres:</b>
   <table>
   <tr>
   <td>
   <b>Caractere</b>
   </td>
   <td>
   <b>Significado</b>
   </td>
   </tr>
   <tr>
   <td>
   1
   </td>
   <td>
   Tipo de arquivo
   </td>
   </tr>
   <tr>
   <td>
   2-4
   </td>
   <td>
   Permissões do proprietário
   </td>
   </tr>
   <tr>
   <td>
   5-7
   </td>
   <td>
   Permissões do grupo
   </td>
   </tr>
   <tr>
   <td>
   8-10
   </td>
   <td>
   Permissões de outros
   </td>
   </tr>
   </table>

   - <b>Tipo de Arquivo (</b><b><code>Type</code></b><b>):</b>
     - Representa se o item é um arquivo, diretório ou outro tipo.
   - <b>Permissões do Proprietário, Grupo e Outros:</b>
     - Cada grupo de três caracteres indica as permissões para o proprietário, grupo e outros, respectivamente.

<table>
<tr>
<td>
<b>Character</b>
</td>
<td>
<b>Example</b>
</td>
<td>
<b>Meaning</b>
</td>
</tr>
<tr>
<td>
1st
</td>
<td>
<b>d</b>rwxrwxrwx
</td>
<td>
file type<br />• <b>d</b> for directory<br />• <b>-</b> for a regular file
</td>
</tr>
<tr>
<td>
2nd
</td>
<td>
d<b>r</b>wxrwxrwx
</td>
<td>
read permissions for the user<br />• <b>r</b> if the user has read permissions<br />• <b>-</b> if the user lacks read permissions
</td>
</tr>
<tr>
<td>
3rd
</td>
<td>
dr<b>w</b>xrwxrwx
</td>
<td>
write permissions for the user<br />• <b>w</b> if the user has write permissions<br />• <b>-</b> if the user lacks write permissions
</td>
</tr>
<tr>
<td>
4th
</td>
<td>
drw<b>x</b>rwxrwx
</td>
<td>
execute permissions for the user<br />• <b>x</b> if the user has execute permissions<br />• <b>-</b> if the user lacks execute permissions
</td>
</tr>
<tr>
<td>
5th
</td>
<td>
drwx<b>r</b>wxrwx
</td>
<td>
read permissions for the group<br />• <b>r</b> if the group has read permissions<br />• <b>-</b> if the group lacks read permissions
</td>
</tr>
<tr>
<td>
6th
</td>
<td>
drwxr<b>w</b>xrwx
</td>
<td>
write permissions for the group<br />• <b>w</b> if the group has write permissions<br />• <b>-</b> if the group lacks write permissions
</td>
</tr>
<tr>
<td>
7th
</td>
<td>
drwxrw<b>x</b>rwx
</td>
<td>
execute permissions for the group<br />• <b>x</b> if the group has execute permissions<br />• <b>-</b> if the group lacks execute permissions
</td>
</tr>
<tr>
<td>
8th
</td>
<td>
drwxrwx<b>r</b>wx
</td>
<td>
read permissions for other<br />• <b>r</b> if the other owner type has read permissions<br />• <b>-</b> if the other owner type lacks read permissions
</td>
</tr>
<tr>
<td>
9th
</td>
<td>
drwxrwxr<b>w</b>x
</td>
<td>
write permissions for other<br />• <b>w</b> if the other owner type has write permissions<br />• <b>-</b> if the other owner type lacks write permissions
</td>
</tr>
<tr>
<td>
10th
</td>
<td>
drwxrwxrw<b>x</b>
</td>
<td>
execute permissions for other<br />• <b>x</b> if the other owner type has execute permissions<br />• <b>-</b> if the other owner type lacks execute permissions
</td>
</tr>
</table>

<b>Explorando Permissões Existentes</b>

1. <b>Usando o Comando </b><b><code>ls</code></b><b>:</b>
   - O comando <b><code>ls</code></b> permite investigar quem possui permissões em arquivos e diretórios.
   - Anteriormente, aprendeu-se que o <b><code>ls</code></b> exibe os nomes dos arquivos nos diretórios no diretório de trabalho atual.
2. <b>Opções Adicionais do </b><b><code>ls</code></b><b> para Analistas de Segurança:</b>
   - <b><code>ls -a</code></b>: Exibe arquivos ocultos que começam com um ponto (.).
   - <b><code>ls -l</code></b>: Exibe permissões de arquivos e diretórios, além de outras informações como nome do proprietário, grupo, tamanho do arquivo e tempo da última modificação.
   - <b><code>ls -la</code></b>: Exibe permissões de arquivos e diretórios, incluindo arquivos ocultos; uma combinação das duas opções anteriores.

---

<b>Alterando Permissões</b>

1. <b>Princípio do Mínimo Privilégio:</b>
   - O princípio do mínimo privilégio envolve conceder apenas o acesso mínimo e autorização necessários para concluir uma tarefa ou função.
   - Usuários não devem ter privilégios além do necessário para evitar riscos de segurança.
2. <b>Comando </b><b><code>chmod</code></b><b>:</b>
   - O comando <b><code>chmod</code></b> ajuda a gerenciar essa autorização, alterando permissões em arquivos e diretórios.
   - Requer dois argumentos: o primeiro indica como alterar as permissões, e o segundo indica o arquivo ou diretório alvo.
3. <b>Uso do </b><b><code>chmod</code></b><b>:</b>
   - Exemplo: O seguinte comando adicionaria todas as permissões a <b><code>login_sessions.txt</code></b>:
     ```shell
     bashCopy code
     chmod u+rwx,g+rwx,o+rwx login_sessions.txt

     ```
   - Para remover todas as permissões, você poderia usar:
     ```shell
     bashCopy code
     chmod u-rwx,g-rwx,o-rwx login_sessions.txt

     ```
4. <b>Atribuição Direta com o Sinal de Igual (=):</b>
   - Usar o sinal de igual (=) no primeiro argumento do <b><code>chmod</code></b> atribui as permissões exatamente como especificado.
   - Exemplo: O seguinte comando definiria permissões de leitura para <b><code>login_sessions.txt</code></b> para usuário, grupo e outros:
     ```shell
     bashCopy code
     chmod u=r,g=r,o=r login_sessions.txt

     ```
   - Esse comando sobrescreve permissões existentes.
5. <b>Tabela de Descrição de Caracteres em </b><b><code>chmod</code></b><b>:</b>
   <table>
   <tr>
   <td>
   <b>Caractere</b>
   </td>
   <td>
   <b>Significado</b>
   </td>
   </tr>
   <tr>
   <td>
   u
   </td>
   <td>
   Proprietário (usuário)
   </td>
   </tr>
   <tr>
   <td>
   g
   </td>
   <td>
   Grupo
   </td>
   </tr>
   <tr>
   <td>
   o
   </td>
   <td>
   Outros
   </td>
   </tr>
   <tr>
   <td>
   +
   </td>
   <td>
   Adicionar permissão
   </td>
   </tr>
   <tr>
   <td>
   -
   </td>
   <td>
   Remover permissão
   </td>
   </tr>
   <tr>
   <td>
   =
   </td>
   <td>
   Atribuir permissão exata
   </td>
   </tr>
   <tr>
   <td>
   r
   </td>
   <td>
   Permissão de leitura
   </td>
   </tr>
   <tr>
   <td>
   w
   </td>
   <td>
   Permissão de escrita
   </td>
   </tr>
   <tr>
   <td>
   x
   </td>
   <td>
   Permissão de execução
   </td>
   </tr>
   </table>

   

   <b>O Princípio do Mínimo Privilégio em Ação</b>
   

   1. <b>Cenário do Analista de Segurança:</b>
      - Como analista de segurança, você pode se deparar com uma situação como esta: Existe um arquivo chamado <b><code>bonuses.txt</code></b> dentro de um diretório chamado <b><code>compensation</code></b>. O proprietário deste arquivo é um membro do departamento de Recursos Humanos com o nome de usuário <b><code>hrrep1</code></b>. Foi decidido que <b><code>hrrep1</code></b> precisa de acesso a este arquivo. No entanto, como este arquivo contém informações confidenciais, mais ninguém no grupo <b><code>hr</code></b> precisa de acesso.
   2. <b>Verificação de Permissões com </b><b><code>ls -l</code></b><b>:</b>
      - Você executa <b><code>ls -l</code></b> para verificar as permissões dos arquivos no diretório <b><code>compensation</code></b> e descobre que as permissões para <b><code>bonuses.txt</code></b> são <b><code>rw-rw----</code></b>. As permissões de leitura e escrita do grupo não estão alinhadas com o princípio do mínimo privilégio.
   3. <b>Correção com </b><b><code>chmod</code></b><b>:</b>
      - Para remediar a situação, você utiliza <b><code>chmod g-rw bonuses.txt</code></b>. Agora, apenas o usuário que precisa acessar este arquivo para desempenhar suas responsabilidades de trabalho pode fazê-lo.

   ---

   

   <b>Principais Conclusões:</b>
   

   - A gestão de permissões de diretórios e arquivos pode ser parte do trabalho de um analista de segurança.
   - O uso de <b><code>ls</code></b> com as opções <b><code>l</code></b> e <b><code>la</code></b> permite investigar permissões de diretórios e arquivos.
   - O <b><code>chmod</code></b> possibilita a alteração das permissões do usuário, garantindo que estejam alinhadas com o princípio do mínimo privilégio.

[Original no Notion](https://app.notion.com/p/1c3b843c69aa813d9780ea32488fcbf3)
