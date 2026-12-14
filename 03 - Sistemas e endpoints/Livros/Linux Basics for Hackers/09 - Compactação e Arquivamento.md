---
tipo: referência
notion_id: 1c3b843c69aa8148905cc293183cae34
fonte_url: https://app.notion.com/p/1c3b843c69aa8148905cc293183cae34
titulo_original: Capítulo 9
caminho_original:
- GDS Defence
- Conteúdo
- 'Biblioteca '
- Biblioteca
- Linux Basics for Hackers
- Linux Basics for Hackers
tags_originais:
- Compactação e Arquivamento
ultima_edicao_origem: '2025-03-27T17:47:12.854Z'
tags:
- area/sistemas-e-endpoints
- tipo/referencia
- origem/gds-defence
- tecnologia/linux
- estudo/capitulo
- tema/sistemas-operacionais
estado_importacao: integral
cobertura_conteudo: completa
responsavel: gds_area_03
estado_pendencia: sem_pendencias_identificadas
pendencias: []
notion_ids_associados:
- 1c3b843c69aa812c9b5aeb96a3abaabd
fontes_associadas:
- https://app.notion.com/p/1c3b843c69aa812c9b5aeb96a3abaabd
caminhos_notion_associados:
- GDS Defence / Cursos / 30 Dias de CyberSec / Linux Basics for Hackers
papel_estudo: capitulo
obra: Linux Basics for Hackers
capitulo: 9
cursos_associados:
- 30 Dias de CyberSec
ordem_leitura: 18
---
# 09 - Compactação e Arquivamento

[[03 - Sistemas e endpoints/Livros/Linux Basics for Hackers/00 - Índice - Linux Basics for Hackers|Linux Basics for Hackers]]  ·  [[03 - Sistemas e endpoints/Livros/Linux Basics for Hackers/09 - Exercícios e respostas do capítulo 9|Prática]]  ·  [[03 - Sistemas e endpoints/Livros/Linux Basics for Hackers/08 - Scripting Bash|← Anterior]]  ·  [[03 - Sistemas e endpoints/Livros/Linux Basics for Hackers/10 - Gerenciamento de Sistemas de Arquivos e Dispositivos de Armazenamento|Próximo →]]

Também em [[01 - Fundamentos de segurança/Cursos/30 Dias de CyberSec/00 - Curso - 30 Dias de CyberSec|30 Dias de CyberSec]]

### Capítulo 9: Compactação e Arquivamento

A compactação e o arquivamento de arquivos são ferramentas essenciais ao lidar com grandes volumes de dados. Neste capítulo, abordaremos o uso de diferentes utilitários de compactação e arquivamento no Linux, como <code>tar</code>, <code>gzip</code>, <code>bzip2</code>, e <code>compress</code>.

### O que é Compactação?

Compactação é o processo de reduzir o tamanho dos arquivos para facilitar o armazenamento e a transmissão de dados. Existem dois tipos principais de compactação:

- <b>Compactação com Perda (Lossy)</b>: Reduz significativamente o tamanho dos arquivos, mas compromete a integridade das informações. Utilizada em arquivos de áudio e vídeo (ex.: MP3, MP4, JPEG).
- <b>Compactação Sem Perda (Lossless)</b>: Mantém a integridade completa do arquivo, sem perda de informações. É amplamente usada para compactar dados sensíveis, como scripts e documentos.

### Arquivando Arquivos com o <code>tar</code>

O comando <code>tar</code> é utilizado para agrupar múltiplos arquivos em um único arquivo compactado, chamado de tarball. Por exemplo, para criar um tarball de três arquivos de script:

```txt
kali > tar -cvf HackersArise.tar hackersarise1 hackersarise2 hackersarise3
```

Essa operação cria o arquivo <code>HackersArise.tar</code> contendo os três arquivos de script. A listagem desses arquivos pode ser exibida sem extraí-los:

```txt
kali > tar -tvf HackersArise.tar
```

### Compactando Arquivos com <code>gzip</code>

Após criar o arquivo <code>tar</code>, você pode compactá-lo com <code>gzip</code> para reduzir ainda mais o seu tamanho. O comando abaixo cria um arquivo <code>.tar.gz</code>:

```txt
kali > gzip HackersArise.tar
```

## Propriedades no Notion

- **Capítulo** — 9
- **Exercícios e respostas** — ["https://app.notion.com/p/1c3b843c69aa81689cfcc95aadfd80e7"]
- **Tags** — ["Compactação e Arquivamento"]

[Original no Notion](https://app.notion.com/p/1c3b843c69aa8148905cc293183cae34)
