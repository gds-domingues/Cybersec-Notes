# Linux architecture explained

**User (Usuário)**
O usuário é a pessoa que interage com um computador. Eles iniciam e gerenciam tarefas de computador. O Linux é um sistema multiusuário, o que significa que vários usuários podem usar os mesmos recursos ao mesmo tempo.

**Applications (Aplicações)**
Uma aplicação é um programa que realiza uma tarefa específica. Existem muitas aplicações diferentes no seu computador. Algumas aplicações geralmente vêm pré-instaladas no seu computador, como calculadoras ou calendários. Outras aplicações podem precisar ser instaladas, como alguns navegadores da web ou clientes de e-mail. No Linux, você frequentemente usa um gerenciador de pacotes para instalar aplicações. Um gerenciador de pacotes é uma ferramenta que ajuda os usuários a instalar, gerenciar e remover pacotes ou aplicações. Um pacote é um software que pode ser combinado com outros pacotes para formar uma aplicação.

**Shell (Shell)**
O shell é o interpretador de linha de comando. Tudo inserido no shell é baseado em texto. O shell permite que os usuários deem comandos ao kernel e recebam respostas dele. Você pode pensar no shell como um tradutor entre você e seu computador. O shell traduz os comandos que você insere para que o computador possa realizar as tarefas desejadas.

**Filesystem Hierarchy Standard (FHS) (Padrão de Hierarquia do Sistema de Arquivos)**
O Filesystem Hierarchy Standard (FHS) é o componente do sistema operacional Linux que organiza dados. Ele especifica a localização onde os dados são armazenados no sistema operacional.

Um diretório é um arquivo que organiza onde outros arquivos são armazenados. Diretórios às vezes são chamados de "pastas" e podem conter arquivos ou outros diretórios. O FHS define como diretórios, conteúdos de diretórios e outros armazenamentos são organizados para que o sistema operacional saiba onde encontrar dados específicos.

**Kernel (Kernel)**
O kernel é o componente do sistema operacional Linux que gerencia processos e memória. Ele se comunica com as aplicações para rotear comandos. O kernel do Linux é exclusivo para o sistema operacional Linux e é fundamental para alocar recursos no sistema. O kernel controla todas as principais funções do hardware, o que pode ajudar a realizar tarefas de maneira mais eficiente.

**Hardware (Hardware)**
O hardware são os componentes físicos de um computador. Você pode estar familiarizado com alguns componentes de hardware, como discos rígidos ou CPUs. O hardware é categorizado como periférico ou interno.

**Peripheral devices (Dispositivos Periféricos)**
Dispositivos periféricos são componentes de hardware que estão conectados e controlados pelo sistema do computador. Eles não são componentes essenciais necessários para executar o sistema do computador. Dispositivos periféricos podem ser adicionados ou removidos livremente. Exemplos de dispositivos periféricos incluem monitores, impressoras, teclados e mouses.

**Internal hardware (Hardware Interno)**
Hardware interno são os componentes necessários para executar o computador. O hardware interno inclui uma placa de circuito principal e todos os componentes a ela conectados. Essa placa de circuito principal também é chamada de placa-mãe. O hardware interno inclui o seguinte:

- **Central Processing Unit (CPU) (Unidade Central de Processamento):** É o processador principal do computador, usado para realizar tarefas de computação geral em um computador. A CPU executa as instruções fornecidas pelos programas, o que permite que esses programas sejam executados.
- **Random Access Memory (RAM) (Memória de Acesso Aleatório):** É um componente de hardware usado para memória de curto prazo. É onde os dados são armazenados temporariamente enquanto você executa tarefas no seu computador. Por exemplo, se você estiver escrevendo um relatório no seu computador, os dados necessários para isso são armazenados na RAM. Após terminar de escrever o relatório e fechar o programa, esses dados são excluídos da RAM. As informações na RAM não podem ser acessadas depois que o computador é desligado. A CPU retira os dados da RAM para executar programas.
- **Hard drive (Disco rígido):** É um componente de hardware usado para memória de longo prazo. É onde programas e arquivos são armazenados para que o computador possa acessá-los mais tarde. As informações no disco rígido podem ser acessadas mesmo depois que o computador é desligado e ligado novamente. Um computador pode ter vários discos rígidos.

**Conclusões Importantes**
É importante para os analistas de segurança entenderem a arquitetura do Linux e como esses componentes estão organizados. Os componentes da arquitetura do Linux são o usuário, aplicações, shell, Padrão de Hierarquia do Sistema de Arquivos, kernel e hardware. Cada um desses componentes é crucial para o funcionamento do Linux.