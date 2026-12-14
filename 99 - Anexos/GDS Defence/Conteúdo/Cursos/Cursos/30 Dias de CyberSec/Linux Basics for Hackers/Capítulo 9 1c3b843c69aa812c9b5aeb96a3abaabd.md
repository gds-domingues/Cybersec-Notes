# Capítulo 9

Tags: Compactação e Arquivamento
Capítulo: 9

### Capítulo 9: Compactação e Arquivamento

A compactação e o arquivamento de arquivos são ferramentas essenciais ao lidar com grandes volumes de dados. Neste capítulo, abordaremos o uso de diferentes utilitários de compactação e arquivamento no Linux, como `tar`, `gzip`, `bzip2`, e `compress`.

### O que é Compactação?

Compactação é o processo de reduzir o tamanho dos arquivos para facilitar o armazenamento e a transmissão de dados. Existem dois tipos principais de compactação:

- **Compactação com Perda (Lossy)**: Reduz significativamente o tamanho dos arquivos, mas compromete a integridade das informações. Utilizada em arquivos de áudio e vídeo (ex.: MP3, MP4, JPEG).
- **Compactação Sem Perda (Lossless)**: Mantém a integridade completa do arquivo, sem perda de informações. É amplamente usada para compactar dados sensíveis, como scripts e documentos.

### Arquivando Arquivos com o `tar`

O comando `tar` é utilizado para agrupar múltiplos arquivos em um único arquivo compactado, chamado de tarball. Por exemplo, para criar um tarball de três arquivos de script:

```
kali > tar -cvf HackersArise.tar hackersarise1 hackersarise2 hackersarise3
```

Essa operação cria o arquivo `HackersArise.tar` contendo os três arquivos de script. A listagem desses arquivos pode ser exibida sem extraí-los:

```
kali > tar -tvf HackersArise.tar
```

### Compactando Arquivos com `gzip`

Após criar o arquivo `tar`, você pode compactá-lo com `gzip` para reduzir ainda mais o seu tamanho. O comando abaixo cria um arquivo `.tar.gz`:

```
kali > gzip HackersArise.tar
```