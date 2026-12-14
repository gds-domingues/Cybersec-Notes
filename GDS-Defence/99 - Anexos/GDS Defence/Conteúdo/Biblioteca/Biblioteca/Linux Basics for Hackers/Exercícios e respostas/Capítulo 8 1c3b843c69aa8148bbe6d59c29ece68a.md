# Capítulo 8

### Exercícios – Capítulo 8: Scripting em Bash

1. Como criar um script em Bash?
2. Qual o comando para tornar um script executável?
3. Como você executa um script Bash no terminal?
4. Explique a função do `#!/bin/bash` no início de um script.
5. Como acessar o primeiro parâmetro passado para um script Bash?
6. Como solicitar entrada do usuário em um script?
7. O que o comando `chmod +x` faz com o script?
8. Como passar variáveis de ambiente para um script?
9. Como verificar o número de argumentos passados para um script?
10. Como usar um loop `for` para iterar sobre uma lista de valores em um script?

---

### Respostas dos Exercícios – Capítulo 8

1. Use `nano nome_do_script.sh` para criar um arquivo.
2. Use `chmod +x nome_do_script`.
3. O comando é `./nome_do_script.sh`.
4. O `#!/bin/bash` indica que o script será interpretado pela shell Bash.
5. O primeiro parâmetro é acessado com `$1`.
6. Use `read` para solicitar entrada do usuário.
7. O comando `chmod +x` torna o script executável.
8. Use `export` para passar variáveis de ambiente.
9. O número de argumentos pode ser verificado com `$#`.
10. Use um loop `for` assim:

```bash
for valor in 1 2 3; do
  echo $valor
done
```