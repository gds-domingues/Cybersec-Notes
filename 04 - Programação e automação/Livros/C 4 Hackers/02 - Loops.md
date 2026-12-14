---
tipo: referência
notion_id: 1c3b843c69aa81318610ddf23390ce8a
fonte_url: https://app.notion.com/p/1c3b843c69aa81318610ddf23390ce8a
titulo_original: Loops
caminho_original:
- GDS Defence
- Conteúdo
- 'Biblioteca '
- Biblioteca
- C 4 Hackers
- Índice
tags_originais: []
ultima_edicao_origem: '2025-03-27T17:45:32.045Z'
tags:
- area/programacao-e-automacao
- tipo/referencia
- origem/gds-defence
- estudo/capitulo
- tema/linguagens-e-algoritmos
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Biblioteca/Biblioteca/C 4 Hackers/Índice/Loops 1c3b843c69aa81318610ddf23390ce8a.md
cobertura_conteudo: completa
responsavel: gds_area_04
estado_pendencia: sem_pendencias_identificadas
pendencias: []
papel_estudo: capitulo
obra: C 4 Hackers
capitulo: 2
ordem_leitura: 4
---
# 02 - Loops

[[04 - Programação e automação/Livros/C 4 Hackers/00 - Índice - C 4 Hackers|C 4 Hackers]]  ·  [[04 - Programação e automação/Livros/C 4 Hackers/02 - Exercícios do capítulo 2|Prática]]  ·  [[04 - Programação e automação/Livros/C 4 Hackers/01 - Condicionais|← Anterior]]  ·  [[04 - Programação e automação/Livros/C 4 Hackers/03 - Vetores|Próximo →]]

Capítulo: 2

### **O que São Estruturas de Repetição?**

Estruturas de repetição (ou loops) são ferramentas que permitem executar um bloco de código várias vezes, com base em uma condição. Em C, os loops são fundamentais para hackers porque:

1. **Automatizam Testes**:
    - São usados em ataques de força bruta e escaneamento de redes.
2. **Exploram Dados**:
    - Iteram em grandes conjuntos de dados, como logs ou pacotes de rede.
3. **Geram Payloads**:
    - Criam strings maliciosas dinamicamente.
4. **Evitam Repetição Manual**:
    - Automatizam tarefas repetitivas, economizando tempo.

---

### **Por Que Loops São Importantes para Hackers?**

1. **Automação de Força Bruta**:
    - Testar todas as combinações possíveis de senhas ou chaves.
2. **Varredura de Redes**:
    - Iterar em faixas de IPs para descobrir dispositivos conectados.
3. **Manipulação de Dados**:
    - Processar grandes volumes de informações, como logs de segurança.
4. **Criação de Exploits**:
    - Construir scripts que ajustem parâmetros dinamicamente durante a exploração.

---

### **Estruturas de Repetição em C**

### **1. `for`**

Usado quando o número de iterações é conhecido. Ideal para automação de tarefas específicas.

**Exemplo: Testar 1000 combinações de senhas**

```c
#include <stdio.h>int verificarSenha(int tentativa) {
    // Simula a senha correta sendo 1234
    return tentativa == 1234;
}

int main() {
    for (int i = 1000; i <= 9999; i++) {
        if (verificarSenha(i)) {
            printf("Senha encontrada: %d\n", i);
            break;
        }
    }
    return 0;
}
```

---

### **2. `while`**

Executa enquanto uma condição for verdadeira. Ideal para loops controlados por eventos.

**Exemplo: Força Bruta Baseada em Respostas**

```c
#include <stdio.h>int sistemaOnline() {
    // Simula a condição do sistema
    return 1;
}

int main() {
    int tentativa = 0;
    while (sistemaOnline()) {
        printf("Tentando payload %d...\n", tentativa);
        tentativa++;
        if (tentativa == 10) break; // Simula um limite de tentativas
    }
    return 0;
}
```

---

### **3. `do-while`**

Garante que o bloco será executado pelo menos uma vez. Ideal para interações iniciais.

**Exemplo: Menu de Comandos**

```c
#include <stdio.h>int main() {
    int opcao;
    do {
        printf("1. Escanear Rede\n");
        printf("2. Enviar Exploit\n");
        printf("3. Sair\n");
        printf("Escolha uma opção: ");
        scanf("%d", &opcao);

        switch (opcao) {
            case 1:
                printf("Escaneando rede...\n");
                break;
            case 2:
                printf("Enviando exploit...\n");
                break;
        }
    } while (opcao != 3);

    return 0;
}
```

---

### **Aplicações de Loops em Hacking**

### **1. Força Bruta em Senhas**

Automatizar tentativas para encontrar combinações válidas.

```c
for (int tentativa = 1000; tentativa <= 9999; tentativa++) {
    if (verificarSenha(tentativa)) {
        printf("Senha correta: %d\n", tentativa);
        break;
    }
}
```

---

### **2. Varredura de Rede**

Identificar dispositivos conectados em uma faixa de IPs.

```c
#include <stdio.h>void escanearRede(char *ipBase) {
    for (int i = 1; i <= 254; i++) {
        printf("Pingando %s.%d...\n", ipBase, i);
    }
}

int main() {
    escanearRede("192.168.0");
    return 0;
}
```

---

### **3. Manipulação de Dados**

Processar grandes volumes de informações, como logs ou pacotes de rede.

```c
#include <stdio.h>void analisarLogs(char logs[][50], int tamanho) {
    for (int i = 0; i < tamanho; i++) {
        if (strstr(logs[i], "ERRO")) {
            printf("Log com erro: %s\n", logs[i]);
        }
    }
}

int main() {
    char logs[][50] = {"Conexão estabelecida", "ERRO: Falha na autenticação", "Acesso concedido"};
    analisarLogs(logs, 3);
    return 0;
}
```

---

### **4. Geração de Payloads**

Criar strings dinâmicas para exploração.

```c
#include <stdio.h>#include <string.h>void gerarPayload(char payload[], int tamanho) {
    for (int i = 0; i < tamanho; i++) {
        payload[i] = 'A'; // Preenche o buffer com 'A'
    }
    payload[tamanho] = '\0';
}

int main() {
    char payload[100];
    gerarPayload(payload, 50);
    printf("Payload gerado: %s\n", payload);
    return 0;
}
```

---

### **Resumo**

- Loops permitem automatizar e escalar operações em hacking.
- `for`, `while` e `do-while` têm usos distintos, dependendo do cenário.
- Hackers usam loops para força bruta, varredura de redes, análise de dados e criação de payloads.
- Praticar os exercícios propostos ajuda a consolidar o conhecimento e aplicá-lo em contextos reais.
