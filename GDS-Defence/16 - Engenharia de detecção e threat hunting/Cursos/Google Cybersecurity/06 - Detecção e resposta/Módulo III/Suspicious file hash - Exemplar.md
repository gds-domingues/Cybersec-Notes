---
tipo: curso
notion_id: 1c3b843c69aa81b182cfed1bcc48945b
fonte_url: https://app.notion.com/p/1c3b843c69aa81b182cfed1bcc48945b
titulo_original: 'Activity Exemplar: Investigate a suspicious file hash'
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
- Google Cybersecurity Certificate
- 'Sound the Alarm: Detection and Response VI'
- Module III
tags_originais: []
ultima_edicao_origem: '2025-03-27T17:39:00.832Z'
tags:
- area/engenharia-de-deteccao-e-threat-hunting
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/resposta-a-incidentes
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Google Cybersecurity Certificate/Sound the Alarm Detection and Response VI/Module III/Activity Exemplar Investigate a suspicious file ha 1c3b843c69aa81b182cfed1bcc48945b.md
cobertura_conteudo: parcial
responsavel: gds_area_16
revisao_tecnica: pendente
estado_pendencia: aberta
pendencias:
- O título promete um exercício de investigação de hash, mas o corpo trata de atualização e correção de software; cotejar nota e anexo Investigation-findings com a fonte original e corrigir a associação de conteúdo.
papel_estudo: aula
curso: Google Cybersecurity Certificate
modulo: 06 - Detecção e resposta · Módulo III
---
# Suspicious file hash - Exemplar

