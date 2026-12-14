---
tipo: curso
notion_id: 1c3b843c69aa81b190ace523d992a6d4
fonte_url: https://app.notion.com/p/1c3b843c69aa81b190ace523d992a6d4
titulo_original: Proof-of-Concept
caminho_original:
- GDS Defence
- Cursos
- Penetration Tester Course (HTB)
- Nova base de dados
- Penetration Testing Process
- Tópicos
tags_originais: []
ultima_edicao_origem: '2025-03-27T17:48:04.935Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/avaliacoes-e-escopo
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Penetration Tester Course (HTB)/Untitled/Penetration Testing Process/Tópicos/Proof-of-Concept 1c3b843c69aa81b190ace523d992a6d4.md
cobertura_conteudo: completa
responsavel: gds_area_14
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
papel_estudo: aula
curso: Penetration Tester Course (HTB)
modulo: Penetration Testing Process
---
# Proof-of-Concept

[[14 - Red Team e avaliação de segurança/Cursos/HTB - Penetration Tester/00 - Curso - Penetration Tester Course (HTB)#Penetration Testing Process|Penetration Tester Course (HTB)]]

Categoria: Project Closeout
Perguntas: Não

**Proof of Concept (PoC)** ou **Proof of Principle** é um termo usado em gerenciamento de projetos. Serve como evidência de que um projeto é viável em princípio, com critérios baseados em fatores técnicos ou comerciais. No contexto de segurança da informação, um PoC prova que uma vulnerabilidade de segurança realmente existe, facilitando a validação, reprodução e avaliação do impacto por parte dos desenvolvedores ou administradores, além de servir como base para decisões sobre as próximas etapas para garantir a segurança da rede.

![[99 - Anexos/GDS Defence/attachments/b6c98173-7c57-4bfa-9b45-9927a5c6be01/image.png]]

Esse processo geralmente é incorporado no desenvolvimento de novas soluções de software (como protótipos) ou soluções de segurança de TI. Para nós, em segurança da informação, isso significa demonstrar vulnerabilidades em sistemas operacionais ou aplicativos. Um exemplo clássico é executar o aplicativo da calculadora (calc.exe) em um sistema Windows comprometido, comprovando a possibilidade de exploração sem causar danos.

### Formatos de PoC

O PoC pode assumir várias formas, desde documentação detalhada das vulnerabilidades encontradas até scripts automatizados que exploram essas vulnerabilidades. Scripts ou códigos PoC são uma maneira prática de demonstrar a exploração e os passos envolvidos, permitindo que administradores e desenvolvedores vejam o processo completo e os impactos da vulnerabilidade, além de facilitar a verificação da correção.

### Importante: Não se Focar Apenas no Script

Uma desvantagem comum ocorre quando administradores e desenvolvedores focam em neutralizar o script PoC fornecido em vez de entender e corrigir a vulnerabilidade subjacente. É essencial que esses profissionais percebam que o script é apenas uma forma de explorar a vulnerabilidade; ao modificarem os sistemas apenas para impedir o funcionamento do script, eles podem deixar a vulnerabilidade subjacente exposta a outros tipos de exploração. Discutir isso com as equipes técnicas é fundamental para garantir que as correções se concentrem nas causas das vulnerabilidades e não em métodos específicos de exploração.

### Reforçando Pontos Importantes no Relatório

O relatório que entregamos deve fornecer uma visão ampla das vulnerabilidades encontradas, incluindo recomendações de remediação claras e exemplos de cadeias de ataques. No caso de uma exploração em ambiente interno, por exemplo, mostrar uma cadeia de ataque completa — onde falhas menores são encadeadas para comprometer o domínio — pode ajudar a entender que, mesmo corrigindo uma vulnerabilidade, outras continuam a oferecer pontos de entrada.

Por exemplo, se um usuário estiver usando a senha **Password123**, a vulnerabilidade não é a senha em si, mas sim a política de senhas. Se um administrador de domínio utiliza essa senha e ela é trocada, esse usuário específico pode estar seguro, mas é provável que o problema de senhas fracas persista na organização. Se a política de senhas estivesse alinhada com altos padrões, o usuário não conseguiria usar uma senha tão fraca.

Assim, administradores e desenvolvedores são responsáveis pela qualidade e segurança dos sistemas. Uma alta qualidade implica em padrões elevados de segurança, e isso deve ser reforçado por nossas recomendações de remediação para prevenir futuras vulnerabilidades.
