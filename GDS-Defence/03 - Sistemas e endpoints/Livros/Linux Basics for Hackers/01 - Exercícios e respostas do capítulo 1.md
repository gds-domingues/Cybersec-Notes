---
tipo: referência
notion_id: 1c3b843c69aa81b89984c23999fee977
fonte_url: https://app.notion.com/p/1c3b843c69aa81b89984c23999fee977
titulo_original: Capítulo 1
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
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Biblioteca/Biblioteca/Linux Basics for Hackers/Exercícios e respostas/Capítulo 1 1c3b843c69aa81b89984c23999fee977.md
cobertura_conteudo: completa
responsavel: gds_area_03
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
papel_estudo: exercicio-livro
obra: Linux Basics for Hackers
capitulo: 1
ordem_leitura: 3
---
# 01 - Exercícios e respostas do capítulo 1

[[03 - Sistemas e endpoints/Livros/Linux Basics for Hackers/00 - Índice - Linux Basics for Hackers|Linux Basics for Hackers]]  ·  [[03 - Sistemas e endpoints/Livros/Linux Basics for Hackers/01 - Fundamentos do Linux|Leitura]]  ·  [[03 - Sistemas e endpoints/Livros/Linux Basics for Hackers/02 - Exercícios e respostas do capítulo 2|Próximo →]]

### Exercícios – Capítulo 1: Iniciando com o Básico

1. Qual o comando utilizado para saber em qual diretório você está atualmente?
2. Como você pode mudar para o diretório raiz (`/`) usando a linha de comando?
3. Qual o comando para criar um diretório chamado "projetos" no diretório `/home`?
4. Crie um arquivo chamado "meu_arquivo.txt" dentro do diretório "projetos". Qual comando você utilizou?
5. Qual é o comando para remover um arquivo chamado "velho_arquivo.txt"?
6. Como copiar o arquivo "meu_arquivo.txt" para o diretório `/home/backup`?
7. Explique a diferença entre os comandos `mv` e `cp`. Quando você usaria cada um?
8. Como alterar o nome do arquivo "meu_arquivo.txt" para "novo_arquivo.txt"?
9. Qual comando pode ser usado para verificar com qual usuário você está logado no sistema?
10. Como você pode listar todos os arquivos e diretórios, incluindo os ocultos, no diretório atual?
11. Quais são os diretórios principais do Linux e qual a função de cada um?
12. Explique o que é o superusuário "root" e por que ele é importante no Linux.
13. Como abrir o terminal no Kali Linux usando o atalho do teclado?
14. Quais são as diferenças entre um arquivo binário e um arquivo de texto no Linux?
15. Qual a função do diretório `/etc` no sistema Linux?
16. Como visualizar os arquivos dentro de um diretório que você acabou de criar?
17. Qual comando exibe informações sobre o sistema operacional e a versão do kernel que você está usando?
18. Como acessar o diretório pessoal de outro usuário diretamente da linha de comando?
19. O que acontece quando você usa o comando `cd ~`? Explique.
20. Explique a sensibilidade a maiúsculas e minúsculas no Linux. Como isso pode afetar a navegação de arquivos?

### Respostas dos Exercícios - Capítulo 1

1. O comando é `pwd`.
2. Use o comando `cd /` para mudar para o diretório raiz.
3. O comando é `mkdir /home/projetos`.
4. Para criar o arquivo, use o comando `touch /home/projetos/meu_arquivo.txt`.
5. O comando é `rm velho_arquivo.txt`.
6. Use o comando `cp /home/projetos/meu_arquivo.txt /home/backup/`.
7. O comando `mv` move ou renomeia arquivos, enquanto `cp` copia os arquivos. Use `mv` para mover ou renomear, e `cp` para criar uma cópia em outro local.
8. O comando é `mv meu_arquivo.txt novo_arquivo.txt`.
9. Use o comando `whoami`.
10. O comando é `ls -a`.
11. Alguns diretórios principais incluem:
    - `/root`: Diretório do superusuário.
    - `/etc`: Contém arquivos de configuração do sistema.
    - `/home`: Diretórios dos usuários.
    - `/bin`: Contém binários do sistema.
    - `/lib`: Contém bibliotecas compartilhadas.
12. O usuário "root" é o administrador do sistema, com permissões totais para fazer modificações no sistema.
13. O atalho é `Ctrl + Alt + T`.
14. Um arquivo binário contém dados executáveis ou compilados, enquanto um arquivo de texto contém informações legíveis, como código ou documentação.
15. O diretório `/etc` contém arquivos de configuração e definições do sistema.
16. Use o comando `ls` no diretório que você criou para visualizar o conteúdo.
17. Use o comando `uname -a`.
18. Você pode acessar o diretório de outro usuário usando `cd /home/nome_do_usuario`.
19. O comando `cd ~` o leva para o diretório home do usuário logado no momento.
20. No Linux, "arquivo.txt" é diferente de "Arquivo.txt" por causa da sensibilidade a maiúsculas e minúsculas. Isso pode afetar a navegação e manipulação de arquivos, pois o sistema não reconhece arquivos com o mesmo nome, mas com letras em maiúsculas ou minúsculas diferentes, como sendo iguais.
