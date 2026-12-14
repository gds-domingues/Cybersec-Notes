---
tipo: curso
notion_id: 1c3b843c69aa8194a3ddc1fee969bb87
fonte_url: https://app.notion.com/p/1c3b843c69aa8194a3ddc1fee969bb87
titulo_original: SQLMap Output Description
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
- Bug Bounty Course
- Bug Bounty Hunter Courses Notes
- SQLMap Essentials
- SQLMap Notes
tags_originais:
- Introduction
ultima_edicao_origem: '2025-03-27T17:41:19.187Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/seguranca-web
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/SQLMap Essentials/SQLMap Notes/SQLMap Output Description 1c3b843c69aa8194a3ddc1fee969bb87.md
cobertura_conteudo: completa
responsavel: gds_area_14
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
papel_estudo: aula
curso: Bug Bounty Course
modulo: SQLMap Essentials
---
# SQLMap Output Description

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#SQLMap Essentials|Bug Bounty Course]]

Tags: Introduction
Página: 3

### SQLMap Output Description

No final da seção anterior, a saída do SQLMap nos mostrou muitas informações durante sua varredura. Esses dados são geralmente cruciais para entender, pois nos guiam através do processo automatizado de injeção SQL. Isso nos mostra exatamente que tipo de vulnerabilidades o SQLMap está explorando, o que nos ajuda a relatar qual tipo de injeção a aplicação web possui. Isso também pode ser útil se quisermos explorar manualmente a aplicação web depois que o SQLMap determinar o tipo de injeção e o parâmetro vulnerável.

### Descrição das Mensagens de Log

A seguir estão algumas das mensagens mais comuns geralmente encontradas durante uma varredura do SQLMap, junto com um exemplo de cada uma do exercício anterior e sua descrição.

### URL content is stable

**Mensagem de Log:**
"target URL content is stable"

Isso significa que não há grandes mudanças entre as respostas em caso de solicitações idênticas contínuas. Isso é importante do ponto de vista da automação, pois, no caso de respostas estáveis, é mais fácil identificar diferenças causadas pelas potenciais tentativas de injeção SQL. Embora a estabilidade seja importante, o SQLMap tem mecanismos avançados para remover automaticamente o potencial "ruído" que poderia vir de alvos potencialmente instáveis.

### Parameter appears to be dynamic

**Mensagem de Log:**
"GET parameter 'id' appears to be dynamic"

É sempre desejado que o parâmetro testado seja "dinâmico", pois é um sinal de que quaisquer mudanças feitas em seu valor resultariam em uma mudança na resposta; portanto, o parâmetro pode estar vinculado a um banco de dados. No caso de a saída ser "estática" e não mudar, isso poderia ser um indicador de que o valor do parâmetro testado não é processado pelo alvo, pelo menos no contexto atual.

### Parameter might be injectable

**Mensagem de Log:**
"heuristic (basic) test shows that GET parameter 'id' might be injectable (possible DBMS: 'MySQL')"

