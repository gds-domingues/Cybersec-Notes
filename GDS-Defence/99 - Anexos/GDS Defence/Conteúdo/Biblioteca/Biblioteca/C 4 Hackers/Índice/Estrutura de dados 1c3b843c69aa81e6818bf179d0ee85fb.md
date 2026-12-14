# Estrutura de dados

Capítulo: 0

### **Por Que Aprender C?**

C é uma das linguagens de programação mais usadas no mundo da segurança cibernética por ser:

1. **Próxima ao Hardware**:
    - Permite manipular memória diretamente, essencial para explorar vulnerabilidades.
2. **Desempenho Rápido**:
    - Ideal para ferramentas de análise de rede, exploits e scripts automatizados.
3. **Amplamente Utilizada em Sistemas**:
    - Muitos sistemas e ferramentas críticas são desenvolvidos em C.

---

### **Primeiro Programa: Hello World**

O clássico "Hello, World!" é o ponto de partida para aprender C.

**Código:**

```c
#include <stdio.h>int main() {
    printf("Hello, World!\n");
    return 0;
}
```

**Explicação:**

1. `#include <stdio.h>`: Inclui a biblioteca padrão para entrada e saída.
2. `int main()`: Declara a função principal do programa.
3. `printf`: Exibe texto na tela.
4. `return 0;`: Indica que o programa terminou com sucesso.

---

### **Tipos de Variáveis**

Variáveis são usadas para armazenar dados. Em C, cada variável tem um tipo definido.

### **Tipos Comuns**

1. **Inteiros (`int`)**:
    - Armazenam números inteiros.
    - **Exemplo**: `int idade = 25;`
2. **Números de Ponto Flutuante (`float`, `double`)**:
    - Armazenam números com casas decimais.
    - **Exemplo**: `float altura = 1.75;`
3. **Caracteres (`char`)**:
    - Armazenam um único caractere.
    - **Exemplo**: `char inicial = 'H';`
4. **Strings**:
    - Armazenam sequências de caracteres (usando arrays de `char`).
    - **Exemplo**: `char nome[20] = "Hacker";`
5. **Tipos Especiais**:
    - **`unsigned`**: Apenas valores positivos.
    - **`long`**: Maior capacidade de armazenamento para inteiros.

### **Exemplo de Declaração e Uso:**

```c
#include <stdio.h>int main() {
    int idade = 25;
    float altura = 1.75;
    char inicial = 'H';
    char nome[20] = "Hacker";

    printf("Nome: %s\n", nome);
    printf("Inicial: %c\n", inicial);
    printf("Idade: %d\n", idade);
    printf("Altura: %.2f\n", altura);

    return 0;
}
```

---

### **Operadores Básicos**

1. **Aritméticos**:
    - `+`, , , `/`, `%` (resto da divisão).
    - **Exemplo**: `int soma = 10 + 5;`
2. **Relacionais**:
    - `==`, `!=`, `<`, `>`, `<=`, `>=`.
    - **Exemplo**: `if (a > b) { ... }`
3. **Lógicos**:
    - `&&` (E), `||` (OU), `!` (NÃO).
    - **Exemplo**: `if (a > 0 && b < 10) { ... }`

---

### **Entrada de Dados**

Use `scanf` para receber dados do usuário:

```c
#include <stdio.h>int main() {
    int idade;
    printf("Digite sua idade: ");
    scanf("%d", &idade);
    printf("Idade informada: %d\n", idade);

    return 0;
}
```

---

### **Strings e Manipulação Básica**

Strings em C são arrays de caracteres. Operações comuns incluem:

1. **Cópia**:
    
    ```c
    strcpy(destino, origem);
    ```
    
2. **Concatenação**:
    
    ```c
    strcat(destino, origem);
    ```
    
3. **Comparação**:
    
    ```c
    strcmp(str1, str2);
    ```
    
4. **Comprimento**:
    
    ```c
    strlen(str);
    ```
    

**Exemplo:**

```c
#include <stdio.h>#include <string.h>int main() {
    char senha[20];
    printf("Digite sua senha: ");
    scanf("%s", senha);

    if (strcmp(senha, "1234") == 0) {
        printf("Acesso permitido.\n");
    } else {
        printf("Acesso negado.\n");
    }

    return 0;
}
```

---

### **Resumo**

- C é uma linguagem poderosa e próxima ao hardware, ideal para exploração e hacking.
- Conceitos básicos como tipos de variáveis, operadores e manipulação de strings formam a base para ataques e ferramentas de segurança.
- Hackers usam C para criar scripts automatizados, explorar vulnerabilidades e processar grandes volumes de dados.

Pratique os exercícios propostos para consolidar os fundamentos e aplicar conceitos em cenários reais. Se precisar de exemplos resolvidos ou mais detalhes, avise!