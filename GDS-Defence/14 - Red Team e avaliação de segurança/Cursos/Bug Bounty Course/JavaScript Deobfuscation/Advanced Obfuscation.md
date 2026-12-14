---
tipo: curso
notion_id: 1c3b843c69aa813a933dc0d5a0d86b77
fonte_url: https://app.notion.com/p/1c3b843c69aa813a933dc0d5a0d86b77
titulo_original: Advanced Obfuscation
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
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/JavaScript Deobfuscation/Java Deobfuscation Notes/Advanced Obfuscation 1c3b843c69aa813a933dc0d5a0d86b77.md
cobertura_conteudo: completa
responsavel: gds_area_14
estado_pendencia: sem_pendencias_identificadas
pendencias: []
papel_estudo: aula
curso: Bug Bounty Course
modulo: JavaScript Deobfuscation
---
# Advanced Obfuscation

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#JavaScript Deobfuscation|Bug Bounty Course]]

Tags: Obfuscation
Página: 5

**Até agora, conseguimos tornar nosso código obfuscado e mais difícil de ler. No entanto, o código ainda contém strings em texto claro, o que pode revelar sua funcionalidade original. Nesta seção, vamos experimentar algumas ferramentas que devem obfuscar completamente o código e ocultar qualquer vestígio de sua funcionalidade original.**

**Obfuscador**

