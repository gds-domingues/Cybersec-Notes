---
tipo: curso
notion_id: 1c3b843c69aa81a2a710d6f3c1fe722f
fonte_url: https://app.notion.com/p/1c3b843c69aa81a2a710d6f3c1fe722f
titulo_original: Manage directories and files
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
- estudo/aula
- tema/sistemas-operacionais
estado_importacao: integral
cobertura_conteudo: completa
responsavel: gds_area_16
estado_pendencia: sem_pendencias_identificadas
pendencias: []
areas_de_origem:
- 04 - Programação e automação
papel_estudo: aula
curso: Google Cybersecurity Certificate
modulo: 04 - Linux e SQL · Módulo III
areas_relacionadas:
- area/programacao-e-automacao
---
# Manage directories and files

[[16 - Engenharia de detecção e threat hunting/Cursos/Google Cybersecurity/00 - Curso - Google Cybersecurity Certificate#04 - Linux e SQL · Módulo III|Google Cybersecurity Certificate]]  ·  [[04 - Programação e automação/Mapa - Programação e automação|Programação e automação]]

<b>Criando e Modificando Diretórios</b>

---

<b><code>mkdir</code></b><b> - Criar Diretório</b>

- O comando <b><code>mkdir</code></b> cria um novo diretório.
- <b>Uso:</b>
  - Pode fornecer o caminho absoluto (a partir da raiz) ou relativo (a partir do diretório atual).
  - Exemplo: <b><code>mkdir /home/analyst/logs/network</code></b> ou <b><code>mkdir network</code></b> (se já estiver em <b><code>/home/analyst/logs</code></b>).

<b>Dica Profissional:</b> Use <b><code>ls</code></b> para confirmar a adição do novo diretório.

---

<b><code>rmdir</code></b><b> - Remover Diretório</b>

- O comando <b><code>rmdir</code></b> remove um diretório.
- <b>Exemplo:</b>
  - <b><code>rmdir /home/analyst/logs/network</code></b> remove esse diretório vazio.

<b>Nota:</b> O <b><code>rmdir</code></b> não pode excluir diretórios com arquivos ou subdiretórios dentro.

---

<b>Criando e Modificando Arquivos</b>

- <b><code>touch</code></b><b> e </b><b><code>rm</code></b><b>:</b>
  - <b><code>touch</code></b> cria um novo arquivo sem conteúdo.
  - <b><code>rm</code></b> remove um arquivo.
  - <b>Uso:</b>
    - Exemplo: <b><code>touch permissions.txt</code></b> cria um novo arquivo em <b><code>/home/analyst/reports</code></b>.
    - <b><code>rm permissions.txt</code></b> remove o arquivo criado.

  

  <b>Dica Profissional:</b> Verifique com <b><code>ls</code></b> se <b><code>permissions.txt</code></b> foi criado ou removido.
  

- <b><code>mv</code></b><b> e </b><b><code>cp</code></b><b>:</b>
  - <b><code>mv</code></b> move um arquivo ou diretório para uma nova localização.
  - <b><code>cp</code></b> copia um arquivo ou diretório para uma nova localização.
  - <b>Uso:</b>
    - Exemplo: <b><code>mv permissions.txt /home/analyst/logs</code></b> move o arquivo.
    - <b><code>cp permissions.txt /home/analyst/logs</code></b> copia o arquivo.

  

  <b>Nota:</b> <b><code>mv</code></b> também pode ser usado para renomear arquivos.
  

---

<b>Editor de Texto </b><b><code>nano</code></b>

- <b><code>nano</code></b> é um editor de texto de linha de comando disponível por padrão em muitas distribuições Linux.
- <b>Uso:</b>
  - Para abrir um arquivo existente: <b><code>nano nome_do_arquivo</code></b>.
  - Para criar um novo arquivo: <b><code>nano novo_arquivo.txt</code></b>.
- <b>Salvar e Sair do </b><b><code>nano</code></b><b>:</b>
  - Use Ctrl + O para salvar e Ctrl + X para sair.

<b>Nota:</b> Vim e Emacs são outros editores de texto de linha de comando populares.

---

<b>Redirecionamento de Saída Padrão</b>

- Além do redirecionamento usando o caractere de pipe (<b><code>|</code></b>), você pode usar os operadores de maior (<b><code>></code></b>) e dois maiores (<b><code>>></code></b>) para redirecionar a saída padrão.
- <b>Com </b><b><code>echo</code></b><b>:</b>
  - <b><code>></code></b> sobrescreve um arquivo existente.
  - <b><code>>></code></b> adiciona conteúdo ao final do arquivo.
  - Exemplo: <b><code>echo "última data de atualização" >> permissions.txt</code></b> adiciona a string ao conteúdo do arquivo.

<b>Nota:</b> Ambos os operadores criarão um novo arquivo se não existir com o nome especificado.

---

<b>Principais Conclusões</b>

- Saber gerenciar o sistema de arquivos no Linux é uma habilidade importante para analistas de segurança.
- Comandos úteis incluem: <b><code>mkdir</code></b>, <b><code>rmdir</code></b>, <b><code>touch</code></b>, <b><code>rm</code></b>, <b><code>mv</code></b>, e <b><code>cp</code></b>.
- Para escrever em arquivos, analistas de segurança podem usar o editor de texto <b><code>nano</code></b> ou os operadores <b><code>></code></b> e <b><code>>></code></b>.

[Original no Notion](https://app.notion.com/p/1c3b843c69aa81a2a710d6f3c1fe722f)
