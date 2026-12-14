---
tipo: referência
notion_id: 1c3b843c69aa81f5b988cea1e22e385d
fonte_url: https://app.notion.com/p/1c3b843c69aa81f5b988cea1e22e385d
titulo_original: Capítulo 2
caminho_original:
- GDS Defence
- Conteúdo
- 'Biblioteca '
- Biblioteca
- Linux Basics for Hackers
- Exercícios e respostas
tags_originais: []
ultima_edicao_origem: '2025-03-27T17:46:52.319Z'
tags:
- area/sistemas-e-endpoints
- tipo/referencia
- origem/gds-defence
- tecnologia/linux
- estudo/exercicio-livro
- tema/sistemas-operacionais
estado_importacao: integral
cobertura_conteudo: completa
responsavel: gds_area_03
estado_pendencia: sem_pendencias_identificadas
pendencias: []
papel_estudo: exercicio-livro
obra: Linux Basics for Hackers
capitulo: 2
ordem_leitura: 5
---
# 02 - Exercícios e respostas do capítulo 2

[[03 - Sistemas e endpoints/Livros/Linux Basics for Hackers/00 - Índice - Linux Basics for Hackers|Linux Basics for Hackers]]  ·  [[03 - Sistemas e endpoints/Livros/Linux Basics for Hackers/02 - Manipulação de Texto|Leitura]]  ·  [[03 - Sistemas e endpoints/Livros/Linux Basics for Hackers/01 - Exercícios e respostas do capítulo 1|← Anterior]]  ·  [[03 - Sistemas e endpoints/Livros/Linux Basics for Hackers/03 - Exercícios e respostas do capítulo 3|Próximo →]]

Exercícios – Capítulo 2: Manipulação de Texto

1. Qual comando você usaria para visualizar as primeiras 15 linhas de um arquivo?
2. Como você exibe as últimas 20 linhas de um arquivo usando o comando <code>tail</code>?
3. Como você exibe as linhas de um arquivo numeradas?
4. Qual o comando para procurar por uma palavra específica dentro de um arquivo de texto?
5. Descreva a função do comando <code>cat</code> e uma de suas limitações.
6. Como você exibe apenas as primeiras 5 linhas de um arquivo?
7. O que o comando <code>grep "root" /etc/passwd</code> faria?
8. Como você redireciona a saída de um comando para um arquivo?
9. Qual comando você usaria para visualizar o conteúdo de um arquivo grande página por página?
10. Como você pode usar o comando <code>grep</code> em conjunto com <code>cat</code> para filtrar resultados?
11. Explique como o comando <code>nl</code> pode ajudar na leitura de arquivos de configuração longos.
12. Como você pode encontrar quantas vezes a palavra "admin" aparece em um arquivo?
13. O que o comando <code>tail -f /var/log/syslog</code> faz?
14. Como você busca por linhas que contenham uma sequência de caracteres específica em vários arquivos de uma vez?
15. Qual a função da flag <code>n</code> nos comandos <code>head</code> e <code>tail</code>?
16. Como você combinaria o <code>grep</code> com o <code>head</code> para buscar as primeiras ocorrências de um padrão em um arquivo?
17. Como você contaria o número de linhas que contêm a palavra "password" em um arquivo?
18. Qual a diferença entre <code>grep</code> e <code>fgrep</code>?
19. Como você usaria o comando <code>grep</code> para fazer uma busca que ignore a distinção entre maiúsculas e minúsculas?
20. Explique o que acontece quando você usa <code>grep -v "root" /etc/passwd</code>.

<b>Respostas dos Exercícios - Capítulo 2</b>

<br />1. O comando é <code>head -n 15</code>.<br />2. O comando é <code>tail -n 20</code>.<br />3. Use o comando <code>nl nome_do_arquivo</code>.<br />4. O comando é <code>grep "palavra" nome_do_arquivo</code>.<br />5. O <code>cat</code> exibe o conteúdo de um arquivo na saída padrão. Ele tem limitações quando o arquivo é muito longo, pois exibe tudo de uma vez.<br />6. Use o comando <code>head -n 5</code>.<br />7. Ele exibiria todas as linhas do arquivo <code>/etc/passwd</code> que contêm a palavra "root".<br />8. Use o operador <code>></code> para redirecionar a saída, por exemplo, <code>comando > arquivo</code>.<br />9. Use os comandos <code>more</code> ou <code>less</code>.<br />10. Use <code>cat nome_do_arquivo | grep "padrão"</code>.<br />11. O <code>nl</code> numera as linhas de um arquivo, o que facilita a navegação em arquivos longos.<br />12. Use o comando <code>grep -c "admin" nome_do_arquivo</code>.<br />13. Ele exibe as últimas linhas do arquivo de log e continua exibindo novas linhas conforme o arquivo é atualizado em tempo real.<br />14. Use <code>grep "padrão" *</code> no diretório desejado.<br />15. A flag <code>-n</code> especifica o número de linhas a serem exibidas.<br />16. Use <code>grep "padrão" nome_do_arquivo | head -n X</code> para exibir as primeiras ocorrências.<br />17. Use <code>grep -c "password" nome_do_arquivo</code>.<br />18. O <code>fgrep</code> é uma versão de <code>grep</code> otimizada para buscas literais sem suporte a expressões regulares.<br />19. Use a flag <code>-i</code>, por exemplo, <code>grep -i "padrão" nome_do_arquivo</code>.<br />20. O comando <code>grep -v "root"</code> exibe todas as linhas que <b>não</b> contêm a palavra "root".

1. 1\. O comando é <code>head -n 15</code>.
2. 2\. O comando é <code>tail -n 20</code>.
3. 3\. Use o comando <code>nl nome_do_arquivo</code>.
4. 4\. O comando é <code>grep "palavra" nome_do_arquivo</code>.
5. 5\. O <code>cat</code> exibe o conteúdo de um arquivo na saída padrão. Ele tem limitações quando o arquivo é muito longo, pois exibe tudo de uma vez.
6. 6\. Use o comando <code>head -n 5</code>.
7. 7\. Ele exibiria todas as linhas do arquivo <code>/etc/passwd</code> que contêm a palavra "root".
8. 8\. Use o operador <code>></code> para redirecionar a saída, por exemplo, <code>comando > arquivo</code>.
9. 9\. Use os comandos <code>more</code> ou <code>less</code>.
10. 10\. Use <code>cat nome_do_arquivo | grep "padrão"</code>.
11. 11\. O <code>nl</code> numera as linhas de um arquivo, o que facilita a navegação em arquivos longos.
12. 12\. Use o comando <code>grep -c "admin" nome_do_arquivo</code>.
13. 13\. Ele exibe as últimas linhas do arquivo de log e continua exibindo novas linhas conforme o arquivo é atualizado em tempo real.
14. 14\. Use <code>grep "padrão" *</code> no diretório desejado.
15. 15\. A flag <code>n</code> especifica o número de linhas a serem exibidas.
16. 16\. Use <code>grep "padrão" nome_do_arquivo | head -n X</code> para exibir as primeiras ocorrências.
17. 17\. Use <code>grep -c "password" nome_do_arquivo</code>.
18. 18\. O <code>fgrep</code> é uma versão de <code>grep</code> otimizada para buscas literais sem suporte a expressões regulares.
19. 19\. Use a flag <code>i</code>, por exemplo, <code>grep -i "padrão" nome_do_arquivo</code>.
20. 20\. O comando <code>grep -v "root"</code> exibe todas as linhas que <b>não</b> contêm a palavra "root".

2/2

[Original no Notion](https://app.notion.com/p/1c3b843c69aa81f5b988cea1e22e385d)
