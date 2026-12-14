---
tipo: curso
notion_id: 1c3b843c69aa8162bdc3f334bd93f7f6
fonte_url: https://app.notion.com/p/1c3b843c69aa8162bdc3f334bd93f7f6
titulo_original: Bandit
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
- OverTheWire
tags_originais: []
ultima_edicao_origem: '2025-03-27T17:38:49.688Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- estudo/indice-curso
- tema/pratica
- grafo/entrada
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/OverTheWire/Bandit 1c3b843c69aa8162bdc3f334bd93f7f6.md
cobertura_conteudo: completa
responsavel: gds_area_14
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
papel_estudo: indice-curso
curso: OverTheWire
visao_grafo: entrada
---
# Bandit

[[00 - Início e mapas/Cursos|Cursos]]  ·  [[14 - Red Team e avaliação de segurança/Mapa - Red Team e avaliação de segurança|Red Team e avaliação de segurança]]

# Descrição

O desafio Bandit é direcionado para iniciantes absolutos. Ele ensinará os fundamentos necessários para poder jogar outros wargames. Se perceber que algo essencial está faltando ou tiver ideias para novos níveis, por favor, nos avise!

**Nota para iniciantes**
Este jogo, como a maioria dos outros jogos, é organizado em níveis. Você começa no Nível 0 e tenta "vencer" ou "terminar" ele. Terminar um nível resulta em informações sobre como iniciar o próximo nível. As páginas neste site para "Nível <X>" contêm informações sobre como iniciar o nível X do nível anterior. Por exemplo, a página para o Nível 1 tem informações sobre como obter acesso do Nível 0 ao Nível 1. Todos os níveis deste jogo têm uma página neste site e todos estão vinculados ao menu lateral esquerdo desta página.

Você encontrará muitas situações em que não terá ideia do que deve fazer. Não entre em pânico! Não desista! O objetivo deste jogo é que você aprenda os fundamentos. Fazer parte da aprendizagem dos fundamentos é ler muitas informações novas. Se nunca usou a linha de comando antes, uma boa leitura inicial é esta introdução aos comandos do usuário.

Existem várias coisas que você pode tentar quando não souber como continuar:

Primeiro, se conhece um comando, mas não sabe como usá-lo, tente o manual (página man) digitando man <comando>. Por exemplo, man ls para aprender sobre o comando "ls". O comando "man" também possui um manual, experimente! Ao usar o man, pressione q para sair (você também pode usar / e n e N para pesquisar).
Segundo, se não houver página man, o comando pode ser um built-in do shell. Nesse caso, use o comando "help <X>". Por exemplo, help cd
Além disso, seu mecanismo de pesquisa favorito é seu amigo. Aprenda a usá-lo! Recomendo o Google.
Por último, se ainda estiver preso, pode nos encontrar via chat.
Você está pronto para começar! Comece com o Nível 0, vinculado à esquerda desta página. Boa sorte!

**Nota para máquinas virtuais:** Você pode falhar ao conectar-se a overthewire.org via SSH com um erro de "pipe quebrado" quando o adaptador de rede da VM estiver configurado para usar o modo NAT. Adicionar a configuração IPQoS throughput em /etc/ssh/ssh_config deve resolver o problema. Se isso não resolver seu problema, a única opção então é mudar o adaptador para o modo Bridged.

# Desafios

## 0 → 1

```bash
ssh bandit.labs.overthewire.org -p 2220 -l bandit0
```

```bash
bandit0@bandit:~$ ls
readme
bandit0@bandit:~$ cat readme
```

```bash
NH2SXQwcBdpmTEzi3bvBHMM9H66vVXjL
```

## 1 → 2

```bash
ssh bandit.labs.overthewire.org -p 2220 -l bandit1
```

```bash
bandit1@bandit:~$ ls
-
bandit1@bandit:~$ cat < -
```

```bash
rRGizSaX8Mk1RTb1CNQoXTcYZWU6lgzi
```

## 2 → 3

```bash
ssh bandit.labs.overthewire.org -p 2220 -l bandit2
```

```bash
bandit2@bandit:~$ ls
spaces in this filename
bandit2@bandit:~$ cat spaces\ in\ this\ filename
```

```bash
aBZ0W5EmUfAf7kHTQeOwd8bauFJ2lAiG
```

## 3 → 4

```bash
ssh bandit.labs.overthewire.org -p 2220 -l bandit3
```

