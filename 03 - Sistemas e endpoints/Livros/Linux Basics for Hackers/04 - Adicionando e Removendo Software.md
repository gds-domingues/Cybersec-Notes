---
tipo: referência
notion_id: 1c3b843c69aa81ab85ace79c7c2aff73
fonte_url: https://app.notion.com/p/1c3b843c69aa81ab85ace79c7c2aff73
titulo_original: Capítulo 4
caminho_original:
- GDS Defence
- Conteúdo
- 'Biblioteca '
- Biblioteca
- Linux Basics for Hackers
- Linux Basics for Hackers
tags_originais:
- Adicionando e Removendo Software
ultima_edicao_origem: '2025-03-27T17:47:12.853Z'
tags:
- area/sistemas-e-endpoints
- tipo/referencia
- origem/gds-defence
- tecnologia/linux
- estudo/capitulo
- tema/sistemas-operacionais
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Biblioteca/Biblioteca/Linux Basics for Hackers/Linux Basics for Hackers/Capítulo 4 1c3b843c69aa81ab85ace79c7c2aff73.md
cobertura_conteudo: completa
responsavel: gds_area_03
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
notion_ids_associados:
- 1c3b843c69aa81fe8705f44244c4563d
fontes_associadas:
- https://app.notion.com/p/1c3b843c69aa81fe8705f44244c4563d
caminhos_notion_associados:
- GDS Defence / Cursos / 30 Dias de CyberSec / Linux Basics for Hackers
papel_estudo: capitulo
obra: Linux Basics for Hackers
capitulo: 4
cursos_associados:
- 30 Dias de CyberSec
ordem_leitura: 8
---
# 04 - Adicionando e Removendo Software

[[03 - Sistemas e endpoints/Livros/Linux Basics for Hackers/00 - Índice - Linux Basics for Hackers|Linux Basics for Hackers]]  ·  [[03 - Sistemas e endpoints/Livros/Linux Basics for Hackers/04 - Exercícios e respostas do capítulo 4|Prática]]  ·  [[03 - Sistemas e endpoints/Livros/Linux Basics for Hackers/03 - Analisando e Gerenciando Redes|← Anterior]]  ·  [[03 - Sistemas e endpoints/Livros/Linux Basics for Hackers/05 - Controlando Permissões de Arquivos e Diretórios|Próximo →]]

Também em [[01 - Fundamentos de segurança/Cursos/30 Dias de CyberSec/00 - Curso - 30 Dias de CyberSec|30 Dias de CyberSec]]

Tags: Adicionando e Removendo Software
Capítulo: 4

### Capítulo 4: Adicionando e Removendo Software

No sistema Kali Linux, gerenciar pacotes de software é uma tarefa essencial para manter suas ferramentas de hacking atualizadas e funcionando corretamente. Neste capítulo, você aprenderá como usar o apt, um dos principais gerenciadores de pacotes, para instalar, remover e atualizar software no Kali Linux.

### Usando apt para Gerenciar Software

O **apt** é o sistema de gerenciamento de pacotes padrão nas distribuições Linux baseadas no Debian, como o Kali. Com o apt, você pode buscar, instalar, remover e atualizar pacotes de software.

### Buscando um Pacote

Antes de instalar um pacote, você pode verificar se ele está disponível no seu repositório usando o comando `apt-cache search`. Por exemplo, se você quiser procurar o sistema de detecção de intrusões **Snort**, use o comando:

```sql
kali > apt-cache search snort
```

A saída do comando mostrará uma lista de pacotes correspondentes, como na **Figura 4-1**.

**Figura 4-1**: Resultado da busca de pacotes usando apt-cache.

### Instalando Software

Para instalar um software, você usa o comando `apt-get install`, seguido do nome do pacote. Por exemplo, para instalar o Snort, digite:

```arduino
kali > apt-get install snort
```

A instalação solicitará confirmação antes de proceder, conforme mostrado na **Figura 4-2**.

**Figura 4-2**: Instalação de software usando apt-get.

### Removendo Software

Para remover software, utilize o comando `apt-get remove`, seguido do nome do software que deseja remover:

```arduino
kali > apt-get remove snort
```

Isso removerá o pacote, como mostrado na **Figura 4-3**.

**Figura 4-3**: Remoção de software com apt-get.

### Atualizando e Atualizando Pacotes

Você pode atualizar todos os pacotes instalados em seu sistema com o comando `apt-get update`, que busca as atualizações disponíveis, seguido de `apt-get upgrade`, que instala as atualizações.

```sql
kali > apt-get update
kali > apt-get upgrade
```
