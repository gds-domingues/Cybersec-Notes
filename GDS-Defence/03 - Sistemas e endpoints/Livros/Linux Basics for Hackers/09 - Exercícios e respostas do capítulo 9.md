---
tipo: referência
notion_id: 1c3b843c69aa81689cfcc95aadfd80e7
fonte_url: https://app.notion.com/p/1c3b843c69aa81689cfcc95aadfd80e7
titulo_original: Capítulo 9
caminho_original:
- GDS Defence
- Conteúdo
- 'Biblioteca '
- Biblioteca
- Linux Basics for Hackers
- Exercícios e respostas
tags_originais: []
ultima_edicao_origem: '2025-03-27T17:46:52.318Z'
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
capitulo: 9
ordem_leitura: 19
---
# 09 - Exercícios e respostas do capítulo 9

[[03 - Sistemas e endpoints/Livros/Linux Basics for Hackers/00 - Índice - Linux Basics for Hackers|Linux Basics for Hackers]]  ·  [[03 - Sistemas e endpoints/Livros/Linux Basics for Hackers/09 - Compactação e Arquivamento|Leitura]]  ·  [[03 - Sistemas e endpoints/Livros/Linux Basics for Hackers/08 - Exercícios e respostas do capítulo 8|← Anterior]]  ·  [[03 - Sistemas e endpoints/Livros/Linux Basics for Hackers/10 - Exercícios e respostas do capítulo 10|Próximo →]]

Exercícios – Capítulo 9: Compactação e Arquivamento

1. Explique a diferença entre compactação com e sem perda.
2. Como criar um arquivo tarball com três arquivos?
3. Qual comando exibe o conteúdo de um tarball sem extraí-lo?
4. Como compactar um arquivo tarball com <code>gzip</code>?
5. Qual comando extrai um arquivo <code>.tar.gz</code>?
6. Como listar os arquivos contidos em um arquivo tar?
7. O que é o <code>tarball</code>?
8. Qual a função do comando <code>gzip</code> no Linux?
9. Como você cria um arquivo tarball silenciosamente, sem exibir a saída?
10. Como descompactar um arquivo <code>.gz</code>?

Respostas dos Exercícios – Capítulo 9

1. Compactação com perda compromete a qualidade dos dados, enquanto a compactação sem perda preserva a integridade total.
2. Use o comando <code>tar -cvf nome_do_arquivo.tar arquivo1 arquivo2 arquivo3</code>.
3. O comando é <code>tar -tvf nome_do_arquivo.tar</code>.
4. Use <code>gzip nome_do_arquivo.tar</code>.
5. O comando é <code>tar -xzvf nome_do_arquivo.tar.gz</code>.
6. Use o comando <code>tar -tvf nome_do_arquivo.tar</code>.
7. Um tarball é um arquivo que agrupa múltiplos arquivos em um único pacote.
8. O <code>gzip</code> compacta arquivos para economizar espaço.
9. Use <code>tar -cf nome_do_arquivo.tar arquivo1 arquivo2 > /dev/null 2>&1</code>.
10. O comando é <code>gunzip nome_do_arquivo.gz</code>.

[Original no Notion](https://app.notion.com/p/1c3b843c69aa81689cfcc95aadfd80e7)
