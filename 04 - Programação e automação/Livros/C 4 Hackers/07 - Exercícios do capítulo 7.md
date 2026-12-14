---
tipo: referência
notion_id: 1c3b843c69aa8169a2c3e9f0f6287ba8
fonte_url: https://app.notion.com/p/1c3b843c69aa8169a2c3e9f0f6287ba8
titulo_original: Capítulo 7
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
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Biblioteca/Biblioteca/C 4 Hackers/Exercícios/Capítulo 7 1c3b843c69aa8169a2c3e9f0f6287ba8.md
cobertura_conteudo: completa
responsavel: gds_area_04
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
papel_estudo: exercicio-livro
obra: C 4 Hackers
capitulo: 7
ordem_leitura: 15
---
# 07 - Exercícios do capítulo 7

[[04 - Programação e automação/Livros/C 4 Hackers/00 - Índice - C 4 Hackers|C 4 Hackers]]  ·  [[04 - Programação e automação/Livros/C 4 Hackers/07 - Arquivos|Leitura]]  ·  [[04 - Programação e automação/Livros/C 4 Hackers/06 - Exercícios do capítulo 6|← Anterior]]  ·  [[04 - Programação e automação/Livros/C 4 Hackers/08 - Exercícios do capítulo 8|Próximo →]]

### Exercícios - Manipulação de Arquivos

1. Crie um programa que gere os seguintes arquivos:
    - **Clientes** com as colunas: Código do Cliente, Nome, Endereço.
    - **Recebimentos** com as colunas: Número do Documento, Valor do Documento, Data de Emissão, Data de Vencimento, Código do Cliente.
2. Desenvolva um programa para cadastrar clientes no arquivo **Clientes**.
3. Faça um programa que registre novos recebimentos no arquivo **Recebimentos**. Antes de cadastrar, verifique se o cliente correspondente já está registrado no arquivo **Clientes**.
4. Elabore um programa que exclua um cliente do arquivo **Clientes** e remova todos os recebimentos associados a ele do arquivo **Recebimentos**.
5. Crie um programa que altere o cadastro de um cliente no arquivo **Clientes**. O programa deve permitir que o usuário informe o código do cliente para realizar a alteração.
6. Desenvolva um programa para alterar os dados de um recebimento no arquivo **Recebimentos**. O usuário deve informar o número do documento e o código do cliente para realizar as alterações.
7. Faça um programa que exiba todos os recebimentos com data de vencimento dentro de um período especificado pelo usuário. Mostre também o nome do cliente associado e o número de dias de atraso (ou zero, caso não haja atraso).
8. Escreva um programa que mostre todos os recebimentos associados a um cliente específico, informando o código do cliente.
9. Desenvolva um programa que exiba todos os recebimentos com valor acima de um determinado valor informado pelo usuário.
10. Crie um programa que mostre todos os recebimentos com valor abaixo de um determinado valor informado pelo usuário.
11. Elabore um programa que exiba todos os recebimentos com valores entre dois limites informados pelo usuário.
12. Crie um programa para gerar os seguintes arquivos:
    - **Estilista** com os campos: Código do Estilista, Nome do Estilista, Salário.
    - **Roupa** com os campos: Código da Roupa, Descrição, Código do Estilista, Código da Estação, Ano.
    - **Estação** com os campos: Código da Estação, Nome da Estação.
13. Desenvolva um programa para:
    - Cadastrar as estações climáticas (ex.: primavera-verão, outono-inverno).
    - Cadastrar estilistas no arquivo **Estilista**.
    - Cadastrar roupas no arquivo **Roupa**, verificando se os estilistas e estações foram previamente cadastrados.
    - Gerar um relatório de todas as roupas associadas a uma estação específica, incluindo o nome do estilista responsável por cada roupa.
14. Crie um programa com um menu que permita:
    - Criar um arquivo com os campos: número, nome, nota1, nota2.
    - Incluir registros no arquivo, garantindo que o número seja único.
    - Mostrar todos os registros cadastrados e calcular a média das notas de cada registro.
