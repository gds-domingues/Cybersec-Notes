# Capítulo 15

### Exercícios – Capítulo 15: Gerenciando o Kernel do Linux e Módulos de Kernel Carregáveis

1. O que são LKMs e qual é sua função no Linux?
2. Qual comando exibe informações detalhadas sobre a versão do kernel?
3. Como você ajusta os parâmetros do kernel temporariamente com sysctl?
4. Qual arquivo deve ser editado para fazer alterações permanentes no kernel com sysctl?
5. Qual comando lista todos os módulos de kernel carregados no sistema?
6. Como você carrega um módulo de kernel e garante que suas dependências sejam tratadas?
7. Explique a função do comando `modinfo`.
8. Qual o procedimento para remover um módulo de kernel do sistema?
9. Como verificar se um módulo de kernel foi carregado corretamente após sua inserção?
10. Quais são os riscos de se adicionar um LKM malicioso ao kernel?

### Respostas dos Exercícios – Capítulo 15

1. LKMs são módulos que podem ser carregados e descarregados do kernel sem a necessidade de recompilá-lo, permitindo que funcionalidades sejam adicionadas ou removidas dinamicamente.
2. O comando é `uname -a`.
3. Use o comando `sysctl -w`.
4. O arquivo a ser editado é `/etc/sysctl.conf`.
5. O comando é `lsmod`.
6. Use o comando `modprobe nome_do_módulo`.
7. O `modinfo` exibe informações detalhadas sobre um módulo de kernel, como sua versão e dependências.
8. Para remover um módulo, use o comando `modprobe -r nome_do_módulo`.
9. Use o comando `dmesg` para verificar se o módulo foi carregado corretamente.
10. Um LKM malicioso pode dar controle total do sistema ao invasor, permitindo manipular processos, ocultar atividades e comprometer a segurança do sistema.