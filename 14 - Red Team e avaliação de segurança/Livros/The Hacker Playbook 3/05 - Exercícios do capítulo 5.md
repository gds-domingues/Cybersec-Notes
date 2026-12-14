---
tipo: referência
notion_id: 1c3b843c69aa810580d0e3dc9021b9b0
fonte_url: https://app.notion.com/p/1c3b843c69aa810580d0e3dc9021b9b0
titulo_original: Capítulo  5
caminho_original:
- GDS Defence
- Conteúdo
- 'Biblioteca '
- Biblioteca
- The Hacker Playbook 3
- Exercícios por capítulo
tags_originais: []
ultima_edicao_origem: '2025-03-27T17:47:12.836Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/referencia
- origem/gds-defence
- estudo/exercicio-livro
- tema/conscientizacao
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Biblioteca/Biblioteca/The Hacker Playbook 3/Exercícios por capítulo/Capítulo 5 1c3b843c69aa810580d0e3dc9021b9b0.md
cobertura_conteudo: completa
responsavel: gds_area_14
estado_pendencia: sem_pendencias_identificadas
pendencias: []
papel_estudo: exercicio-livro
obra: The Hacker Playbook 3
capitulo: 5
ordem_leitura: 11
---
# 05 - Exercícios do capítulo 5

[[14 - Red Team e avaliação de segurança/Livros/The Hacker Playbook 3/00 - Índice - The Hacker Playbook 3|The Hacker Playbook 3]]  ·  [[14 - Red Team e avaliação de segurança/Livros/The Hacker Playbook 3/05 - The Screen|Leitura]]  ·  [[14 - Red Team e avaliação de segurança/Livros/The Hacker Playbook 3/04 - Exercícios do capítulo 4|← Anterior]]  ·  [[14 - Red Team e avaliação de segurança/Livros/The Hacker Playbook 3/06 - Exercícios do capítulo 6|Próximo →]]

### Perguntas:

1. O que é **engenharia social** em uma campanha de Red Team?
2. Quais são as principais técnicas de engenharia social usadas em campanhas de Red Team?
3. O que é **phishing** e como ele pode ser usado em uma campanha de Red Team?
4. Quais são as diferenças entre **phishing** e **spear phishing**?
5. O que é **vishing** e como ele se diferencia de outros tipos de ataques de engenharia social?
6. Como os ataques de **smishing** são realizados?
7. Qual é a importância de usar domínios dublê em campanhas de phishing?
8. O que são domínios dublê (**doppelganger domains**) e como são criados?
9. Como o **Setoolkit** é utilizado para campanhas de engenharia social?
10. O que é uma página de login clonada e como ela é utilizada em ataques de phishing?
11. Quais são as técnicas usadas para contornar a autenticação de dois fatores (2FA) durante ataques de phishing?
12. Como o **Evilginx** pode ser usado em ataques de proxy reverso para capturar tokens 2FA?
13. O que são arquivos maliciosos com macros e como eles são usados em ataques de engenharia social?
14. Como ataques de **DDE (Dynamic Data Exchange)** podem ser explorados em documentos do Microsoft Office?
15. O que é **payload oculto** e como ele é utilizado para evitar a detecção em campanhas de engenharia social?
16. Como o **QuickCreds** no **Bash Bunny** pode ser usado para capturar credenciais automaticamente?
17. O que é o **Packet Squirrel** e como ele pode ser utilizado em ataques físicos baseados em engenharia social?
18. Como os ataques de engenharia social podem ser combinados com **ataques físicos** para comprometer redes?
19. O que é **engenharia social interna** e como ela difere de ataques externos?
20. Como a execução de scripts e payloads maliciosos pode ser disfarçada em uma campanha de engenharia social?

### Respostas:

1. **O que é engenharia social em uma campanha de Red Team?**
    
    A engenharia social é o uso de manipulação psicológica para enganar indivíduos e fazê-los divulgar informações confidenciais ou realizar ações que comprometam a segurança de uma organização. Em uma campanha de Red Team, isso envolve técnicas como phishing, vishing, smishing e ataques baseados em identidade.
    
2. **Quais são as principais técnicas de engenharia social usadas em campanhas de Red Team?**
    
    As principais técnicas incluem phishing (envio de e-mails fraudulentos), spear phishing (phishing direcionado), vishing (phishing por telefone), smishing (phishing por SMS), e o uso de páginas clonadas para capturar credenciais.
    
3. **O que é phishing e como ele pode ser usado em uma campanha de Red Team?**
    
    Phishing é a técnica de enviar e-mails fraudulentos que parecem ser de fontes confiáveis para enganar os destinatários e obter informações confidenciais, como senhas e números de cartão de crédito. Em uma campanha de Red Team, o phishing pode ser usado para coletar credenciais ou entregar malware.
    
4. **Quais são as diferenças entre phishing e spear phishing?**
    
    Enquanto o phishing tradicional é enviado em massa para vários alvos, o **spear phishing** é mais direcionado e personalizado, focando em um indivíduo ou organização específica. O spear phishing é mais difícil de detectar e costuma ter uma taxa de sucesso maior.
    
5. **O que é vishing e como ele se diferencia de outros tipos de ataques de engenharia social?**
    
    **Vishing** é o phishing realizado por telefone. O atacante finge ser uma entidade confiável, como um representante de banco, para enganar a vítima e coletar informações confidenciais.
    
6. **Como os ataques de smishing são realizados?**
    
    **Smishing** é o phishing realizado via SMS. O atacante envia mensagens contendo links maliciosos ou solicitações fraudulentas, convencendo a vítima a fornecer informações confidenciais ou instalar malware em seus dispositivos móveis.
    