15. Desenvolva um programa para criar um arquivo chamado **PRODUTOS.DAT**, com os campos: Código, Descrição, Preço.
16. Faça um programa para incluir produtos no arquivo **PRODUTOS.DAT**, garantindo que não existam dois produtos com o mesmo código.
17. Elabore um programa que exiba a descrição de todos os produtos com preço superior a R$ 500,00.
18. Crie um programa para aumentar os preços de todos os produtos em 15%.
19. Desenvolva um programa que aumente em R$ 10,00 os preços de todos os produtos com valor acima de R$ 100,00.
20. Escreva um programa para consultar todos os produtos com nomes que começam com a letra "M".
21. Crie um programa para excluir produtos do arquivo **PRODUTOS.DAT**.
22. Faça um programa para consultar os produtos com preços inferiores a R$ 15,00.
23. Elabore um programa para consultar todos os produtos com nomes iniciados por uma letra digitada pelo usuário e com preços entre dois valores fornecidos pelo usuário.
24. Desenvolva um programa para excluir todos os produtos com preços superiores a R$ 200,00.
25. Faça um programa que aplique um desconto percentual informado pelo usuário a todos os produtos com preços entre dois limites especificados.

### **Exercícios Focados em Hacking usando arquivos**

1. **Análise de Logs**:
    - Crie um programa que leia logs de um arquivo e exiba linhas contendo palavras-chave como "ERRO" ou "ALERTA".
2. **Geração de Wordlists**:
    - Desenvolva um programa que gere combinações de senhas (ex.: de 4 dígitos) e salve em um arquivo.
3. **Modificação de Arquivos de Configuração**:
    - Crie um programa que adicione configurações em um arquivo de texto.
4. **Busca de Informações Sensíveis**:
    - Implemente um programa que leia um arquivo e exiba linhas contendo endereços de e-mail.
5. **Simulação de Buffer Overflow**:
    - Crie um programa que grave dados em excesso em um arquivo e analise o comportamento.
6. **Manipulação de Dados Binários**:
    - Leia um arquivo binário e exiba os valores em formato hexadecimal.
7. **Esteganografia com Strings**:
    - Escreva um programa que oculte mensagens dentro de arquivos de texto.
8. **Criação de Exploits Automatizados**:
    - Crie um programa que leia uma lista de IPs de um arquivo e simule ataques.
9. **Extração de Dados de Configuração**:
    - Desenvolva um programa que leia arquivos de configuração e extraia valores de parâmetros específicos.
10. **Manipulação de Logs de Rede**:
    - Leia logs de conexões de rede e exiba apenas os IPs bloqueados.
11. **Modificação de Permissões**:
    - Escreva um programa que edite arquivos simulando alterações de permissões.
12. **Criação de Arquivos Dinâmicos**:
    - Use um programa para criar vários arquivos de texto dinamicamente, cada um com conteúdo único.
13. **Validação de Arquivos Vulneráveis**:
    - Implemente um programa que leia arquivos em busca de senhas salvas em texto puro.
14. **Compressão Simulada**:
    - Crie um programa que compacte strings armazenadas em um arquivo, substituindo caracteres repetidos.
15. **Automação de Processamento de Arquivos**:
    - Desenvolva um script que analise vários arquivos em um diretório e exiba um resumo dos dados.

# **Esteganografia com Strings**: Escreva um programa que oculte mensagens dentro de arquivos de texto.

### **Resolução**

Aqui está uma implementação simples:

```c
c
Copy code
#include <stdio.h>void ocultarMensagem(char *arquivo, char *mensagem) {
    FILE *fp = fopen(arquivo, "a");
    if (fp == NULL) {
        printf("Erro ao abrir o arquivo.\n");
        return;
    }
    fprintf(fp, "\n#%s#", mensagem); // Oculta a mensagem no arquivo
    fclose(fp);
}

int main() {
    ocultarMensagem("dados.txt", "Mensagem secreta");
    printf("Mensagem oculta com sucesso.\n");
    return 0;
}

```

---
