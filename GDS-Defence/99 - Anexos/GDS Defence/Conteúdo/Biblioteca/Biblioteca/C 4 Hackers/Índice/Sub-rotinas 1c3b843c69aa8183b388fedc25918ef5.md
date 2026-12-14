# Sub-rotinas

Capítulo: 5

### **Material Didático: Sub-rotinas em C para Hackers**

---

### **O que São Sub-rotinas?**

Sub-rotinas são blocos de código reutilizáveis que realizam tarefas específicas. Em C, sub-rotinas podem ser implementadas como:

1. **Funções**: Retornam um valor após a execução.
2. **Procedimentos (funções `void`)**: Executam ações, mas não retornam valores.

Para hackers, sub-rotinas são ferramentas essenciais porque:

1. **Automatizam Exploits**:
    - Dividem scripts maliciosos em partes reutilizáveis e modulares.
2. **Organizam Ataques Complexos**:
    - Gerenciam fluxos de ataque com eficiência.
3. **Exploram Vulnerabilidades**:
    - Usam sub-rotinas para criar payloads dinâmicos ou explorar sistemas.
4. **Aumentam a Flexibilidade**:
    - Permitem ajustes rápidos em ferramentas de hacking.

---

### **Por Que Sub-rotinas São Importantes para Hackers?**

1. **Modularidade em Exploits**:
    - Funções permitem dividir ataques em partes, como escaneamento, exploração e coleta de dados.
2. **Criação de Ferramentas Reutilizáveis**:
    - Sub-rotinas reduzem o retrabalho, criando ferramentas para diferentes cenários.
3. **Automação de Testes**:
    - Scripts de ataque podem usar funções para testar milhares de combinações.
4. **Interceptação de Funções**:
    - Hackers podem substituir ou interceptar sub-rotinas em programas alvos.

---

### **Conceitos Básicos de Sub-rotinas**

### **1. Declaração de Funções**

Uma função é declarada com o tipo de retorno, nome, parâmetros (se houver) e bloco de código:

```c
int somar(int a, int b) {
    return a + b;
}
```

**Exemplo de Uso**:

```c
#include <stdio.h>int somar(int a, int b) {
    return a + b;
}

int main() {
    int resultado = somar(10, 20);
    printf("Resultado: %d\n", resultado);
    return 0;
}
```

---

### **2. Funções `void`**

Funções que não retornam valores são usadas para executar ações específicas.

```c
void exibirMensagem() {
    printf("Bem-vindo ao sistema!\n");
}
```

---

### **3. Passagem por Referência**

Sub-rotinas podem manipular diretamente variáveis usando ponteiros.

```c
void dobrar(int *x) {
    *x = *x * 2;
}

int main() {
    int valor = 10;
    dobrar(&valor);
    printf("Dobrado: %d\n", valor); // Saída: 20
    return 0;
}
```

---

### **4. Funções Recursivas**

Funções que chamam a si mesmas são úteis para resolver problemas repetitivos.

```c
int fatorial(int n) {
    if (n == 0) return 1;
    return n * fatorial(n - 1);
}
```

---

### **Aplicações de Sub-rotinas em Hacking**

### **1. Modularização de Exploits**

Divida um exploit em partes menores para facilitar a exploração.

**Exemplo:**

```c
void escanearRede() {
    printf("Escaneando rede...\n");
}

void enviarPayload() {
    printf("Enviando payload...\n");
}

void coletarDados() {
    printf("Coletando dados do sistema...\n");
}

int main() {
    escanearRede();
    enviarPayload();
    coletarDados();
    return 0;
}
```

---

### **2. Criação de Wordlists**

Funções podem automatizar a geração de combinações para ataques de força bruta.

```c
#include <stdio.h>#include <string.h>void gerarWordlist(char lista[][20], int tamanho) {
    for (int i = 0; i < tamanho; i++) {
        sprintf(lista[i], "senha%d", i);
    }
}
```

---

### **3. Geração de Payloads Dinâmicos**

Use funções para criar strings maliciosas adaptadas ao contexto.

```c
#include <stdio.h>#include <string.h>void criarPayload(char payload[], int tamanho) {
    for (int i = 0; i < tamanho; i++) {
        payload[i] = 'A'; // Preenchendo com 'A'
    }
    payload[tamanho] = '\0';
}
```

---

### **4. Substituição de Funções em Binários**

Sub-rotinas são alvos comuns em engenharia reversa. Hackers podem substituir funções para modificar comportamentos.

**Exemplo:**

```c
void interceptarPrintf() {
    printf("Interceptação detectada!\n");
}

int main() {
    interceptarPrintf(); // Substitui o comportamento padrão
    return 0;
}
```

---

### **Resumo**

- Sub-rotinas tornam scripts e exploits mais modulares, flexíveis e reutilizáveis.
- Hackers usam sub-rotinas para criar ferramentas eficazes e explorar sistemas de forma organizada.
- Praticar os exercícios propostos ajuda a desenvolver habilidades para manipular e modificar sub-rotinas em hacking.

Se precisar de mais exemplos ou explicações detalhadas, é só avisar!