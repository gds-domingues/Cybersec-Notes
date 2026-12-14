# The command line in use

Anteriormente, você explorou as interfaces gráficas do usuário (GUI) e as interfaces de usuário de linha de comando (CLI). Nesta leitura, você comparará essas duas interfaces e aprenderá mais sobre como elas são usadas em cibersegurança.

CLI vs. GUI
Uma interface gráfica do usuário (GUI) é uma interface que usa ícones na tela para gerenciar diferentes tarefas no computador. Uma interface de linha de comando (CLI) é uma interface de usuário baseada em texto que usa comandos para interagir com o computador.

Exibição
Uma diferença notável entre essas duas interfaces é como elas aparecem na tela. Uma GUI tem gráficos e ícones, como os ícones na área de trabalho ou na barra de tarefas para iniciar programas. Em contraste, uma CLI possui apenas texto. Parece semelhante a linhas de código.

![Untitled](../../../../../../../attachments/93b5c344-40ad-4609-9e7e-03d24706ec87/Untitled.png)

Lado a lado, comparação de uma interface gráfica do usuário com ícones e uma interface de linha de comando com código.
Função
Essas duas interfaces também diferem em como funcionam. Uma GUI é uma interface que só permite fazer uma solicitação por vez. No entanto, uma CLI permite fazer várias solicitações ao mesmo tempo.

Vantagens de uma CLI em cibersegurança
A escolha entre usar uma GUI ou CLI é em parte baseada na preferência pessoal, mas os analistas de segurança devem ser capazes de usar ambas as interfaces. Usar uma CLI pode oferecer certas vantagens.

Eficiência
Alguns preferem a CLI porque pode ser usada mais rapidamente quando se sabe como gerenciar essa interface. Para um novo usuário, uma GUI pode ser mais eficiente porque é mais fácil para iniciantes navegar.

Como uma CLI pode aceitar várias solicitações ao mesmo tempo, ela é mais poderosa quando você precisa realizar várias tarefas de maneira eficiente. Por exemplo, se você precisasse criar vários arquivos novos em seu sistema, poderia realizar rapidamente essa tarefa em uma CLI. Se estivesse usando uma GUI, isso poderia levar muito mais tempo, pois você teria que repetir as mesmas etapas para cada novo arquivo.

Histórico de comandos
Para analistas de segurança, usar a CLI do Linux é útil porque ela registra um arquivo de histórico de todos os comandos e ações na CLI. Se estivesse usando uma GUI, suas ações não seriam necessariamente salvas em um arquivo de histórico.

Por exemplo, você pode estar em uma situação em que está respondendo a um incidente usando um playbook. As instruções do playbook exigem que você execute uma série de comandos diferentes. Se você usasse uma CLI, poderia voltar ao histórico e garantir que todos os comandos foram usados corretamente. Isso poderia ser útil se houvesse problemas ao usar o playbook e você precisasse revisar as etapas que realizou na linha de comando.

Além disso, se você suspeitar que um invasor comprometeu seu sistema, poderá rastrear suas ações usando o arquivo de histórico.

Principais conclusões
GUIs e CLIs são dois tipos de interfaces do usuário com os quais os analistas de segurança devem estar familiarizados. Existem várias diferenças entre uma GUI e uma CLI, incluindo suas exibições e como funcionam. Ao trabalhar em cibersegurança, uma CLI é frequentemente preferida em relação a uma GUI porque pode lidar com várias tarefas simultaneamente e inclui um arquivo de histórico.