# Capítulo 8

Tags: Scripting Bash
Capítulo: 8

### Capítulo 8: Scripting em Bash

Escrever scripts em Bash é uma habilidade fundamental para hackers e administradores de sistemas. Com scripts, você pode automatizar tarefas repetitivas e criar ferramentas personalizadas. Vamos criar nosso primeiro script.

### Criando um Script Simples

Primeiro, crie um arquivo para o script:

```
kali > nano meu_script.sh
```

Em seguida, adicione o seguinte código:

```bash
#!/bin/bash
echo "Olá, Hackers-Arise!"
```

Salve o arquivo e torne-o executável:

```bash
kali > chmod +x meu_script.sh
```

Agora, execute o script:

```bash
kali > ./meu_script.sh
```

A saída no terminal deve ser "Olá, Hackers-Arise!", como mostrado na **Figura 8-1**.

**Figura 8-1**: Executando um script Bash.

### Adicionando Variáveis e Entrada de Usuário

Você pode melhorar seus scripts adicionando variáveis e solicitando entrada do usuário. Aqui está um exemplo de script que solicita o nome do usuário e o capítulo em que ele está:

```bash
#!/bin/bash
echo "Qual é o seu nome?"
read nome
echo "Em qual capítulo você está?"
read capitulo
echo "Bem-vindo, $nome, ao capítulo $capitulo!"
```

Salve este arquivo como `welcome_script.sh` e torne-o executável:

```bash
kali > chmod +x welcome_script.sh
```

Ao executá-lo, o script pedirá seu nome e o número do capítulo, e retornará uma saudação personalizada, conforme mostrado na **Figura 8-2**.

**Figura 8-2**: Script solicitando entrada de usuário e utilizando variáveis.