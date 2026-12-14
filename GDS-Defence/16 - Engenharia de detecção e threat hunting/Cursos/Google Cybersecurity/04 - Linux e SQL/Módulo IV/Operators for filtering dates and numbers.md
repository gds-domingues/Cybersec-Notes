---
tipo: curso
notion_id: 1c3b843c69aa8170a564fb1f7c9cd7c0
fonte_url: https://app.notion.com/p/1c3b843c69aa8170a564fb1f7c9cd7c0
titulo_original: Operators for filtering dates and numbers
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
- Google Cybersecurity Certificate
- 'Tools of the Trade: Linux and SQL IV'
- Module IV
tags_originais: []
ultima_edicao_origem: '2025-03-27T17:39:00.830Z'
tags:
- area/engenharia-de-deteccao-e-threat-hunting
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/sistemas-operacionais
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Google Cybersecurity Certificate/Tools of the Trade Linux and SQL IV/Module IV/Operators for filtering dates and numbers 1c3b843c69aa8170a564fb1f7c9cd7c0.md
cobertura_conteudo: completa
responsavel: gds_area_16
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
areas_de_origem:
- 04 - Programação e automação
papel_estudo: aula
curso: Google Cybersecurity Certificate
modulo: 04 - Linux e SQL · Módulo IV
areas_relacionadas:
- area/programacao-e-automacao
---
# Operators for filtering dates and numbers

[[16 - Engenharia de detecção e threat hunting/Cursos/Google Cybersecurity/00 - Curso - Google Cybersecurity Certificate#04 - Linux e SQL · Módulo IV|Google Cybersecurity Certificate]]  ·  [[04 - Programação e automação/Mapa - Programação e automação|Programação e automação]]

### **Introdução**

Anteriormente, você examinou operadores como menor que (<) ou maior que (>) e explorou como eles podem ser usados na filtragem de tipos de dados numéricos, de data e hora. Esta leitura resume o que você aprendeu e fornece novos exemplos do uso de operadores em filtros.

### **Números, Datas e Horas na Cibersegurança**

- Analistas de segurança lidam com mais do que apenas dados de strings, ou dados que consistem em uma sequência ordenada de caracteres.
- Eles frequentemente trabalham com dados numéricos, ou dados que consistem em números.
- Exemplos de dados numéricos que você pode encontrar como analista de segurança incluem o número de tentativas de login, a contagem de um tipo específico de entrada de log, o volume de dados sendo enviado de uma fonte e o volume de dados sendo enviado para um destino.
- Também encontrará dados de datas e horas, representando uma data e/ou hora, como datas de login, horários de login, datas de patches e a duração de uma conexão.

### **Operadores de Comparação**

- Em SQL, a filtragem de dados numéricos e de data e hora frequentemente envolve operadores.
- Os seguintes operadores são usados em filtros para garantir que você retorne apenas as linhas necessárias:
    - **<**: menor que
    - **>**: maior que
    - **=**: igual a
    - **<=**: menor ou igual a
    - **>=**: maior ou igual a
    - **<>**: diferente de
- Observação: Você também pode usar **!=** como operador alternativo para diferente de.

### **Incorporando Operadores em Filtros**

- Esses operadores de comparação são usados na cláusula **WHERE** no final de uma consulta.
- A seguinte consulta usa o operador **>** para filtrar a coluna de data de nascimento. Você pode executar esta consulta para explorar sua saída:
    
    ```sql
    sqlCopy code
    SELECT firstname, lastname, birthdate
    FROM employees
    WHERE birthdate > '1970-01-01';
    
    ```
    
    - Esta consulta retorna os nomes e sobrenomes dos funcionários nascidos após, mas não em, '1970-01-01' (ou 1 de janeiro de 1970).
    - Se você usar o operador **>=** em vez disso, os resultados também incluiriam resultados exatamente em '1970-01-01'.
    - Em outras palavras, o operador **>** é exclusivo, e o operador **>=** é inclusivo. Um operador exclusivo não inclui o valor da comparação. Um operador inclusivo inclui o valor da comparação.

### **BETWEEN**

- Outro operador usado para dados numéricos, bem como dados de data e hora, é o operador **BETWEEN**.
- O **BETWEEN** filtra números ou datas dentro de um intervalo.
- Por exemplo, se você quiser encontrar os primeiros e últimos nomes de todos os funcionários contratados entre 1 de janeiro de 2002 e 1 de janeiro de 2003, pode usar o operador **BETWEEN** da seguinte maneira:
    
    ```sql
    sqlCopy code
    SELECT firstname, lastname, hiredate
    FROM employees
    WHERE hiredate BETWEEN '2002-01-01' AND '2003-01-01';
    
    ```
    
    - Observação: O operador **BETWEEN** é inclusivo. Isso significa que registros com uma data de contratação em 1 de janeiro de 2002 ou 1 de janeiro de 2003 estão incluídos nos resultados da consulta anterior.

### **Principais Conclusões**

- Operadores são importantes ao filtrar dados numéricos e de data e hora, incluindo operadores exclusivos como **<** e operadores inclusivos como **<=**.
- O operador **BETWEEN**, outro operador inclusivo, ajuda a retornar os dados necessários dentro de um intervalo.
