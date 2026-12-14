# Novell NetWare

Capítulo: 13
Parte: 4
Tópico: Hackeando Sistemas Operacionais

### **Vulnerabilidades do Novell NetWare**

Embora menos comum nos dias de hoje, o NetWare ainda é usado em algumas empresas e possui vulnerabilidades específicas que precisam ser geridas com cuidado. As principais vulnerabilidades incluem:

- **Configuração padrão fraca**: Senhas fracas e permissões padrão em serviços como o `rconsole` podem permitir que invasores acessem remotamente o console.
- **Armazenamento de senhas em texto claro**: Ferramentas administrativas do NetWare, como o rconsole, armazenam senhas em um formato que pode ser facilmente capturado e descriptografado.
- **Pacotes em texto claro**: A falta de criptografia nas comunicações de rede torna o NetWare vulnerável a interceptações de pacotes, expondo dados sensíveis como credenciais e informações corporativas.

### **Ferramentas para Auditoria de Segurança no NetWare**

Existem várias ferramentas e métodos que ajudam a auditar e reforçar a segurança do NetWare:

1. **SuperScan**: Ferramenta utilizada para escanear portas abertas e identificar serviços vulneráveis.
2. **NCPQuery**: Permite a enumeração de diretórios e servidores, ajudando a identificar potenciais falhas de configuração.
3. **Ferramentas de Controle de Intrusos**: Utilizadas para monitorar e bloquear acessos não autorizados.

---

### **Contramedidas Contra Acessos Não Autorizados**

Para mitigar riscos de acesso não autorizado, recomenda-se:

- **Renomear a conta de administrador padrão**: Reduz a probabilidade de ataques de força bruta bem-sucedidos na conta mais privilegiada.
- **Desativar navegação pública no eDirectory**: Restringe o acesso a informações sensíveis apenas a usuários autorizados.
- **Restringir serviços e portas desnecessários**: Como o NetWare é vulnerável em portas específicas, bloquear o que não é essencial aumenta a segurança.

---

### **Gerenciamento de Patches e Atualizações**

Manter o NetWare atualizado com patches é crucial para reduzir vulnerabilidades conhecidas. As melhores práticas incluem:

- **Aplicar atualizações regulares de segurança**: Utilizar os patches fornecidos pela Novell para corrigir vulnerabilidades.
- **Configurar alertas para novas vulnerabilidades**: Ferramentas de monitoramento podem ajudar a identificar novos riscos e garantir que o sistema esteja protegido contra as ameaças emergentes.

## Perguntas

- **Quais são as principais vulnerabilidades do NetWare?**
    
    Configurações fracas, armazenamento de senhas em texto claro e falta de criptografia em pacotes.
    
- **Como proteger o NetWare contra acessos não autorizados?**
    
    Renomear contas padrão, restringir serviços desnecessários e desativar a navegação pública.
    
- **O que é NCPQuery?**
    
    Uma ferramenta usada para listar diretórios e servidores, útil para identificar falhas de configuração.
    
- **Qual é a função do rconsole no NetWare?**
    
    Permite acesso remoto ao console do servidor, mas é vulnerável a captura de senhas.
    
- **Como o NetWare pode detectar intrusos?**
    
    O sistema possui detecção de intrusos que bloqueia contas após várias tentativas de login falhas.