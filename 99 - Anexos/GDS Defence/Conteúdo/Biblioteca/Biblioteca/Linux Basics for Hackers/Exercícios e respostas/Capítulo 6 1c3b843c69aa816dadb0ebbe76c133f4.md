# Capítulo 6

### Exercícios – Capítulo 6: Gerenciamento de Processos

1. Qual comando lista todos os processos em execução no sistema?
2. Como você pode encerrar um processo com o PID 4567?
3. Qual a função do comando `top`?
4. Como localizar o PID de um processo específico com `ps`?
5. O que acontece quando você usa o comando `kill -9`?
6. Como visualizar apenas os processos do usuário atual?
7. Qual comando exibe os processos em execução com informações detalhadas de CPU e memória?
8. Como alternar entre a exibição de processos em ordem de uso de memória no `top`?
9. O que o comando `pkill` faz, e como ele difere de `kill`?
10. Como enviar um sinal para recomeçar um processo sem terminá-lo?

### Respostas dos Exercícios – Capítulo 6

1. O comando é `ps aux`.
2. Use `kill 4567`.
3. O `top` exibe processos em tempo real, mostrando o uso da CPU e memória.
4. Use `ps aux | grep nome_do_processo`.
5. O `kill -9` força o encerramento imediato de um processo.
6. O comando é `ps ux`.
7. Use o comando `top`.
8. Pressione `M` enquanto estiver no `top` para ordenar por uso de memória.
9. O `pkill` encerra processos com base no nome, enquanto `kill` usa o PID.
10. Use `kill -HUP PID`.