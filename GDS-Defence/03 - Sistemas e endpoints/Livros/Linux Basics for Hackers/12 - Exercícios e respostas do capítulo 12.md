---
tipo: referência
notion_id: 1c3b843c69aa81bb9702eb14323fdd7f
fonte_url: https://app.notion.com/p/1c3b843c69aa81bb9702eb14323fdd7f
titulo_original: Capítulo 12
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
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Biblioteca/Biblioteca/Linux Basics for Hackers/Exercícios e respostas/Capítulo 12 1c3b843c69aa81bb9702eb14323fdd7f.md
cobertura_conteudo: completa
responsavel: gds_area_03
estado_pendencia: sem_pendencias_identificadas
pendencias: []
papel_estudo: exercicio-livro
obra: Linux Basics for Hackers
capitulo: 12
ordem_leitura: 25
---
# 12 - Exercícios e respostas do capítulo 12

[[03 - Sistemas e endpoints/Livros/Linux Basics for Hackers/00 - Índice - Linux Basics for Hackers|Linux Basics for Hackers]]  ·  [[03 - Sistemas e endpoints/Livros/Linux Basics for Hackers/12 - Usando e Abusando de Serviços|Leitura]]  ·  [[03 - Sistemas e endpoints/Livros/Linux Basics for Hackers/11 - Exercícios e respostas do capítulo 11|← Anterior]]  ·  [[03 - Sistemas e endpoints/Livros/Linux Basics for Hackers/13 - Exercícios e respostas do capítulo 13|Próximo →]]

### Exercícios – Capítulo 12: Usando e Abusando de Serviços

1. Como iniciar o serviço Apache no Kali Linux pela linha de comando?
2. Onde está localizado o arquivo padrão `index.html` do servidor Apache?
3. Qual o comando para reiniciar um serviço no Linux?
4. Como parar o serviço SSH no Kali Linux?
5. Como editar a página padrão do Apache para personalizar o conteúdo do servidor?
6. Qual o comando para iniciar o serviço MySQL no Kali Linux?
7. Como você se conecta a um servidor SSH em outra máquina na rede?
8. Qual comando você usa para se conectar ao banco de dados MySQL no Kali Linux?
9. Como você inicia o serviço PostgreSQL para usar com o Metasploit?
10. Como conectar o Metasploit ao banco de dados PostgreSQL?

### Respostas dos Exercícios – Capítulo 12

1. O comando é `service apache2 start`.
2. O arquivo está localizado em `/var/www/html/index.html`.
3. Use o comando `service nome_do_serviço restart`.
4. O comando é `service ssh stop`.
5. Abra o arquivo `/var/www/html/index.html` em um editor de texto e faça as alterações necessárias.
6. Use o comando `service mysql start`.
7. O comando é `ssh nome_de_usuário@IP_da_máquina`.
8. O comando é `mysql -u root -p`.
9. Use `service postgresql start`.
10. O comando é `db_connect msf_user:senha@127.0.0.1/hackers_arise_db`.
