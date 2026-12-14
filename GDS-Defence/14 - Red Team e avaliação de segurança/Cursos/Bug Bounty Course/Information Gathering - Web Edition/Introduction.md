---
tipo: curso
notion_id: 1c3b843c69aa812aa809da220069b415
fonte_url: https://app.notion.com/p/1c3b843c69aa812aa809da220069b415
titulo_original: Introduction
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
- Bug Bounty Course
- Bug Bounty Hunter Courses Notes
- Information Gathering - Web Edition
- Info Gathering Notes
tags_originais:
- Introduction
ultima_edicao_origem: '2025-03-27T17:41:51.992Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/seguranca-web
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/Information Gathering - Web Edition/Info Gathering Notes/Introduction 1c3b843c69aa812aa809da220069b415.md
cobertura_conteudo: completa
responsavel: gds_area_14
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
papel_estudo: aula
curso: Bug Bounty Course
modulo: Information Gathering - Web Edition
---
# Introduction

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#Information Gathering - Web Edition|Bug Bounty Course]]

Tags: Introduction
Página: 1

**Reconhecimento Web: Fundamento da Avaliação de Segurança**

Reconhecimento web é a base de uma avaliação de segurança minuciosa. Esse processo envolve coletar informações sobre um site ou aplicação web de maneira sistemática e meticulosa. Pense nisso como a fase preparatória antes de uma análise mais profunda e potencial exploração. Isso constitui uma parte crítica da fase de "Coleta de Informações" do Processo de Teste de Penetração.

![[99 - Anexos/GDS Defence/attachments/bc0e3d1d-b660-475c-abc2-849a4998436b/Untitled.png]]

### Objetivos Principais do Reconhecimento Web

1. **Identificação de Ativos**: Descobrir todos os componentes publicamente acessíveis do alvo, como páginas web, subdomínios, endereços IP e tecnologias utilizadas. Esta etapa fornece uma visão geral abrangente da presença online do alvo.
2. **Descoberta de Informações Ocultas**: Localizar informações sensíveis que possam estar expostas inadvertidamente, incluindo arquivos de backup, arquivos de configuração ou documentação interna. Essas descobertas podem revelar pontos de entrada valiosos para ataques.
3. **Análise da Superfície de Ataque**: Examinar a superfície de ataque do alvo para identificar potenciais vulnerabilidades e fraquezas. Isso envolve avaliar as tecnologias usadas, configurações e possíveis pontos de entrada para exploração.
4. **Coleta de Inteligência**: Coletar informações que podem ser usadas para exploração futura ou ataques de engenharia social. Isso inclui identificar pessoal chave, endereços de email ou padrões de comportamento que podem ser explorados.

Os atacantes utilizam essas informações para adaptar seus ataques, permitindo que eles visem fraquezas específicas e contornem medidas de segurança. Por outro lado, os defensores usam o reconhecimento para identificar e corrigir vulnerabilidades proativamente antes que atores maliciosos possam aproveitá-las.

### Tipos de Reconhecimento

Reconhecimento web engloba duas metodologias fundamentais: reconhecimento ativo e passivo. Cada abordagem oferece vantagens e desafios distintos, e entender suas diferenças é crucial para uma coleta de informações adequada.

### Reconhecimento Ativo

No reconhecimento ativo, o atacante interage diretamente com o sistema alvo para coletar informações. Esta interação pode assumir várias formas:

