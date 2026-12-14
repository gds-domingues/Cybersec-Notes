# Capítulo 10

Tags: Gerenciamento de Sistemas de Arquivos e Dispositivos de Armazenamento
Capítulo: 10

### Capítulo 10: Gerenciamento de Sistemas de Arquivos e Dispositivos de Armazenamento

O gerenciamento de dispositivos de armazenamento e sistemas de arquivos é uma tarefa fundamental para qualquer hacker que trabalha com sistemas Linux. Neste capítulo, veremos como o Linux representa dispositivos de armazenamento e aprenderemos como montar, desmontar e gerenciar sistemas de arquivos e dispositivos.

### O Diretório `/dev`

No Linux, cada dispositivo de hardware é representado por um arquivo dentro do diretório `/dev`. Vamos começar verificando o conteúdo desse diretório para visualizar os dispositivos conectados ao sistema.

```bash
kali > cd /dev
kali > ls -l
```

A listagem longa mostra informações detalhadas sobre os dispositivos. Como mostrado na **Figura 10-1**, você verá dispositivos como `sda`, que representam o disco rígido, e `sdb`, que pode ser uma unidade USB.

**Figura 10-1**: Listagem longa dos dispositivos no diretório `/dev`.

### Como o Linux Representa Dispositivos de Armazenamento

O Linux utiliza rótulos lógicos para representar dispositivos de armazenamento, que podem mudar dependendo de onde o dispositivo é montado. O dispositivo `sda` geralmente representa o primeiro disco SATA, enquanto `sdb` pode representar uma segunda unidade de armazenamento. Além disso, os dispositivos podem ser divididos em partições, como `sda1`, `sda2`, etc., como mostrado na **Figura 10-2**.

**Figura 10-2**: Representação de dispositivos de armazenamento e partições no Linux.

### Montando e Desmontando Dispositivos de Armazenamento

Para acessar os dados de um dispositivo de armazenamento, ele deve ser "montado" no sistema de arquivos. O ponto de montagem é o local no sistema onde o dispositivo será acessado, como `/mnt` ou `/media`.

Para montar um dispositivo de armazenamento manualmente:

```bash
kali > mount /dev/sdb1 /mnt
```

Isso monta o dispositivo `sdb1` no diretório `/mnt`. Para desmontar o dispositivo, use o comando `umount`:

```bash
kali > umount /dev/sdb1
```

Lembre-se de sempre desmontar um dispositivo antes de removê-lo fisicamente do sistema para evitar perda de dados.

### Verificando o Espaço Livre em Discos

O comando `df` exibe informações sobre o uso de espaço em disco. Por exemplo, para verificar quanto espaço resta em seu disco principal:

```bash
kali > df -h
```

A saída será semelhante à da **Figura 10-3**, mostrando o espaço utilizado e disponível em cada dispositivo montado.

**Figura 10-3**: Informações sobre o espaço em disco utilizando o comando `df`.

### Verificando e Corrigindo Erros no Sistema de Arquivos

O comando `fsck` é utilizado para verificar a integridade de um sistema de arquivos. Antes de usar o `fsck`, é necessário desmontar o dispositivo:

```bash
kali > umount /dev/sdb1
kali > fsck -p /dev/sdb1
```

Isso verifica o dispositivo `sdb1` e repara quaisquer problemas detectados, como mostrado na **Figura 10-4**.

**Figura 10-4**: Verificação e reparo de sistemas de arquivos com o `fsck`.

### Criando Cópias Físicas de Dispositivos com `dd`

O comando `dd` é usado para fazer cópias físicas de dispositivos de armazenamento. Ele copia o dispositivo bit a bit, incluindo arquivos deletados. Por exemplo, para copiar uma unidade USB:

```jsx
kali > dd if=/dev/sdb of=/root/backup.img
```

Essa operação copia todo o conteúdo do dispositivo `sdb` para um arquivo de imagem chamado `backup.img`.