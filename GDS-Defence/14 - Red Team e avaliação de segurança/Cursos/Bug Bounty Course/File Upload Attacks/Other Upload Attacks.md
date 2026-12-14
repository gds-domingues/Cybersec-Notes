---
tipo: curso
notion_id: 1c3b843c69aa81bb8e1ce5ebff1e622a
fonte_url: https://app.notion.com/p/1c3b843c69aa81bb8e1ce5ebff1e622a
titulo_original: Other Upload Attacks
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
- Bug Bounty Course
- Bug Bounty Hunter Courses Notes
- File Upload Attacks
- File Uploads Notes
tags_originais:
- Other Upload Attacks
ultima_edicao_origem: '2025-03-27T17:41:51.996Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/seguranca-web
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/File Upload Attacks/File Uploads Notes/Other Upload Attacks 1c3b843c69aa81bb8e1ce5ebff1e622a.md
cobertura_conteudo: completa
responsavel: gds_area_14
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
areas_de_origem:
- 08 - Segurança de aplicações e produtos
papel_estudo: aula
curso: Bug Bounty Course
modulo: File Upload Attacks
areas_relacionadas:
- area/seguranca-de-aplicacoes-e-produtos
---
# Other Upload Attacks

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#File Upload Attacks|Bug Bounty Course]]  ·  [[08 - Segurança de aplicações e produtos/Mapa - Segurança de aplicações e produtos|Segurança de aplicações e produtos]]

Tags: Other Upload Attacks
Página: 9

## Técnicas e Ataques Adicionais de Upload de Arquivo

Além de uploads de arquivos arbitrários e ataques de upload de arquivo limitados, existem algumas outras técnicas e ataques que vale a pena mencionar, pois podem ser úteis em alguns testes de penetração web ou testes de bug bounty. Vamos discutir algumas dessas técnicas e quando podemos usá-las.

### Injeções no Nome do Arquivo

Um ataque comum de upload de arquivo usa uma string maliciosa para o nome do arquivo enviado, que pode ser executada ou processada se o nome do arquivo enviado for exibido (ou seja, refletido) na página. Podemos tentar injetar um comando no nome do arquivo e, se a aplicação web usar o nome do arquivo dentro de um comando do sistema operacional, isso pode levar a um ataque de injeção de comando.

Por exemplo, se nomearmos um arquivo como `file$(whoami).jpg`, `file`whoami`.jpg` ou `file.jpg||whoami` e a aplicação web tentar mover o arquivo enviado com um comando do sistema operacional (por exemplo, `mv file /tmp`), então nosso nome de arquivo injetaria o comando `whoami`, que seria executado, levando à execução remota de código. Você pode se referir ao módulo de Injeções de Comando para mais informações.

Da mesma forma, podemos usar uma carga útil de XSS no nome do arquivo (por exemplo, `<script>alert(window.origin);</script>`), que seria executada na máquina do alvo se o nome do arquivo for exibido para eles. Também podemos injetar uma consulta SQL no nome do arquivo (por exemplo, `file';select+sleep(5);--.jpg`), que pode levar a uma injeção de SQL se o nome do arquivo for usado de forma insegura em uma consulta SQL.

### Divulgação do Diretório de Upload

Em alguns formulários de upload de arquivo, como um formulário de feedback ou um formulário de submissão, podemos não ter acesso ao link do nosso arquivo enviado e podemos não saber o diretório de uploads. Nesses casos, podemos utilizar fuzzing para procurar o diretório de uploads ou até mesmo usar outras vulnerabilidades (por exemplo, LFI/XXE) para encontrar onde os arquivos enviados estão, lendo o código-fonte das aplicações web, como vimos na seção anterior. Além disso, o módulo de Ataques Web/IDOR discute vários métodos de encontrar onde os arquivos podem estar armazenados e identificar o esquema de nomeação de arquivos.

Outro método que podemos usar para divulgar o diretório de uploads é forçar mensagens de erro, pois elas geralmente revelam informações úteis para exploração adicional. Um ataque que podemos usar para causar tais erros é enviar um arquivo com um nome que já existe ou enviar duas solicitações idênticas simultaneamente. Isso pode levar o servidor web a mostrar um erro de que não conseguiu gravar o arquivo, o que pode divulgar o diretório de uploads. Também podemos tentar enviar um arquivo com um nome excessivamente longo (por exemplo, 5.000 caracteres). Se a aplicação web não lidar corretamente com isso, ela também pode falhar e divulgar o diretório de upload.

Da mesma forma, podemos tentar várias outras técnicas para causar erro no servidor e divulgar o diretório de uploads, juntamente com outras informações úteis.

### Ataques Específicos do Windows

Também podemos usar algumas técnicas específicas do Windows em alguns dos ataques que discutimos nas seções anteriores.

Um desses ataques é o uso de caracteres reservados, como (|, <, >, *, ou ?), que são geralmente reservados para usos especiais, como curingas. Se a aplicação web não sanitizar corretamente esses nomes ou não os envolver entre aspas, eles podem se referir a outro arquivo (que pode não existir) e causar um erro que divulgue o diretório de upload. Da mesma forma, podemos usar nomes reservados do Windows para o nome do arquivo enviado, como (CON, COM1, LPT1, ou NUL), o que também pode causar um erro, pois a aplicação web não poderá gravar um arquivo com esse nome.

Finalmente, podemos utilizar a Convenção de Nomes de Arquivo 8.3 do Windows para sobrescrever arquivos existentes ou se referir a arquivos que não existem. Versões mais antigas do Windows eram limitadas a um comprimento curto para nomes de arquivos, então usavam um caractere Til (~) para completar o nome do arquivo, o que podemos usar a nosso favor.

Por exemplo, para se referir a um arquivo chamado (hackthebox.txt) podemos usar (HAC~~1.TXT) ou (HAC~~2.TXT), onde o dígito representa a ordem dos arquivos correspondentes que começam com (HAC). Como o Windows ainda suporta essa convenção, podemos escrever um arquivo chamado (por exemplo, WEB~.CONF) para sobrescrever o arquivo web.conf. Da mesma forma, podemos escrever um arquivo que substitui arquivos de sistema sensíveis. Esse ataque pode levar a vários resultados, como causar divulgação de informações através de erros, causar um DoS no servidor back-end ou até mesmo acessar arquivos privados.

### Ataques Avançados de Upload de Arquivo

Além de todos os ataques que discutimos neste módulo, existem ataques mais avançados que podem ser usados com funcionalidades de upload de arquivo. Qualquer processamento automático que ocorra em um arquivo enviado, como codificação de vídeo, compactação de arquivo ou renomeação de arquivo, pode ser explorado se não for codificado com segurança.

Algumas bibliotecas comumente usadas podem ter exploits públicos para tais vulnerabilidades, como a vulnerabilidade de upload AVI levando a XXE no ffmpeg. No entanto, ao lidar com código personalizado e bibliotecas personalizadas, detectar tais vulnerabilidades requer mais conhecimento e técnicas avançadas, o que pode levar a descobrir uma vulnerabilidade avançada de upload de arquivo em algumas aplicações web.

Existem muitas outras vulnerabilidades avançadas de upload de arquivo que não discutimos neste módulo. Tente ler alguns relatórios de bug bounty para explorar mais vulnerabilidades avançadas de upload de arquivo.
