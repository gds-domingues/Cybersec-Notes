---
tipo: curso
notion_id: 1c3b843c69aa812e8175ee7268bdc167
fonte_url: https://app.notion.com/p/1c3b843c69aa812e8175ee7268bdc167
titulo_original: Creepy Crawlies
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
- Crawling
ultima_edicao_origem: '2025-03-27T17:41:51.993Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/seguranca-web
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/Information Gathering - Web Edition/Info Gathering Notes/Creepy Crawlies 1c3b843c69aa812e8175ee7268bdc167.md
cobertura_conteudo: completa
responsavel: gds_area_14
estado_pendencia: sem_pendencias_identificadas
pendencias: []
papel_estudo: aula
curso: Bug Bounty Course
modulo: Information Gathering - Web Edition
---
# Creepy Crawlies

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#Information Gathering - Web Edition|Bug Bounty Course]]

Tags: Crawling
Página: 15

### Explorando Ferramentas de Web Crawling

O web crawling é vasto e intricado, mas você não precisa embarcar nessa jornada sozinho. Uma infinidade de ferramentas de web crawling está disponível para ajudá-lo, cada uma com suas próprias forças e especialidades. Essas ferramentas automatizam o processo de crawling, tornando-o mais rápido e eficiente, permitindo que você se concentre na análise dos dados extraídos.

### Principais Ferramentas de Web Crawling

- **Burp Suite Spider:** Burp Suite, uma plataforma amplamente usada para testes de aplicações web, inclui um poderoso crawler ativo chamado Spider. O Spider se destaca em mapear aplicações web, identificar conteúdos ocultos e descobrir potenciais vulnerabilidades.
- **OWASP ZAP (Zed Attack Proxy):** ZAP é um scanner de segurança de aplicações web gratuito e de código aberto. Pode ser usado em modos automatizados e manuais e inclui um componente spider para crawlar aplicações web e identificar vulnerabilidades potenciais.
- **Scrapy (Framework em Python):** Scrapy é um framework Python versátil e escalável para construir crawlers web personalizados. Oferece recursos avançados para extrair dados estruturados de websites, lidar com cenários complexos de crawling e automatizar o processamento de dados. Sua flexibilidade o torna ideal para tarefas de reconhecimento personalizado.
- **Apache Nutch (Crawler Escalável):** Nutch é um crawler web de código aberto altamente extensível e escalável escrito em Java. É projetado para lidar com crawls massivos em toda a web ou focar em domínios específicos. Embora exija mais expertise técnica para configuração, seu poder e flexibilidade o tornam um recurso valioso para projetos de reconhecimento em larga escala.

### Práticas Éticas e Responsáveis de Crawling

Adotar práticas éticas e responsáveis de crawling é crucial, independentemente da ferramenta escolhida. Sempre obtenha permissão antes de crawlar um website, especialmente se planeja realizar escaneamentos extensivos ou intrusivos. Esteja atento aos recursos do servidor do website e evite sobrecarregá-los com solicitações excessivas.

### Utilizando Scrapy para Reconhecimento em inlanefreight.com

### Instalação do Scrapy

Antes de começar, certifique-se de ter o Scrapy instalado no seu sistema. Se não tiver, você pode instalá-lo facilmente usando o pip, o instalador de pacotes Python:

```bash
$ pip3 install scrapy
```

Este comando irá baixar e instalar o Scrapy junto com suas dependências, preparando seu ambiente para construir nosso spider.

### ReconSpider

Primeiro, execute este comando no seu terminal para baixar o spider personalizado do Scrapy, ReconSpider, e extrair para o diretório de trabalho atual.

```bash
$ wget -O ReconSpider.zip https://academy.hackthebox.com/storage/modules/144/ReconSpider.v1.2.zip
$ unzip ReconSpider.zip
```

Com os arquivos extraídos, você pode executar o ReconSpider.py usando o seguinte comando:

```bash
$ python3 ReconSpider.py http://inlanefreight.com
```

Substitua inlanefreight.com pelo domínio que você deseja crawlar. O spider irá explorar o alvo e coletar informações valiosas.

### results.json

Após executar o ReconSpider.py, os dados serão salvos em um arquivo JSON, results.json. Este arquivo pode ser explorado usando qualquer editor de texto. Abaixo está a estrutura do arquivo JSON produzido:

```json
jsonCopy code
{
    "emails": [
        "lily.floid@inlanefreight.com",
        "cvs@inlanefreight.com",
        ...
    ],
    "links": [
        "https://www.themeansar.com",
        "https://www.inlanefreight.com/index.php/offices/",
        ...
    ],
    "external_files": [
        "https://www.inlanefreight.com/wp-content/uploads/2020/09/goals.pdf",
        ...
    ],
    "js_files": [
        "https://www.inlanefreight.com/wp-includes/js/jquery/jquery-migrate.min.js?ver=3.3.2",
        ...
    ],
    "form_fields": [],
    "images": [
        "https://www.inlanefreight.com/wp-content/uploads/2021/03/AboutUs_01-1024x810.png",
        ...
    ],
    "videos": [],
    "audio": [],
    "comments": [
        "<!-- #masthead -->",
        ...
    ]
}

```

Cada chave no arquivo JSON representa um tipo diferente de dados extraídos do website-alvo:

- **emails:** Lista de endereços de e-mail encontrados no domínio.
- **links:** Lista de URLs de links encontrados dentro do domínio.
- **external_files:** Lista de URLs de arquivos externos como PDFs.
- **js_files:** Lista de URLs de arquivos JavaScript usados pelo website.
- **form_fields:** Lista de campos de formulário encontrados no domínio (vazio neste exemplo).
- **images:** Lista de URLs de imagens encontradas no domínio.
- **videos:** Lista de URLs de vídeos encontrados no domínio (vazio neste exemplo).
- **audio:** Lista de URLs de arquivos de áudio encontrados no domínio (vazio neste exemplo).
- **comments:** Lista de comentários HTML encontrados no código fonte.

Explorando esta estrutura JSON, você pode obter insights valiosos sobre a arquitetura da aplicação web, conteúdo e pontos de interesse potenciais para investigações adicionais.
