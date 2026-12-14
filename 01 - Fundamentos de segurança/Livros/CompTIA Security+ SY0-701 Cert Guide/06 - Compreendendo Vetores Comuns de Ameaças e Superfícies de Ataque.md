---
tipo: referência
notion_id: 1c3b843c69aa8195999ae981d3e445a5
fonte_url: https://app.notion.com/p/1c3b843c69aa8195999ae981d3e445a5
titulo_original: Compreendendo Vetores Comuns de Ameaças e Superfícies de Ataque
caminho_original:
- GDS Defence
- Conteúdo
- 'Biblioteca '
- Biblioteca
- 'CompTIA Security+ SY0-701 Cert Guide '
- Capítulos
tags_originais:
- Ameaças Vulnerabilidades e Mitigações
ultima_edicao_origem: '2025-03-27T17:39:22.950Z'
tags:
- area/fundamentos-de-seguranca
- tipo/referencia
- origem/gds-defence
- estudo/capitulo
- tema/principios-de-seguranca
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Biblioteca/Biblioteca/CompTIA Security+ SY0-701 Cert Guide/Capítulos/Compreendendo Vetores Comuns de Ameaças e Superfíc 1c3b843c69aa8195999ae981d3e445a5.md
cobertura_conteudo: completa
responsavel: gds_area_01
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Validar tecnicamente conteúdo, exemplos e gabaritos com a fonte original; rever destino temático quando o conteúdo não for específico de hardware/firmware.
areas_de_origem:
- 25 - Hardware, firmware e sistemas embarcados
papel_estudo: capitulo
obra: CompTIA Security+ SY0-701 Cert Guide
capitulo: 6
areas_relacionadas:
- area/hardware-firmware-e-sistemas-embarcados
ordem_leitura: 12
---
# 06 - Compreendendo Vetores Comuns de Ameaças e Superfícies de Ataque

[[01 - Fundamentos de segurança/Livros/CompTIA Security+ SY0-701 Cert Guide/00 - Índice - CompTIA Security+ SY0-701 Cert Guide|CompTIA Security+ SY0-701 Cert Guide]]  ·  [[01 - Fundamentos de segurança/Livros/CompTIA Security+ SY0-701 Cert Guide/Questionários/06 - Questões de revisão|Prática]]  ·  [[01 - Fundamentos de segurança/Livros/CompTIA Security+ SY0-701 Cert Guide/05 - Comparando e Contrastando Atores de Ameaça Comuns e Suas Motivações|← Anterior]]  ·  [[01 - Fundamentos de segurança/Livros/CompTIA Security+ SY0-701 Cert Guide/07 - Tipos de vulnerabilidades|Próximo →]]

Parte: 2
Capítulo: 6
Status: Done
Tags: Ameaças Vulnerabilidades e Mitigações

Este capítulo aborda os tópicos relacionados ao Objetivo 2.2 (Explicar vetores de ameaça comuns e superfícies de ataque) da certificação CompTIA Security+ SY0-701, incluindo:

1. **Vetores Baseados em Mensagens** - ameaças veiculadas por e-mail, SMS, mensagens instantâneas (IM) e técnicas de spam (SPIM).
2. **Vetores Baseados em Imagens e Arquivos** - ameaças que usam imagens e documentos como veículos para entregar malware.
3. **Chamadas de Voz** - ameaças como vishing e interceptação de chamadas.
4. **Dispositivos Removíveis** - riscos de dispositivos externos, como pen drives, que podem introduzir malware.
5. **Software Vulnerável** - diferenciação entre segurança baseada em clientes e baseada em agentes para mitigar vulnerabilidades.
6. **Redes Inseguras** - vulnerabilidades em redes sem fio, com fio e Bluetooth.
7. **Portas de Serviço Abertas** - riscos de portas não protegidas e métodos de mitigação.
8. **Credenciais Padrão** - importância de alterar credenciais padrão para aumentar a segurança.
9. **Cadeia de Suprimentos** - riscos associados a fornecedores e provedores de serviços gerenciados.
10. **Vetores Humanos e Engenharia Social** - psicologia por trás de ataques como phishing, vishing, smishing e outras técnicas de engenharia social.

