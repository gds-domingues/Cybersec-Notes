---
tipo: referência
notion_id: 1c3b843c69aa81399b0bedbb8a87a931
fonte_url: https://app.notion.com/p/1c3b843c69aa81399b0bedbb8a87a931
titulo_original: Capítulo 5
caminho_original:
- GDS Defence
- Conteúdo
- 'Biblioteca '
- Biblioteca
- C 4 Hackers
- Exercícios
tags_originais: []
ultima_edicao_origem: '2025-03-27T17:45:32.043Z'
tags:
- area/programacao-e-automacao
- tipo/referencia
- origem/gds-defence
- estudo/exercicio-livro
- tema/linguagens-e-algoritmos
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Biblioteca/Biblioteca/C 4 Hackers/Exercícios/Capítulo 5 1c3b843c69aa81399b0bedbb8a87a931.md
cobertura_conteudo: completa
responsavel: gds_area_04
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
papel_estudo: exercicio-livro
obra: C 4 Hackers
capitulo: 5
ordem_leitura: 11
---
# 05 - Exercícios do capítulo 5

[[04 - Programação e automação/Livros/C 4 Hackers/00 - Índice - C 4 Hackers|C 4 Hackers]]  ·  [[04 - Programação e automação/Livros/C 4 Hackers/05 - Sub-rotinas|Leitura]]  ·  [[04 - Programação e automação/Livros/C 4 Hackers/04 - Exercícios do capítulo 4|← Anterior]]  ·  [[04 - Programação e automação/Livros/C 4 Hackers/06 - Exercícios do capítulo 6|Próximo →]]

### Exercícios - Sub-rotinas

1. Crie uma sub-rotina que receba um número inteiro e positivo NNN como parâmetro e retorne a soma de todos os números inteiros entre 1 e NNN, inclusive.
2. Desenvolva uma sub-rotina que receba três números inteiros representando horas, minutos e segundos, e os converta em segundos. Por exemplo: 2h, 40min e 10s equivalem a 9.610 segundos.
3. Elabore uma sub-rotina que receba dois números como parâmetros e:
    - Retorne 0 se o primeiro número for divisível pelo segundo.
    - Caso contrário, retorne o próximo divisor do primeiro número.
4. Escreva uma sub-rotina que receba o raio de uma esfera e calcule seu volume, retornando o valor para o programa principal. Use a fórmula v=43πR3v = \frac{4}{3} \pi R^3v=34πR3.
5. Crie uma sub-rotina que verifique se um número inteiro recebido como parâmetro é positivo ou negativo.
6. Desenvolva uma sub-rotina que calcule o peso ideal de uma pessoa com base na altura e no sexo:
    - Homens: peso_ideal=72,7×altura−58
        
        peso_ideal=72,7×altura−58peso\_ideal = 72,7 \times altura - 58
        
    - Mulheres: peso_ideal=62,1×altura−44,7
        
        peso_ideal=62,1×altura−44,7peso\_ideal = 62,1 \times altura - 44,7
        
7. Elabore uma sub-rotina que calcule a média aritmética de um número indeterminado de valores positivos, terminando a entrada com o valor zero.
8. Escreva uma sub-rotina que receba um número inteiro e positivo e calcule o seu fatorial.
9. Desenvolva uma sub-rotina que receba um número inteiro positivo e retorne a soma de seus divisores.
10. Crie uma sub-rotina para calcular a sequência S=1+12+13+…+1NS = 1 + \frac{1}{2} + \frac{1}{3} + \ldots + \frac{1}{N}S=1+21+31+…+N1, onde NNN é um valor inteiro maior ou igual a 1.
11. Elabore uma sub-rotina que receba um vetor de 15 números inteiros e retorne a quantidade de números pares.
12. Crie uma sub-rotina que receba um vetor de 20 números reais e retorne a soma de todos os seus elementos.
13. Desenvolva uma sub-rotina que calcule o Máximo Divisor Comum (MDC) de dois números inteiros recebidos como parâmetros.
14. Escreva uma sub-rotina que gere e exiba os três primeiros números primos maiores que 100.
15. Crie uma sub-rotina que receba dois vetores de 10 números inteiros e retorne um vetor contendo a interseção entre eles.
16. Elabore uma sub-rotina que colete dados sobre salário e número de filhos de um número indeterminado de pessoas, retornando:
    - A média dos salários.
    - A média do número de filhos.
    - O maior salário.
    - O percentual de pessoas com salário inferior a R$ 380,00.
17. Escreva uma sub-rotina que receba uma matriz 10×1010 \times 1010×10 e determine o maior elemento acima da diagonal principal. Exiba o resultado no programa principal.
18. Crie uma sub-rotina que leia uma matriz 10×510 \times 510×5 de números reais e:
    - Some todos os elementos abaixo da sexta linha.
    - Exiba os resultados no programa principal.
19. Desenvolva sub-rotinas para analisar as medidas de três lados fornecidos, determinando:
    - Se eles formam um triângulo.
    - Qual o tipo do triângulo (equilátero, isósceles ou escaleno).
20. Crie uma sub-rotina que receba a temperatura média de cada mês do ano e retorne:
    - O mês com a maior temperatura.
    - O mês com a menor temperatura.
    - Mostre os resultados no programa principal com os meses por extenso.
21. Escreva uma sub-rotina que receba números de 10 alunos e suas notas em 4 avaliações. Determine:
    - A média de cada aluno.
    - Quais alunos precisarão de recuperação (média inferior a 6).

### **Exercícios Focados em Hacking com sub-rotinas**

1. **Automação de Exploits**:
    - Crie funções que realizem reconhecimento, exploração e coleta de dados em um sistema fictício.
2. **Geração de Wordlists**:
    - Escreva uma função que gere combinações de senhas baseadas em um padrão.
3. **Manipulação Direta de Variáveis**:
    - Use funções para modificar valores diretamente por referência.
4. **Simulação de Payloads Dinâmicos**:
    - Crie uma função que gere um payload com tamanho especificado pelo usuário.
5. **Interceptação de Funções**:
    - Simule uma substituição de função para alterar o comportamento de um programa.
6. **Validação de Senhas**:
    - Crie uma função que valide uma senha e retorne "sucesso" ou "falha".
7. **Recursão em Ataques**:
    - Use funções recursivas para explorar diretórios e encontrar arquivos específicos.
8. **Automatização de Testes de Força Bruta**:
    - Implemente uma função que teste todas as combinações de senhas de 4 dígitos.
9. **Criação de Ferramentas Modulares**:
    - Divida um programa em funções que realizem diferentes tarefas, como escanear portas ou gerar logs.
10. **Exploração de Buffer Overflow**:
    - Escreva uma função que preencha um buffer com um payload malicioso.
11. **Manipulação de Strings Criptografadas**:
    - Crie uma função que decodifique strings baseadas em uma chave fornecida.
12. **Geração de Exploits Baseada em Entrada**:
    - Desenvolva uma função que modifique payloads dinamicamente com base em respostas do sistema.
13. **Validação de Dados com Funções**:
    - Escreva uma função que verifique se entradas são seguras (ex.: evitar injeção de SQL).
14. **Monitoramento de Atividade**:
    - Use funções para processar logs e identificar eventos suspeitos.
15. **Simulação de Comandos Maliciosos**:
    - Crie uma função que combine pedaços de strings para formar comandos executáveis.
