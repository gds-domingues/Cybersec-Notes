---
tipo: curso
notion_id: 1c3b843c69aa817f98aee4966efe37a1
fonte_url: https://app.notion.com/p/1c3b843c69aa817f98aee4966efe37a1
titulo_original: Fingerprinting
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
- Fingerprinting
ultima_edicao_origem: '2025-03-27T17:41:51.994Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/seguranca-web
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/Information Gathering - Web Edition/Info Gathering Notes/Fingerprinting 1c3b843c69aa817f98aee4966efe37a1.md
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
# Fingerprinting

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#Information Gathering - Web Edition|Bug Bounty Course]]

Tags: Fingerprinting
Página: 11

### Fingerprinting: Revelando os Detalhes Técnicos dos Sites

Fingerprinting concentra-se em extrair detalhes técnicos sobre as tecnologias que impulsionam um site ou aplicativo web. Similar a como uma impressão digital identifica única uma pessoa, as assinaturas digitais de servidores web, sistemas operacionais e componentes de software podem revelar informações críticas sobre a infraestrutura de um alvo e potenciais vulnerabilidades de segurança. Esse conhecimento capacita os atacantes a direcionar ataques e explorar vulnerabilidades específicas das tecnologias identificadas.

### Papel do Fingerprinting na Reconhecimento Web

O Fingerprinting é fundamental para o reconhecimento web por várias razões:

- **Ataques Direcionados**: Ao conhecer as tecnologias específicas em uso, os atacantes podem focar seus esforços em exploits e vulnerabilidades conhecidas desses sistemas, aumentando significativamente as chances de comprometimento bem-sucedido.
- **Identificação de Configurações Incorretas**: Fingerprinting pode expor software mal configurado ou desatualizado, configurações padrão ou outras fraquezas que podem não ser evidentes por métodos de reconhecimento alternativos.
- **Priorização de Alvos**: Quando confrontado com múltiplos alvos potenciais, o Fingerprinting ajuda a priorizar esforços identificando sistemas mais vulneráveis ou que possuam informações valiosas.
- **Construção de um Perfil Abrangente**: Combinando dados de fingerprinting com outras descobertas de reconhecimento, cria-se uma visão holística da infraestrutura do alvo, auxiliando na compreensão do seu estado geral de segurança e potenciais vetores de ataque.

### Técnicas de Fingerprinting

Existem várias técnicas usadas para fingerprinting de servidores web e tecnologias:

- **Banner Grabbing**: Envolve analisar os banners apresentados por servidores web e outros serviços, revelando o software do servidor, números de versão e outros detalhes.
- **Análise de Cabeçalhos HTTP**: Os cabeçalhos HTTP transmitidos com cada solicitação e resposta de página web contêm uma riqueza de informações. Por exemplo, o cabeçalho Server normalmente revela o software do servidor web.
- **Sondagem por Respostas Específicas**: Enviar solicitações especialmente elaboradas ao alvo pode revelar respostas únicas que indicam tecnologias ou versões específicas.
- **Análise de Conteúdo da Página**: O conteúdo de uma página web, incluindo sua estrutura, scripts e outros elementos, frequentemente fornece pistas sobre as tecnologias subjacentes.

### Ferramentas de Fingerprinting

Diversas ferramentas automatizam o processo de fingerprinting, combinando várias técnicas para identificar servidores web, sistemas operacionais, sistemas de gerenciamento de conteúdo e outras tecnologias:

| Ferramenta | Descrição | Recursos |
| --- | --- | --- |
| Wappalyzer | Extensão de navegador e serviço online para perfil de tecnologia de website. | Identifica uma ampla gama de tecnologias web, incluindo CMSs, frameworks, ferramentas de análise, e mais. |
| BuiltWith | Profiler de tecnologia web que fornece relatórios detalhados sobre o stack tecnológico de um website. | Oferece planos gratuitos e pagos com diferentes níveis de detalhe. |
| WhatWeb | Ferramenta de linha de comando para fingerprinting de websites. | Usa um vasto banco de dados de assinaturas para identificar várias tecnologias web. |
| Nmap | Scanner de rede versátil que pode ser usado para várias tarefas de reconhecimento, incluindo fingerprinting de serviços e sistemas operacionais. | Pode ser utilizado com scripts (NSE) para realizar fingerprinting mais especializado. |
| Netcraft | Oferece uma variedade de serviços de segurança web, incluindo fingerprinting de websites e relatórios de segurança. | Fornece relatórios detalhados sobre a tecnologia do website, provedor de hospedagem e postura de segurança. |
| wafw00f | Ferramenta de linha de comando projetada especificamente para identificar Firewalls de Aplicação Web (WAFs). | Ajuda a determinar se um WAF está presente e, caso positivo, seu tipo e configuração. |

### Exemplo de Fingerprinting em inlanefreight.com

Vamos aplicar nosso conhecimento de fingerprinting para descobrir a "impressão digital digital" do nosso host dedicado, inlanefreight.com. Vamos utilizar técnicas manuais e automatizadas para coletar informações sobre seu servidor web, tecnologias e vulnerabilidades potenciais.

### Banner Grabbing

Nosso primeiro passo é obter informações diretamente do servidor web. Podemos fazer isso usando o comando curl com a flag `-I` (ou `--head`) para buscar apenas os cabeçalhos HTTP, não o conteúdo completo da página.

```bash
curl -I inlanefreight.com
```

Isso nos dará o banner do servidor, revelando o software e a versão:

```
HTTP/1.1 301 Moved Permanently
Date: Fri, 31 May 2024 12:07:44 GMT
Server: Apache/2.4.41 (Ubuntu)
Location: https://inlanefreight.com/
Content-Type: text/html; charset=iso-8859-1
```

Neste caso, vemos que inlanefreight.com está rodando Apache/2.4.41, especificamente na versão Ubuntu.

```bash
curl -I https://inlanefreight.com
```

Ao acessar o HTTPS, obtemos mais informações, incluindo o redirecionamento para [https://www.inlanefreight.com/](https://www.inlanefreight.com/) e a presença do WordPress.

```
HTTP/1.1 301 Moved Permanently
Date: Fri, 31 May 2024 12:12:12 GMT
Server: Apache/2.4.41 (Ubuntu)
X-Redirect-By: WordPress
Location: https://www.inlanefreight.com/
Content-Type: text/html; charset=UTF-8
```

Ao acessar [https://www.inlanefreight.com](https://www.inlanefreight.com/), confirmamos que o site utiliza WordPress.

### Wafw00f

Antes de prosseguir com o fingerprinting, é crucial determinar se inlanefreight.com emprega um WAF (Firewall de Aplicação Web), pois isso pode interferir em nossas sondagens ou potencialmente bloquear nossas solicitações.

Para detectar a presença de um WAF, utilizaremos a ferramenta wafw00f:

```bash
pip3 install git+https://github.com/EnableSecurity/wafw00f
wafw00f inlanefreight.com
```

O scan com wafw00f revela que o site está protegido pelo Wordfence WAF.

### Nikto

Nikto é um poderoso scanner de servidor web de código aberto que também possui capacidades de fingerprinting. Para escanear inlanefreight.com usando Nikto:

```bash
nikto -h inlanefreight.com -Tuning b
```

Isso iniciará uma série de testes para identificar software desatualizado, arquivos ou configurações inseguras e outros riscos de segurança potenciais.

Espero que este guia sobre fingerprinting seja útil para entender como identificar tecnologias em websites e como usar ferramentas para investigar infraestruturas web em busca de vulnerabilidades potenciais.
