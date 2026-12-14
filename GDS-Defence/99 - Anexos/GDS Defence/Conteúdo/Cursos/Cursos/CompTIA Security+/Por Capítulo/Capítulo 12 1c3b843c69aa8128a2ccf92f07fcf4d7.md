# Capítulo 12

Tags: Arquitetura de Segurança
Parte: 3
Status: Done

1. **Qual é o principal propósito da classificação de dados em uma organização?**
    - **Resposta:** B) Estabelecer níveis de segurança para diferentes tipos de dados**Explicação:** A classificação de dados ajuda a definir o nível de proteção adequado para cada tipo de dado, com base em sua sensibilidade e no impacto potencial em caso de vazamento ou perda.
2. **Qual é o termo para dados que estão sendo processados em tempo real?**
    - **Resposta:** C) Dados em uso**Explicação:** Dados em uso referem-se aos dados que estão sendo ativamente acessados, processados ou manipulados em sistemas e dispositivos. Esse estado exige proteções específicas, como controles de acesso baseados em funções.
3. **Qual tipo de dado está sujeito a regulamentos específicos devido à sua sensibilidade?**
    - **Resposta:** B) Dados regulamentados**Explicação:** Dados regulamentados, como informações de saúde (sob HIPAA) ou dados financeiros (sob SOX), são protegidos por regulamentos legais devido à sua natureza sensível e o impacto de seu uso indevido.
4. **Qual técnica de segurança envolve a substituição de dados reais por valores fictícios, mas estruturalmente semelhantes?**
    - **Resposta:** D) Mascaramento de dados**Explicação:** O mascaramento de dados substitui informações reais por valores fictícios que têm a mesma estrutura, permitindo que os dados sejam usados para testes e análises sem expor informações sensíveis.
5. **O que é segmentação de rede?**
    - **Resposta:** B) A divisão de uma rede em várias seções para isolamento**Explicação:** A segmentação de rede divide a rede em diferentes segmentos para isolar dados ou recursos críticos, reduzindo a superfície de ataque e limitando o acesso interno a informações sensíveis.
6. **Qual método de segurança usa uma chave de criptografia para tornar os dados ilegíveis para qualquer pessoa sem a chave?**
    - **Resposta:** C) Criptografia**Explicação:** A criptografia protege a confidencialidade dos dados convertendo-os em um formato ilegível, que só pode ser revertido ao formato original com uma chave de decriptação apropriada.
7. **Como a GDPR afeta o armazenamento de dados de cidadãos europeus?**
    - **Resposta:** B) Exige que os dados dos cidadãos europeus sejam armazenados dentro das fronteiras da UE, salvo proteção equivalente**Explicação:** A GDPR impõe que os dados de cidadãos da UE sejam armazenados dentro da União Europeia ou, se forem transferidos, que o país receptor ofereça proteções equivalentes.
8. **Qual é o objetivo principal da tokenização em segurança de dados?**
    - **Resposta:** D) Substituir dados sensíveis por tokens sem valor intrínseco**Explicação:** A tokenização substitui informações sensíveis por um token que não revela dados significativos, reduzindo o impacto de um vazamento de dados.
9. **O que é geotagging?**
    - **Resposta:** B) Incorporar informações geográficas em mídias digitais**Explicação:** Geotagging envolve adicionar informações de localização a fotos, vídeos ou mensagens, o que pode representar riscos de privacidade se essas informações forem indevidamente acessadas.
10. **Qual técnica converte dados em uma sequência de caracteres fixa, geralmente usada para verificar a integridade de dados?**
    - **Resposta:** C) Hashing**Explicação:** O hashing transforma dados em um código fixo que permite verificar alterações, pois uma modificação nos dados resulta em um hash completamente diferente.
11. **Quando dados armazenados são protegidos contra acesso não autorizado, eles são considerados como qual estado?**
    - **Resposta:** A) Dados em repouso**Explicação:** Dados em repouso são dados armazenados em discos rígidos, bancos de dados ou mídia de armazenamento que não estão sendo processados ou transmitidos e necessitam de criptografia para proteção contra acesso não autorizado.
12. **Qual método de controle de acesso concede permissões com base em atributos como localização e dispositivo?**
    - **Resposta:** D) Controle de acesso baseado em atributos (ABAC)**Explicação:** ABAC usa atributos adicionais para definir permissões, permitindo um controle de acesso mais refinado, adaptando-se ao contexto do usuário.
13. **Qual medida de segurança limita o acesso de usuários a dados com base em sua localização geográfica?**
    - **Resposta:** A) Restrições geográficas**Explicação:** As restrições geográficas limitam o acesso aos dados conforme a localização, sendo úteis para conformidade regulatória e proteção contra ataques de regiões específicas.
14. **Como o mascaramento de dados protege as informações pessoais em um sistema de suporte ao cliente?**
    - **Resposta:** C) Escondendo partes sensíveis dos dados com caracteres como asteriscos**Explicação:** O mascaramento permite que atendentes acessem dados parcialmente (ex.: ver apenas os últimos quatro dígitos de um CPF), preservando a privacidade dos dados completos.
15. **Qual medida é usada para verificar a integridade de uma senha armazenada?**
    - **Resposta:** B) Hashing da senha**Explicação:** As senhas são armazenadas como hashes. No login, o sistema compara o hash da senha inserida com o hash armazenado, protegendo a senha original contra exposição direta.
16. **Qual técnica permite o acesso a dados em diferentes contextos, mas dificulta a compreensão por quem não possui autorização?**
    - **Resposta:** B) Obfuscação**Explicação:** A obfuscação torna os dados difíceis de entender sem alterar sua funcionalidade, como transformar o código fonte para evitar engenharia reversa.
17. **Qual é o impacto de dividir uma rede em segmentos como financeiro, vendas e firewall?**
    - **Resposta:** A) Limitar o acesso a informações específicas para cada departamento**Explicação:** A segmentação limita o acesso a dados sensíveis dentro de cada segmento, minimizando o risco de acesso não autorizado entre departamentos.
18. **Qual é uma prática comum para evitar a exposição de senhas?**
    - **Resposta:** A) Armazenar as senhas como hashes, em vez de texto simples**Explicação:** Ao usar hashing, o sistema armazena apenas o hash da senha, reduzindo os riscos em caso de vazamento.
19. **O que significa o princípio do menor privilégio em segurança de dados?**
    - **Resposta:** C) Conceder apenas o mínimo de permissões necessárias para uma função**Explicação:** Esse princípio restringe o acesso de usuários a apenas os dados necessários para suas tarefas, limitando a exposição a dados confidenciais.
20. **Qual controle de acesso baseia-se em funções predefinidas dentro de uma organização?**
    - **Resposta:** A) Controle de acesso baseado em função (RBAC)**Explicação:** O RBAC atribui permissões a funções específicas (ex.: médicos, enfermeiros) em vez de usuários individuais, simplificando o gerenciamento de acesso e mantendo a conformidade.