Como discutido anteriormente, erros de DBMS são uma boa indicação de uma potencial injeção SQL. Neste caso, houve um erro de MySQL quando o SQLMap enviou um valor intencionalmente inválido (por exemplo, ?id=1",)..).))'), o que indica que o parâmetro testado poderia ser injetável por SQLi e que o alvo poderia ser MySQL. Deve-se notar que isso não é uma prova de SQLi, mas apenas uma indicação de que o mecanismo de detecção precisa ser comprovado na execução subsequente.

### Parameter might be vulnerable to XSS attacks

**Mensagem de Log:**
"heuristic (XSS) test shows that GET parameter 'id' might be vulnerable to cross-site scripting (XSS) attacks"

Embora não seja seu propósito principal, o SQLMap também executa um teste heurístico rápido para a presença de uma vulnerabilidade XSS. Em testes de grande escala, onde muitos parâmetros estão sendo testados com o SQLMap, é bom ter esse tipo de verificação heurística rápida, especialmente se não forem encontradas vulnerabilidades de SQLi.

### Back-end DBMS is '...'

**Mensagem de Log:**
"it looks like the back-end DBMS is 'MySQL'. Do you want to skip test payloads specific for other DBMSes? [Y/n]"

Em uma execução normal, o SQLMap testa todos os DBMSes suportados. Caso haja uma indicação clara de que o alvo está usando o DBMS específico, podemos restringir os payloads apenas para esse DBMS específico.

### Level/risk values

**Mensagem de Log:**
"for the remaining tests, do you want to include all tests for 'MySQL' extending provided level (1) and risk (1) values? [Y/n]"

Se houver uma indicação clara de que o alvo usa o DBMS específico, também é possível estender os testes para esse mesmo DBMS específico além dos testes regulares. Isso basicamente significa executar todos os payloads de injeção SQL para esse DBMS específico, enquanto se nenhum DBMS fosse detectado, apenas os payloads principais seriam testados.

### Reflective values found

**Mensagem de Log:**
"reflective value(s) found and filtering out"

Apenas um aviso de que partes dos payloads usados foram encontrados na resposta. Esse comportamento poderia causar problemas para ferramentas de automação, pois representa o "lixo". No entanto, o SQLMap tem mecanismos de filtragem para remover esse "lixo" antes de comparar o conteúdo da página original.

### Parameter appears to be injectable

**Mensagem de Log:**
"GET parameter 'id' appears to be 'AND boolean-based blind - WHERE or HAVING clause' injectable (with --string="luther")"

Esta mensagem indica que o parâmetro parece ser injetável, embora ainda haja uma chance de ser um achado falso-positivo. No caso de injeções SQL do tipo boolean-based blind e similares (por exemplo, time-based blind), onde há uma alta chance de falsos positivos, no final da execução, o SQLMap realiza testes extensivos consistindo de verificações lógicas simples para remoção de achados falsos-positivos. Adicionalmente, com --string="luther" indica que o SQLMap reconheceu e usou a aparição do valor constante "luther" na resposta para distinguir respostas TRUE de FALSE. Esta é uma descoberta importante porque, em tais casos, não há necessidade de usar mecanismos internos avançados, como remoção de dinamismo/reflexão ou comparação fuzzy de respostas, que não podem ser consideradas como falso-positivas.

### Time-based comparison statistical model

**Mensagem de Log:**
"time-based comparison requires a larger statistical model, please wait........... (done)"

O SQLMap usa um modelo estatístico para o reconhecimento de respostas regulares e (deliberadamente) atrasadas do alvo. Para que este modelo funcione, há a necessidade de coletar um número suficiente de tempos de resposta regulares. Desta forma, o SQLMap pode distinguir estatisticamente entre o atraso deliberado, mesmo em ambientes de rede de alta latência.

### Extending UNION query injection technique tests

**Mensagem de Log:**
"automatically extending ranges for UNION query injection technique tests as there is at least one other (potential) technique found"

As verificações de SQLi por UNION-query requerem consideravelmente mais solicitações para reconhecimento bem-sucedido de payloads utilizáveis do que outros tipos de SQLi. Para reduzir o tempo de teste por parâmetro, especialmente se o alvo não parecer ser injetável, o número de solicitações é limitado a um valor constante (ou seja, 10) para este tipo de verificação. No entanto, se houver uma boa chance de que o alvo seja vulnerável, especialmente se uma outra técnica (potencial) de SQLi for encontrada, o SQLMap estende o número padrão de solicitações para SQLi por UNION-query, devido a uma maior expectativa de sucesso.

### Technique appears to be usable

**Mensagem de Log:**
"ORDER BY' technique appears to be usable. This should reduce the time needed to find the right number of query columns. Automatically extending the range for current UNION query injection technique test"

Como uma verificação heurística para o tipo de SQLi por UNION-query, antes de os payloads reais de UNION serem enviados, uma técnica conhecida como ORDER BY é verificada quanto à sua usabilidade. No caso de ser utilizável, o SQLMap pode rapidamente reconhecer o número correto de colunas necessárias para a UNION, conduzindo a abordagem de busca binária. Observe que isso depende da tabela afetada na consulta vulnerável.

### Parameter is vulnerable

**Mensagem de Log:**
"GET parameter 'id' is vulnerable. Do you want to keep testing the others (if any)? [y/N]"

Esta é uma das mensagens mais importantes do SQLMap, pois significa que o parâmetro foi encontrado vulnerável a injeções SQL. Nos casos regulares, o usuário pode querer encontrar apenas um ponto de injeção (ou seja, parâmetro) utilizável contra o alvo. No entanto, se estivermos executando um teste extensivo na aplicação web e quisermos relatar todas as vulnerabilidades potenciais, podemos continuar procurando por todos os parâmetros vulneráveis.

### Sqlmap identified injection points

**Mensagem de Log:**
"sqlmap identified the following injection point(s) with a total of 46 HTTP(s) requests:"

A seguir, há uma listagem de todos os pontos de injeção com tipo, título e payloads, o que representa a prova final de detecção e exploração bem-sucedida das vulnerabilidades de SQLi encontradas. Deve-se notar que o SQLMap lista apenas aquelas descobertas que são comprovadamente exploráveis (ou seja, utilizáveis).

### Data logged to text files

**Mensagem de Log:**
"fetched data logged to text files under '/home/user/.sqlmap/output/[www.example.com](http://www.example.com/)'"

Isso indica a localização do sistema de arquivos local usado para armazenar todos os logs, sessões e dados de saída para um alvo específico - neste caso, [www.example.com](http://www.example.com/). Após uma execução inicial como essa, onde o ponto de injeção é detectado com sucesso, todos os detalhes para futuras execuções são armazenados dentro dos arquivos de sessão do mesmo diretório. Isso significa que o SQLMap tenta reduzir o número de solicitações necessárias ao alvo o máximo possível, dependendo dos dados dos arquivos de sessão.