Este capítulo examina essas superfícies de ataque e vetores de ameaça, fornecendo uma visão sobre as estratégias de ataque mais comuns e como mitigá-las. Desde aspectos técnicos, como redes não seguras e portas de serviço abertas, até a vulnerabilidade humana, o capítulo enfatiza a necessidade de entender esses vetores para fortalecer as defesas de segurança cibernética da organização.

---

### Vetores Baseados em Mensagens

**Email**

O e-mail é uma das superfícies de ataque mais comuns, frequentemente usado em ataques de phishing para induzir o usuário a baixar malware ou divulgar informações pessoais. O spear-phishing, uma forma mais específica de phishing, utiliza informações sobre o alvo para aumentar a chance de sucesso. Combater ameaças de e-mail requer filtros de spam, gateways de e-mail seguros e treinamento para identificar e-mails suspeitos.

**SMS e Smishing**

O SMS também é um vetor de ameaça, especialmente em ataques de smishing, onde os atacantes enviam links maliciosos que aparentam ser de fontes confiáveis, como bancos. Muitos usuários consideram o SMS mais seguro que o e-mail, o que aumenta a taxa de sucesso dos ataques. A autenticação por SMS também pode ser vulnerável a ataques de interceptação (on-path).

**Mensagens Instantâneas (IM)**

IMs são usadas tanto em comunicações pessoais quanto profissionais, sendo alvo de ataques que incluem malware e links maliciosos. Para mitigar ameaças de IM, é essencial ter softwares atualizados, autenticação robusta e treinamento para reconhecer atividades suspeitas.

---

### Vetores Baseados em Imagens e Arquivos

**Imagens**

Imagens digitais podem carregar códigos maliciosos ocultos em seu metadado ou estrutura. Abrir uma imagem maliciosa pode executar esse código, comprometendo o sistema. Programas de antivírus e cautela ao baixar imagens de fontes não confiáveis ajudam a mitigar esse risco.

**Arquivos**

Arquivos como documentos e PDFs podem conter scripts maliciosos que comprometem sistemas ao serem abertos. Esse tipo de ameaça é comum em anexos de e-mail. Scanners de segurança e treinamento de conscientização sobre anexos ajudam a reduzir o risco.

---

### Chamadas de Voz

**Vishing**

Assim como o phishing, o vishing usa chamadas telefônicas para induzir as vítimas a divulgar informações sensíveis. Os atacantes podem falsificar a identificação de chamadas, passando-se por entidades confiáveis. Métodos de autenticação de chamadas seguras e conscientização dos usuários ajudam a prevenir ataques de vishing.

---

### Dispositivos Removíveis

Dispositivos como USBs podem introduzir malware se infectados e conectados a um computador. Políticas de restrição e varreduras de segurança ajudam a reduzir esses riscos.

---

### Software Vulnerável

**Segurança baseada em cliente** exige a instalação de software (agente) no dispositivo do cliente, fornecendo maior controle, porém consumindo mais recursos. **Segurança baseada em agente** não requer instalação e é gerida centralmente. Ambas são formas de lidar com vulnerabilidades em softwares.

---

### Redes Inseguras

Redes sem fio, com fio e Bluetooth podem ser vulneráveis se mal configuradas. Medidas de segurança robustas, como criptografia WPA3 para redes sem fio, segmentação de rede e controle de acesso, ajudam a mitigar esses riscos.

---

### Portas de Serviço Abertas

Portas de serviço abertas são pontos de comunicação na rede que, se deixados desprotegidos, podem ser explorados. Ferramentas como Nmap e configurações de firewall são recomendadas para identificar e gerenciar essas portas.

---

### Credenciais Padrão

