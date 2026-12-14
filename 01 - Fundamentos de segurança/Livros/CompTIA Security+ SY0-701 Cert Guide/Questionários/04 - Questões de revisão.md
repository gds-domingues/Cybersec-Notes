---
tipo: curso
notion_id: 1c3b843c69aa816b9004e06dfee43423
fonte_url: https://app.notion.com/p/1c3b843c69aa816b9004e06dfee43423
titulo_original: Capítulo 4
caminho_original:
- GDS Defence
- Cursos
- CompTIA Security+
- Por Capítulo
tags_originais:
- Conceitos Gerais de Segurança
ultima_edicao_origem: '2025-03-27T17:47:12.841Z'
tags:
- area/fundamentos-de-seguranca
- tipo/curso
- origem/gds-defence
- estudo/exercicio-livro
- tema/principios-de-seguranca
estado_importacao: integral
cobertura_conteudo: completa
responsavel: gds_area_01
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
areas_de_origem:
- 07 - Criptografia e confiança digital
papel_estudo: exercicio-livro
obra: CompTIA Security+ SY0-701 Cert Guide
capitulo: 4
areas_relacionadas:
- area/criptografia-e-confianca-digital
ordem_leitura: 9
---
# 04 - Questões de revisão

[[01 - Fundamentos de segurança/Livros/CompTIA Security+ SY0-701 Cert Guide/00 - Índice - CompTIA Security+ SY0-701 Cert Guide|CompTIA Security+ SY0-701 Cert Guide]]  ·  [[01 - Fundamentos de segurança/Livros/CompTIA Security+ SY0-701 Cert Guide/04 - Explique a importância do uso de soluções criptográficas adequadas|Leitura]]  ·  [[01 - Fundamentos de segurança/Livros/CompTIA Security+ SY0-701 Cert Guide/Questionários/03 - Questões de revisão|← Anterior]]  ·  [[01 - Fundamentos de segurança/Livros/CompTIA Security+ SY0-701 Cert Guide/Questionários/05 - Questões de revisão|Próximo →]]

### Perguntas

1. Qual é a principal função de uma chave privada em uma Infraestrutura de Chave Pública (PKI)?
   - A) Criptografar dados confidenciais
   - B) Gerar certificados digitais
   - C) Descriptografar dados e gerar assinaturas digitais
   - D) Armazenar chaves criptográficas

   
   <b>Resposta:</b> 

   C

   <b>Explicação:</b> A chave privada é usada exclusivamente pelo proprietário para descriptografar dados criptografados com a chave pública correspondente e para criar assinaturas digitais que autenticam o remetente, garantindo integridade e não repúdio.
   
2. Que tipo de criptografia usa uma única chave para criptografar grandes volumes de dados, utilizando uma técnica de cifra em bloco?
   - A) Hashing
   - B) Criptografia assimétrica
   - C) Criptografia simétrica
   - D) Troca de chaves

   
   <b>Resposta:</b> 

   C

   <b>Explicação:</b> A criptografia simétrica usa uma chave única para criptografar e descriptografar dados, sendo rápida e eficiente para proteger grandes volumes de informações, embora exija um método seguro para o compartilhamento da chave.
   
3. Qual técnica envolve transformar dados sensíveis, como números de cartões de crédito, em tokens únicos que não possuem valor intrínseco, sendo usados para transações seguras?
   - A) Ofuscação
   - B) Salting
   - C) Tokenização
   - D) Esteganografia

   
   <b>Resposta:</b> 

   C

   <b>Explicação:</b> A tokenização substitui dados sensíveis por tokens exclusivos que não têm valor sem o sistema que os gerou, protegendo dados reais contra roubo ou uso indevido em transações.
   
4. Qual método criptográfico utiliza operações matemáticas complexas para garantir a transformação irreversível dos dados durante a criptografia?
   - A) Criptografia de transporte/comunicação
   - B) Criptografia assimétrica
   - C) Troca de chaves
   - D) Algoritmo de criptografia

   
   <b>Resposta:</b> 

   D

   <b>Explicação:</b> Algoritmos de criptografia aplicam operações matemáticas complexas para transformar dados em formas irreversíveis, protegendo-os contra acesso não autorizado.
   
