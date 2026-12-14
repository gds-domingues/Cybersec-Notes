---
tipo: curso
notion_id: 1c3b843c69aa813aadfeeb1f970fcc8b
fonte_url: https://app.notion.com/p/1c3b843c69aa813aadfeeb1f970fcc8b
titulo_original: Filter content in Linux
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
- Google Cybersecurity Certificate
- 'Tools of the Trade: Linux and SQL IV'
- Module III
tags_originais: []
ultima_edicao_origem: '2025-03-27T17:39:00.847Z'
tags:
- area/engenharia-de-deteccao-e-threat-hunting
- tipo/curso
- origem/gds-defence
- tecnologia/linux
- estudo/aula
- tema/sistemas-operacionais
estado_importacao: integral
cobertura_conteudo: completa
responsavel: gds_area_16
estado_pendencia: sem_pendencias_identificadas
pendencias: []
areas_de_origem:
- 03 - Sistemas e endpoints
papel_estudo: aula
curso: Google Cybersecurity Certificate
modulo: 04 - Linux e SQL · Módulo III
areas_relacionadas:
- area/sistemas-e-endpoints
---
# Filter content in Linux

[[16 - Engenharia de detecção e threat hunting/Cursos/Google Cybersecurity/00 - Curso - Google Cybersecurity Certificate#04 - Linux e SQL · Módulo III|Google Cybersecurity Certificate]]  ·  [[03 - Sistemas e endpoints/Mapa - Sistemas e endpoints|Sistemas e endpoints]]

<b>Filtrando por Informações</b>

---

<b>Introdução</b>

- Filtrar informações é uma habilidade crucial para analistas de segurança, permitindo a seleção de dados que atendam a condições específicas. Isso é particularmente valioso para identificar arquivos afetados por um vírus com base em extensões de arquivo, por exemplo.

---

<b>Comando </b><b><code>grep</code></b>

- O comando <b><code>grep</code></b> busca em um arquivo especificado por linhas que contenham uma determinada string.
- <b>Uso:</b>
  - Exemplo: <b><code>grep OS updates.txt</code></b>
    - Retorna as linhas em <b><code>updates.txt</code></b> que contêm a string "OS."

---

<b>Redirecionamento (</b><b><code>Piping</code></b><b>):</b>

- O comando de pipe (<b><code>|</code></b>) envia a saída de um comando como entrada para outro.
- <b>Localização do Caractere:</b>
  - Localizado na mesma tecla que a barra invertida () em muitos teclados.
  - Se não encontrado, pesquise online a localização no seu teclado.
- <b>Uso com </b><b><code>grep</code></b><b>:</b>
  - Exemplo: <b><code>ls /home/analyst/reports | grep users</code></b>
    - Lista os nomes de arquivos e diretórios no diretório <b><code>reports</code></b> que contêm "users."

<b>Observação:</b> O redirecionamento é uma ferramenta versátil, indo além da filtragem, servindo para várias tarefas de redirecionamento no Linux.

---

<b>Comando </b><b><code>find</code></b>

- O comando <b><code>find</code></b> busca diretórios e arquivos com base em critérios especificados.
- <b>Exemplos de Critérios:</b>
  - Contêm uma string específica no nome.
  - Têm um determinado tamanho de arquivo.
  - Foram modificados pela última vez dentro de um determinado período.
- <b>Uso do </b><b><code>find</code></b><b>:</b>
  - Exemplo: <b><code>find /home/analyst/projects</code></b>
    - Pesquisa tudo a partir do diretório <b><code>projects</code></b>.
- <b>Critérios Específicos:</b>
  - Se não incluir critérios específicos na pesquisa, ela retornará muitos diretórios e arquivos.
- <b>Opções:</b>
  - As opções modificam o comportamento do comando e geralmente começam com um hífen (-).
- <b><code>name</code></b><b> e </b><b><code>iname</code></b><b>:</b>
  - Encontrar nomes de arquivos ou diretórios que contenham uma determinada string.
  - <b><code>name</code></b> é sensível a maiúsculas e minúsculas, enquanto <b><code>iname</code></b> não é.
  - Exemplo: <b><code>find /home/analyst/projects -name "*log*"</code></b> ou <b><code>find /home/analyst/projects -iname "*log*"</code></b>.
- <b><code>mtime</code></b><b>:</b>
  - Encontrar arquivos ou diretórios modificados dentro de um certo período.
  - Exemplo: <b><code>find /home/analyst/projects -mtime -3</code></b> para itens modificados nos últimos três dias.
  - <b><code>+1</code></b> indica itens modificados há mais de um dia, e <b><code>1</code></b> indica itens modificados há menos de um dia.

<b>Observação:</b> A opção <b><code>-mmin</code></b> pode ser usada em vez de <b><code>-mtime</code></b> se a pesquisa for baseada em minutos, não em dias.

---

<b>Principais Conclusões</b>

- Filtrar informações usando comandos do Linux é uma habilidade importante para analistas de segurança, permitindo a personalização de dados de acordo com suas necessidades.
- Três comandos-chave do Linux para isso são <b><code>grep</code></b>, redirecionamento (<b><code>piping</code></b>), e <b><code>find</code></b>.
- Esses comandos podem ser usados para navegar e filtrar informações no sistema de arquivos.

[Original no Notion](https://app.notion.com/p/1c3b843c69aa813aadfeeb1f970fcc8b)
