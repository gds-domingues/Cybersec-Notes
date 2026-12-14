---
tipo: curso
notion_id: 1c3b843c69aa8133a361f44b53ea471c
fonte_url: https://app.notion.com/p/1c3b843c69aa8133a361f44b53ea471c
titulo_original: Responsible use of sudo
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
# Responsible use of sudo

[[16 - Engenharia de detecção e threat hunting/Cursos/Google Cybersecurity/00 - Curso - Google Cybersecurity Certificate#04 - Linux e SQL · Módulo III|Google Cybersecurity Certificate]]  ·  [[04 - Programação e automação/Mapa - Programação e automação|Programação e automação]]

1. <b>Introdução:</b>
   - Para gerenciar autorização e autenticação, é necessário ser um usuário root, ou seja, um usuário com privilégios elevados para modificar o sistema. O root também pode ser chamado de "super usuário". No entanto, executar comandos como root não é recomendado no Linux devido aos riscos de segurança e à possibilidade de cometer erros irreversíveis. Em vez de fazer login como root, é recomendável usar o sudo no Linux quando são necessários privilégios elevados.
2. <b>Comando Sudo:</b>
   - O comando sudo concede temporariamente permissões elevadas a usuários específicos. O nome desse comando vem de "super user do". Os usuários devem ter acesso a um arquivo de configuração para usar o sudo, chamado "sudoers file". Embora usar o sudo seja preferível a fazer login como root, é importante estar ciente de que usuários com permissões elevadas para usar o sudo podem estar mais em risco em caso de ataque.
3. <b>Analogia do Hotel:</b>
   - Pode-se comparar isso a um hotel com uma chave mestra. A chave mestra pode ser usada para acessar qualquer quarto no hotel. Alguns funcionários do hotel precisam dessa chave para realizar seu trabalho. No entanto, se alguém fora da rede do hotel obtiver acesso ao crachá de identificação e à chave mestra do zelador, poderá acessar qualquer quarto no hotel. Nesse exemplo, o zelador com a chave mestra representa um usuário usando sudo para privilégios elevados. Devido aos perigos do sudo, apenas usuários que realmente precisam usá-lo devem ter essas permissões.
4. <b>Autenticação e Autorização com Sudo:</b>
   - O sudo pode ser usado em várias tarefas de gerenciamento de autenticação e autorização. Algundos comandos-chave incluem:
     - <b><code>useradd</code></b>: Adiciona um usuário ao sistema.
     - <b><code>usermod</code></b>: Modifica contas de usuário existentes.
     - <b><code>userdel</code></b>: Exclui um usuário do sistema.
     - <b><code>chown</code></b>: Altera a propriedade de um arquivo ou diretório.
5. <b>Useradd:</b>
   - O comando <b><code>useradd</code></b> adiciona um usuário ao sistema. Opções adicionais incluem:
     - <b><code>g</code></b>: Define o grupo padrão do usuário.
     - <b><code>G</code></b>: Adiciona o usuário a grupos adicionais.
6. <b>Usermod:</b>
   - O comando <b><code>usermod</code></b> modifica contas de usuário existentes, usando as mesmas opções do <b><code>useradd</code></b>.
7. <b>Userdel:</b>
   - O comando <b><code>userdel</code></b> exclui um usuário do sistema. Use a opção <b><code>r</code></b> para excluir também os arquivos do diretório do usuário.
8. <b>Chown:</b>
   - O comando <b><code>chown</code></b> altera a propriedade de um arquivo ou diretório, permitindo alterar o proprietário ou grupo.

<b>Conclusões Principais:</b>

- A autenticação verifica a identidade do usuário, e a autorização determina o acesso a recursos específicos em um sistema.
- O comando <b><code>sudo</code></b> permite temporariamente executar comandos com privilégios elevados para concluir tarefas de autenticação e autorização.
- Comandos como <b><code>useradd</code></b>, <b><code>usermod</code></b>, <b><code>userdel</code></b>, e <b><code>chown</code></b> são úteis para gerenciar usuários e a propriedade de arquivos.

[Original no Notion](https://app.notion.com/p/1c3b843c69aa8133a361f44b53ea471c)
