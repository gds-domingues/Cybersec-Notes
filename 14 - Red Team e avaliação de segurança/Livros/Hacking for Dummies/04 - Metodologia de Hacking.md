---
tipo: referência
notion_id: 1c3b843c69aa81c6af1ff2fa0d1d9331
fonte_url: https://app.notion.com/p/1c3b843c69aa81c6af1ff2fa0d1d9331
titulo_original: Metodologia de Hacking
caminho_original:
- GDS Defence
- Conteúdo
- 'Biblioteca '
- Biblioteca
- Hacking for Dummies
- Nova base de dados
tags_originais: []
ultima_edicao_origem: '2025-03-27T17:46:52.321Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/referencia
- origem/gds-defence
- estudo/capitulo
- tema/avaliacoes-e-escopo
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Biblioteca/Biblioteca/Hacking for Dummies/Untitled/Metodologia de Hacking 1c3b843c69aa81c6af1ff2fa0d1d9331.md
cobertura_conteudo: completa
responsavel: gds_area_14
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
papel_estudo: capitulo
obra: Hacking for Dummies
capitulo: 4
ordem_leitura: 8
---
# 04 - Metodologia de Hacking

[[14 - Red Team e avaliação de segurança/Livros/Hacking for Dummies/00 - Índice - Hacking for Dummies|Hacking for Dummies]]  ·  [[14 - Red Team e avaliação de segurança/Livros/Hacking for Dummies/03 - Desenvolvendo seu Plano de Hacking Ético|← Anterior]]  ·  [[14 - Red Team e avaliação de segurança/Livros/Hacking for Dummies/05 - Engenharia Social|Próximo →]]

Capítulo: 4
Parte: 1
Tópico: Construindo a Base para o Hacking Ético

### **Definindo o Cenário**

Este capítulo destaca a importância de ter uma metodologia estruturada para hacking ético. Enquanto ferramentas modernas automatizam várias tarefas, entender o que ocorre “nos bastidores” dos testes é essencial para um processo de hacking ético bem-sucedido. O hacking ético é comparável ao teste beta de software, onde o profissional de segurança analisa cada componente de rede, buscando vulnerabilidades e observando como esses elementos interagem. A diferença entre um hacker ético e um invasor malicioso está nos objetivos e na forma de agir, pois o hacker ético busca corrigir as falhas identificadas, em vez de explorá-las.

---

### **Identificando Informações Públicas**

A primeira fase do hacking ético consiste em ver as informações que estão disponíveis para qualquer um. Esse processo, chamado de "footprinting", envolve o uso da internet para coletar informações públicas da organização. Isso pode incluir:

- Nomes de funcionários, contatos, datas importantes e informações sobre produtos e serviços.
- Informações de registro, como patentes e marcas, e até apresentações ou webcasts públicos.

Essas informações ajudam a construir um perfil detalhado da organização, revelando pontos que podem ser alvos de um ataque.

**Dicas de Pesquisa:**

Ferramentas como Google são extremamente úteis para descobrir dados de documentos e outros arquivos publicamente acessíveis. Isso pode incluir números de telefone, endereços e até arquivos internos que podem estar mal protegidos em servidores públicos.

### **Mapeamento de Rede**

Após a coleta de informações públicas, o próximo passo é mapear a rede interna da organização. Isso permite ao hacker ético entender a estrutura e layout da rede, incluindo:

- Endereços IP e nomes de host.
- Protocolos em execução, portas abertas e serviços disponíveis.

Esse mapeamento pode revelar portas ou serviços abertos que podem ser vulneráveis a exploração.

---

### **Escaneamento de Sistemas**

Uma vez que o mapeamento esteja completo, o escaneamento detalhado dos sistemas é realizado para verificar vulnerabilidades. Isso pode incluir a verificação de modems e portas abertas, além de verificar quais serviços estão ativos em cada sistema. Ferramentas como Nmap são comuns nesse processo e ajudam a identificar o que está exposto ao acesso externo e quais dispositivos estão conectados na rede.

---

### **Avaliação de Vulnerabilidades**

Com os dados de escaneamento em mãos, a avaliação de vulnerabilidades é a próxima etapa. Ferramentas como QualysGuard oferecem uma análise detalhada de quais pontos da rede são mais suscetíveis a ataques. Esta etapa requer conhecimento técnico para interpretar os dados e definir a criticidade de cada vulnerabilidade descoberta.

