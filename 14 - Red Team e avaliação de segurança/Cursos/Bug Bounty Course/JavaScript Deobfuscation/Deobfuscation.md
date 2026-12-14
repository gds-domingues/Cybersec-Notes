---
tipo: curso
notion_id: 1c3b843c69aa81ad91d5ee2248f553af
fonte_url: https://app.notion.com/p/1c3b843c69aa81ad91d5ee2248f553af
titulo_original: Deobfuscation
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
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/JavaScript Deobfuscation/Java Deobfuscation Notes/Deobfuscation 1c3b843c69aa81ad91d5ee2248f553af.md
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
# Deobfuscation

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#JavaScript Deobfuscation|Bug Bounty Course]]

Tags: Obfuscation
Página: 6

**Agora que entendemos como a obfuscação de código funciona, vamos começar a aprender sobre desobfuscação. Assim como existem ferramentas para obfuscar código automaticamente, há ferramentas para embelezar e desobfuscar o código automaticamente.**

**Embelezar**

Vemos que o código atual que temos está todo escrito em uma única linha. Isso é conhecido como código JavaScript Minificado. Para formatar adequadamente o código, precisamos Embelezar nosso código. O método mais básico para fazer isso é através das Ferramentas de Desenvolvedor do Navegador.

Por exemplo, se estivermos usando o Firefox, podemos abrir o depurador do navegador com [ CTRL+SHIFT+Z ] e, em seguida, clicar em nosso script secret.js. Isso mostrará o script em sua formatação original, mas podemos clicar no botão '{ }' na parte inferior, que Imprimirá Bonito o script em sua formatação adequada de JavaScript:

![[99 - Anexos/GDS Defence/attachments/3f7f9dc6-5931-443b-974e-3c890119e867/Screenshot_2024-07-08_18-18-47.png]]

Além disso, podemos utilizar muitas ferramentas online ou plugins de editores de código, como Prettier ou Beautifier. Vamos copiar o script secret.js: Código: javascript

```jsx
eval(function (p, a, c, k, e, d) { e = function (c) { return c.toString(36) }; if (!''.replace(/^/, String)) { while (c--) { d[c.toString(a)] = k[c] || c.toString(a) } k = [function (e) { return d[e] }]; e = function () { return '\\\\w+' }; c = 1 }; while (c--) { if (k[c]) { p = p.replace(new RegExp('\\\\b' + e(c) + '\\\\b', 'g'), k[c]) } } return p }('g 4(){0 5="6{7!}";0 1=8 a();0 2="/9.c";1.d("e",2,f);1.b(3)}', 17, 17, 'var|xhr|url|null|generateSerial|flag|HTB|flag|new|serial|XMLHttpRequest|send|php|open|POST|true|function'.split('|'), 0, {}))
```

Podemos ver que ambos os sites fazem um bom trabalho na formatação do código:
No entanto, o código ainda não é muito fácil de ler. Isso porque o código com o qual estamos lidando não foi apenas minificado, mas também obfuscado. Portanto, simplesmente formatar ou embelezar o código não será suficiente. Para isso, precisaremos de ferramentas para desobfuscar o código.

![[99 - Anexos/GDS Defence/attachments/89641d77-60b6-422c-a6a5-b5031e2032e6/Screenshot_2024-07-08_18-20-34.png]]

![[99 - Anexos/GDS Defence/attachments/37ee2ec0-0010-4fd9-998a-02fd81960bd5/Screenshot_2024-07-08_18-21-05.png]]

**Desobfuscar**

Podemos encontrar muitas boas ferramentas online para desobfuscar código JavaScript e transformá-lo em algo que possamos entender. Uma boa ferramenta é a UnPacker. Vamos tentar copiar nosso código obfuscado acima e executá-lo no UnPacker clicando no botão UnPack.

Dica: Certifique-se de não deixar linhas vazias antes do script, pois isso pode afetar o processo de desobfuscação e dar resultados imprecisos.

Podemos ver que essa ferramenta faz um trabalho muito melhor em desobfuscar o código JavaScript e nos deu um resultado que podemos entender: 

![[99 - Anexos/GDS Defence/attachments/fd9f5391-55bf-48ee-8dd9-84273bc4a2dc/Screenshot_2024-07-08_18-22-24.png]]

```jsx
function generateSerial() {
...SNIP...
var xhr = new XMLHttpRequest;
var url = "/serial.php";
xhr.open("POST", url, true);
xhr.send(null);
};
```

```
**Engenharia Reversa**

Embora essas ferramentas estejam fazendo um bom trabalho até agora em limpar o código para algo que possamos entender, uma vez que o código se torne mais obfuscado e codificado, será muito mais difícil para as ferramentas automatizadas limpá-lo. Isso é especialmente verdadeiro se o código foi obfuscado usando uma ferramenta de obfuscação personalizada.

Para esses casos, precisaríamos fazer a engenharia reversa manualmente do código para entender como ele foi obfuscado e sua funcionalidade. Se você estiver interessado em saber mais sobre Desobfuscação Avançada de JavaScript e Engenharia Reversa, você pode conferir o módulo Secure Coding 101, que deve cobrir esse tópico de forma abrangente.
```