```bash
bandit3@bandit:~$ ls
inhere
bandit3@bandit:~$ cd inhere
bandit3@bandit:~/inhere$ ls -la
total 12
drwxr-xr-x 2 root    root    4096 Oct  5  2023 .
drwxr-xr-x 3 root    root    4096 Oct  5  2023 ..
-rw-r----- 1 bandit4 bandit3   33 Oct  5  2023 .hidden
bandit3@bandit:~/inhere$ cat .hidden
```

```bash
2EW7BBsr6aMMoJ2HjW067dm8EgX26xNe
```

## 4 → 5

```bash
ssh bandit.labs.overthewire.org -p 2220 -l bandit4
```

```bash
bandit4@bandit:~$ ls
inhere
bandit4@bandit:~$ cd inhere
bandit4@bandit:~/inhere$ ls -la
total 48
drwxr-xr-x 2 root    root    4096 Oct  5  2023 .
drwxr-xr-x 3 root    root    4096 Oct  5  2023 ..
-rw-r----- 1 bandit5 bandit4   33 Oct  5  2023 -file00
-rw-r----- 1 bandit5 bandit4   33 Oct  5  2023 -file01
-rw-r----- 1 bandit5 bandit4   33 Oct  5  2023 -file02
-rw-r----- 1 bandit5 bandit4   33 Oct  5  2023 -file03
-rw-r----- 1 bandit5 bandit4   33 Oct  5  2023 -file04
-rw-r----- 1 bandit5 bandit4   33 Oct  5  2023 -file05
-rw-r----- 1 bandit5 bandit4   33 Oct  5  2023 -file06
-rw-r----- 1 bandit5 bandit4   33 Oct  5  2023 -file07
-rw-r----- 1 bandit5 bandit4   33 Oct  5  2023 -file08
-rw-r----- 1 bandit5 bandit4   33 Oct  5  2023 -file09
bandit4@bandit:~/inhere$ cat ./-file07
```

```bash
lrIWWI6bB37kxfiCQZqUdOIYfr6eEeqR
```

## 5 → 6

```bash
ssh bandit.labs.overthewire.org -p 2220 -l bandit5
```

```bash
bandit5@bandit:~$ ls
inhere
bandit5@bandit:~$ cd inhere
bandit5@bandit:~/inhere$ find \! -executable -exec ls -lah {} \;
-rw-r----- 1 root bandit5 1.1K Oct  5  2023 ./maybehere07/.file2
cat ./maybehere07/.file2
```

```bash
P4L4vucdmLnm8I7Vl7jG1ApGSfjYKqJU
```

## 6 → 7

```bash
ssh bandit.labs.overthewire.org -p 2220 -l bandit6
```

```bash
cd ..
cd ..
find -group bandit6 -exec find -user bandit7 {} \;
77124      4 -rw-r-----   1 bandit7  bandit6        33 Oct  5  2023 ./var/lib/dpkg/info/bandit7.password
bandit6@bandit:/$ cat ./var/lib/dpkg/info/bandit7.password
```

```bash
z7WtoNQU2XfjmMtWA8u5rN4vzqu4v99S
```

## 7 → 8

```bash
ssh bandit.labs.overthewire.org -p 2220 -l bandit7
```

```bash
bandit7@bandit:~$ ls
data.txt
bandit7@bandit:~$ cat data.txt | grep millionth
millionth       TESKZC0XvTetK0S9xNwm25STk5iWrBvP
```

```bash
TESKZC0XvTetK0S9xNwm25STk5iWrBvP
```

## 8 → 9

```bash
ssh bandit.labs.overthewire.org -p 2220 -l bandit8
```

```bash
bandit8@bandit:~$ ls
data.txt
bandit8@bandit:~$ grep -f <(sort data.txt | uniq -u) data.txt
```

```bash
EN632PlfYiZbn3PhVK3XOGSlNInNE00t
```

## 9 → 10

```bash
ssh bandit.labs.overthewire.org -p 2220 -l bandit9
```

```bash
bandit9@bandit:~$ ls
data.txt
bandit9@bandit:~$ strings data.txt | grep ===
x]T========== theG)"
========== passwordk^
========== is
```

```bash
G7w8LIi6J3kTb8A7j9LgrywtEUlyyp6s
```

## 10 → 11

```bash
ssh bandit.labs.overthewire.org -p 2220 -l bandit10
```

```bash
bandit10@bandit:~$ ls
data.txt
bandit10@bandit:~$ base64 -d data.txt
The password is 
```

```bash
6zPeziLdR2RKNdNYFNb6nVCKzphlXHBM
```