| Técnica | Descrição | Exemplo | Ferramentas | Risco de Detecção |
| --- | --- | --- | --- | --- |
| Varredura de Portas | Identificação de portas abertas e serviços em execução | Usando Nmap para escanear um servidor web em busca de portas abertas como 80 (HTTP) e 443 (HTTPS) | Nmap, Masscan, Unicornscan | Alto: Interação direta pode acionar IDS e firewalls |
| Varredura de Vulnerabilidades | Probing para vulnerabilidades conhecidas | Executando Nessus contra uma aplicação web para verificar falhas de SQL injection ou XSS | Nessus, OpenVAS, Nikto | Alto: Scanners de vulnerabilidade enviam payloads detectáveis |
| Mapeamento de Rede | Mapeamento da topologia de rede do alvo | Usando traceroute para determinar o caminho dos pacotes até o servidor alvo | Traceroute, Nmap | Médio a Alto: Tráfego de rede excessivo pode levantar suspeitas |
| Captura de Banners | Recuperação de informações de banners de serviços | Conectando-se a um servidor web na porta 80 e examinando o banner HTTP | Netcat, curl | Baixo: Interação mínima, mas pode ser registrada |
| Identificação de SO | Identificação do sistema operacional em execução | Usando Nmap com detecção de SO (-O) para determinar se o alvo está executando Windows ou Linux | Nmap, Xprobe2 | Baixo: Técnicas avançadas podem ser detectadas |
| Enumeração de Serviços | Determinação de versões específicas de serviços | Usando Nmap para detectar a versão do serviço (-sV) como Apache 2.4.50 ou Nginx 1.18.0 | Nmap | Baixo: Pode ser registrada, mas é menos propensa a acionar alertas |
| Spidering da Web | Rastreamento do site alvo | Executando um rastreador web como Burp Suite Spider para mapear a estrutura do site | Burp Suite Spider, OWASP ZAP Spider, Scrapy | Baixo a Médio: Pode ser detectado se o comportamento não for cuidadosamente configurado |

O reconhecimento ativo oferece uma visão direta e muitas vezes mais abrangente da infraestrutura e postura de segurança do alvo, mas também carrega um risco maior de detecção, pois as interações podem acionar alertas ou levantar suspeitas.

### Reconhecimento Passivo

Em contraste, o reconhecimento passivo envolve a coleta de informações sobre o alvo sem interagir diretamente com ele. Isso depende da análise de informações e recursos publicamente disponíveis, como:

| Técnica | Descrição | Exemplo | Ferramentas | Risco de Detecção |
| --- | --- | --- | --- | --- |
| Consultas de Motores de Busca | Utilização de motores de busca para descobrir informações | Pesquisar no Google por "[Nome do Alvo] funcionários" para encontrar informações de funcionários ou perfis sociais | Google, DuckDuckGo, Bing, Shodan | Muito Baixo: Consultas são atividades normais |
| Consultas WHOIS | Consulta a bancos de dados WHOIS para detalhes de registro | Realizar uma consulta WHOIS em um domínio alvo para encontrar o nome do registrante, informações de contato e servidores de nome | Comando whois, serviços de consulta online | Muito Baixo: Consultas são legítimas e não levantam suspeitas |
| Análise de DNS | Análise de registros DNS para identificar subdomínios | Usar dig para enumerar subdomínios de um domínio alvo | dig, nslookup, host, dnsenum, fierce, dnsrecon | Muito Baixo: Consultas DNS são essenciais e não são típicamente suspeitas |
| Análise de Arquivo Web | Exame de snapshots históricos do site do alvo | Usar a Wayback Machine para ver versões passadas de um site alvo | Wayback Machine | Muito Baixo: Acesso a versões arquivadas é uma atividade normal |
| Análise de Mídias Sociais | Coleta de informações de plataformas sociais | Pesquisar no LinkedIn por funcionários de uma organização alvo | LinkedIn, Twitter, Facebook, ferramentas de OSINT | Muito Baixo: Acesso a perfis públicos não é intrusivo |
| Repositórios de Código | Análise de repositórios de código acessíveis publicamente | Pesquisar no GitHub por trechos de código ou repositórios relacionados ao alvo | GitHub, GitLab | Muito Baixo: Repositórios são para acesso público, pesquisa não é suspeita |

O reconhecimento passivo é geralmente considerado mais furtivo e menos propenso a acionar alarmes do que o reconhecimento ativo. No entanto, pode fornecer informações menos abrangentes, pois depende do que já está publicamente acessível.

### Ferramentas e Técnicas Essenciais de Reconhecimento Web

Nesta seção, vamos explorar as ferramentas e técnicas essenciais usadas no reconhecimento web, começando com WHOIS. Entender o protocolo WHOIS fornece um acesso vital às informações sobre registros de domínio, detalhes de propriedade e a infraestrutura digital dos alvos. Esse conhecimento fundamental prepara o terreno para métodos de reconhecimento mais avançados que exploraremos a seguir.
