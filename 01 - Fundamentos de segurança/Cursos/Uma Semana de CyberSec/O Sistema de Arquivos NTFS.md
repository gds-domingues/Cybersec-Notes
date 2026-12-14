---
tipo: curso
notion_id: 1c3b843c69aa819ea89ccad5e319c669
fonte_url: https://app.notion.com/p/1c3b843c69aa819ea89ccad5e319c669
titulo_original: O Sistema de Arquivos NTFS
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
- Uma Semana de CyberSec
- Dias
- Fundamentos de Windows
- Fundamentos
tags_originais: []
ultima_edicao_origem: '2025-03-27T17:42:53.903Z'
tags:
- area/fundamentos-de-seguranca
- tipo/curso
- origem/gds-defence
- tecnologia/windows
- tema/sistemas-de-arquivos
- tecnologia/ntfs
- estudo/aula
estado_importacao: parcial
cobertura_conteudo: a_revisar
responsavel: gds_area_01
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Confirmar a fonte e a integridade do material importado e revisar a atualidade das afirmações sobre NTFS.
areas_de_origem:
- 20 - Forense digital
papel_estudo: aula
curso: Uma Semana de CyberSec
modulo: Aulas e materiais
areas_relacionadas:
- area/forense-digital
---
# O Sistema de Arquivos NTFS

[[01 - Fundamentos de segurança/Cursos/Uma Semana de CyberSec/00 - Curso - Uma Semana de CyberSec#Aulas e materiais|Uma Semana de CyberSec]]  ·  [[20 - Forense digital/Mapa - Forense digital|Forense digital]]

O sistema de arquivos utilizado nas versões modernas do Windows é o <b>New Technology File System (NTFS)</b>. Ele substituiu sistemas mais antigos como o FAT16/FAT32 (File Allocation Table) e o HPFS (High Performance File System).

---

### <b>Comparação com FAT e HPFS</b>

Embora o NTFS seja o padrão em computadores e servidores Windows, ainda é comum encontrar partições FAT em dispositivos como pen drives e cartões MicroSD. No entanto, esses sistemas de arquivos não são usados em PCs ou servidores Windows modernos devido a suas limitações.


### <b>Benefícios do NTFS</b>

O NTFS é um <b>sistema de arquivos com journaling</b>, o que significa que ele pode reparar automaticamente pastas e arquivos após uma falha, utilizando informações armazenadas em um arquivo de log. Essa funcionalidade não está disponível em sistemas como FAT. Além disso, o NTFS resolve várias limitações dos sistemas anteriores ao oferecer:

1. <b>Suporte a arquivos maiores que 4GB</b>.
2. <b>Definição de permissões específicas para pastas e arquivos</b>.
3. <b>Compressão de arquivos e pastas</b>.
4. <b>Criptografia através do EFS (Encryption File System)</b>.

---

### <b>Verificando o Sistema de Arquivos</b>

Se você está usando Windows, é possível verificar o sistema de arquivos da unidade onde o sistema operacional está instalado (geralmente, a unidade C:). Basta clicar com o botão direito na unidade, selecionar <b>Propriedades</b> e conferir o sistema listado.

---

### <b>Permissões NTFS</b>

Uma das características mais importantes do NTFS é a capacidade de definir permissões detalhadas para arquivos e pastas. As permissões incluem:

- <b>Controle total</b>: Permite acesso total e alterações nas permissões.
- <b>Modificar</b>: Permite editar, excluir e criar conteúdo.
- <b>Ler e executar</b>: Permite abrir e executar arquivos.
- <b>Listar conteúdo da pasta</b>: Exibe os itens contidos em uma pasta.
- <b>Ler</b>: Permite apenas leitura.
- <b>Escrever</b>: Permite adicionar ou modificar arquivos.


### <b>Como visualizar permissões?</b>

1. Clique com o botão direito no arquivo ou pasta.
2. Selecione <b>Propriedades</b> no menu de contexto.
3. Na aba <b>Segurança</b>, selecione o usuário, computador ou grupo cujas permissões deseja verificar.
4. As permissões atribuídas serão exibidas.


---

### <b>Streams Alternativos de Dados (ADS)</b>

Os <b>Streams Alternativos de Dados (Alternate Data Streams - ADS)</b> são um atributo exclusivo do NTFS. Cada arquivo possui pelo menos um stream de dados (\$DATA), mas o ADS permite que um arquivo contenha múltiplos streams.

### <b>Características do ADS</b>:

- Não são exibidos nativamente no Windows Explorer.
- Podem ser visualizados com ferramentas de terceiros ou utilizando o PowerShell.
- São usados para fins legítimos e maliciosos:
  - <b>Uso legítimo</b>: Identificadores em arquivos baixados da Internet para marcar sua origem.
  - <b>Uso malicioso</b>: Hackers podem esconder dados em ADS para evitar detecção.

Para mais informações sobre ADS, é recomendável consultar recursos como os da <b>MalwareBytes</b>.

---

### <b>Conclusão</b>

O NTFS é um sistema robusto e amplamente utilizado no Windows por suas funcionalidades avançadas, como permissões granulares, journaling e suporte a streams alternativos. Essas características o tornam essencial para o ambiente Windows, oferecendo segurança e flexibilidade que seus predecessores não alcançaram.

<b>Perguntas</b>

1. O que diferencia o NTFS dos sistemas de arquivos FAT16/FAT32 e HPFS?
2. Quais são os benefícios do journaling no NTFS e como ele ajuda a proteger os dados?
3. Liste três permissões que podem ser configuradas no NTFS e explique suas funções.
4. O que são Streams Alternativos de Dados (ADS) e quais são seus usos legítimos e maliciosos?
5. Como verificar o sistema de arquivos de uma unidade no Windows?

[Original no Notion](https://app.notion.com/p/1c3b843c69aa819ea89ccad5e319c669)

## Anexos da exportação GDS Defense

![[ 99 - Anexos/GDS Defence/attachments/32ac2b47-9c85-4748-86bd-ac9c38812f82/image.png]]
![[ 99 - Anexos/GDS Defence/attachments/596965f8-b292-49b0-aa63-a5f63b8a293c/image.png]]
![[ 99 - Anexos/GDS Defence/attachments/c5314f63-f73b-4ff2-8bf0-81fad480e50b/image.png]]
