# Proof-of-Concept

Categoria: Project Closeout
Perguntas: Não

**Proof of Concept (PoC)** ou **Proof of Principle** é um termo usado em gerenciamento de projetos. Serve como evidência de que um projeto é viável em princípio, com critérios baseados em fatores técnicos ou comerciais. No contexto de segurança da informação, um PoC prova que uma vulnerabilidade de segurança realmente existe, facilitando a validação, reprodução e avaliação do impacto por parte dos desenvolvedores ou administradores, além de servir como base para decisões sobre as próximas etapas para garantir a segurança da rede.

![image.png](../../../../../../../../attachments/b6c98173-7c57-4bfa-9b45-9927a5c6be01/image.png)

Esse processo geralmente é incorporado no desenvolvimento de novas soluções de software (como protótipos) ou soluções de segurança de TI. Para nós, em segurança da informação, isso significa demonstrar vulnerabilidades em sistemas operacionais ou aplicativos. Um exemplo clássico é executar o aplicativo da calculadora (calc.exe) em um sistema Windows comprometido, comprovando a possibilidade de exploração sem causar danos.

### Formatos de PoC

O PoC pode assumir várias formas, desde documentação detalhada das vulnerabilidades encontradas até scripts automatizados que exploram essas vulnerabilidades. Scripts ou códigos PoC são uma maneira prática de demonstrar a exploração e os passos envolvidos, permitindo que administradores e desenvolvedores vejam o processo completo e os impactos da vulnerabilidade, além de facilitar a verificação da correção.

### Importante: Não se Focar Apenas no Script

Uma desvantagem comum ocorre quando administradores e desenvolvedores focam em neutralizar o script PoC fornecido em vez de entender e corrigir a vulnerabilidade subjacente. É essencial que esses profissionais percebam que o script é apenas uma forma de explorar a vulnerabilidade; ao modificarem os sistemas apenas para impedir o funcionamento do script, eles podem deixar a vulnerabilidade subjacente exposta a outros tipos de exploração. Discutir isso com as equipes técnicas é fundamental para garantir que as correções se concentrem nas causas das vulnerabilidades e não em métodos específicos de exploração.

### Reforçando Pontos Importantes no Relatório

O relatório que entregamos deve fornecer uma visão ampla das vulnerabilidades encontradas, incluindo recomendações de remediação claras e exemplos de cadeias de ataques. No caso de uma exploração em ambiente interno, por exemplo, mostrar uma cadeia de ataque completa — onde falhas menores são encadeadas para comprometer o domínio — pode ajudar a entender que, mesmo corrigindo uma vulnerabilidade, outras continuam a oferecer pontos de entrada.

Por exemplo, se um usuário estiver usando a senha **Password123**, a vulnerabilidade não é a senha em si, mas sim a política de senhas. Se um administrador de domínio utiliza essa senha e ela é trocada, esse usuário específico pode estar seguro, mas é provável que o problema de senhas fracas persista na organização. Se a política de senhas estivesse alinhada com altos padrões, o usuário não conseguiria usar uma senha tão fraca.

Assim, administradores e desenvolvedores são responsáveis pela qualidade e segurança dos sistemas. Uma alta qualidade implica em padrões elevados de segurança, e isso deve ser reforçado por nossas recomendações de remediação para prevenir futuras vulnerabilidades.