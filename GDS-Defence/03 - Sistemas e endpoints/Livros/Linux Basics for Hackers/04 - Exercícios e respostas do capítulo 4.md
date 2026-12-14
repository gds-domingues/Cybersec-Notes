---
tipo: referência
notion_id: 1c3b843c69aa816a8d41ded9ec45ca5b
fonte_url: https://app.notion.com/p/1c3b843c69aa816a8d41ded9ec45ca5b
titulo_original: Capítulo 4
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
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Biblioteca/Biblioteca/Linux Basics for Hackers/Exercícios e respostas/Capítulo 4 1c3b843c69aa816a8d41ded9ec45ca5b.md
cobertura_conteudo: completa
responsavel: gds_area_03
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
papel_estudo: exercicio-livro
obra: Linux Basics for Hackers
capitulo: 4
ordem_leitura: 9
---
# 04 - Exercícios e respostas do capítulo 4

[[03 - Sistemas e endpoints/Livros/Linux Basics for Hackers/00 - Índice - Linux Basics for Hackers|Linux Basics for Hackers]]  ·  [[03 - Sistemas e endpoints/Livros/Linux Basics for Hackers/04 - Adicionando e Removendo Software|Leitura]]  ·  [[03 - Sistemas e endpoints/Livros/Linux Basics for Hackers/03 - Exercícios e respostas do capítulo 3|← Anterior]]  ·  [[03 - Sistemas e endpoints/Livros/Linux Basics for Hackers/05 - Exercícios e respostas do capítulo 5|Próximo →]]

### Exercícios – Capítulo 4: Adicionando e Removendo Software

1. Qual o comando usado para verificar se um pacote está disponível em seu repositório?
2. Como você instala o pacote Snort no Kali Linux?
3. Qual comando remove um pacote de software?
4. Como você atualiza todos os pacotes do sistema usando apt?
5. O que significa um "pacote" no contexto do apt?
6. Como verificar se um pacote específico está instalado?
7. Qual a diferença entre `apt-get update` e `apt-get upgrade`?
8. Como remover pacotes instalados automaticamente como dependências que não são mais necessários?
9. Qual comando busca por pacotes que têm "intrusion" no nome?
10. Como você instala pacotes sugeridos junto com um pacote principal?
11. Explique o que é uma dependência em pacotes de software.
12. Como você pode verificar o espaço em disco usado pelos pacotes instalados?
13. O que acontece quando você usa `apt-get remove` em um pacote que outros pacotes dependem?
14. Como listar os pacotes instalados no seu sistema?
15. Qual comando verifica se um pacote específico precisa ser atualizado?
16. Como reverter uma atualização de um pacote para uma versão anterior?
17. O que é um repositório no contexto do gerenciamento de pacotes?
18. Como você adiciona um novo repositório à sua lista de fontes apt?
19. Qual o comando para forçar a reinstalação de um pacote?
20. O que fazer quando a instalação de um pacote é interrompida antes de ser finalizada?

### Respostas dos Exercícios – Capítulo 4

1. O comando é `apt-cache search`.
2. Use `apt-get install snort`.
3. O comando é `apt-get remove`.
4. Use `apt-get update` seguido de `apt-get upgrade`.
5. Um pacote é um arquivo que contém tudo necessário para um software específico funcionar, incluindo dependências.
6. O comando é `dpkg -l | grep nome_do_pacote`.
7. `apt-get update` atualiza a lista de pacotes, enquanto `apt-get upgrade` instala as atualizações disponíveis.
8. O comando é `apt-get autoremove`.
9. O comando é `apt-cache search intrusion`.
10. Use `apt-get install` seguido do nome do pacote e das opções de pacotes sugeridos.
11. Uma dependência é um software necessário para que outro software funcione corretamente.
12. O comando é `dpkg-query -Wf '${Installed-Size}\t${Package}\n'`.
13. O apt alerta que outros pacotes dependem do pacote que você está tentando remover.
14. O comando é `dpkg -l`.
15. Use o comando `apt list --upgradable`.
16. Use `apt-get install nome_do_pacote=versão`.
17. Um repositório é um local de onde o sistema baixa pacotes.
18. Edite o arquivo `/etc/apt/sources.list` para adicionar um repositório.
19. Use `apt-get install --reinstall nome_do_pacote`.
20. Use `dpkg --configure -a` para corrigir instalações interrompidas.
