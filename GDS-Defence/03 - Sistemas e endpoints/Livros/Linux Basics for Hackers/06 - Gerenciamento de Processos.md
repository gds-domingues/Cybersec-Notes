---
tipo: referência
notion_id: 1c3b843c69aa81d2a88efd4632657b18
fonte_url: https://app.notion.com/p/1c3b843c69aa81d2a88efd4632657b18
titulo_original: Capítulo 6
caminho_original:
- GDS Defence
- Conteúdo
- 'Biblioteca '
- Biblioteca
- Linux Basics for Hackers
- Linux Basics for Hackers
tags_originais:
- Gerenciamento de Processos
ultima_edicao_origem: '2025-03-27T17:47:12.854Z'
tags:
- area/sistemas-e-endpoints
- tipo/referencia
- origem/gds-defence
- tecnologia/linux
- estudo/capitulo
- tema/sistemas-operacionais
estado_importacao: integral
cobertura_conteudo: completa
responsavel: gds_area_03
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
notion_ids_associados:
- 1c3b843c69aa818a8d6cda4cc34927e2
fontes_associadas:
- https://app.notion.com/p/1c3b843c69aa818a8d6cda4cc34927e2
caminhos_notion_associados:
- GDS Defence / Cursos / 30 Dias de CyberSec / Linux Basics for Hackers
papel_estudo: capitulo
obra: Linux Basics for Hackers
capitulo: 6
cursos_associados:
- 30 Dias de CyberSec
ordem_leitura: 12
---
# 06 - Gerenciamento de Processos

[[03 - Sistemas e endpoints/Livros/Linux Basics for Hackers/00 - Índice - Linux Basics for Hackers|Linux Basics for Hackers]]  ·  [[03 - Sistemas e endpoints/Livros/Linux Basics for Hackers/06 - Exercícios e respostas do capítulo 6|Prática]]  ·  [[03 - Sistemas e endpoints/Livros/Linux Basics for Hackers/05 - Controlando Permissões de Arquivos e Diretórios|← Anterior]]  ·  [[03 - Sistemas e endpoints/Livros/Linux Basics for Hackers/07 - Gerenciamento de Variáveis de Ambiente de Usuário|Próximo →]]

Também em [[01 - Fundamentos de segurança/Cursos/30 Dias de CyberSec/00 - Curso - 30 Dias de CyberSec|30 Dias de CyberSec]]

### Capítulo 6: Gerenciamento de Processos

O gerenciamento de processos é uma habilidade fundamental ao trabalhar com o Linux. Processos são instâncias de programas em execução, e entender como visualizá-los, matá-los ou manipulá-los é crucial para manter o controle do sistema. Neste capítulo, veremos como gerenciar processos no Linux usando várias ferramentas e comandos.

### Visualizando Processos com <code>ps</code>

O comando <code>ps</code> é usado para exibir uma lista de processos em execução no sistema. Ao usá-lo sem argumentos, <code>ps</code> mostra os processos em execução no terminal atual:

```txt
kali > ps
```

Para visualizar todos os processos em execução no sistema, use a opção <code>aux</code>:

```txt
kali > ps aux
```

Isso exibe uma lista completa de processos, como mostrado na <b>Figura 6-1</b>.

<b>Figura 6-1</b>: Saída do comando <code>ps aux</code>.

### Matando Processos com <code>kill</code>

Para encerrar um processo no Linux, você pode usar o comando <code>kill</code>. Primeiro, localize o ID do processo (PID) com <code>ps</code> ou <code>top</code>. Depois, use o comando <code>kill</code> seguido do PID:

```shell
kali > kill 1234
```

Isso enviará um sinal para o processo <code>1234</code>, encerrando-o, como mostrado na <b>Figura 6-2</b>.

<b>Figura 6-2</b>: Encerrando um processo com o comando <code>kill</code>.

### Monitorando Processos com <code>top</code>

O comando <code>top</code> exibe uma visão em tempo real dos processos ativos, com informações sobre o uso da CPU e da memória. Execute <code>top</code> no terminal:

```css
kali > top
```

Você verá uma tela que é atualizada constantemente, mostrando os processos ativos. Veja a <b>Figura 6-3</b> para uma visualização da interface <code>top</code>.

<b>Figura 6-3</b>: Monitoramento de processos com <code>top</code>.

## Propriedades no Notion

- **Capítulo** — 6
- **Exercícios e respostas** — ["https://app.notion.com/p/1c3b843c69aa816dadb0ebbe76c133f4"]
- **Tags** — ["Gerenciamento de Processos"]

[Original no Notion](https://app.notion.com/p/1c3b843c69aa81d2a88efd4632657b18)