[[16 - Engenharia de detecção e threat hunting/Cursos/Google Cybersecurity/00 - Curso - Google Cybersecurity Certificate#06 - Detecção e resposta · Módulo III|Google Cybersecurity Certificate]]

**Atualizações de Software: Protegendo contra Vulnerabilidades**

**Introdução**

Em algum momento, você pode ter se perguntado: "Por que meus dispositivos precisam de atualizações constantes?" Para os consumidores, as atualizações fornecem melhorias de desempenho, estabilidade e até mesmo novos recursos! Mas do ponto de vista da segurança, elas têm um propósito específico. As atualizações permitem que organizações abordem vulnerabilidades de segurança que podem colocar seus usuários, dispositivos e redes em risco.

Em um vídeo, você aprendeu que as atualizações se encaixam na estratégia de remediação de todas as equipes de segurança. Geralmente, elas ocorrem após uma avaliação de vulnerabilidades, que é o processo de revisão interna dos sistemas de segurança de uma organização. Nesta leitura, você aprenderá o que as atualizações fazem, como são entregues e por que são importantes para a cibersegurança.

---

[[99 - Anexos/GDS Defence/attachments/cf54935a-1f5f-4098-8d40-fa5877ce12a6/7-xsgu6_Ri2HFxYAaGu_iQ_7eb2e8762e00465cacf14547666.pptx|7-xsgu6_Ri2HFxYAaGu_iQ_7eb2e8762e00465cacf14547666540f1_Investigation-findings.pptx]]

**Preenchendo Lacunas na Segurança**

Um computador desatualizado é como uma casa com portas destrancadas. Atores maliciosos usam essas lacunas na segurança da mesma maneira, para obter acesso não autorizado. As atualizações de software são semelhantes a trancar as portas para mantê-los afastados.

Uma atualização de correção é uma atualização de software e sistema operacional que aborda vulnerabilidades de segurança dentro de um programa ou produto. Normalmente, as correções contêm correções de bugs que lidam com vulnerabilidades e exposições comuns de segurança.

Observação: Idealmente, as correções abordam vulnerabilidades e exposições comuns antes que hackers maliciosos as descubram. No entanto, as correções às vezes são desenvolvidas como resultado de um dia zero, que é uma exploração que era desconhecida anteriormente.

---

**Estratégias Comuns de Atualização**

Quando as atualizações de software estão disponíveis, clientes e usuários têm duas opções de instalação:

Atualizações manuais

Atualizações automáticas

Como você verá, cada estratégia tem benefícios e desvantagens.

**Atualizações Manuais**

Uma estratégia de implantação manual depende de departamentos de TI ou usuários obtendo atualizações dos desenvolvedores. Ambientes de home office ou pequenas empresas podem exigir que você encontre, baixe e instale atualizações. Em configurações empresariais, o processo geralmente é gerenciado com uma ferramenta de gerenciamento de configuração. Essas ferramentas oferecem uma variedade de opções para implantar atualizações, como para todos os clientes em sua rede ou um grupo seleto de usuários.

Vantagem: Uma vantagem das estratégias manuais de implantação de atualizações é o controle. Isso pode ser útil se as atualizações de software não forem totalmente testadas pelos desenvolvedores, levando a problemas de instabilidade.

Desvantagem: Uma desvantagem das implantações manuais de atualizações é que as atualizações críticas podem ser esquecidas ou totalmente ignoradas.

**Atualizações Automáticas**

Uma estratégia de implantação automática adota uma abordagem oposta. Com esta opção, encontrar, baixar e instalar atualizações pode ser feito pelo sistema ou aplicativo.

Dica Pro: A Agência de Segurança Cibernética e Infraestrutura (CISA) recomenda o uso de opções automáticas sempre que estiverem disponíveis.

Certas permissões precisam ser ativadas pelos usuários ou grupos de TI antes que as atualizações possam ser instaladas ou enviadas quando estiverem disponíveis. Cabe aos desenvolvedores testar adequadamente suas correções antes do lançamento.

Vantagem: Uma vantagem das atualizações automáticas é que o processo de implantação é simplificado. Isso também mantém sistemas e software atualizados com as últimas correções críticas.

Desvantagem: Uma desvantagem das atualizações automáticas é que problemas de instabilidade podem ocorrer se as correções não foram totalmente testadas pelo fornecedor. Isso pode resultar em problemas de desempenho e em uma experiência ruim do usuário.

---

**Software com Fim de Vida Útil**

Às vezes, as atualizações não estão disponíveis para um certo tipo de software conhecido como software com fim de vida (EOL). Todo software tem um ciclo de vida. Ele começa quando é produzido e termina quando uma versão mais recente é lançada. Nesse ponto, os desenvolvedores devem alocar recursos para as versões mais recentes, o que leva ao software EOL. Embora o software mais antigo ainda seja útil, o fabricante não o suporta mais.

Observação: Correções e atualizações são muito diferentes de upgrades. Upgrades referem-se a versões completamente novas de hardware ou software que podem ser adquiridas.

A CISA recomenda a descontinuação do uso de software EOL porque ele representa um risco irreparável para os sistemas. No entanto, essa recomendação nem sempre é seguida. Substituir a tecnologia EOL pode ser custoso para empresas e usuários individuais.

Os riscos que o software EOL apresenta continuam a crescer à medida que mais dispositivos conectados entram no mercado. Por exemplo, existem bilhões de dispositivos da Internet das Coisas (IoT), como lâmpadas inteligentes, conectados a redes domésticas e de trabalho. Em alguns ambientes empresariais, tudo o que um invasor precisa é de um único dispositivo não corrigido para obter acesso à rede e causar problemas.

---

**Conclusão**

Atualizar o software e corrigir vulnerabilidades é uma prática importante na qual todos devem participar. Infelizmente, nem sempre é o caso. Muitos dos maiores ataques cibernéticos do mundo poderiam ter sido evitados se os sistemas fossem mantidos atualizados. Um exemplo é o ataque WannaCry de 2017. O ataque afetou computadores em mais de 150 países e causou um prejuízo estimado de US$ 4 bilhões. Pesquisadores descobriram posteriormente que o WannaCry poderia ter sido evitado se os sistemas infectados estivessem atualizados com uma correção de segurança disponibilizada meses antes do ataque. Manter o software atualizado requer esforço. No entanto, os benefícios que eles proporcionam tornam esse esforço valioso.