7. **Qual é a importância de usar domínios dublê em campanhas de phishing?**
    
    Domínios dublê (também conhecidos como **doppelganger domains**) são criados com pequenas variações do domínio legítimo, enganando as vítimas ao parecerem confiáveis. Eles são usados em campanhas de phishing para aumentar a credibilidade dos e-mails fraudulentos e páginas clonadas.
    
8. **O que são domínios dublê (doppelganger domains) e como são criados?**
    
    **Domínios dublê** são domínios falsos criados para se parecer com um domínio legítimo. Eles podem envolver trocas de caracteres, como substituir "L" por "1" (ex: goog1e.com), ou pequenas variações no nome do domínio, como usar "empresa-security.com" em vez de "empresa.com".
    
9. **Como o Setoolkit é utilizado para campanhas de engenharia social?**
    
    O **Setoolkit (Social Engineering Toolkit)** é uma ferramenta que permite criar campanhas de engenharia social, como clonagem de páginas de login, envio de e-mails de phishing, ou criação de payloads maliciosos. Ele é amplamente utilizado para automatizar a execução de ataques de phishing.
    
10. **O que é uma página de login clonada e como ela é utilizada em ataques de phishing?**
    
    Uma página de login clonada é uma cópia exata de uma página de login legítima usada para enganar usuários a inserirem suas credenciais. O atacante captura essas credenciais quando o usuário tenta fazer login na página falsa, acreditando que está acessando um serviço legítimo.
    
11. **Quais são as técnicas usadas para contornar a autenticação de dois fatores (2FA) durante ataques de phishing?**
    
    Técnicas como **phishing em tempo real** (usando um proxy reverso) podem capturar o token de 2FA à medida que a vítima o insere. Ferramentas como o **Evilginx** permitem interceptar e usar o token antes que expire.
    
12. **Como o Evilginx pode ser usado em ataques de proxy reverso para capturar tokens 2FA?**
    
    O **Evilginx** é uma ferramenta que atua como um proxy reverso, capturando credenciais e tokens 2FA inseridos por vítimas em páginas clonadas. Ele intercepta a comunicação entre a vítima e o site legítimo, permitindo que o atacante use o token 2FA para se autenticar.
    
13. **O que são arquivos maliciosos com macros e como eles são usados em ataques de engenharia social?**
    
    Arquivos maliciosos com macros, como documentos do Word ou Excel, contêm scripts que executam comandos maliciosos quando as macros são ativadas. Esses arquivos são enviados às vítimas em campanhas de phishing, e, ao serem abertos, permitem que o atacante execute código remotamente no sistema da vítima.
    
14. **Como ataques de DDE (Dynamic Data Exchange) podem ser explorados em documentos do Microsoft Office?**
    
    O **DDE** é uma tecnologia do Microsoft Office que permite que documentos troquem dados com outros programas. Atacantes podem explorar o DDE para executar comandos maliciosos sem a necessidade de macros, pedindo à vítima para atualizar os dados vinculados, o que aciona a execução de comandos.
    
15. **O que é payload oculto e como ele é utilizado para evitar a detecção em campanhas de engenharia social?**
    
    Um **payload oculto** é um código malicioso que é disfarçado ou criptografado dentro de um arquivo aparentemente inofensivo. Ele é ativado após ser baixado ou executado, geralmente escapando de ferramentas de segurança que analisam o arquivo de forma superficial.
    
16. **Como o QuickCreds no Bash Bunny pode ser usado para capturar credenciais automaticamente?**
    
    O **QuickCreds** no **Bash Bunny** é um payload que, quando conectado a uma máquina, automaticamente captura hashes de credenciais ou senhas usando técnicas de **Responder** e **Impacket**, exfiltrando essas informações sem a necessidade de intervenção do atacante.
    
17. **O que é o Packet Squirrel e como ele pode ser utilizado em ataques físicos baseados em engenharia social?**
    
    O **Packet Squirrel** é um dispositivo de rede pequeno e discreto que pode ser conectado entre um computador e o roteador, permitindo capturar e monitorar o tráfego de rede. Ele pode ser usado em ataques físicos onde o atacante ganha acesso temporário ao ambiente e deseja interceptar comunicações sem ser detectado.
    
18. **Como os ataques de engenharia social podem ser combinados com ataques físicos para comprometer redes?**
    
    Ataques de engenharia social podem ser usados para obter acesso físico, como convencer um funcionário a abrir uma porta ou fornecer acesso a uma área restrita. Uma vez dentro, o atacante pode conectar dispositivos como o **LAN Turtle** ou o **Packet Squirrel** para comprometer a rede.
    
19. **O que é engenharia social interna e como ela difere de ataques externos?**
    
    **Engenharia social interna** envolve manipular funcionários ou insiders dentro da organização para realizar ações prejudiciais, como compartilhar credenciais ou desabilitar sistemas de segurança. É diferente de ataques externos, pois o foco está em usar funcionários como vetores diretos de comprometimento.
    
20. **Como a execução de scripts e payloads maliciosos pode ser disfarçada em uma campanha de engenharia social?**
    
    A execução de scripts e payloads maliciosos pode ser disfarçada através da ofuscação de código, utilizando ferramentas de criptografia ou codificação de scripts maliciosos. Ferramentas como **PowerShell Empire** e **Invoke-Obfuscation** ajudam a esconder a verdadeira natureza do código malicioso, evitando a detecção por antivírus ou sistemas de monitoramento. Além disso, os scripts podem ser incorporados em documentos aparentemente legítimos, como PDFs ou planilhas do Excel, que enganam a vítima a executar o payload sem suspeitar.
