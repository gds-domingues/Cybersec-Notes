---
tipo: referência
notion_id: 1c3b843c69aa811ca267ff90bd878078
fonte_url: https://app.notion.com/p/1c3b843c69aa811ca267ff90bd878078
titulo_original: Capítulo 5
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
- tema/diretorios
estado_importacao: integral
cobertura_conteudo: completa
responsavel: gds_area_03
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
papel_estudo: exercicio-livro
obra: Linux Basics for Hackers
capitulo: 5
ordem_leitura: 11
---
# 05 - Exercícios e respostas do capítulo 5

[[03 - Sistemas e endpoints/Livros/Linux Basics for Hackers/00 - Índice - Linux Basics for Hackers|Linux Basics for Hackers]]  ·  [[03 - Sistemas e endpoints/Livros/Linux Basics for Hackers/05 - Controlando Permissões de Arquivos e Diretórios|Leitura]]  ·  [[03 - Sistemas e endpoints/Livros/Linux Basics for Hackers/04 - Exercícios e respostas do capítulo 4|← Anterior]]  ·  [[03 - Sistemas e endpoints/Livros/Linux Basics for Hackers/06 - Exercícios e respostas do capítulo 6|Próximo →]]

Exercícios – Capítulo 5: Controlando Permissões de Arquivos e Diretórios

1. Qual comando exibe as permissões de arquivos em um diretório?
2. Como adicionar a permissão de execução a um arquivo para todos os usuários?
3. O que significa <code>rwxr-xr--</code> nas permissões de um arquivo?
4. Como alterar o grupo de um arquivo usando o comando <code>chown</code>?
5. Explique a diferença entre as permissões <code>r</code>, <code>w</code> e <code>x</code>.
6. Como remover a permissão de escrita para outros usuários em um arquivo?
7. Qual comando altera o proprietário de um diretório?
8. Como você concede todas as permissões ao proprietário, mas nenhuma para outros?
9. O que o comando <code>chmod 755 script.sh</code> faz?
10. Como visualizar as permissões de um arquivo oculto?

Respostas dos Exercícios – Capítulo 5

1. O comando é <code>ls -l</code>.
2. Use <code>chmod a+x arquivo</code>.
3. Isso significa que o proprietário pode ler, escrever e executar; o grupo pode ler e executar; e outros podem apenas ler.
4. Use <code>chown :grupo arquivo</code>.
5. <code>r</code> permite leitura, <code>w</code> permite escrita, e <code>x</code> permite execução.
6. Use <code>chmod o-w arquivo</code>.
7. O comando é <code>chown proprietário diretório</code>.
8. Use <code>chmod 700 diretório</code>.
9. O comando <code>chmod 755</code> concede permissão total ao proprietário e leitura e execução ao grupo e outros.
10. O comando é <code>ls -la</code>.

[Original no Notion](https://app.notion.com/p/1c3b843c69aa811ca267ff90bd878078)
