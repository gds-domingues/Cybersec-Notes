---
tipo: curso
notion_id: 1c3b843c69aa814d996dd8e4407e511b
fonte_url: https://app.notion.com/p/1c3b843c69aa814d996dd8e4407e511b
titulo_original: Basic Obfuscation
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
- Bug Bounty Course
- Bug Bounty Hunter Courses Notes
- JavaScript Deobfuscation
- Java Deobfuscation Notes
tags_originais:
- Obfuscation
ultima_edicao_origem: '2025-03-27T17:42:17.388Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/seguranca-web
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/JavaScript Deobfuscation/Java Deobfuscation Notes/Basic Obfuscation 1c3b843c69aa814d996dd8e4407e511b.md
cobertura_conteudo: completa
responsavel: gds_area_14
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
papel_estudo: aula
curso: Bug Bounty Course
modulo: JavaScript Deobfuscation
---
# Basic Obfuscation

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#JavaScript Deobfuscation|Bug Bounty Course]]

Tags: Obfuscation
Página: 4

**Obfuscação de Código geralmente não é feita manualmente, pois existem muitas ferramentas para várias linguagens que fazem obfuscação de código automatizada. Muitas ferramentas online podem ser encontradas para fazer isso, embora muitos atores maliciosos e desenvolvedores profissionais desenvolvam suas próprias ferramentas de obfuscação para torná-la mais difícil de desobfuscar.**

**Executando código JavaScript**

Vamos pegar a seguinte linha de código como exemplo e tentar obfuscá-la:

```jsx
console.log('HTB JavaScript Deobfuscation Module');
```

Primeiro, vamos testar a execução deste código em texto claro para ver como ele funciona. Podemos ir para o JSConsole, colar o código e pressionar Enter para ver sua saída:
Vemos que esta linha de código imprime "HTB JavaScript Deobfuscation Module", que é feito usando a função `console.log()`.

![[99 - Anexos/GDS Defence/attachments/53291360-6e02-43ad-87d3-2a4e6f2fa906/Screenshot_2024-07-08_15-21-29.png]]

**Minificando código JavaScript**

Uma forma comum de reduzir a legibilidade de um trecho de código JavaScript enquanto o mantém totalmente funcional é a minificação de JavaScript. Minificar código significa ter todo o código em uma única (geralmente muito longa) linha. A minificação de código é mais útil para código mais longo, pois se o nosso código consistisse apenas em uma única linha, ele não pareceria muito diferente quando minificado.

Muitas ferramentas podem nos ajudar a minificar código JavaScript, como o javascript-minifier. Simplesmente copiamos nosso código, clicamos em Minify, e obtemos a saída minificada à direita:
Novamente, podemos copiar o código minificado para o JSConsole e executá-lo, e vemos que ele funciona conforme esperado. Geralmente, código JavaScript minificado é salvo com a extensão .min.js.

![[99 - Anexos/GDS Defence/attachments/cd08e5e2-84ce-48c7-9084-f00d040fa240/Screenshot_2024-07-08_15-22-41.png]]

*Nota: A minificação de código não é exclusiva do JavaScript e pode ser aplicada a muitas outras linguagens, como pode ser visto no javascript-minifier.*

**Empacotando código JavaScript**

Agora, vamos obfuscar nossa linha de código para torná-la mais obscura e difícil de ler. Primeiro, vamos tentar o BeautifyTools para obfuscar nosso código:

![[99 - Anexos/GDS Defence/attachments/0c13116c-1497-4961-bd28-be89fd673296/Screenshot_2024-07-08_15-23-18.png]]

```jsx
eval(function(p,a,c,k,e,d){e=function(c){return c};if(!''.replace(/^/,String)){while(c--){d[c]=k[c]||c}k=[function(e){return d[e]}];e=function(){return'\\\\w+'};c=1};while(c--){if(k[c]){p=p.replace(new RegExp('\\\\b'+e(c)+'\\\\b','g'),k[c])}}return p}('5.4(\\'3 2 1 0\\');',6,6,'Module|Deobfuscation|JavaScript|HTB|log|console'.split('|'),0,{}))
```

Vemos que nosso código se tornou muito mais obfuscado e difícil de ler. Podemos copiar este código para o [https://jsconsole.com](https://jsconsole.com/) para verificar se ele ainda faz sua função principal:
Vemos que obtemos a mesma saída.

![[99 - Anexos/GDS Defence/attachments/fe6c60bb-8ce7-433c-8815-8be50cfa6203/Screenshot_2024-07-08_15-24-18.png]]

- Nota: O tipo de obfuscação acima é conhecido como "empacotamento", que geralmente é reconhecível pelos seis argumentos de função usados na função inicial "function(p,a,c,k,e,d)".

Uma ferramenta de obfuscação de empacotamento geralmente tenta converter todas as palavras e símbolos do código em uma lista ou dicionário e depois se refere a eles usando a função (p,a,c,k,e,d) para reconstruir o código original durante a execução. O (p,a,c,k,e,d) pode ser diferente de um empacotador para outro. No entanto, geralmente contém uma ordem específica na qual as palavras e símbolos do código original foram empacotados para saber como ordená-los durante a execução.

Embora um empacotador faça um ótimo trabalho em reduzir a legibilidade do código, ainda podemos ver suas principais strings escritas em texto claro, o que pode revelar parte de sua funcionalidade. É por isso que podemos querer buscar maneiras melhores de obfuscar nosso código.
