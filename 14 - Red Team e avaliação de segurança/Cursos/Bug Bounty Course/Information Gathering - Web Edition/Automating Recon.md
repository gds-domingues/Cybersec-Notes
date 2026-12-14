---
tipo: curso
notion_id: 1c3b843c69aa814492dddc22c94346b7
fonte_url: https://app.notion.com/p/1c3b843c69aa814492dddc22c94346b7
titulo_original: Automating Recon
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
- Automating Recon
ultima_edicao_origem: '2025-03-27T17:41:51.993Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/seguranca-web
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/Information Gathering - Web Edition/Info Gathering Notes/Automating Recon 1c3b843c69aa814492dddc22c94346b7.md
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
# Automating Recon

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#Information Gathering - Web Edition|Bug Bounty Course]]

Tags: Automating Recon
Página: 18

### Automatizando a Reconstrução Web

Enquanto a reconstrução manual pode ser eficaz, também pode ser demorada e sujeita a erros humanos. Automatizar tarefas de reconstrução web pode aumentar significativamente a eficiência e a precisão, permitindo que você colete informações em escala e identifique vulnerabilidades potenciais de forma mais rápida.

### Por que Automatizar a Reconstrução?

A automação oferece várias vantagens importantes para a reconstrução web:

- **Eficiência:** Ferramentas automatizadas podem executar tarefas repetitivas muito mais rapidamente do que os humanos, liberando tempo valioso para análise e tomada de decisões.
- **Escalabilidade:** A automação permite escalar esforços de reconstrução para um grande número de alvos ou domínios, descobrindo um escopo mais amplo de informações.
- **Consistência:** Ferramentas automatizadas seguem regras e procedimentos predefinidos, garantindo resultados consistentes e reproduzíveis e minimizando o risco de erros humanos.
- **Cobertura Abrangente:** A automação pode ser programada para realizar uma ampla gama de tarefas de reconstrução, incluindo enumeração DNS, descoberta de subdomínios, crawling web, scan de portas, entre outros, garantindo uma cobertura completa de vetores de ataque potenciais.
- **Integração:** Muitos frameworks de automação permitem integração fácil com outras ferramentas e plataformas, criando um fluxo de trabalho contínuo desde a reconstrução até a avaliação de vulnerabilidades e exploração.

### Frameworks de Reconstrução

Esses frameworks visam fornecer uma suíte completa de ferramentas para reconstrução web:

- **FinalRecon:** Uma ferramenta de reconstrução baseada em Python que oferece uma variedade de módulos para diferentes tarefas, como verificação de certificado SSL, coleta de informações Whois, análise de cabeçalhos e crawling. Sua estrutura modular permite fácil personalização para necessidades específicas.
- **Recon-ng:** Um framework poderoso escrito em Python que oferece uma estrutura modular com vários módulos para diferentes tarefas de reconstrução. Ele pode realizar enumeração DNS, descoberta de subdomínios, scan de portas, crawling web e até explorar vulnerabilidades conhecidas.
- **theHarvester:** Especificamente projetado para coletar endereços de e-mail, subdomínios, hosts, nomes de funcionários, portas abertas e banners de diferentes fontes públicas como motores de busca, servidores de chaves PGP e o banco de dados SHODAN. É uma ferramenta de linha de comando escrita em Python.
- **SpiderFoot:** Uma ferramenta de automação de inteligência de código aberto que se integra com várias fontes de dados para coletar informações sobre um alvo, incluindo endereços IP, nomes de domínio, endereços de e-mail e perfis de redes sociais. Pode realizar consultas DNS, crawling web, scan de portas, entre outras.
- **OSINT Framework:** Uma coleção de várias ferramentas e recursos para coleta de inteligência de código aberto. Abrange uma ampla gama de fontes de informação, incluindo redes sociais, motores de busca, registros públicos, entre outros.

### FinalRecon

FinalRecon oferece uma riqueza de informações de reconstrução:

- **Informações de Cabeçalho:** Revela detalhes do servidor, tecnologias utilizadas e possíveis configurações de segurança.
- **Consulta Whois:** Descobre detalhes de registro de domínio, incluindo informações do registrante e detalhes de contato.
- **Informações de Certificado SSL:** Examina o certificado SSL/TLS quanto à validade, emissão e outros detalhes relevantes.
- **Crawler:** HTML, CSS, JavaScript: Extrai links, recursos e vulnerabilidades potenciais desses arquivos.
- **Links Internos/Externos:** Mapeia a estrutura do website e identifica conexões com outros domínios.
- **Imagens, robots.txt, sitemap.xml:** Coleta informações sobre caminhos permitidos/não permitidos para crawling e estrutura do website.
- **Links em JavaScript, Wayback Machine:** Descobre links ocultos e dados históricos do website.
- **Enumeração DNS:** Consulta mais de 40 tipos de registros DNS, incluindo registros DMARC para avaliação de segurança de e-mail.
- **Enumeração de Subdomínios:** Utiliza várias fontes de dados (crt.sh, AnubisDB, ThreatMiner, CertSpotter, API do Facebook, API do VirusTotal, API do Shodan, API do BeVigil) para descobrir subdomínios.
- **Enumeração de Diretórios:** Suporta wordlists personalizadas e extensões de arquivo para descobrir diretórios e arquivos ocultos.
- **Wayback Machine:** Recupera URLs dos últimos cinco anos para analisar mudanças no website e vulnerabilidades potenciais.

### Instalação Rápida e Fácil:

Para começar, você deve clonar o repositório FinalRecon do GitHub usando o comando `git clone https://github.com/thewhiteh4t/FinalRecon.git`. Isso criará um diretório chamado "FinalRecon" contendo todos os arquivos necessários.

Em seguida, entre no diretório recém-criado com `cd FinalRecon`. Uma vez dentro, instale as dependências Python necessárias com `pip3 install -r requirements.txt`. Isso garante que o FinalRecon tenha todas as bibliotecas e módulos necessários para funcionar corretamente.

Para garantir que o script principal seja executável, altere as permissões do arquivo com `chmod +x ./finalrecon.py`. Isso permite que você execute o script diretamente do seu terminal.

Finalmente, verifique se o FinalRecon está instalado corretamente e obtenha uma visão geral de suas opções disponíveis executando `./finalrecon.py --help`. Isso exibirá uma mensagem de ajuda com detalhes sobre como usar a ferramenta, incluindo os vários módulos e suas respectivas opções.

Por exemplo, se quisermos que o FinalRecon obtenha informações de cabeçalho e execute uma consulta Whois para o site inlanefreight.com, usaríamos as flags correspondentes (`--headers` e `--whois`), assim o comando seria:

```bash
./finalrecon.py --headers --whois --url http://inlanefreight.com
```

Espero que este formato organizado e detalhado sobre a automação da reconstrução web seja útil para você entender melhor como essas ferramentas podem ser aplicadas efetivamente.
