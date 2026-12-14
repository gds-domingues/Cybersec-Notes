# Controle de Conta de Usuário

A grande maioria dos usuários domésticos acessa seus sistemas Windows como **administradores locais**. Como visto anteriormente, qualquer usuário com esse tipo de conta pode realizar alterações no sistema.

No entanto, para tarefas como navegar na Internet ou editar documentos no Word, não é necessário utilizar privilégios elevados. Executar o sistema com esses privilégios aumenta o risco de comprometimento, pois facilita a infecção por malware. Como a conta do usuário pode modificar o sistema, o malware também herda essas permissões, permitindo alterações prejudiciais.

---

### **Introdução ao UAC**

Para proteger usuários locais com privilégios administrativos, a Microsoft introduziu o **Controle de Conta de Usuário (User Account Control - UAC)** no Windows Vista. Apesar da curta vida útil do Vista, o UAC continuou a ser implementado nas versões subsequentes do Windows.

> Observação: O UAC, por padrão, não se aplica à conta de administrador local integrada.
> 

---

### **Como o UAC Funciona?**

- Quando um usuário administrador faz login no sistema, a sessão não é iniciada com permissões elevadas.
- Sempre que uma operação exige privilégios mais altos, o UAC solicita a confirmação do usuário antes de executá-la.

---

### **Exemplo Prático**

1. Faça login em uma conta de administrador integrada.
2. Clique com o botão direito em um programa e selecione **Propriedades**.
3. Na aba **Segurança**, observe os usuários/grupos e suas permissões para o arquivo. Note que o usuário padrão não está listado.

### **Testando com um Usuário Padrão**

1. Faça login como usuário padrão (utilizando o **lusrmgr.msc** para encontrar as credenciais).
2. Antes de instalar o programa, observe o ícone:
    - O **ícone com o escudo** indica que o UAC será acionado para solicitar privilégios elevados.
3. Dê um duplo clique no programa. O UAC aparecerá solicitando a senha da conta de administrador.

---

### **Comportamento do UAC**

- Se a senha não for inserida após algum tempo, o UAC fecha automaticamente e o programa não é instalado.

---

### **Conclusão**

O **UAC** é uma ferramenta essencial para proteger sistemas Windows contra alterações não autorizadas, reduzindo os riscos de infecção por malware, especialmente quando contas administrativas são utilizadas. Ele oferece uma camada adicional de segurança, garantindo que operações críticas só sejam executadas com a permissão explícita do usuário.