---
tipo: mapa-mental
representa: 08 - Segurança de aplicações e produtos/Trabalhos acadêmicos/Auditoria de aplicações web/AT - Auditoria web e reteste de controles.md
origem_mapa: manual
tipo_mapa: trabalho
tags:
- area/seguranca-de-aplicacoes-e-produtos
- tipo/mapa-mental
- estudo/mapa-trabalho
- tema/auditoria-e-conformidade
- tema/seguranca-web
cobertura_conteudo: completa
responsavel: gds_area_08
estado_pendencia: sem_pendencias_identificadas
pendencias: []
papel_estudo: mapa-trabalho
disciplina: Auditoria de aplicações web
etapa: AT
pratica_relacionada: gds-08-bf50e15a78
areas_relacionadas:
- area/gestao-de-vulnerabilidades-e-exposicao
areas_de_origem:
- 12 - Gestão de vulnerabilidades e exposição
area_principal: 08 - Segurança de aplicações e produtos
ordem_etapa: 90
---
# Mapa mental - AT - Auditoria web e reteste de controles

[[00 - Início e mapas/Faculdade/Disciplina - Auditoria de aplicações web|Auditoria de aplicações web]]  ·  [[08 - Segurança de aplicações e produtos/Trabalhos acadêmicos/Auditoria de aplicações web/AT - Auditoria web e reteste de controles|Trabalho completo]]

## Nota completa
- [[08 - Segurança de aplicações e produtos/Trabalhos acadêmicos/Auditoria de aplicações web/AT - Auditoria web e reteste de controles|Abrir trabalho]]
## Pasta principal
- [[Mapa - Segurança de aplicações e produtos]]
## Mapas relacionados
## Arquivos
## main.tex
## Parte 1 — Reteste Consolidado
## Reteste TP1 — Ambiente e Reconhecimento
## reteste\_ambiente.txt
## Validação do Ambiente
## Verificação do Container
## Validação do Serviço HTTP
## Validação do Proxy OWASP ZAP
## reteste\_crawling.txt
## Reconhecimento com OWASP ZAP Spider
## Resultado do Crawling
## Classificação dos Recursos
## Superfície de Ataque Identificada
## Resumo do ZAP Spider
## flag\_reteste\_tp1.txt
## Síntese dos Resultados do Reteste TP1
## Reteste TP2 — Vulnerabilidades Web
## reteste\_scan.txt
## Varredura com OWASP ZAP Active Scan
## Resultados do Active Scan
## Vulnerabilidade 1 — SQL Injection
## Vulnerabilidade 2 — Cross-Site Scripting Refletido
## Outros Alertas Identificados
## Resumo da Varredura
## reteste\_exploracao.txt
## Confirmação Manual da Vulnerabilidade
## Payload Utilizado
## Resposta Obtida
## Comparação entre Requisição Legítima e Manipulada
## Evidência da Exploração
## Análise do Impacto
## Correlação entre ZAP e Burp Suite
## flag\_reteste\_tp2.txt
## Síntese dos Resultados do Reteste TP2
## Reteste TP3 — Sessão e Autenticação
## reteste\_cookies.txt
## Identificação dos Cookies
## Análise do Cabeçalho Set-Cookie
## Análise do Cookie security
## Resultado da Análise dos Cookies
## reteste\_sessao.txt
## Teste de Persistência após Logout
## Execução do Logout
## Reutilização do Identificador Antigo
## Resultado do Teste de Persistência
## reteste\_autenticacao.txt
## Avaliação dos Controles de Autorização
## Manipulação do Identificador
## Confirmação da Falha de Autorização
## Causa Técnica
## Impacto
## Classificação do Achado
## flag\_reteste\_tp3.txt
## Síntese dos Resultados do Reteste TP3
## Parte 2 --- Novas Competências
## Atividade 1 --- Controles de Autorização
## perfis\_usuario.txt
## Mapeamento dos Perfis de Usuário
## acesso\_indevido.txt
## Teste de Acesso a Recurso Restrito
## Evidência Obtida
## escalonamento\_privilegios.txt
## Escalonamento Horizontal de Privilégios
## Escalonamento Vertical de Privilégios
## Comparação dos Resultados
## inconsistencias\_permissao.txt
## Análise de Permissões entre Interface e API
## Causa Técnica
## Classificação da Vulnerabilidade
## Recomendações de Mitigação
## Síntese dos Resultados da Atividade 1
## flag\_atividade1.txt
## Atividade 2 --- Lógica de Negócio
## fluxos\_negocio.txt
## Mapeamento dos Fluxos Funcionais
## inconsistencias\_logica.txt
## Identificação de Inconsistências de Lógica
## ataque\_logica\_negocio.txt
## Exploração da Falha com Burp Suite Repeater
## Confirmação da Operação
## Fluxo da Exploração
## Evidência da Vulnerabilidade
## impacto\_logica\_negocio.txt
## Avaliação do Impacto
## Possíveis Consequências
## Causa Técnica
## Recomendações de Mitigação
## Síntese dos Resultados da Atividade 2
## flag\_atividade2.txt
## Atividade 3 --- Ataques no Lado do Cliente
## vetores\_cliente.txt
## Identificação dos Vetores de Ataque no Lado do Cliente
## dom\_xss.txt
## Teste de DOM-Based Cross-Site Scripting
## Análise da Requisição e do Fragmento
## Evidência do Comportamento
## Impacto Potencial
## cabecalhos\_seguranca.txt
## Análise dos Cabeçalhos HTTP de Segurança
## Content-Security-Policy
## X-Frame-Options e Clickjacking
## X-Content-Type-Options
## Síntese da Análise dos Cabeçalhos
## zap\_client\_side.txt
## Automação da Análise com OWASP ZAP
## Alertas Identificados
## Correlação entre Análise Manual e Automatizada
## Análise Técnica dos Resultados
## Recomendações de Mitigação
## Síntese dos Resultados da Atividade 3
## flag\_atividade3.txt
## Atividade 4 --- Automações e Extensões
## macro\_burp.txt
## Criação da Macro no Burp Suite
## Requisição Inicial
## Configuração da Macro
## Resultado da Macro
## zap\_developer\_guide.txt
## Análise dos Recursos de Automação do OWASP ZAP
## API do OWASP ZAP
## Scripts do OWASP ZAP
## script\_zap.py
## Desenvolvimento do Script de Automação
## Acesso inicial ao alvo
## Execucao do Spider
## URLs encontradas
## Consulta de alertas
## Parâmetros Utilizados
## resultado\_script\_zap.txt
## Execução do Script
## Alertas Recuperados
## Resultado do Cenário Automatizado
## analise\_automacao.txt
## Análise da Automação Desenvolvida
## Consistência
## Repetibilidade
## Eficiência
## Limitações da Automação
## Aplicação em um Processo de Reteste
## Síntese dos Resultados da Atividade 4
## flag\_atividade4.txt
