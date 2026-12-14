---
tipo: referência
notion_id: 1c3b843c69aa8100842bec128415db95
fonte_url: https://app.notion.com/p/1c3b843c69aa8100842bec128415db95
titulo_original: Desafios
caminho_original:
- GDS Defence
- Conteúdo
- 'Biblioteca '
- Biblioteca
- C 4 Hackers
- Exercícios
tags_originais: []
ultima_edicao_origem: '2025-03-27T17:45:32.042Z'
tags:
- area/programacao-e-automacao
- tipo/referencia
- origem/gds-defence
- estudo/exercicio-livro
- tema/linguagens-e-algoritmos
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Biblioteca/Biblioteca/C 4 Hackers/Exercícios/Desafios 1c3b843c69aa8100842bec128415db95.md
cobertura_conteudo: completa
responsavel: gds_area_04
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
papel_estudo: exercicio-livro
obra: C 4 Hackers
ordem_leitura: 100
---
# Desafios complementares

[[04 - Programação e automação/Livros/C 4 Hackers/00 - Índice - C 4 Hackers|C 4 Hackers]]  ·  [[04 - Programação e automação/Livros/C 4 Hackers/09 - Exercícios do capítulo 9|← Anterior]]

### **Exercícios Originais (Reestruturados)**

1. **Potência Manual**:
Desenvolva uma sub-rotina que receba dois números inteiros `X` e `Z` e calcule XZX^ZXZ, sem usar operadores ou funções de potência prontos.
2. **Análise Demográfica**:
Faça uma sub-rotina que armazene a idade, sexo, salário e número de filhos de 15 pessoas em vetores. Implemente funções para:
    - Calcular a média salarial.
    - Identificar a maior e a menor idade.
    - Contar mulheres com até 3 filhos e salário inferior a R$ 500,00.
3. **Separação de Números**:
Crie uma sub-rotina que receba um vetor `X` com 30 inteiros e retorne dois vetores:
    - Vetor `A`: números positivos.
    - Vetor `B`: números não positivos.
4. **Fatoração Vetorial**:
Implemente uma sub-rotina que receba um vetor de 15 números inteiros e conte quantos deles são pares.
5. **Soma dos Elementos**:
Crie uma sub-rotina que receba um vetor de 20 números reais e retorne a soma dos elementos.
6. **Máximo Divisor Comum**:
Desenvolva uma sub-rotina que calcule o MDC de dois números inteiros recebidos como parâmetros.
7. **Números Primos**:
Crie uma sub-rotina que encontre os três primeiros números primos acima de 100.
8. **Interseção de Vetores**:
Faça uma sub-rotina que receba dois vetores de 10 números inteiros e retorne o vetor interseção.
9. **Análise Populacional**:
Escreva uma sub-rotina para processar dados de salário e número de filhos de várias pessoas, retornando:
    - Média salarial.
    - Média de filhos por pessoa.
    - Maior salário.
    - Porcentagem de pessoas com salário abaixo de R$ 380,00.

---

### **Desafios Focados em Hacking**

1. **Criptografia Personalizada**:
Crie uma sub-rotina que receba uma string e aplique uma cifra de substituição simples. Por exemplo, substitua cada letra por sua sucessora no alfabeto (ex.: `A` → `B`, `Z` → `A`).
2. **Exploração de Memória**:
Implemente uma sub-rotina que preencha um buffer com um payload de 100 bytes usando um vetor de caracteres. Certifique-se de detectar e evitar overflow.
3. **Simulação de Rede**:
Escreva uma sub-rotina que receba um intervalo de IPs e simule um scanner de portas, retornando quais portas estão "abertas" (aleatoriamente geradas).
4. **Validação de Senhas**:
Desenvolva uma sub-rotina que receba um conjunto de strings representando senhas e verifique:
    - Comprimento mínimo de 8 caracteres.
    - Presença de caracteres especiais.
    - Uso de letras maiúsculas e minúsculas.
5. **Geração de Wordlists**:
Crie uma sub-rotina que gere combinações de palavras para ataques de força bruta com base em um conjunto de caracteres fornecido. Limite o tamanho das combinações e salve os resultados em um arquivo.

---

### **Orientações**

- Todos os exercícios envolvem conceitos fundamentais de programação, como vetores, loops e manipulação de strings, mas adicionam uma camada prática voltada à segurança cibernética.
- Use boas práticas de programação, como modularidade e documentação, para facilitar futuras aplicações.
- Teste cada solução com diferentes entradas para verificar sua robustez.
