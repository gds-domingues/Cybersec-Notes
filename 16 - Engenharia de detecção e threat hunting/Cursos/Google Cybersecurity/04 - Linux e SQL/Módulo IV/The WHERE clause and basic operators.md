---
tipo: curso
notion_id: 1c3b843c69aa812ab7a5efb6153e4c34
fonte_url: https://app.notion.com/p/1c3b843c69aa812ab7a5efb6153e4c34
titulo_original: The WHERE clause and basic operators
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
- Google Cybersecurity Certificate
- 'Tools of the Trade: Linux and SQL IV'
- Module IV
tags_originais: []
ultima_edicao_origem: '2025-03-27T17:39:00.831Z'
tags:
- area/engenharia-de-deteccao-e-threat-hunting
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/sistemas-operacionais
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Google Cybersecurity Certificate/Tools of the Trade Linux and SQL IV/Module IV/The WHERE clause and basic operators 1c3b843c69aa812ab7a5efb6153e4c34.md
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
# The WHERE clause and basic operators

[[16 - Engenharia de detecção e threat hunting/Cursos/Google Cybersecurity/00 - Curso - Google Cybersecurity Certificate#04 - Linux e SQL · Módulo IV|Google Cybersecurity Certificate]]  ·  [[04 - Programação e automação/Mapa - Programação e automação|Programação e automação]]

### **Introdução**

Anteriormente, você se concentrou em como aprimorar suas consultas SQL usando a cláusula WHERE para filtrar resultados. Nesta leitura, exploraremos mais a fundo como usar a cláusula WHERE, o operador LIKE e o caractere curinga (%) percentual. Também será introduzido o sublinhado (_), outro caractere curinga que pode ajudar na filtragem de consultas.

### **Importância da Filtragem**

- Como analista de segurança, você frequentemente será responsável por trabalhar com registros de segurança muito grandes e complicados.
- Para encontrar as informações necessárias, muitas vezes precisará usar SQL para filtrar esses registros.
- No contexto de cibersegurança, filtros podem ser usados para encontrar tentativas de login de um usuário específico, identificar todos os logins durante um problema de segurança, ou encontrar dispositivos que executam uma versão específica de um aplicativo.

### **Cláusula WHERE**

- Para criar um filtro em SQL, você precisa usar a palavra-chave **WHERE**.
- Indica a condição para um filtro.

### Exemplo de Uso

```sql
SELECT firstname, lastname, title, email
FROM employees
WHERE title = 'IT Staff';
```

- Esta cláusula WHERE instrui o SQL a retornar apenas os registros que contêm 'IT Staff' na coluna de título.
- Usa o operador de igualdade (=) para definir essa condição.

### **Filtrando por Padrões**

- Você também pode filtrar com base em um padrão, identificando entradas que começam ou terminam com um caractere ou caracteres específicos.
- Filtrar por padrão requer a incorporação de dois elementos adicionais na cláusula WHERE: um caractere curinga e o operador LIKE.

### **Caracteres Curinga**

- Um caractere curinga é um caractere especial que pode ser substituído por qualquer outro caractere.
- Dois dos mais úteis são o caractere percentual (%) e o sublinhado (_).

### Tabela de Exemplos

| **Padrão** | **Resultados Possíveis** |
| --- | --- |
| 'a%' | apple123, art, a |
| 'a_' | as, an, a7 |
| 'a__' | ant, add, a1c |
| '%a' | pizza, Z6ra, a |
| '_a' | ma, 1a, Ha |
| '%a%' | Again, back, a |
| '*a*' | Car, ban, ea7 |

### **Operador LIKE**

- Para aplicar caracteres curingas ao filtro, use o operador **LIKE** em vez do operador de igualdade (=).
- O LIKE é usado com WHERE para procurar um padrão em uma coluna.

### Exemplo de Uso

```sql
SELECT lastname, firstname, title, email
FROM employees
WHERE title LIKE 'IT%';
```

- Esta consulta retorna todos os registros com valores na coluna de título que começam com o padrão 'IT'.
- Isso significa que tanto 'IT Staff' quanto 'IT Manager' são retornados.

### Outro Exemplo

```sql
SELECT firstname,lastname, state, country
FROM customers
WHERE state LIKE 'N_';
```

- Retorna todos os registros com abreviações de estado que seguem esse padrão.

### **Principais Conclusões**

- Filtros são importantes para refinar os resultados de suas consultas.
- **WHERE** é uma palavra-chave essencial para adicionar um filtro à sua consulta.
- Você também pode filtrar por padrões combinando o operador **LIKE** com os caracteres curingas (%) e (_).