## 11 → 12

```bash
ssh bandit.labs.overthewire.org -p 2220 -l bandit11
```

```bash
bandit11@bandit:~$ ls
data.txt
bandit11@bandit:~$ cat data.txt
Gur cnffjbeq vf WIAOOSFzMjXXBC0KoSKBbJ8puQm5lIEi
Rot13 decoding...
The password is 
```

```bash
JVNBBFSmZwKKOP0XbFXOoW8chDz5yVRv
```

## 12 → 13

```bash
ssh bandit.labs.overthewire.org -p 2220 -l bandit12
```

```markdown
bandit12@bandit:/
bandit12@bandit:/tmp/hexdump$ xxd -r data.txt > data2
bandit12@bandit:/tmp/hexdump$ ls
data2  data.txt
bandit12@bandit:/tmp/hexdump$ file data2
data2: gzip compressed data, was "data2.bin", last modified: Thu Oct  5 06:19:20 2023, max compression, from Unix, original size modulo 2^32 573
bandit12@bandit:/tmp/hexdump$ mv data2 data2.gz
bandit12@bandit:/tmp/hexdump$ ls
data2.gz  data.txt
bandit12@bandit:/tmp/hexdump$ file data2.gz
data2.gz: bzip2 compressed data, block size = 900k
bandit12@bandit:/tmp/hexdump$ mv data2.gz data2.bz2
bandit12@bandit:/tmp/hexdump$ ls
data2.bz2  data.txt
bandit12@bandit:/tmp/hexdump$ file data2.bz2
data2.bz2: bzip2 compressed data, block size = 900k
bandit12@bandit:/tmp/hexdump$ bzip2 -d data2.bz2
bandit12@bandit:/tmp/hexdump$ ls
data2  data.txt
bandit12@bandit:/tmp/hexdump$ file data2
data2: gzip compressed data, was "data4.bin", last modified: Thu Oct  5 06:19:20 2023, max compression, from Unix, original size modulo 2^32 20480
bandit12@bandit:/tmp/hexdump$ mv data2 data2.gz
bandit12@bandit:/tmp/hexdump$ gunzip data2.gz
bandit12@bandit:/tmp/hexdump$ ls
data2  data.txt
bandit12@bandit:/tmp/hexdump$ file data2
data2: POSIX tar archive (GNU)
bandit12@bandit:/tmp/hexdump$ mv data2 data2.tar
bandit12@bandit:/tmp/hexdump$ tar -xf data2.tar
bandit12@bandit:/tmp/hexdump$ ls
data2.tar  data5.bin  data.txt
bandit12@bandit:/tmp/hexdump$ file data5.bin
data5.bin: POSIX tar archive (GNU)
bandit12@bandit:/tmp/hexdump$ mv data5.bin data5.tar
bandit12@bandit:/tmp/hexdump$ tar -xf data5.tar
bandit12@bandit:/tmp/hexdump$ ls
data2.tar  data5.tar  data6.bin  data.txt
bandit12@bandit:/tmp/hexdump$ file data6.bin
data6.bin: bzip2 compressed data, block size = 900k
bandit12@bandit:/tmp/hexdump$ mv data6.bin data6.bz2
bandit12@bandit:/tmp/hexdump$ bzip2 -d data6.bz2
bandit12@bandit:/tmp/hexdump$ ls
data2.tar  data5.tar  data6  data.txt
bandit12@bandit:/tmp/hexdump$ file data6
data6: POSIX tar archive (GNU)
bandit12@bandit:/tmp/hexdump$ mv data6 data6.tar
bandit12@bandit:/tmp/hexdump$ tar -xf data6.tar
bandit12@bandit:/tmp/hexdump$ ls
data2.tar  data5.tar  data6.tar  data8.bin  data.txt
bandit12@bandit:/tmp/hexdump$ file data8.bin
data8.bin: gzip compressed data, was "data9.bin", last modified: Thu Oct  5 06:19:20 2023, max compression, from Unix, original size modulo 2^32 49
bandit12@bandit:/tmp/hexdump$ mv data8.bin data8.gz
bandit12@bandit:/tmp/hexdump$ gunzip data8.gz
bandit12@bandit:/tmp/hexdump$ ls
data2.tar  data5.tar  data6.tar  data8  data.txt
bandit12@bandit:/tmp/hexdump$ cat data8
The password is 
```

```bash
wbWdlBxEir4CaE8LaPhauuOo6pwRmrDw
```