5. Qual termo é usado para descrever as listas que contêm certificados digitais invalidados e asseguram a segurança das comunicações online?
   - A) Autoassinados
   - B) Geração de Solicitação de Assinatura de Certificado (CSR)
   - C) Autoridades certificadoras (CAs)
   - D) Listas de Revogação de Certificados (CRLs) / Protocolo de Status de Certificado Online (OCSP)

   
   <b>Resposta:</b> 

   D

   <b>Explicação:</b> As Listas de Revogação de Certificados (CRLs) e o Protocolo de Status de Certificado Online (OCSP) verificam e invalidam certificados comprometidos, garantindo que apenas certificados válidos sejam usados.
   
6. O que você precisa para armazenar com segurança chaves criptográficas e realizar operações criptográficas dentro de um sistema de computador? (Escolha duas respostas corretas)
   - A) Um chip Trusted Platform Module (TPM)
   - B) Um Hardware Security Module (HSM)
   - C) Software de gerenciamento de chaves
   - D) Criptografia baseada em senha

   
   <b>Resposta:</b> 

   A, B

   <b>Explicação:</b> O Trusted Platform Module (TPM) e o Hardware Security Module (HSM) são dispositivos de segurança que geram, armazenam e gerenciam chaves criptográficas, aumentando a segurança de dados e operações críticas.
   
7. O que envolve a troca de chaves na criptografia?
   - A) Criptografar grandes quantidades de dados usando uma única chave
   - B) Transmitir chaves criptográficas com segurança
   - C) Garantir a irreversibilidade da criptografia
   - D) Utilizar chaves privadas e públicas para descriptografia

   
   <b>Resposta:</b> 

   B

   <b>Explicação:</b> A troca de chaves permite que partes compartilhem uma chave secreta por um canal seguro, fundamental para garantir a confidencialidade em comunicações criptografadas.
   
8. Que tipo de certificado digital é autoassinado, sem validação de terceiros, e geralmente usado para múltiplos servidores internos para economizar custos?
   - A) Wildcard (coringa)
   - B) Autoridade certificadora (CA)
   - C) Geração de CSR
   - D) Autoassinado

   
   <b>Resposta:</b> 

   D

   <b>Explicação:</b> Certificados autoassinados são emitidos e assinados pela própria entidade, sem verificação externa. São comuns em redes internas onde o controle e a confiança são gerenciados internamente.
   
9. Qual tecnologia atua como um livro-razão digital descentralizado, garantindo um registro seguro e à prova de violações de transações?
   - A) Criptografia
   - B) Assinaturas digitais
   - C) Blockchain
   - D) Prova de trabalho

   
   <b>Resposta:</b> 

   C

   Explicação: O blockchain é uma tecnologia que cria um registro descentralizado e à prova de violação para registrar transações. A estrutura distribuída e o uso de algoritmos de consenso tornam o blockchain altamente seguro.
   
10. Qual das seguintes técnicas envolve o ato estratégico de deliberadamente obscurecer o código para criar um enigma complexo, dificultando a compreensão do código?
    - A) Ofuscação
    - B) Tokenização
    - C) Esteganografia
    - D) Mascaramento de dados

    
    <b>Resposta:</b> 

    A

    <b>Explicação:</b> A ofuscação altera o código para torná-lo mais complexo, dificultando a engenharia reversa e protegendo contra tentativas de decifração por invasores.
    
11. Qual é o principal objetivo da função de hash em uma senha?
    - A) Tornar a senha mais curta
    - B) Transformar a senha em um código não revertido para dificultar ataques
    - C) Aumentar a visibilidade da senha
    - D) Substituir a senha por um número fixo

    
    <b>Resposta:</b> 

    B

    <b>Explicação:</b> O hashing transforma senhas em um código único e irreversível, permitindo sua verificação sem armazenar a senha original, o que ajuda a proteger contra vazamentos.
    
12. Para que serve um sistema de gerenciamento de chaves?
    - A) Para armazenar senhas de usuário
    - B) Para criptografar senhas automaticamente
    - C) Para criar, gerenciar e armazenar chaves criptográficas
    - D) Para verificar a identidade de usuários

    
    <b>Resposta:</b> 

    C

    <b>Explicação:</b> Um sistema de gerenciamento de chaves permite o controle centralizado do ciclo de vida das chaves criptográficas, essencial para manter a segurança e integridade dos dados criptografados.
    
