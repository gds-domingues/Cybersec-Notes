# What is Authentication

Tags: Introduction
Página: 1

### Autenticação e Autorização em Segurança da Informação

### Definição de Autenticação

**Autenticação** é definida como "O processo de verificar uma alegação de que uma entidade do sistema ou recurso do sistema possui um determinado valor de atributo" conforme o RFC 4949. Em segurança da informação, autenticação é o processo de confirmar a identidade de uma entidade, garantindo que ela é quem afirma ser.

![Untitled](../../../../../../../../attachments/03ed2d0c-9066-4e55-aa79-e2742c03c697/Untitled.png)

Por outro lado, **autorização** é uma "aprovação concedida a uma entidade do sistema para acessar um recurso do sistema". Embora este módulo não cubra profundamente a autorização, compreender a diferença entre autenticação e autorização é essencial para abordar este módulo com a mentalidade adequada.

![Untitled](../../../../../../../../attachments/0d7ba839-5be5-4e06-ac55-1be08c925de9/Untitled.png)

### Métodos de Autenticação Comuns

A autenticação pode ser realizada de várias maneiras, sendo dividida em três categorias principais:

1. **Autenticação Baseada em Conhecimento**
    - **Senhas**: Informações que o usuário conhece e deve fornecer para provar sua identidade.
    - **PINs**: Números pessoais usados para autenticação.
    - **Respostas a Perguntas de Segurança**: Informações que o usuário conhece, muitas vezes usadas como uma camada adicional de segurança.
2. **Autenticação Baseada em Propriedade**
    - **Cartão de Identidade**: Documento físico usado para autenticar a identidade do usuário.
    - **Token de Segurança**: Dispositivo físico gerador de códigos de autenticação.
    - **Aplicativos de Autenticação**: Aplicativos no smartphone que geram códigos temporários de autenticação.
3. **Autenticação Baseada em Inerência**
    - **Impressão Digital**: Dados biométricos únicos do usuário.
    - **Padrão Facial**: Reconhecimento baseado em características faciais.
    - **Reconhecimento de Voz**: Análise da voz para autenticação.

**Tabela de Métodos de Autenticação:**

| **Conhecimento** | **Propriedade** | **Inerência** |
| --- | --- | --- |
| Senha | Cartão de Identidade | Impressão Digital |
| PIN | Token de Segurança | Padrão Facial |
| Resposta a Pergunta de Segurança | Aplicativo de Autenticação | Reconhecimento de Voz |

### Autenticação de Um Fator vs. Autenticação de Múltiplos Fatores

- **Autenticação de Um Fator**
    - Baseia-se em um único método. Por exemplo, a autenticação por senha depende exclusivamente do conhecimento da senha.
- **Autenticação de Múltiplos Fatores (MFA)**
    - Envolve múltiplos métodos de autenticação. Por exemplo, se uma aplicação web requer uma senha e um código de uso único baseado no tempo (TOTP), está usando tanto o conhecimento da senha quanto a posse do dispositivo TOTP para autenticação. Quando exatamente dois fatores são requeridos, MFA é comumente referido como **Autenticação de Dois Fatores (2FA)**.

### Aplicações Práticas

Em testes de penetração de aplicações web, como o Hack The Box Academy:

- **Formulários de Login**: São comuns em muitos sites, incluindo provedores de email e bancos online. O objetivo dos testes de penetração é verificar se a autenticação está implementada de maneira segura.

### Conclusão

Entender os diferentes métodos de autenticação e suas categorias ajuda a avaliar e testar a segurança de sistemas de forma mais eficaz. A diferenciação entre autenticação e autorização é crucial para uma abordagem correta em testes de segurança e análise de vulnerabilidades.