---
tipo: curso
notion_id: 1c3b843c69aa81578866c34479988ed6
fonte_url: https://app.notion.com/p/1c3b843c69aa81578866c34479988ed6
titulo_original: Tipos de Contas de Usuário no Windows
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
ultima_edicao_origem: '2025-03-27T17:42:53.904Z'
tags:
- area/fundamentos-de-seguranca
- tipo/curso
- origem/gds-defence
- tecnologia/windows
- estudo/aula
- tema/sistemas-operacionais
estado_importacao: integral
cobertura_conteudo: completa
responsavel: gds_area_01
estado_pendencia: sem_pendencias_identificadas
pendencias: []
areas_de_origem:
- 03 - Sistemas e endpoints
papel_estudo: aula
curso: Uma Semana de CyberSec
modulo: Aulas e materiais
areas_relacionadas:
- area/sistemas-e-endpoints
---
# Tipos de Contas de Usuário no Windows

[[01 - Fundamentos de segurança/Cursos/Uma Semana de CyberSec/00 - Curso - Uma Semana de CyberSec#Aulas e materiais|Uma Semana de CyberSec]]  ·  [[03 - Sistemas e endpoints/Mapa - Sistemas e endpoints|Sistemas e endpoints]]

No Windows, as contas de usuário podem ser de dois tipos principais: <b>Administrador</b> e <b>Usuário Padrão</b>. O tipo de conta define as permissões e ações que o usuário pode realizar no sistema.

---

### <b>Diferenças entre Administrador e Usuário Padrão</b>

1. <b>Administrador</b>:
   - Pode realizar mudanças no sistema, como:
     - Adicionar e excluir usuários.
     - Modificar grupos e configurações do sistema.
     - Realizar instalações e ajustes de software e hardware.
2. <b>Usuário Padrão</b>:
   - Limitado a alterações em pastas e arquivos atribuídos ao próprio usuário.
   - Não pode realizar alterações em nível de sistema, como instalar programas.

### <b>Verificação do Tipo de Conta</b>

Como Administrador, você pode verificar e modificar tipos de contas pelo <b>Menu Iniciar</b>:

1. Digite <b>Other User</b> e clique no atalho para <b>Configurações do Sistema > Outros Usuários</b>.
2. Na janela de configurações, será exibida a opção de <b>Adicionar outra pessoa a este PC</b> (opção não disponível para Usuários Padrão).
3. Clique na conta local para ver opções como <b>Alterar tipo de conta</b> ou <b>Remover</b>.

---

### <b>Perfis de Usuário</b>

Quando uma conta de usuário é criada, um perfil correspondente também é gerado na pasta <code>C:\Users</code>. Por exemplo:

- Para a conta "Max", o perfil será criado em <code>C:\Users\Max</code>.

O perfil é configurado no primeiro login da conta no sistema. Durante esse processo, o <b>User Profile Service</b> cria as pastas padrão, como:

- Desktop
- Documents
- Downloads
- Music
- Pictures

---

### <b>Gerenciamento de Usuários e Grupos Locais</b>

Outra maneira de acessar informações detalhadas sobre contas é por meio do <b>Gerenciamento de Usuários e Grupos Locais</b>:

1. Clique com o botão direito no <b>Menu Iniciar</b> e selecione <b>Executar</b>.
2. Digite <code>lusrmgr.msc</code> e pressione Enter.

No Gerenciador de Usuários e Grupos, há duas pastas principais:

1. <b>Usuários</b>:
   - Lista todas as contas de usuário locais.
2. <b>Grupos</b>:
   - Exibe os grupos locais e uma breve descrição de cada um.
   - As permissões são definidas para cada grupo, e usuários adicionados a grupos herdam suas permissões.
   - Um usuário pode pertencer a vários grupos simultaneamente.

---

### <b>Resumo</b>

Administradores têm controle total sobre o sistema e podem gerenciar contas e grupos de usuários. Já os Usuários Padrão têm permissões limitadas para garantir maior segurança. O Gerenciador de Usuários e Grupos Locais é uma ferramenta fundamental para administrar permissões e configurações no Windows.

<b>Perguntas</b>

1. Quais são as principais diferenças entre as permissões de um Administrador e um Usuário Padrão no Windows?
2. Onde os perfis de usuários são armazenados no sistema, e como o Windows cria esses perfis no primeiro login?
3. Qual é a função do comando <code>lusrmgr.msc</code>, e como ele ajuda na gestão de usuários e grupos locais?
4. O que acontece quando um usuário é adicionado a um grupo no Gerenciador de Usuários e Grupos?
5. Como verificar ou alterar o tipo de uma conta de usuário utilizando as Configurações do Sistema?

[Original no Notion](https://app.notion.com/p/1c3b843c69aa81578866c34479988ed6)