13. Em criptografia, o que significa "longevidade da chave"?
    - A) A quantidade de dados que a chave pode criptografar
    - B) A duração em que uma chave criptográfica permanece segura antes de ser substituída
    - C) O nível de complexidade da chave
    - D) O tamanho da chave em bits

    
    <b>Resposta:</b> 

    B

    <b>Explicação:</b> Longevidade da chave refere-se ao tempo em que uma chave permanece segura. Após esse período, a chave deve ser substituída para proteger os dados.
    
14. Em qual cenário o mascaramento de dados seria mais adequado?
    - A) Ao compartilhar dados em tempo real entre duas empresas
    - B) Em ambientes de testes para ocultar dados sensíveis sem alterar sua estrutura
    - C) Ao realizar transações financeiras
    - D) Em backups de sistemas

    
    <b>Resposta:</b> 

    B

    <b>Explicação:</b> O mascaramento substitui dados reais por fictícios, permitindo seu uso em ambientes de teste ou compartilhamento, sem risco de exposição de informações sensíveis.
    
15. Por que um blockchain é considerado seguro?
    - A) Porque é centralizado em um único servidor
    - B) Porque os dados precisam ser alterados em cada cópia para que uma modificação seja efetiva
    - C) Porque usa criptografia simétrica
    - D) Porque cada bloco é controlado por uma autoridade certificadora

    
    <b>Resposta:</b> 

    B

    <b>Explicação:</b> Como os dados do blockchain são armazenados em múltiplos nós descentralizados, uma alteração requer modificar todas as cópias, o que torna o sistema resistente a fraudes.
    
16. Como o Protocolo de Status de Certificado Online (OCSP) valida certificados?
    - A) Consultando o arquivo de um servidor de email
    - B) Permitindo validação em tempo real de certificados ao consultar o servidor da CA
    - C) Baixando a lista completa de certificados
    - D) Criptografando o certificado com uma chave privada

    
    <b>Resposta:</b> 

    B

    <b>Explicação:</b> O OCSP permite que sistemas validem certificados em tempo real consultando diretamente o servidor da autoridade certificadora, garantindo sua validade.
    
17. O que diferencia um certificado de terceiros de um autoassinado?
    - A) Um certificado de terceiros é verificado por uma CA, enquanto o autoassinado é gerado e assinado pela própria entidade
    - B) O autoassinado é sempre mais seguro
    - C) Um certificado de terceiros é utilizado apenas internamente
    - D) O autoassinado é sempre mais barato

    
    <b>Resposta:</b> 

    A

    <b>Explicação:</b> Certificados de terceiros são emitidos por uma CA confiável, oferecendo maior segurança e confiança pública, ao contrário dos certificados autoassinados, que são verificados pela própria entidade.
    
18. Em uma Infraestrutura de Chave Pública (PKI), o que o Key Escrow faz?
    - A) Gera novas chaves privadas
    - B) Armazena chaves criptográficas com um terceiro para recuperação em caso de perda
    - C) Verifica a validade de certificados digitais
    - D) Destrói chaves antigas

    
    <b>Resposta:</b> 

    B

    <b>Explicação:</b> O Key Escrow armazena cópias de chaves criptográficas com um terceiro confiável, permitindo recuperação segura em caso de perda da chave original.
    
19. O que é uma CA offline, e por que é usada?
    - A) Uma CA que opera online para facilitar o acesso rápido
    - B) Uma CA offline que aumenta a segurança, minimizando a exposição a ataques
    - C) Uma CA que é menos confiável que uma CA pública
    - D) Uma CA usada apenas para criptografar dados locais

    
    <b>Resposta:</b> 

    B

    <b>Explicação:</b> Uma CA offline permanece desconectada para reduzir o risco de ataques externos, oferecendo segurança adicional para operações de certificação em ambientes sensíveis.
    
20. Qual é a principal vantagem do key stretching?
    - A) Diminuir o tamanho da chave
    - B) Facilitar o compartilhamento de senhas
    - C) Tornar a derivação de senhas mais lenta, dificultando ataques de força bruta
    - D) Garantir que as chaves nunca expiram

    
    <b>Resposta:</b> 

    C

    <b>Explicação:</b> O key stretching torna a derivação de senhas mais lenta e complexa, dificultando ataques de força bruta, aumentando a proteção das senhas.

## Propriedades no Notion

- **Parte** — 1
- **Status** — Done
- **Tags** — ["Conceitos Gerais de Segurança"]

[Original no Notion](https://app.notion.com/p/1c3b843c69aa816b9004e06dfee43423)
