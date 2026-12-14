---
tipo: referência
notion_id: 1c3b843c69aa8155a218c2da122c6962
fonte_url: https://app.notion.com/p/1c3b843c69aa8155a218c2da122c6962
titulo_original: Capítulo 7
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
capitulo: 7
ordem_leitura: 15
---
# 07 - Exercícios e respostas do capítulo 7

[[03 - Sistemas e endpoints/Livros/Linux Basics for Hackers/00 - Índice - Linux Basics for Hackers|Linux Basics for Hackers]]  ·  [[03 - Sistemas e endpoints/Livros/Linux Basics for Hackers/07 - Gerenciamento de Variáveis de Ambiente de Usuário|Leitura]]  ·  [[03 - Sistemas e endpoints/Livros/Linux Basics for Hackers/06 - Exercícios e respostas do capítulo 6|← Anterior]]  ·  [[03 - Sistemas e endpoints/Livros/Linux Basics for Hackers/08 - Exercícios e respostas do capítulo 8|Próximo →]]

Exercícios – Capítulo 7: Gerenciando Variáveis de Ambiente de Usuário

1. Como listar todas as variáveis de ambiente atuais?
2. Qual comando define uma variável de ambiente temporária?
3. Como definir uma variável de ambiente de forma permanente?
4. O que faz a variável de ambiente <code>PATH</code>?
5. Como remover uma variável de ambiente?
6. Qual a diferença entre <code>printenv</code> e <code>env</code>?
7. Como visualizar o valor de uma variável de ambiente específica?
8. O que acontece se você adicionar uma variável ao <code>.bashrc</code>?
9. Como modificar a variável <code>PATH</code> para incluir um novo diretório?
10. Qual o comando para tornar uma variável local em variável de ambiente?

Respostas dos Exercícios – Capítulo 7

1. Use o comando <code>printenv</code>.
2. O comando é <code>export</code>.
3. Adicione a variável ao arquivo <code>.bashrc</code>.
4. A variável <code>PATH</code> armazena os diretórios onde o shell procura executáveis.
5. Use <code>unset NOME_DA_VARIÁVEL</code>.
6. Ambos listam variáveis, mas <code>env</code> pode ser usado para rodar comandos com variáveis específicas.
7. Use <code>echo $NOME_DA_VARIÁVEL</code>.
8. Ela será carregada em todas as sessões futuras.
9. Use <code>export PATH=$PATH:/novo/diretório</code>.
10. Use <code>export VARIÁVEL</code>.

[Original no Notion](https://app.notion.com/p/1c3b843c69aa8155a218c2da122c6962)
