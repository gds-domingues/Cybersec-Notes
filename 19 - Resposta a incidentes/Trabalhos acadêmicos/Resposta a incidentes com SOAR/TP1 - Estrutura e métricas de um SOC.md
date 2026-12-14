---
tipo: trabalho-academico
titulo_original: Resposta a Inicdentes SOAR
arquivo_origem: 99 - Anexos/Resposta_a_Inicdentes_SOAR.zip
sha256_origem: ee64b8f3310e9be4754dc8b541d78d077036efd2b3c87c94428c3d564130998a
estado_documento: material-importado
quantidade_arquivos: 1
areas_relacionadas:
- area/blue-team-e-operacoes-de-seguranca
tags:
- area/resposta-a-incidentes
- tipo/trabalho-academico
- origem/anexo
- tecnologia/siem
- estudo/trabalho
- tema/operacoes-de-soc
classificacao_revisada: true
cobertura_conteudo: completa
responsavel: gds_area_19
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Cotejar a conversão com o ZIP/PDF original e verificar se tabelas, figuras, código e entregáveis foram preservados.
id_pratica: gds-19-37bc06d257
titulo_pratica: Estrutura e métricas de um SOC
origem_pratica: Proposta de estudo adaptada do material acadêmico. Consulte o enunciado original para os requisitos e critérios oficiais.
competencias_importadas:
- area/resposta-a-incidentes
- area/blue-team-e-operacoes-de-seguranca
- area/engenharia-de-deteccao-e-threat-hunting
- area/inteligencia-de-ameacas-e-osint
- area/forense-digital
- tema/siem
- tema/ids-ips
- tema/soar
- tema/dfir
- tema/threat-intelligence
competencias:
- Planejar operações
- Definir indicadores
pre_requisitos:
- Organização de equipes
- Gestão de incidentes
entrega_esperada: Carta de serviços para um SOC fictício com papéis, cobertura e metas.
criterios_avaliacao:
- Delimita o escopo de atendimento e os encaminhamentos externos.
- Define fórmula e fonte para cada indicador proposto.
papel_estudo: trabalho
disciplina: Resposta a incidentes com SOAR
etapa: TP1
temas_anteriores:
- tema/ids-ips
- tema/soar
- tema/dfir
- tema/inteligencia-de-ameacas
areas_importadas:
- area/resposta-a-incidentes
- area/blue-team-e-operacoes-de-seguranca
- area/engenharia-de-deteccao-e-threat-hunting
- area/inteligencia-de-ameacas-e-osint
- area/forense-digital
areas_de_origem:
- 15 - Blue Team e operações de segurança
area_principal: 19 - Resposta a incidentes
ordem_etapa: 10
---
# Resposta a incidentes com SOAR · TP1 - Estrutura e métricas de um SOC

[[00 - Início e mapas/Faculdade/Disciplina - Resposta a incidentes com SOAR|Resposta a incidentes com SOAR]]  ·  [[19 - Resposta a incidentes/Trabalhos acadêmicos/Resposta a incidentes com SOAR/Mapas/Mapa mental - TP1 - Estrutura e métricas de um SOC|Mapa mental]]

Pacote original: [[99 - Anexos/Resposta_a_Inicdentes_SOAR.zip]]. Arquivos internos: 1. SHA-256: ee64b8f3310e9be4754dc8b541d78d077036efd2b3c87c94428c3d564130998a.

## Mapas relacionados

- Área principal · [[19 - Resposta a incidentes/Mapa - Resposta a incidentes|Resposta a incidentes]]
- Conexões · [[15 - Blue Team e operações de segurança/Mapa - Blue Team e operações de segurança|Blue Team e operações de segurança]]

Os originais extraídos estão sob 99 - Anexos/Extraídos/Resposta_a_Inicdentes_SOAR. Binários não foram executados.

## Arquivos

- main.tex → 99 - Anexos/Extraídos/Resposta_a_Inicdentes_SOAR/main.tex (8761 bytes, SHA-256 355d4b817640592e25d8e9510221469617cd366743a13b0afdb47459a24b3091)

## main.tex

\titleGM % Título gerado pelo comando personalizado
 % Geração automática do índice

## Parte 1 -- Fundamentos e Estrutura de um SOC

### Definição de um SOC

Um *Security Operations Center* (SOC) é uma unidade organizacional dedicada ao monitoramento contínuo, detecção, análise e resposta a incidentes de segurança da informação. Seu propósito é assegurar a proteção dos ativos digitais da organização, mantendo os princípios de confidencialidade, integridade e disponibilidade da informação.

O SOC atua como um núcleo centralizado de correlação de eventos, investigação de alertas e coordenação de respostas, integrando profissionais especializados, processos formalizados e tecnologias de segurança para a gestão eficiente de riscos cibernéticos.

### Problemas mitigados por um SOC

A adoção de um SOC contribui diretamente para a mitigação de diversos desafios recorrentes em ambientes corporativos, incluindo:

    
- Ausência de visibilidade centralizada sobre eventos de segurança;
    
- Dificuldade na detecção tempestiva de atividades maliciosas;
    
- Excesso de alertas sem mecanismos adequados de priorização;
    
- Respostas inconsistentes ou tardias a incidentes;
    
