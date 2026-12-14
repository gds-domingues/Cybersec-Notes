# Package managers for installing applications

**Introdução aos Gerenciadores de Pacotes**

Um pacote é um componente de software que pode ser combinado com outros pacotes para formar uma aplicação. Alguns pacotes podem ser grandes o suficiente para formar aplicações por conta própria.

Os pacotes contêm os arquivos necessários para a instalação de uma aplicação. Esses arquivos incluem dependências, que são arquivos complementares usados para executar uma aplicação.

Os gerenciadores de pacotes podem ajudar a resolver quaisquer problemas com dependências e realizar outras tarefas de gerenciamento. Um gerenciador de pacotes é uma ferramenta que ajuda os usuários a instalar, gerenciar e remover pacotes ou aplicações. O Linux utiliza vários gerenciadores de pacotes.

Observação: É importante usar a versão mais recente de um pacote sempre que possível. A versão mais recente possui as correções de bugs e patches de segurança mais atualizados. Isso ajuda a manter o sistema mais seguro.

**Tipos de Gerenciadores de Pacotes**

Muitas distribuições Linux comumente usadas são derivadas da mesma distribuição principal. Por exemplo, KALI LINUX ™, Ubuntu e Parrot todos derivam do Debian. O CentOS vem do Red Hat.

Essa informação é útil ao instalar aplicações, pois determinados gerenciadores de pacotes funcionam com certas distribuições. Por exemplo, o Red Hat Package Manager (RPM) pode ser usado em distribuições Linux derivadas do Red Hat, e gerenciadores de pacotes como o dpkg podem ser usados em distribuições Linux derivadas do Debian.

Diferentes gerenciadores de pacotes geralmente usam extensões de arquivo diferentes. Por exemplo, o Red Hat Package Manager (RPM) tem arquivos que usam a extensão .rpm, como Package-Version-Release_Architecture.rpm. Gerenciadores de pacotes para distribuições Linux derivadas do Debian, como o dpkg, têm arquivos que usam a extensão .deb, como Package_Version-Release_Architecture.deb.

**Ferramentas de Gerenciamento de Pacotes**

Além dos gerenciadores de pacotes como RPM e dpkg, também existem ferramentas de gerenciamento de pacotes que permitem trabalhar facilmente com pacotes por meio do shell. Ferramentas de gerenciamento de pacotes são às vezes utilizadas em vez de gerenciadores de pacotes, pois permitem que os usuários realizem tarefas básicas, como a instalação de um novo pacote, de forma mais fácil. Duas ferramentas notáveis são o Advanced Package Tool (APT) e o Yellowdog Updater Modified (YUM).

**Advanced Package Tool (APT)**
O APT é uma ferramenta usada em distribuições derivadas do Debian. É executado a partir da interface de linha de comando para gerenciar, pesquisar e instalar pacotes.

**Yellowdog Updater Modified (YUM)**
O YUM é uma ferramenta usada em distribuições derivadas do Red Hat. É executado a partir da interface de linha de comando para gerenciar, pesquisar e instalar pacotes. O YUM trabalha com arquivos .rpm.

**Principais Conclusões**

Um pacote é um componente de software que pode ser combinado com outros pacotes para formar uma aplicação. Os pacotes podem ser gerenciados usando um gerenciador de pacotes. Existem vários gerenciadores de pacotes e ferramentas de gerenciamento de pacotes para diferentes distribuições Linux. Ferramentas de gerenciamento de pacotes permitem que os usuários trabalhem facilmente com pacotes por meio do shell. Distribuições Linux derivadas do Debian usam gerenciadores de pacotes como dpkg, além de ferramentas de gerenciamento de pacotes como o Advanced Package Tool (APT). Distribuições derivadas do Red Hat usam o Red Hat Package Manager (RPM) ou ferramentas como o Yellowdog Updater Modified (YUM).