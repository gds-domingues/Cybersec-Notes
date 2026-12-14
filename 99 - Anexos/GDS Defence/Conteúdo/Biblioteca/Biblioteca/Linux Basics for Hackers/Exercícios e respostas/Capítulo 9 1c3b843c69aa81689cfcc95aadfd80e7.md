# Capítulo 9

### Exercícios – Capítulo 9: Compactação e Arquivamento

1. Explique a diferença entre compactação com e sem perda.
2. Como criar um arquivo tarball com três arquivos?
3. Qual comando exibe o conteúdo de um tarball sem extraí-lo?
4. Como compactar um arquivo tarball com `gzip`?
5. Qual comando extrai um arquivo `.tar.gz`?
6. Como listar os arquivos contidos em um arquivo tar?
7. O que é o `tarball`?
8. Qual a função do comando `gzip` no Linux?
9. Como você cria um arquivo tarball silenciosamente, sem exibir a saída?
10. Como descompactar um arquivo `.gz`?

### Respostas dos Exercícios – Capítulo 9

1. Compactação com perda compromete a qualidade dos dados, enquanto a compactação sem perda preserva a integridade total.
2. Use o comando `tar -cvf nome_do_arquivo.tar arquivo1 arquivo2 arquivo3`.
3. O comando é `tar -tvf nome_do_arquivo.tar`.
4. Use `gzip nome_do_arquivo.tar`.
5. O comando é `tar -xzvf nome_do_arquivo.tar.gz`.
6. Use o comando `tar -tvf nome_do_arquivo.tar`.
7. Um tarball é um arquivo que agrupa múltiplos arquivos em um único pacote.
8. O `gzip` compacta arquivos para economizar espaço.
9. Use `tar -cf nome_do_arquivo.tar arquivo1 arquivo2 > /dev/null 2>&1`.
10. O comando é `gunzip nome_do_arquivo.gz`.