# Capítulo 4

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