---
tipo: referência
notion_id: 1c3b843c69aa81209f15f59b0e46e974
fonte_url: https://app.notion.com/p/1c3b843c69aa81209f15f59b0e46e974
titulo_original: Capítulo 10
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
- tema/sistemas-de-arquivos
estado_importacao: integral
cobertura_conteudo: completa
responsavel: gds_area_03
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
papel_estudo: exercicio-livro
obra: Linux Basics for Hackers
capitulo: 10
ordem_leitura: 21
---
# 10 - Exercícios e respostas do capítulo 10

[[03 - Sistemas e endpoints/Livros/Linux Basics for Hackers/00 - Índice - Linux Basics for Hackers|Linux Basics for Hackers]]  ·  [[03 - Sistemas e endpoints/Livros/Linux Basics for Hackers/10 - Gerenciamento de Sistemas de Arquivos e Dispositivos de Armazenamento|Leitura]]  ·  [[03 - Sistemas e endpoints/Livros/Linux Basics for Hackers/09 - Exercícios e respostas do capítulo 9|← Anterior]]  ·  [[03 - Sistemas e endpoints/Livros/Linux Basics for Hackers/11 - Exercícios e respostas do capítulo 11|Próximo →]]

Exercícios – Capítulo 10: Gerenciamento de Sistemas de Arquivos e Dispositivos de Armazenamento

1. Qual comando exibe o espaço em disco em um formato legível para humanos?
2. Como montar o dispositivo <code>/dev/sdb1</code> no diretório <code>/mnt/usb</code>?
3. O que faz o comando <code>fsck</code>, e quando você o utilizaria?
4. Como listar todos os dispositivos de armazenamento conectados ao sistema?
5. Como desmontar um dispositivo de armazenamento montado no diretório <code>/mnt/usb</code>?
6. O que acontece se você tentar desmontar um dispositivo enquanto ele está em uso?
7. Como configurar a montagem automática de um dispositivo na inicialização?
8. O que significa o diretório <code>/dev</code>, e o que ele contém?
9. Como verificar o uso de inodes em um sistema de arquivos?
10. O que o comando <code>mount</code> faz e quais são seus parâmetros principais?

Respostas dos Exercícios – Capítulo 10

1. O comando é <code>df -h</code>.
2. Use <code>mount /dev/sdb1 /mnt/usb</code>.
3. O <code>fsck</code> verifica e repara sistemas de arquivos corrompidos.
4. Use o comando <code>lsblk</code>.
5. O comando é <code>umount /mnt/usb</code>.
6. O sistema retornará um erro indicando que o dispositivo está ocupado.
7. Edite o arquivo <code>/etc/fstab</code> e adicione uma linha de configuração para o dispositivo.
8. O diretório <code>/dev</code> contém arquivos especiais que representam dispositivos do sistema.
9. Use o comando <code>df -i</code>.
10. O <code>mount</code> monta sistemas de arquivos e dispositivos de armazenamento. Seus parâmetros incluem o dispositivo e o diretório de montagem.

[Original no Notion](https://app.notion.com/p/1c3b843c69aa81209f15f59b0e46e974)