- Falta de padronização nos processos de investigação e resposta;
    
- Limitações na rastreabilidade, auditoria e histórico de incidentes;
    
- Dependência excessiva de ações manuais e reativas.

### Pilares estruturais de um SOC

A efetividade de um SOC está fundamentada em três pilares essenciais:

    
- **Pessoas**: analistas de segurança distribuídos em níveis operacionais (N1, N2 e N3), especialistas em resposta a incidentes, profissionais de gestão e responsáveis pela governança de segurança.
    
- **Processos**: procedimentos formalizados para triagem, investigação, escalonamento, contenção, erradicação, recuperação e lições aprendidas.
    
- **Tecnologias**: plataformas e ferramentas voltadas à detecção, correlação, automação e resposta, tais como SIEM, SOAR, EDR, IDS/IPS, soluções de Threat Intelligence e sistemas de gerenciamento de casos.

O alinhamento adequado entre esses pilares é determinante para a maturidade operacional e a eficiência do SOC.

### Modelos de operação de um SOC

Os SOCs podem ser estruturados de acordo com diferentes modelos operacionais, conforme as necessidades e capacidades da organização:

    
- **SOC Interno**: operado integralmente pela própria organização, oferecendo maior controle sobre processos e dados, porém demandando investimentos elevados em infraestrutura e capacitação.
    
- **SOC Terceirizado**: operado por um provedor especializado, reduzindo custos iniciais e tempo de implantação, com menor controle direto sobre as operações.
    
- **SOC Híbrido**: combina recursos internos e externos, equilibrando controle estratégico, flexibilidade operacional e eficiência de custos.

## Parte 2 -- Planejamento de um SOC Fictício

### Caracterização da organização

Para fins deste trabalho, foi considerada uma organização fictícia do setor financeiro, denominada *FinSecure Corp*, atuante em serviços de pagamentos digitais e custódia de ativos financeiros.

### Missão e visão do SOC

**Missão**: Proteger os ativos digitais da organização por meio de monitoramento contínuo, resposta estruturada a incidentes e aprimoramento contínuo da postura de segurança.

**Visão**: Alcançar um nível elevado de maturidade em operações de segurança, com foco em prevenção, automação e uso estratégico de inteligência de ameaças.

### Escopo de atuação

O escopo de atuação do SOC proposto compreende:

    
- Monitoramento de servidores, endpoints e aplicações críticas;
    
- Análise de logs de sistemas, redes e autenticação;
    
- Detecção e resposta a incidentes de malware, phishing, vazamento de dados e acessos não autorizados;
    
- Integração com fontes internas e externas de Threat Intelligence.

Atividades administrativas de TI e suporte ao usuário final não fazem parte do escopo do SOC.

### Perfis profissionais envolvidos

center
tabular|l|p8cm|
\hline
**Perfil** & **Responsabilidades** 

\hline
Analista de Segurança Nível 1 & Triagem inicial, categorização e priorização de alertas 

\hline
Analista de Segurança Nível 2 & Investigação aprofundada, correlação de eventos e análise de contexto 

\hline
Analista de Segurança Nível 3 & Resposta avançada, contenção, erradicação e apoio forense 

\hline
Gestão do SOC & Governança, métricas de desempenho e melhoria contínua 

\hline
tabular
center

### Tecnologias e ferramentas adotadas

    
- Plataforma SIEM para coleta e correlação de eventos;
    
- TheHive para gerenciamento de incidentes e casos;
    
- Cortex para automação, análise e resposta;
    
- MISP para compartilhamento e enriquecimento de Threat Intelligence;
    
- Soluções EDR e IDS/IPS para detecção de ameaças.

### Modelo operacional

Foi adotado o modelo operacional híbrido, combinando uma equipe interna responsável pelas decisões estratégicas com suporte especializado externo para demandas específicas ou de alta complexidade.

### Indicadores de desempenho (KPIs)

Os principais indicadores definidos para avaliação do desempenho do SOC incluem:

    
- *Mean Time to Acknowledge* (MTTA);
    
- *Mean Time to Respond* (MTTR);
    
- Taxa de falsos positivos;
    
- Volume de incidentes resolvidos por nível de analista;
    
- Disponibilidade das ferramentas de monitoramento e resposta.

## Parte 3 -- Instalação do TheHive

A instalação do TheHive foi realizada em ambiente de laboratório conforme orientações previamente estabelecidas. Todos os serviços necessários à operação da plataforma foram devidamente configurados e integrados, assegurando o funcionamento adequado da aplicação.

Após a conclusão da instalação, a interface web do TheHive foi acessada com sucesso por meio de navegador, validando a disponibilidade e operacionalidade do ambiente.

## Parte 4 -- Validação e Registro

Foram analisados os logs da aplicação e dos serviços dependentes, não sendo identificados erros críticos de execução. O acesso à interface web foi realizado com sucesso e permitiu a exploração dos menus iniciais, incluindo funcionalidades de criação de casos, tarefas, observáveis e configurações iniciais.

Os principais comandos e procedimentos executados durante a instalação e validação foram registrados, assim como eventuais ajustes necessários para a estabilização do ambiente, conforme boas práticas recomendadas pela documentação oficial do TheHive.