## 13 → 14

```bash
ssh bandit.labs.overthewire.org -p 2220 -l bandit13
```

```bash
bandit13@bandit:~$ ls
sshkey.private
ssh -i sshkey.private bandit14@localhost -p 2220
bandit14@bandit:~$ cd /etc/bandit_pass/
bandit14@bandit:/etc/bandit_pass$ ls
bandit0   bandit11  bandit14  bandit17  bandit2   bandit22  bandit25  bandit28  bandit30  bandit33  bandit6  bandit9
bandit1   bandit12  bandit15  bandit18  bandit20  bandit23  bandit26  bandit29  bandit31  bandit4   bandit7
bandit10  bandit13  bandit16  bandit19  bandit21  bandit24  bandit27  bandit3   bandit32  bandit5   bandit8
bandit14@bandit:/etc/bandit_pass$ cat bandit14
```

```bash
fGrHPx402xGC7U7rXKDaxiWFTOiF0ENq
```

## 14 → 15

```bash
ssh bandit.labs.overthewire.org -p 2220 -l bandit14
```

```bash
bandit14@bandit:~$ nc localhost 30000
fGrHPx402xGC7U7rXKDaxiWFTOiF0ENq
Correct!
```

```bash
jN2kgmIXJ6fShzhT2avhotn4Zcka6tnt
```

## 15 → 16

```bash
ssh bandit.labs.overthewire.org -p 2220 -l bandit15
```

```bash
bandit15@bandit:~$ openssl s_client -connect localhost:30001
jN2kgmIXJ6fShzhT2avhotn4Zcka6tnt
Correct!
```

```bash
JQttfApK4SeyHwDlI9SXGR50qclOAil1
```

## 16 → 17

```bash
ssh bandit.labs.overthewire.org -p 2220 -l bandit16
```

```bash
bandit16@bandit:~$ mkdir -p /tmp/bandit17
bandit16@bandit:~$ cd /tmp/bandit17
bandit16@bandit:/tmp/bandit17$ openssl s_client -connect localhost:31790
bandit16@bandit:/tmp/bandit17$ nano bandit17.private (paste the key)
bandit16@bandit:/tmp/bandit17$ chmod 600 bandit17.private
bandit16@bandit:/tmp/bandit17$ ssh -i ./privatekey.private bandit17@localhost -p 2220
bandit17@bandit:~$ ls
passwords.new  passwords.old
bandit17@bandit:~$ cd /etc/bandit_pass
bandit17@bandit:/etc/bandit_pass$ ls
bandit0   bandit11  bandit14  bandit17  bandit2   bandit22  bandit25  bandit28  bandit30  bandit33  bandit6  bandit9
bandit1   bandit12  bandit15  bandit18  bandit20  bandit23  bandit26  bandit29  bandit31  bandit4   bandit7
bandit10  bandit13  bandit16  bandit19  bandit21  bandit24  bandit27  bandit3   bandit32  bandit5   bandit8
bandit17@bandit:/etc/bandit_pass$ cat bandit17
```

```bash
VwOSWtCA7lRKkTfbr2IDh6awj9RNZM5e
```

## 17 → 18

```bash
ssh bandit.labs.overthewire.org -p 2220 -l bandit17
```

```bash
bandit17@bandit:~$ ls
passwords.new  passwords.old
bandit17@bandit:~$ diff passwords.new passwords.old
42c42
< hga5tuuCLF6fFzUpnagiMN8ssu9LFrdg
---
> p6ggwdNHncnmCNxuAt0KtKVq185ZU7AW
```

```bash
hga5tuuCLF6fFzUpnagiMN8ssu9LFrdg
```

## 18 → 19

```bash
ssh bandit.labs.overthewire.org -p 2220 -l bandit18
```

```bash
ssh bandit18@bandit.labs.overthewire.org "bash --norc"
ls
readme
cat readme
```

```bash
awhqfNnAbc1naukrpqDYcF95h7HoMTrC
```

## 19 → 20

```bash
ssh bandit.labs.overthewire.org -p 2220 -l bandit19
```

```bash
bandit19@bandit:~$ ls
bandit20-do
bandit19@bandit:~$ ./bandit20-do id
uid=11019(bandit19) gid=11019(bandit19) euid=11020(bandit20) groups=11019(bandit19)
bandit19@bandit:~$ ./bandit20-do cat /etc/bandit_pass/bandit20
```

```bash
VxCazJaVykI6W36BkBU0mJTCM8rR95XT
```
