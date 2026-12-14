# Strings

Capítulo: 6

### **O que São Strings?**

Strings são cadeias de caracteres terminadas com o caractere nulo (`\0`) em C. Elas são amplamente usadas para armazenar e manipular texto, sendo fundamentais para hackers devido à sua ubiquidade em sistemas, logs e aplicações.

---

### **Por Que Strings São Importantes para Hackers?**

1. **Interação com Sistemas**:
    - Strings formam URLs, comandos, mensagens de erro e muito mais.
2. **Exploração de Vulnerabilidades**:
    - Ataques como buffer overflow dependem de manipulação de strings para sobrescrever memória.
3. **Automatização de Exploits**:
    - Permitem criar scripts e payloads dinâmicos.
4. **Análise e Extração de Dados**:
    - Strings são usadas para analisar logs, decodificar mensagens e encontrar informações sensíveis.
5. **Criptografia e Ofuscação**:
    - Strings armazenam mensagens cifradas que podem ser exploradas ou criadas.

---

### **Declaração e Uso de Strings em C**

### **1. Declaração de Strings**

Strings são arrays de caracteres:

```c
char nome[20] = "Hacker";
```

---

### **2. Acessando Caracteres**

Os caracteres são acessados pelos índices:

```c
printf("%c\n", nome[1]); // Saída: a
```

---

### **3. Operações Comuns com Strings**

- **Comprimento da String (`strlen`)**:
Retorna o número de caracteres (excluindo o `\0`):
    
    ```c
    #include <string.h>printf("Comprimento: %lu\n", strlen(nome));
    ```
    
- **Cópia de Strings (`strcpy`)**:
Copia uma string para outra:
    
    ```c
    char destino[20];
    strcpy(destino, nome);
    ```
    
- **Concatenação de Strings (`strcat`)**:
Junta duas strings:
    
    ```c
    char saudacao[50] = "Olá, ";
    strcat(saudacao, nome); // Saída: Olá, Hacker
    ```
    
- **Comparação de Strings (`strcmp`)**:
Compara duas strings:
    
    ```c
    if (strcmp(nome, "Hacker") == 0) {
        printf("Strings iguais!\n");
    }
    ```
    

---

### **Manipulação Avançada de Strings**

### **1. Reversão de Strings**

Permite inverter o conteúdo:

```c
void reverter(char str[]) {
    int len = strlen(str);
    for (int i = 0; i < len / 2; i++) {
        char temp = str[i];
        str[i] = str[len - i - 1];
        str[len - i - 1] = temp;
    }
}
```

---

### **2. Substituição de Caracteres**

Permite ofuscar ou modificar mensagens:

```c
void substituir(char str[], char velho, char novo) {
    for (int i = 0; str[i] != '\0'; i++) {
        if (str[i] == velho) {
            str[i] = novo;
        }
    }
}
```

---

### **3. Busca de Substrings**

Identifica padrões em strings:

```c
#include <string.h>if (strstr("Hack the planet", "Hack") != NULL) {
    printf("Padrão encontrado!\n");
}
```

---

### **4. Tokenização**

Divide uma string em partes usando delimitadores:

```c
#include <string.h>char texto[] = "Exploit: Buffer Overflow";
char *token = strtok(texto, ": ");
while (token != NULL) {
    printf("%s\n", token);
    token = strtok(NULL, ": ");
}
```

---

### **Aplicações em Hacking**

1. **Automação de Exploits**:
    - Criar strings dinâmicas para adaptar ataques.
2. **Análise de Logs**:
    - Buscar strings específicas em arquivos de log.
3. **Exploração de Vulnerabilidades**:
    - Manipular strings para explorar buffers.
4. **Criação de Payloads**:
    - Geração de comandos maliciosos baseados em inputs.
5. **Decodificação de Mensagens Criptografadas**:
    - Usar manipulações de strings para decifrar dados.

---

### **Resumo**

- Strings são fundamentais em hacking, permitindo manipular textos e explorar vulnerabilidades.
- Operações básicas como cópia, concatenação e comparação são a base para automação e exploração.
- Hackers usam strings para criar payloads, explorar buffers e analisar dados sensíveis.
- Pratique os exercícios para dominar o uso de strings em contextos de segurança cibernética.