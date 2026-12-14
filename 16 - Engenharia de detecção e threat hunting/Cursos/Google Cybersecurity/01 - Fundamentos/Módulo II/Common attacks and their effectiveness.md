---
tipo: curso
notion_id: 1c3b843c69aa81b3abfef0d52f87c07b
fonte_url: https://app.notion.com/p/1c3b843c69aa81b3abfef0d52f87c07b
titulo_original: Common attacks and their effectiveness
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
- Google Cybersecurity Certificate
- Cybersecurity Foundations I
- Module II
tags_originais: []
ultima_edicao_origem: '2025-03-27T17:44:46.646Z'
tags:
- area/engenharia-de-deteccao-e-threat-hunting
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/principios-de-seguranca
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Google Cybersecurity Certificate/Cybersecurity Foundations I/Module II/Common attacks and their effectiveness 1c3b843c69aa81b3abfef0d52f87c07b.md
cobertura_conteudo: completa
responsavel: gds_area_16
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
areas_de_origem:
- 01 - Fundamentos de segurança
papel_estudo: aula
curso: Google Cybersecurity Certificate
modulo: 01 - Fundamentos · Módulo II
areas_relacionadas:
- area/fundamentos-de-seguranca
---
# Common attacks and their effectiveness

[[16 - Engenharia de detecção e threat hunting/Cursos/Google Cybersecurity/00 - Curso - Google Cybersecurity Certificate#01 - Fundamentos · Módulo II|Google Cybersecurity Certificate]]  ·  [[01 - Fundamentos de segurança/Mapa - Fundamentos de segurança|Fundamentos de segurança]]

Anteriormente, você aprendeu sobre ataques passados e presentes que ajudaram a moldar a indústria de cibersegurança. Isso incluiu o ataque LoveLetter, também chamado de vírus ILOVEYOU, e o worm Morris. Uma consequência foi o estabelecimento de equipes de resposta, agora comumente referidas como equipes de resposta a incidentes de segurança de computadores (CSIRTs). Nesta leitura, você aprenderá mais sobre métodos comuns de ataque. Tornar-se familiarizado com diferentes métodos de ataque, bem como as táticas e técnicas em evolução que atores de ameaças usam, o ajudará a proteger melhor organizações e pessoas.

**Phishing**
Phishing é o uso de comunicações digitais para enganar as pessoas a revelar dados sensíveis ou implantar software malicioso.

Alguns dos tipos mais comuns de ataques de phishing hoje incluem:

- **Business Email Compromise (BEC):** Um ator de ameaça envia uma mensagem de e-mail que parece ser de uma fonte conhecida para fazer uma solicitação aparentemente legítima de informações, a fim de obter uma vantagem financeira.
- **Spear phishing:** Um ataque de e-mail malicioso que visa um usuário específico ou grupo de usuários. O e-mail parece se originar de uma fonte confiável.
- **Whaling:** Uma forma de spear phishing. Ameaças visam executivos de empresas para obter acesso a dados sensíveis.
- **Vishing:** A exploração da comunicação de voz eletrônica para obter informações sensíveis ou para se passar por uma fonte conhecida.
- **Smishing:** O uso de mensagens de texto para enganar os usuários, a fim de obter informações sensíveis ou se fazer passar por uma fonte conhecida.

**Malware**
Malware é um software projetado para prejudicar dispositivos ou redes. Existem muitos tipos de malware. O objetivo principal do malware é obter dinheiro ou, em alguns casos, uma vantagem de inteligência que pode ser usada contra uma pessoa, uma organização ou um território.

Alguns dos tipos mais comuns de ataques de malware hoje incluem:

- **Vírus:** Código malicioso escrito para interferir nas operações do computador e causar danos a dados e software. Um vírus precisa ser iniciado por um usuário (ou seja, um ator de ameaça), que transmite o vírus por meio de um anexo malicioso ou download de arquivo. Quando alguém abre o anexo malicioso ou o download, o vírus se oculta em outros arquivos no sistema agora infectado. Quando os arquivos infectados são abertos, isso permite que o vírus insira seu próprio código para danificar e/ou destruir dados no sistema.
- **Worms:** Malware que pode se duplicar e se espalhar por sistemas por conta própria. Em contraste com um vírus, um worm não precisa ser baixado por um usuário. Em vez disso, ele se replica e se espalha a partir de um computador já infectado para outros dispositivos na mesma rede.
- **Ransomware:** Um ataque malicioso em que atores de ameaça criptografam os dados de uma organização e exigem pagamento para restaurar o acesso.
- **Spyware:** Malware usado para coletar e vender informações sem consentimento. O spyware pode ser usado para acessar dispositivos. Isso permite que atores de ameaça coletem dados pessoais, como e-mails particulares, mensagens de texto, gravações de voz e imagem, e localizações.

**Engenharia social**
A engenharia social é uma técnica de manipulação que explora erros humanos para obter informações privadas, acesso ou objetos de valor. O erro humano geralmente é resultado de confiar em alguém sem questionar. A missão de um ator de ameaça, atuando como engenheiro social, é criar um ambiente de falsa confiança e mentiras para explorar o máximo de pessoas possível.

Alguns dos tipos mais comuns de ataques de engenharia social hoje incluem:

- **Phishing em mídias sociais:** Um ator de ameaça coleta informações detalhadas sobre seu alvo em sites de redes sociais. Em seguida, eles iniciam um ataque.
- **Ataque a ponto de encontro:** Um ator de ameaça ataca um site frequentemente visitado por um grupo específico de usuários.
- **USB baiting:** Um ator de ameaça deixa estrategicamente um pendrive com malware para que um funcionário encontre e instale, infectando inadvertidamente uma rede.
- **Engenharia social física:** Um ator de ameaça se faz passar por um funcionário, cliente ou fornecedor para obter acesso não autorizado a um local físico.

**Princípios da engenharia social**
A engenharia social é incrivelmente eficaz. Isso ocorre porque as pessoas geralmente são confiantes e condicionadas a respeitar a autoridade. O número de ataques de engenharia social está aumentando com cada nova aplicação de mídia social que permite acesso público aos dados das pessoas. Embora compartilhar dados pessoais, como localização ou fotos, possa ser conveniente, também representa um risco.

As razões pelas quais os ataques de engenharia social são eficazes incluem:

- **Autoridade:** Atores de ameaça se passam por indivíduos com poder. Isso ocorre porque as pessoas, em geral, foram condicionadas a respeitar e seguir figuras de autoridade.
- **Intimidação:** Atores de ameaça usam táticas de intimidação. Isso inclui persuadir e intimidar vítimas a fazer o que lhes é dito.
- **Consenso/Prova social:** Como as pessoas às vezes fazem coisas que acreditam que muitos outros estão fazendo, atores de ameaça usam a confiança dos outros para fingir que são legítimos. Por exemplo, um ator de ameaça pode tentar obter acesso a dados privados, dizendo a um funcionário que outras pessoas da empresa já lhe deram acesso a esses dados no passado.
- **Escassez:** Uma tática usada para implicar que bens ou serviços estão em oferta limitada.
- **Familiaridade:** Atores de ameaça estabelecem uma conexão emocional falsa com os usuários que pode ser explorada.
- **Confiança:** Ator de ameaça estabelecem um relacionamento emocional com os usuários que pode ser explorado ao longo do tempo. Eles usam esse relacionamento para desenvolver a confiança e obter informações pessoais.
- **Urgência:** Um ator de ameaça persuade outras pessoas a responder rapidamente e sem questionar.

**Principais conclusões**
Nesta leitura, você aprendeu sobre alguns ataques comuns e seus impactos. Você também aprendeu sobre a engenharia social e por que ela é tão bem-sucedida. Embora esta seja apenas uma breve introdução aos tipos de ataques, você terá muitas oportunidades ao longo do programa para desenvolver ainda mais sua compreensão de como identificar e se defender contra ataques de cibersegurança.
