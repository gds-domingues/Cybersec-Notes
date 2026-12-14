---
tipo: mapa-mental
representa: 15 - Blue Team e operações de segurança/Trabalhos acadêmicos/Projeto de bloco - Blue Team/AT - Arquitetura integrada de um SOC.md
origem_mapa: manual
tipo_mapa: trabalho
tags:
- area/blue-team-e-operacoes-de-seguranca
- tipo/mapa-mental
- estudo/mapa-trabalho
- tema/operacoes-de-soc
- tema/arquitetura-de-seguranca
cobertura_conteudo: a_revisar
responsavel: gds_area_15
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Confirmar se esta nota deve ser um mapa conceitual ou um índice do trabalho; os títulos listados ainda precisam de relações entre conceitos e propósito pedagógico.
papel_estudo: mapa-trabalho
disciplina: Projeto de bloco - Blue Team
etapa: AT
pratica_relacionada: gds-15-bff1a70144
areas_relacionadas:
- area/arquitetura-e-engenharia-de-seguranca
- area/engenharia-de-deteccao-e-threat-hunting
areas_importadas:
- area/blue-team
areas_de_origem:
- 05 - Arquitetura e engenharia de segurança
- 16 - Engenharia de detecção e threat hunting
area_principal: 15 - Blue Team e operações de segurança
ordem_etapa: 90
---
# Mapa mental - AT - Arquitetura integrada de um SOC

[[00 - Início e mapas/Faculdade/Disciplina - Projeto de bloco - Blue Team|Projeto de bloco - Blue Team]]  ·  [[15 - Blue Team e operações de segurança/Trabalhos acadêmicos/Projeto de bloco - Blue Team/AT - Arquitetura integrada de um SOC|Trabalho completo]]

## Nota completa
- [[15 - Blue Team e operações de segurança/Trabalhos acadêmicos/Projeto de bloco - Blue Team/AT - Arquitetura integrada de um SOC|Abrir trabalho]]
## Pasta principal
- [[Mapa - Blue Team e operações de segurança]]
## Mapas relacionados
## Arquivos
## main.tex
## Introdução
## Parte I -- Configuração do Ambiente de Monitoramento com Snort 3 e Wazuh
## Visão Geral do Ambiente
## Etapa 1 -- Teste Inicial do Snort 3
## Procedimentos
## Resultado Esperado
## Etapa 2 -- Confirmação do Funcionamento do Wazuh
## Procedimentos
## Resultado Esperado
## Etapa 3 -- Verificação da Integração Básica entre Snort e Wazuh
## Procedimentos
## Pontos de Observação
## Etapa 4 -- Provocação e Rastreamento de Evento Conjunto
## Procedimentos
## Resultado Esperado
## Parte II -- Reflexão Estratégica Guiada por Vozes da Comunidade
## Objetivo da Atividade
## Metodologia
## Reconhecimento do Trabalho de Blue Team
## Primeiros Passos em uma SMB com Infraestrutura Primitiva
## Prioridades Iniciais
## Definição de Blue Team
## Elemento Fundamental para Construção de uma Rede Segura
## Aspectos Relacionados à Visibilidade
## Reflexão a partir de Marcus J. Carey
## Aprendizado Pessoal e Aplicação Futura
## Parte III -- Criação de Regras, Simulação de Ataques e Resposta a Incidentes
## Etapa 1 -- Criação de Regras Personalizadas no Snort 3
## Procedimentos
## Exemplos de Regras Criadas
## Resultado Esperado
## Etapa 2 -- Simulação de Eventos no Ambiente
## Simulações Realizadas
## Validação
## Etapa 3 -- Confirmação dos Alertas no Wazuh
## Procedimentos
## Elementos de Análise
## Etapa 4 -- Ativação de Respostas no Wazuh
## Resposta Automática (Active Response)
## Resposta Manual Simulada
## Integração Snort e Wazuh: Detecção, Alerta e Resposta
## Parte IV -- Integração de Alertas com MISP e Planejamento de Automação
## Etapa 1 -- Integração de Regras com Snort 3
## Criação da Regra Customizada
## Validação da Regra
## Análise para Uso como IoC
## Etapa 2 -- Integração entre Simulações de Ataque e Alertas no Wazuh
## Simulação de Ataque
## Registro e Análise no Wazuh
## Etapa 3 -- Interação com o MISP
## Criação de Evento no MISP
## Inserção de Atributos (IoCs)
## Correlação Manual entre Ferramentas
## Benefícios da Organização no MISP
## Etapa 4 -- Planejamento de Integração Futura entre Ferramentas
## Fluxo Ideal de Integração
## Decisões Passíveis de Automação
## Parte V -- Integração Completa do Ecossistema SOC: Snort, Wazuh, MISP e TheHive
## Etapa 1 -- Integração entre Snort e Wazuh para Coleta de Alertas
## Geração de Alertas no Snort
## Monitoramento dos Logs pelo Wazuh
## Validação da Coleta
## Relação com o TheHive
## Etapa 2 -- Integração entre Wazuh e TheHive para Criação Automática de Casos
## Configuração da Integração
## Geração e Validação do Caso
## Etapa 3 -- Integração entre Inteligência (MISP) e Detecção (Snort)
## Criação de Evento no MISP
## Criação de Regra Snort Baseada em IoC
## Validação do Fluxo
## Etapa 4 -- Integração entre MISP e TheHive para Enriquecimento de Casos
## Configuração da Integração
## Criação de Caso a partir de Evento do MISP
## Validação dos Observáveis
## Benefícios para a Investigação
## Importância da Integração Automática
## Parte VI -- Fluxo Completo de SOC: Integração Automatizada entre Snort, Wazuh, MISP, TheHive e Cortex
## Visão Geral do Fluxo Operacional
## Checklist Inicial de Preparação
## Geração de Alerta no Snort
## Exportação e Monitoramento de Logs
## Validação no Wazuh
## Configuração de Envio de Alertas
## Criação Automática do Caso
## Etapa 3 -- Integração de Inteligência: Enriquecimento com MISP
## Adição de Observáveis
## Consulta ao MISP
## Criação Manual de Evento no MISP (se necessário)
## Etapa 4 -- Integração com Cortex: Execução de Analyzer
## Seleção do Observável
## Execução do Analyzer
## Análise do Resultado
## Etapa 5 -- Encerramento do Ciclo de Resposta
## Documentação das Ações
## Análise de Impacto
## Encerramento do Caso
## Avaliação Final do Fluxo
## Conclusão
## Referências Bibliográficas
