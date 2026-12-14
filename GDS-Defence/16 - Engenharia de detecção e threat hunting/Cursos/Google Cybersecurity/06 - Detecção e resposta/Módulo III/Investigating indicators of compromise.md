---
tipo: curso
notion_id: 1c3b843c69aa8104b2b3d717e49918d9
fonte_url: https://app.notion.com/p/1c3b843c69aa8104b2b3d717e49918d9
titulo_original: Analyze indicators of compromise with investigative tools
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
- Google Cybersecurity Certificate
- 'Sound the Alarm: Detection and Response VI'
- Module III
tags_originais: []
ultima_edicao_origem: '2025-03-27T17:39:00.831Z'
tags:
- area/engenharia-de-deteccao-e-threat-hunting
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/resposta-a-incidentes
estado_importacao: integral
cobertura_conteudo: completa
responsavel: gds_area_16
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Validar tecnicamente as definições de IoCs, a Pirâmide da Dor e o uso de inteligência de ameaças; cotejar com a fonte original para confirmar fidelidade e atualização.
papel_estudo: aula
curso: Google Cybersecurity Certificate
modulo: 06 - Detecção e resposta · Módulo III
---
# Investigating indicators of compromise

[[16 - Engenharia de detecção e threat hunting/Cursos/Google Cybersecurity/00 - Curso - Google Cybersecurity Certificate#06 - Detecção e resposta · Módulo III|Google Cybersecurity Certificate]]

Até agora, você aprendeu sobre os diferentes tipos de métodos de detecção que podem ser usados para identificar incidentes de segurança. Esta leitura explora como ferramentas de investigação podem ser utilizadas durante investigações para analisar indicadores suspeitos de comprometimento (IoCs) e construir contexto em torno dos alertas. Lembre-se de que um IoC é uma evidência observável que sugere sinais de um possível incidente de segurança.

### Adicionando contexto às investigações

Você aprendeu sobre a "Pirâmide da Dor", que descreve a relação entre indicadores de comprometimento e o nível de dificuldade que os atores mal-intencionados enfrentam quando seus indicadores são bloqueados por equipes de segurança. Também aprendeu sobre diferentes tipos de IoCs, mas como sabe, nem todos os IoCs são iguais. Atores maliciosos podem conseguir evitar a detecção e continuar comprometendo sistemas, mesmo que sua atividade relacionada aos IoCs tenha sido bloqueada ou limitada.

Por exemplo, identificar e bloquear um único endereço IP associado a uma atividade maliciosa não oferece uma visão mais ampla sobre um ataque, nem impede que um ator mal-intencionado continue sua atividade. Focar em uma única evidência é como se fixar em uma seção de uma pintura: você perde a visão do quadro completo.

### A importância do contexto

Os analistas de segurança precisam de uma maneira de expandir o uso dos IoCs para que possam adicionar contexto aos alertas. A inteligência de ameaças é uma informação baseada em evidências que oferece contexto sobre ameaças existentes ou emergentes. Ao acessar informações adicionais relacionadas aos IoCs, os analistas de segurança podem expandir seu ponto de vista para observar o quadro completo e construir uma narrativa que ajuda a informar suas ações de resposta.

Adicionando contexto a um IoC — por exemplo, identificando outros artefatos relacionados ao endereço IP suspeito, como comunicações de rede suspeitas ou processos incomuns — as equipes de segurança podem começar a desenvolver um quadro detalhado de um incidente de segurança. Esse contexto pode ajudar as equipes a detectar incidentes mais rapidamente e adotar uma abordagem mais informada em sua resposta.

### O poder do crowdsourcing

Crowdsourcing é a prática de reunir informações por meio de entrada e colaboração pública. Plataformas de inteligência de ameaças usam crowdsourcing para coletar informações da comunidade global de segurança cibernética. Tradicionalmente, a resposta a incidentes de uma organização era realizada de forma isolada. Uma equipe de segurança recebia e analisava um alerta e, em seguida, trabalhava para remediá-lo sem informações adicionais sobre como abordá-lo. Sem crowdsourcing, os atacantes podem executar os mesmos ataques contra várias organizações.

Com o crowdsourcing, as organizações aproveitam o conhecimento de milhões de outros profissionais de cibersegurança, incluindo fornecedores de produtos de segurança, agências governamentais, provedores de nuvem e muito mais. Isso permite que pessoas e organizações da comunidade global de cibersegurança compartilhem e acessem abertamente uma coleção de dados de inteligência de ameaças, o que ajuda a melhorar continuamente as tecnologias e metodologias de detecção.

Exemplos de organizações de compartilhamento de informações incluem os Centros de Análise e Compartilhamento de Informações (ISACs), que se concentram em coletar e compartilhar inteligência de ameaças específicas de setores para empresas de indústrias específicas, como energia, saúde e outras. A inteligência de código aberto (OSINT) é a coleta e análise de informações de fontes públicas para gerar inteligência utilizável, sendo também usada para reunir informações relacionadas a atores de ameaças, vulnerabilidades e muito mais.

[Original no Notion](https://app.notion.com/p/1c3b843c69aa8104b2b3d717e49918d9)