Dispositivos com credenciais padrão são um alvo fácil para ataques, pois essas informações são facilmente acessíveis. Mudanças obrigatórias nas senhas padrão e controle de acesso restrito são práticas recomendadas.

---

### Cadeia de Suprimentos

A cadeia de suprimentos representa um ponto de risco, especialmente com fornecedores e prestadores de serviços gerenciados. Avaliações regulares de segurança, gerenciamento de riscos de fornecedores e monitoramento contínuo são essenciais.

---

### Vetores Humanos e Engenharia Social

**Engenharia Social** manipula psicologicamente as pessoas para acessar informações ou sistemas. Métodos incluem phishing, vishing e pretexting. A conscientização de segurança e treinamento regular são chaves para fortalecer a defesa contra ataques de engenharia social.

### Atividades de Revisão do Capítulo

### Revisão dos Tópicos-Chave

Revisite os tópicos mais importantes apresentados no capítulo, especialmente aqueles identificados com o ícone de Tópico-Chave. A tabela a seguir lista alguns deles:

| Tópico-Chave | Descrição | Página |
| --- | --- | --- |
| Vetores Baseados em Mensagens | Exploração de e-mails, SMS e IM como superfícies de ataque. | 109 |
| Software Vulnerável | Abordagens para mitigar vulnerabilidades de software. | 112 |
| Redes Inseguras | Vulnerabilidades em redes sem fio, com fio e Bluetooth. | 113 |
| Cadeia de Suprimentos | Riscos introduzidos por fornecedores e provedores de serviços. | 116 |
| Vetores Humanos/Engenharia Social | Técnicas de manipulação e ataques de engenharia social. | 116 |

### Definição de Termos-Chave

Aqui estão alguns dos termos fundamentais deste capítulo, com suas definições:

- **SMS (Short Message Service)**: Serviço de mensagens curtas usado como vetor em ataques de smishing.
- **Spam**: Mensagens não solicitadas que podem conter links maliciosos ou tentativas de phishing.
- **Imagem**: Arquivos de imagem digital que podem conter códigos maliciosos escondidos em seus metadados.
- **Arquivo**: Arquivos comuns (documentos, PDFs) que podem transportar scripts maliciosos.
- **Chamadas de Voz**: Uso de chamadas telefônicas em ataques de engenharia social, como vishing.
- **Dispositivo Removível**: Dispositivos externos que podem introduzir malware ao serem conectados.
- **Software Vulnerável**: Software com falhas exploráveis para acesso não autorizado.
- **Segurança Baseada em Cliente**: Segurança que exige instalação de um agente no dispositivo.
- **Segurança Baseada em Agente**: Segurança gerida centralmente, sem instalação em cada dispositivo.
- **Sistemas e Aplicativos Sem Suporte**: Software sem atualizações de segurança, propenso a ataques.
- **Rede Sem Fio**: Redes que, sem configuração segura, são vulneráveis a acessos não autorizados.
- **Rede com Fio**: Redes físicas que também podem ser comprometidas se mal segmentadas.
- **Rede Bluetooth**: Redes de curto alcance vulneráveis quando não configuradas corretamente.
- **Portas de Serviço Abertas**: Portas de comunicação desprotegidas, suscetíveis a exploração.
- **Cadeia de Suprimentos**: Conjunto de fornecedores e prestadores de serviços que pode introduzir vulnerabilidades.
- **Phishing**: Técnica para obter informações privadas disfarçando-se de entidade confiável.
- **Vishing**: Phishing via chamada telefônica.
- **Smishing**: Phishing realizado via mensagens SMS.
- **Misinformation/Disinformation**: Divulgação de informações falsas, intencionalmente ou não.
- **Pretexting**: Técnica de engenharia social onde um cenário falso é criado para extrair informações.
- **Ataque Watering Hole**: Técnica que infecta sites comuns a um grupo-alvo.
- **Impersonação de Marca**: Técnica onde uma marca confiável é falsamente representada para enganar o usuário.
- **Typosquatting**: Uso de domínios com erros de digitação para hospedar sites maliciosos.