Vamos visitar [https://obfuscator.io](https://obfuscator.io/). Antes de clicarmos em "Obfuscate", vamos mudar a "String Array Encoding" para Base64, como visto abaixo:

![[99 - Anexos/GDS Defence/attachments/d05c782e-938c-4426-84d0-9909b9eaa1ba/Screenshot_2024-07-08_18-13-11.png]]

Agora, podemos colar nosso código e clicar em "Obfuscate":

![[99 - Anexos/GDS Defence/attachments/2fe2e931-f0bd-45a3-b6a9-ec36e8682847/Screenshot_2024-07-08_18-13-41.png]]

```jsx
var _0x1ec6=['Bg9N','sfrciePHDMfty3jPChqGrgvVyMz1C2nHDgLVBIbnB2r1Bgu='];(function(_0x13249d,_0x1ec6e5){var _0x14f83b=function(_0x3f720f){while(--_0x3f720f){_0x13249d['push'](_0x13249d['shift']());}};_0x14f83b(++_0x1ec6e5);}(_0x1ec6,0xb4));var _0x14f8=function(_0x13249d,_0x1ec6e5){_0x13249d=_0x13249d-0x0;var _0x14f83b=_0x1ec6[_0x13249d];if(_0x14f8['eOTqeL']===undefined){var _0x3f720f=function(_0x32fbfd){var _0x523045='abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789+/=',_0x4f8a49=String(_0x32fbfd)['replace'](/=+$/,'');var _0x1171d4='';for(var _0x44920a=0x0,_0x2a30c5,_0x443b2f,_0xcdf142=0x0;_0x443b2f=_0x4f8a49['charAt'](_0xcdf142++);~_0x443b2f&&(_0x2a30c5=_0x44920a%0x4?_0x2a30c5*0x40+_0x443b2f:_0x443b2f,_0x44920a++%0x4)?_0x1171d4+=String['fromCharCode'](0xff&_0x2a30c5>>(-0x2*_0x44920a&0x6)):0x0){_0x443b2f=_0x523045['indexOf'](_0x443b2f);}return _0x1171d4;};_0x14f8['oZlYBE']=function(_0x8f2071){var _0x49af5e=_0x3f720f(_0x8f2071);var _0x52e65f=[];for(var _0x1ed1cf=0x0,_0x79942e=_0x49af5e['length'];_0x1ed1cf<_0x79942e;_0x1ed1cf++){_0x52e65f+='%'+('00'+_0x49af5e['charCodeAt'](_0x1ed1cf)['toString'](0x10))['slice'](-0x2);}return decodeURIComponent(_0x52e65f);},_0x14f8['qHtbNC']={},_0x14f8['eOTqeL']=!![];}var _0x20247c=_0x14f8['qHtbNC'][_0x13249d];return _0x20247c===undefined?(_0x14f83b=_0x14f8['oZlYBE'](_0x14f83b),_0x14f8['qHtbNC'][_0x13249d]=_0x14f83b):_0x14f83b=_0x20247c,_0x14f83b;};console[_0x14f8('0x0')](_0x14f8('0x1'));

```

Este código está claramente mais obfuscado e não podemos ver nenhum vestígio de nosso código original. Agora, podemos tentar executá-lo em [https://jsconsole.com](https://jsconsole.com/) para verificar se ele ainda executa sua função original. Experimente ajustar as configurações de obfuscação em [https://obfuscator.io](https://obfuscator.io/) para gerar um código ainda mais obfuscado e, em seguida, tente executá-lo novamente em [https://jsconsole.com](https://jsconsole.com/) para verificar se ainda executa sua função original.
**Mais Obfuscação**

Agora devemos ter uma ideia clara de como a obfuscação de código funciona. Ainda há muitas variações de ferramentas de obfuscação de código, cada uma obfuscando o código de maneira diferente. Pegue o seguinte código JavaScript, por exemplo:

```jsx
[][(![]+[])[+[]]+([![]]+[][[]])[+!+[]+[+[]]]+(![]+[])[!+[]+!+[]]+(!![]+[])[+[]]+(!![]+[])[!+[]+!+[]+!+[]]+(!![]+[])[+!+[]]][([][(![]+[])[+[]]+([![]]+[][[]])[+!+[]+[+[]]]+(![]+[])[!+[]+!+[]]+(!![]+[])[+[]]+(!![]+[])[!+[]+!+[]+!+[]]+(!![]+[])[+!+[]]]+[])[!+[]+!+[]+!+[]]+(!![]+[][(![]+[])[+[]]+([![]]+[][[]])[+!+[]+[+[]]]+(![]+[])[!+[]+!+[]]+(!![]+[])[+[]]+(!![]+[])[!+[]+!+[]+!+[]]+(!![]+[])[+!+[]]])[+!+[]+[+[]]]+([][[]]+[])[+!+[]]+(![]+[])[!+[]+!+[]+!+[]]+(!![]+[])[+[]]+(!![]+[])[+!+[]]+([][[]]+[])[+[]]+([][(!
...SNIP...
[]]+(!![]+[][(![]+[])[+[]]+([![]]+[][[]])[+!+[]+[+[]]]+(![]+[])[!+[]+!+[]]+(!![]+[])[+[]]+(!![]+[])[!+[]+!+[]+!+[]]+(!![]+[])[+!+[]]])[+!+[]+[+[]]]+([][[]]+[])[+!+[]]+(![]+[])[!+[]+!+[]+!+[]]+(!![]+[])[+[]]+(!![]+[])[+!+[]]+([][[]]+[])[+[]]+([][(![]+[])[+[]]+([![]]+[][[]])[+!+[]+[+[]]]+(![]+[])[!+[]+!+[]]+(!![]+[])[+[]]+(!![]+[])[!+[]+!+[]+!+[]]+(!![]+[])[+!+[]]]+[])[!+[]+!+[]+!+[]]+(!![]+[])[+[]]+(!![]+[][(![]+[])[+[]]+([![]]+[][[]])[+!+[]+[+[]]]+(![]+[])[!+[]+!+[]]+(!![]+[])[+[]]+(!![]+[])[!+[]+!+[]+!+[]]+(!![]+[])[+!+[]]])[+!+[]+[+[]]]+(!![]+[])[+!+[]]])[!+[]+!+[]+[+[]]]](!+[]+!+[]+[+[]])))()

```

Ainda podemos executar este código, e ele ainda executaria sua função original:
[Imagem citada na nota original, mas ausente na exportação de anexos.]
*Nota: O código acima foi removido porque o código completo é muito longo, mas o código completo deveria ser executado com sucesso.*

Podemos tentar obfuscar o código usando a mesma ferramenta em JSF, e depois executá-lo novamente. Vamos notar que o código pode levar algum tempo para ser executado, o que mostra como a obfuscação de código pode afetar o desempenho, como mencionado anteriormente.

Existem muitos outros obfuscadores de JavaScript, como JJ Encode ou AA Encode. No entanto, esses obfuscadores geralmente tornam a execução/compilação do código muito lenta, então não é recomendado usá-los, a menos que seja por um motivo óbvio, como contornar filtros ou restrições da web.