Esse conhecimento permite que o hacker ético determine os sistemas mais críticos e priorize as correções com base na criticidade das falhas encontradas.

### **Determinação do que está em execução em Portas Abertas**

Após identificar as portas abertas em um sistema, o próximo passo é determinar os serviços e protocolos em execução. As portas abertas revelam informações críticas, como:

- **Protocolos**: IP, IPX, e NetBEUI.
- **Serviços**: Aplicações de e-mail, web, e bancos de dados.
- **Acesso remoto**: Serviços como Windows Terminal Services, pcAnywhere e SSH.
- **VPNs**: PPTP, SSL e IPSec.

Essas informações permitem identificar áreas de potencial exploração. Ferramentas de análise de porta, como Nmap e SuperScan, são essenciais para esta tarefa, pois indicam as portas abertas e os serviços associados.

---

### **Avaliação de Vulnerabilidades**

A partir das portas e serviços identificados, inicia-se a avaliação das vulnerabilidades. Este processo pode ser manual ou automatizado, utilizando ferramentas como **QualysGuard** para identificar as vulnerabilidades específicas. A análise inclui a pesquisa em bancos de dados como:

- **Common Vulnerabilities and Exposures (CVE)** e **US-CERT Vulnerability Notes Database**, que contêm uma lista de vulnerabilidades conhecidas para correlação com os sistemas testados.

Ferramentas automatizadas agilizam o processo, mas podem perder algumas correlações entre vulnerabilidades, enquanto a avaliação manual permite uma análise detalhada e personalizada.

---

### **Penetração no Sistema**

A fase de penetração testa a extensão das vulnerabilidades descobertas. Os objetivos comuns incluem:

- Obter um prompt de comando remoto.
- Desativar registros ou controles de segurança.
- Realizar captura de teclas e capturas de tela, entre outras atividades.

Ferramentas como **Metasploit** e **CORE IMPACT** ajudam a explorar vulnerabilidades e permitem o controle total do sistema alvo. Em algumas situações, é suficiente demonstrar a existência de vulnerabilidades sem avançar para a exploração completa.

### **Avaliação e Exploração de Vulnerabilidades**

No processo de hacking ético, a avaliação de vulnerabilidades é fundamental após identificar portas e serviços abertos. Aqui, as vulnerabilidades potenciais são analisadas e classificadas para decidir quais são exploráveis de forma segura.

### **Ferramentas para Avaliação de Vulnerabilidades**

Ferramentas como **QualysGuard** e **Nessus** são eficazes para a detecção e análise de vulnerabilidades específicas, permitindo uma visão detalhada dos riscos. Outras ferramentas incluem:

- **SuperScan** para varredura de portas.
- **LANguard** para avaliações detalhadas e coleta de informações do sistema.

Estas ferramentas são especialmente úteis para criar relatórios executivos e técnicos sobre vulnerabilidades e suas medidas de segurança recomendadas.

### **Exploração de Vulnerabilidades**

A exploração consiste em verificar se as vulnerabilidades podem ser usadas para acessar ou controlar o sistema. Ferramentas populares para essa fase incluem:

- **Metasploit**: Automatiza a exploração de várias falhas, gerando shells de comando remotos e demonstrando como uma falha pode ser usada para controle do sistema.
- **CORE IMPACT**: Oferece funcionalidades avançadas para explorar vulnerabilidades, incluindo um fluxo de trabalho estruturado em seis etapas: coleta de informações, ataque e penetração, coleta de informações locais, elevação de privilégios, limpeza e geração de relatórios.

## Perguntas

- **Qual é o objetivo principal da metodologia de hacking?**
    
    Fornecer um processo estruturado para identificar, explorar e documentar vulnerabilidades de forma eficaz e organizada.
    
- **Quais são as fases da metodologia de hacking**
    
    As principais fases incluem coleta de informações, escaneamento, exploração, pós-exploração e documentação.
    
- **Por que a coleta de informações é importante?**
    
    Permite reunir dados essenciais sobre o sistema-alvo, como endereços IP e nomes de domínio, que facilitam os testes.
    
- **O que é um escaneamento de portas?**
    
    É uma técnica para identificar portas abertas em um sistema e determinar quais serviços estão disponíveis para exploração.
    
- **Como a pós-exploração contribui para o hacking ético?**
    
    Verifica se outras vulnerabilidades podem ser exploradas a partir do acesso inicial, simulando o comportamento de um invasor.
