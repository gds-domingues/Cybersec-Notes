# Tipos de Contas de Usuário no Windows

No Windows, as contas de usuário podem ser de dois tipos principais: **Administrador** e **Usuário Padrão**. O tipo de conta define as permissões e ações que o usuário pode realizar no sistema.

---

### **Diferenças entre Administrador e Usuário Padrão**

1. **Administrador**:
    - Pode realizar mudanças no sistema, como:
        - Adicionar e excluir usuários.
        - Modificar grupos e configurações do sistema.
        - Realizar instalações e ajustes de software e hardware.
2. **Usuário Padrão**:
    - Limitado a alterações em pastas e arquivos atribuídos ao próprio usuário.
    - Não pode realizar alterações em nível de sistema, como instalar programas.

### **Verificação do Tipo de Conta**

Como Administrador, você pode verificar e modificar tipos de contas pelo **Menu Iniciar**:

1. Digite **Other User** e clique no atalho para **Configurações do Sistema > Outros Usuários**.
2. Na janela de configurações, será exibida a opção de **Adicionar outra pessoa a este PC** (opção não disponível para Usuários Padrão).
3. Clique na conta local para ver opções como **Alterar tipo de conta** ou **Remover**.

---

### **Perfis de Usuário**

Quando uma conta de usuário é criada, um perfil correspondente também é gerado na pasta `C:\Users`. Por exemplo:

- Para a conta "Max", o perfil será criado em `C:\Users\Max`.

O perfil é configurado no primeiro login da conta no sistema. Durante esse processo, o **User Profile Service** cria as pastas padrão, como:

- Desktop
- Documents
- Downloads
- Music
- Pictures

---

### **Gerenciamento de Usuários e Grupos Locais**

Outra maneira de acessar informações detalhadas sobre contas é por meio do **Gerenciamento de Usuários e Grupos Locais**:

1. Clique com o botão direito no **Menu Iniciar** e selecione **Executar**.
2. Digite `lusrmgr.msc` e pressione Enter.

No Gerenciador de Usuários e Grupos, há duas pastas principais:

1. **Usuários**:
    - Lista todas as contas de usuário locais.
2. **Grupos**:
    - Exibe os grupos locais e uma breve descrição de cada um.
    - As permissões são definidas para cada grupo, e usuários adicionados a grupos herdam suas permissões.
    - Um usuário pode pertencer a vários grupos simultaneamente.

---

### **Resumo**

Administradores têm controle total sobre o sistema e podem gerenciar contas e grupos de usuários. Já os Usuários Padrão têm permissões limitadas para garantir maior segurança. O Gerenciador de Usuários e Grupos Locais é uma ferramenta fundamental para administrar permissões e configurações no Windows.

## **Perguntas**

1. Quais são as principais diferenças entre as permissões de um Administrador e um Usuário Padrão no Windows?
2. Onde os perfis de usuários são armazenados no sistema, e como o Windows cria esses perfis no primeiro login?
3. Qual é a função do comando `lusrmgr.msc`, e como ele ajuda na gestão de usuários e grupos locais?
4. O que acontece quando um usuário é adicionado a um grupo no Gerenciador de Usuários e Grupos?
5. Como verificar ou alterar o tipo de uma conta de usuário utilizando as Configurações do Sistema?