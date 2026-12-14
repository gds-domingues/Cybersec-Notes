# Aplicações Web

Capítulo: 15
Parte: 5
Tópico: Hackeando Aplicações

### **Vulnerabilidades de Aplicações Web**

Aplicações Web são vulneráveis a uma variedade de ataques, especialmente SQL injection, XSS (cross-site scripting) e travessia de diretórios, que podem comprometer dados confidenciais e a integridade do sistema. As principais vulnerabilidades incluem:

- **Login inseguro**: Mensagens de erro detalhadas que revelam informações sobre usuários e senhas válidas.
- **SQL Injection**: Permite que invasores insiram comandos SQL maliciosos através de entradas não validadas.
- **Campos ocultos e manipulação de URL**: Dados críticos são frequentemente armazenados em campos de formulário ocultos ou na URL, sendo facilmente exploráveis.

### **Ferramentas para Auditoria de Aplicações Web**

1. **Acunetix Web Vulnerability Scanner** e **WebInspect**: Ferramentas abrangentes para escanear vulnerabilidades, incluindo SQL injection e XSS.
2. **Paros Proxy**: Proxies HTTP que ajudam a manipular informações enviadas a servidores e a realizar varreduras básicas.
3. **HTTrack Website Copier**: Ferramenta de espelhamento de sites para análise offline.

---

### **Contramedidas Contra Ataques Comuns**

Para reduzir os riscos, recomenda-se:

- **Uso de autenticação e mensagens de erro genéricas**: Evitar erros que revelam quais parâmetros de login estão incorretos.
- **Validação de entrada e filtragem de caracteres**: Minimiza a possibilidade de SQL injection e XSS.
- **Remoção de scripts padrão e teste de segurança**: Scripts padrão podem expor o servidor a ataques. Testar scripts antes de usá-los é fundamental.

---

### **Vulnerabilidades de Banco de Dados**

Os bancos de dados, que armazenam informações valiosas, são especialmente atraentes para invasores:

- **Configurações padrão fracas**: Permissões padrão e procedimentos armazenados podem permitir acesso indesejado.
- **Autenticação inadequada**: Acesso fácil para usuários internos sem autenticação robusta.

Ferramentas como **SQLPing2** e **AppDetective** ajudam a encontrar e testar vulnerabilidades em servidores de banco de dados, e ferramentas de firewall específicas para bancos de dados também são recomendadas.

## Peguntas

- **Quais são os ataques mais comuns em aplicações web?**
    
    SQL injection, XSS e travessia de diretórios.
    
- **Como o SQL injection funciona?**
    
    Explorando entradas não validadas para injetar comandos SQL e manipular o banco de dados.
    
- **Por que a validação de entrada é importante?**
    
    Impede que dados maliciosos sejam enviados ao servidor, reduzindo o risco de exploração.
    
- **Quais ferramentas ajudam a auditar aplicações web?**
    
    Acunetix, WebInspect e Paros Proxy.
    
- **Como proteger campos de formulário em aplicações web?**
    
    Usar criptografia, validação de entrada e evitar armazenamento de dados críticos em campos ocultos.