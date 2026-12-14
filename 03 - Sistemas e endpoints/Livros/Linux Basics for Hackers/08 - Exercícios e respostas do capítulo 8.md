---
tipo: referência
notion_id: 1c3b843c69aa8148bbe6d59c29ece68a
fonte_url: https://app.notion.com/p/1c3b843c69aa8148bbe6d59c29ece68a
titulo_original: Capítulo 8
caminho_original:
- GDS Defence
- Conteúdo
- 'Biblioteca '
- Biblioteca
- Linux Basics for Hackers
- Exercícios e respostas
tags_originais: []
ultima_edicao_origem: '2025-03-27T17:46:52.318Z'
tags:
- area/sistemas-e-endpoints
- tipo/referencia
- origem/gds-defence
- tecnologia/linux
- estudo/exercicio-livro
- tema/sistemas-operacionais
estado_importacao: integral
cobertura_conteudo: completa
responsavel: gds_area_03
estado_pendencia: sem_pendencias_identificadas
pendencias: []
papel_estudo: exercicio-livro
obra: Linux Basics for Hackers
capitulo: 8
ordem_leitura: 17
---
# 08 - Exercícios e respostas do capítulo 8

[[03 - Sistemas e endpoints/Livros/Linux Basics for Hackers/00 - Índice - Linux Basics for Hackers|Linux Basics for Hackers]]  ·  [[03 - Sistemas e endpoints/Livros/Linux Basics for Hackers/08 - Scripting Bash|Leitura]]  ·  [[03 - Sistemas e endpoints/Livros/Linux Basics for Hackers/07 - Exercícios e respostas do capítulo 7|← Anterior]]  ·  [[03 - Sistemas e endpoints/Livros/Linux Basics for Hackers/09 - Exercícios e respostas do capítulo 9|Próximo →]]

Exercícios – Capítulo 8: Scripting em Bash

1. Como criar um script em Bash?
2. Qual o comando para tornar um script executável?
3. Como você executa um script Bash no terminal?
4. Explique a função do <code>#!/bin/bash</code> no início de um script.
5. Como acessar o primeiro parâmetro passado para um script Bash?
6. Como solicitar entrada do usuário em um script?
7. O que o comando <code>chmod +x</code> faz com o script?
8. Como passar variáveis de ambiente para um script?
9. Como verificar o número de argumentos passados para um script?
10. Como usar um loop <code>for</code> para iterar sobre uma lista de valores em um script?

---

Respostas dos Exercícios – Capítulo 8

1. Use <code>nano nome_do_script.sh</code> para criar um arquivo.
2. Use <code>chmod +x nome_do_script</code>.
3. O comando é <code>./nome_do_script.sh</code>.
4. O <code>#!/bin/bash</code> indica que o script será interpretado pela shell Bash.
5. O primeiro parâmetro é acessado com <code>$1</code>.
6. Use <code>read</code> para solicitar entrada do usuário.
7. O comando <code>chmod +x</code> torna o script executável.
8. Use <code>export</code> para passar variáveis de ambiente.
9. O número de argumentos pode ser verificado com <code>$#</code>.
10. Use um loop <code>for</code> assim:

```shell
for valor in 1 2 3; do
  echo $valor
done
```

[Original no Notion](https://app.notion.com/p/1c3b843c69aa8148bbe6d59c29ece68a)
