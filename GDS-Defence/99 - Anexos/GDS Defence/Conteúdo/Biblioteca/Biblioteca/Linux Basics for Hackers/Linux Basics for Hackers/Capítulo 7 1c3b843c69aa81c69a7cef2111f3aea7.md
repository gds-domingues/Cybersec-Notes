# Capítulo 7

Tags: Gerenciamento de Variáveis de Ambiente de Usuário
Capítulo: 7

### Capítulo 7: Gerenciando Variáveis de Ambiente de Usuário

As variáveis de ambiente controlam muitos aspectos do comportamento do shell e dos programas. Elas armazenam informações que podem ser usadas pelos programas em execução no sistema. Saber como definir, modificar e visualizar essas variáveis é essencial ao trabalhar com o Linux.

### Visualizando Variáveis de Ambiente

O comando `printenv` exibe as variáveis de ambiente atuais. Para listar todas as variáveis definidas:

```bash
kali > printenv
```

Você verá uma saída listando todas as variáveis, como na **Figura 7-1**.

**Figura 7-1**: Saída do comando `printenv`.

### Definindo Variáveis de Ambiente Temporárias

Para definir uma variável de ambiente temporária (válida apenas durante a sessão atual), use o comando `export`. Por exemplo, para definir a variável `MYVAR` com o valor "meu_valor":

```arduino
kali > export MYVAR=meu_valor
```

Isso cria a variável, mas ela será apagada ao sair da sessão, como mostrado na **Figura 7-2**.

**Figura 7-2**: Definindo uma variável de ambiente temporária.

### Definindo Variáveis de Ambiente Permanentes

Para tornar uma variável de ambiente permanente, adicione-a ao arquivo `.bashrc` ou `.bash_profile` no diretório home do usuário. Por exemplo:

```bash
kali > echo 'export MYVAR=meu_valor' >> ~/.bashrc
```