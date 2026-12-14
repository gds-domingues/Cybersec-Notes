---
tipo: curso
notion_id: 1c3b843c69aa81febf08f450a9eda25b
fonte_url: https://app.notion.com/p/1c3b843c69aa81febf08f450a9eda25b
titulo_original: Intro to File Upload Attacks
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
- Bug Bounty Course
- Bug Bounty Hunter Courses Notes
- File Upload Attacks
- File Uploads Notes
tags_originais:
- Introduction
ultima_edicao_origem: '2025-03-27T17:41:51.997Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/seguranca-web
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/File Upload Attacks/File Uploads Notes/Intro to File Upload Attacks 1c3b843c69aa81febf08f450a9eda25b.md
cobertura_conteudo: completa
responsavel: gds_area_14
estado_pendencia: sem_pendencias_identificadas
pendencias: []
areas_de_origem:
- 08 - Segurança de aplicações e produtos
papel_estudo: aula
curso: Bug Bounty Course
modulo: File Upload Attacks
areas_relacionadas:
- area/seguranca-de-aplicacoes-e-produtos
---
# Intro to File Upload Attacks

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#File Upload Attacks|Bug Bounty Course]]  ·  [[08 - Segurança de aplicações e produtos/Mapa - Segurança de aplicações e produtos|Segurança de aplicações e produtos]]

Tags: Introduction
Página: 1

Fazer upload de arquivos se tornou uma funcionalidade chave para a maioria das aplicações web modernas, permitindo a extensibilidade das aplicações com informações dos usuários. Um site de mídia social permite o upload de imagens de perfil e outras mídias, enquanto um site corporativo pode permitir que os usuários façam upload de PDFs e outros documentos para uso corporativo.

No entanto, ao habilitar essa funcionalidade, os desenvolvedores de aplicações web também correm o risco de permitir que os usuários armazenem dados potencialmente maliciosos no servidor de back-end da aplicação web. Se os arquivos enviados e os dados do usuário não forem corretamente filtrados e validados, atacantes podem explorar a funcionalidade de upload de arquivos para realizar atividades maliciosas, como executar comandos arbitrários no servidor de back-end para tomar o controle dele.

As vulnerabilidades de upload de arquivos estão entre as vulnerabilidades mais comuns encontradas em aplicações web e móveis, como podemos ver nos últimos relatórios CVE. Também notamos que a maioria dessas vulnerabilidades são classificadas como vulnerabilidades de Alto ou Crítico risco, mostrando o nível de risco causado por uploads de arquivos inseguros.

## Tipos de Ataques de Upload de Arquivos

O motivo mais comum por trás das vulnerabilidades de upload de arquivos é a validação e verificação fracas dos arquivos, que podem não ser suficientemente seguras para prevenir tipos de arquivos indesejados ou podem estar ausentes. O pior tipo de vulnerabilidade de upload de arquivos é a vulnerabilidade de upload arbitrário de arquivos não autenticados. Com esse tipo de vulnerabilidade, uma aplicação web permite que qualquer usuário não autenticado faça o upload de qualquer tipo de arquivo, tornando-o um passo para permitir que qualquer usuário execute código no servidor de back-end.

Muitos desenvolvedores web empregam vários tipos de testes para validar a extensão ou o conteúdo do arquivo enviado. No entanto, como veremos neste módulo, se esses filtros não forem seguros, podemos ser capazes de contorná-los e ainda alcançar uploads arbitrários de arquivos para realizar nossos ataques.

O ataque mais comum e crítico causado por uploads arbitrários de arquivos é obter a execução remota de comandos no servidor de back-end, enviando uma web shell ou um script que envia uma reverse shell. Uma web shell, como discutiremos na próxima seção, nos permite executar qualquer comando que especificarmos e pode ser transformada em um shell interativo para enumerar o sistema facilmente e explorar a rede ainda mais. Também pode ser possível enviar um script que envia uma reverse shell para um ouvinte em nossa máquina e, em seguida, interagir com o servidor remoto dessa maneira.

Em alguns casos, pode não haver uploads arbitrários de arquivos e podemos ser capazes de enviar apenas um tipo específico de arquivo. Mesmo nesses casos, existem vários ataques que podemos realizar para explorar a funcionalidade de upload de arquivos se certas proteções de segurança estiverem ausentes da aplicação web.

Exemplos desses ataques incluem:

- **Introdução de outras vulnerabilidades**, como XSS ou XXE.
- **Causar uma Negação de Serviço (DoS)** no servidor de back-end.
- **Sobrescrever arquivos e configurações do sistema críticos**.
- E muitos outros.

Finalmente, uma vulnerabilidade de upload de arquivos não é causada apenas pela escrita de funções inseguras, mas também frequentemente pelo uso de bibliotecas desatualizadas que podem ser vulneráveis a esses ataques. No final do módulo, passaremos por várias dicas e práticas para proteger nossas aplicações web contra os tipos mais comuns de ataques de upload de arquivos, além de outras recomendações para prevenir vulnerabilidades de upload de arquivos que possamos ter deixado passar.
