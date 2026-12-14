---
tipo: referência
notion_id: 1c3b843c69aa81aa8968edcd72ce133a
fonte_url: https://app.notion.com/p/1c3b843c69aa81aa8968edcd72ce133a
titulo_original: Capítulo 10
caminho_original:
- GDS Defence
- Conteúdo
- 'Biblioteca '
- Biblioteca
- Linux Basics for Hackers
- Linux Basics for Hackers
tags_originais:
- Gerenciamento de Sistemas de Arquivos e Dispositivos de Armazenamento
ultima_edicao_origem: '2025-03-27T17:47:12.853Z'
tags:
- area/sistemas-e-endpoints
- tipo/referencia
- origem/gds-defence
- tecnologia/linux
- tema/sistemas-de-arquivos
- estudo/capitulo
estado_importacao: integral
cobertura_conteudo: completa
responsavel: gds_area_03
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
notion_ids_associados:
- 1c3b843c69aa81c8a3e8ec175fbb4fec
fontes_associadas:
- https://app.notion.com/p/1c3b843c69aa81c8a3e8ec175fbb4fec
caminhos_notion_associados:
- GDS Defence / Cursos / 30 Dias de CyberSec / Linux Basics for Hackers
papel_estudo: capitulo
obra: Linux Basics for Hackers
capitulo: 10
cursos_associados:
- 30 Dias de CyberSec
ordem_leitura: 20
---
# 10 - Gerenciamento de Sistemas de Arquivos e Dispositivos de Armazenamento

[[03 - Sistemas e endpoints/Livros/Linux Basics for Hackers/00 - Índice - Linux Basics for Hackers|Linux Basics for Hackers]]  ·  [[03 - Sistemas e endpoints/Livros/Linux Basics for Hackers/10 - Exercícios e respostas do capítulo 10|Prática]]  ·  [[03 - Sistemas e endpoints/Livros/Linux Basics for Hackers/09 - Compactação e Arquivamento|← Anterior]]  ·  [[03 - Sistemas e endpoints/Livros/Linux Basics for Hackers/11 - Sistema de Logs|Próximo →]]

Também em [[01 - Fundamentos de segurança/Cursos/30 Dias de CyberSec/00 - Curso - 30 Dias de CyberSec|30 Dias de CyberSec]]

### Capítulo 10: Gerenciamento de Sistemas de Arquivos e Dispositivos de Armazenamento

O gerenciamento de dispositivos de armazenamento e sistemas de arquivos é uma tarefa fundamental para qualquer hacker que trabalha com sistemas Linux. Neste capítulo, veremos como o Linux representa dispositivos de armazenamento e aprenderemos como montar, desmontar e gerenciar sistemas de arquivos e dispositivos.

### O Diretório <code>/dev</code>

No Linux, cada dispositivo de hardware é representado por um arquivo dentro do diretório <code>/dev</code>. Vamos começar verificando o conteúdo desse diretório para visualizar os dispositivos conectados ao sistema.

```shell
kali > cd /dev
kali > ls -l
```

A listagem longa mostra informações detalhadas sobre os dispositivos. Como mostrado na <b>Figura 10-1</b>, você verá dispositivos como <code>sda</code>, que representam o disco rígido, e <code>sdb</code>, que pode ser uma unidade USB.

<b>Figura 10-1</b>: Listagem longa dos dispositivos no diretório <code>/dev</code>.

### Como o Linux Representa Dispositivos de Armazenamento

O Linux utiliza rótulos lógicos para representar dispositivos de armazenamento, que podem mudar dependendo de onde o dispositivo é montado. O dispositivo <code>sda</code> geralmente representa o primeiro disco SATA, enquanto <code>sdb</code> pode representar uma segunda unidade de armazenamento. Além disso, os dispositivos podem ser divididos em partições, como <code>sda1</code>, <code>sda2</code>, etc., como mostrado na <b>Figura 10-2</b>.

<b>Figura 10-2</b>: Representação de dispositivos de armazenamento e partições no Linux.

### Montando e Desmontando Dispositivos de Armazenamento

Para acessar os dados de um dispositivo de armazenamento, ele deve ser "montado" no sistema de arquivos. O ponto de montagem é o local no sistema onde o dispositivo será acessado, como <code>/mnt</code> ou <code>/media</code>.

Para montar um dispositivo de armazenamento manualmente:

```shell
kali > mount /dev/sdb1 /mnt
```

Isso monta o dispositivo <code>sdb1</code> no diretório <code>/mnt</code>. Para desmontar o dispositivo, use o comando <code>umount</code>:

```shell
kali > umount /dev/sdb1
```

Lembre-se de sempre desmontar um dispositivo antes de removê-lo fisicamente do sistema para evitar perda de dados.

### Verificando o Espaço Livre em Discos

O comando <code>df</code> exibe informações sobre o uso de espaço em disco. Por exemplo, para verificar quanto espaço resta em seu disco principal:

```shell
kali > df -h
```

A saída será semelhante à da <b>Figura 10-3</b>, mostrando o espaço utilizado e disponível em cada dispositivo montado.

<b>Figura 10-3</b>: Informações sobre o espaço em disco utilizando o comando <code>df</code>.

### Verificando e Corrigindo Erros no Sistema de Arquivos

O comando <code>fsck</code> é utilizado para verificar a integridade de um sistema de arquivos. Antes de usar o <code>fsck</code>, é necessário desmontar o dispositivo:

```shell
kali > umount /dev/sdb1
kali > fsck -p /dev/sdb1
```

Isso verifica o dispositivo <code>sdb1</code> e repara quaisquer problemas detectados, como mostrado na <b>Figura 10-4</b>.

<b>Figura 10-4</b>: Verificação e reparo de sistemas de arquivos com o <code>fsck</code>.

### Criando Cópias Físicas de Dispositivos com <code>dd</code>

O comando <code>dd</code> é usado para fazer cópias físicas de dispositivos de armazenamento. Ele copia o dispositivo bit a bit, incluindo arquivos deletados. Por exemplo, para copiar uma unidade USB:

```javascript
kali > dd if=/dev/sdb of=/root/backup.img
```

Essa operação copia todo o conteúdo do dispositivo <code>sdb</code> para um arquivo de imagem chamado <code>backup.img</code>.

## Propriedades no Notion

- **Capítulo** — 10
- **Exercícios e respostas** — ["https://app.notion.com/p/1c3b843c69aa81209f15f59b0e46e974"]
- **Tags** — ["Gerenciamento de Sistemas de Arquivos e Dispositivos de Armazenamento"]

[Original no Notion](https://app.notion.com/p/1c3b843c69aa81aa8968edcd72ce133a)
