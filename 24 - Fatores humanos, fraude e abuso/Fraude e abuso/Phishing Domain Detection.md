---
tipo: projeto
notion_id: 1c3b843c69aa8105abd2f63666e2da3b
fonte_url: https://app.notion.com/p/1c3b843c69aa8105abd2f63666e2da3b
titulo_original: Phishing Domain Detection
caminho_original:
- GDS Defence
- Conteúdo
- Projetos
- Projetos
tags_originais:
- Python tool
ultima_edicao_origem: '2025-03-27T17:38:26.282Z'
tags:
- area/fatores-humanos-fraude-e-abuso
- tipo/projeto
- github/revisado
- github/codigo
- origem/github
- github/repositorio
- tema/conscientizacao
- github/em-colecao
- origem/gds-defence
- tema/fraude-e-abuso
- tecnologia/python
estado_importacao: integral
cobertura_conteudo: completa
responsavel: gds_area_24
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar tecnicamente conceitos e recomendações de engenharia social/phishing e cotejar com a fonte original para confirmar escopo.
github_id: '844330168'
github_repositorio: Phishing_Domain_Detector
github_conta: gds-domingues
github_url: https://github.com/gds-domingues/Phishing_Domain_Detector
github_fork: false
github_visibilidade: publico
github_branch: main
github_commit: a50ad6c78157cdb7e4a00271a0611283a27ce13f
github_data_commit: '2024-08-19'
github_consulta: '2026-12-13'
github_licenca: MIT
github_linguagem: Python
github_vinculo: codigo_coincidente
github_tema: Prevenção a fraudes
github_recuperado: false
github_colecoes:
- Cybersec-Tools
- Cybersec-Notes
aliases:
- Phishing_Domain_Detector
codigo_github_projeto: Phishing_Domain_Detector
codigo_github_arquivos:
- phishing_detector.py
codigo_github_estado: existente
codigo_github_revisao: a50ad6c78157cdb7e4a00271a0611283a27ce13f
codigo_github_data: '2026-12-13'
github_codigo: existente
github_verificado_em: '2026-12-13'
github_associacao_revisada: true
---
# Phishing Domain Detection

<!-- github-gds -->
## Projeto no GitHub

O projeto descreve a avaliação de sinais associados a domínios potencialmente fraudulentos. A triagem fica mais útil quando cada sinal é documentado junto com as explicações alternativas.

[gds-domingues/Phishing_Domain_Detector](https://github.com/gds-domingues/Phishing_Domain_Detector) · [Documentação da revisão](https://github.com/gds-domingues/Phishing_Domain_Detector/blob/a50ad6c78157cdb7e4a00271a0611283a27ce13f/README.md) · [Revisão a50ad6c7](https://github.com/gds-domingues/Phishing_Domain_Detector/commit/a50ad6c78157cdb7e4a00271a0611283a27ce13f)

Ramo **main** · Commit de **19/08/2024** · Linguagem principal **Python** · Licença **MIT**.

**Revisão da associação em 13/12/2026** · O código completo já aparece na nota e coincide com o arquivo do repositório. O marcador de exemplo no restante da documentação não é a origem do projeto. [[90 - Manutenção/Sincronização GitHub e Obsidian|Ver critérios da comparação]].

Também aparece em [[00 - Início e mapas/Projetos/Ferramentas de Cibersegurança|Cybersec-Tools]] em `Phishing-Domain-Detector` e [[00 - Início e mapas/Projetos/Notas da Faculdade de Segurança da Informação|Cybersec-Notes]] em `Projetos/Phishing-Domain-Detector`. A comparação entre coleções considera os identificadores dos arquivos de código na data da consulta.

### Prática sugerida

Classifique três mensagens fictícias como confiável, inconclusiva ou suspeita. Para cada uma, registre a evidência que poderia alterar a decisão.

**Entrega** · Uma ficha de triagem com sinais, incertezas e confirmação por canal conhecido. Não inclua dados de clientes.

### Conexões para estudar

- **Leitura** · [[24 - Fatores humanos, fraude e abuso/Trabalhos acadêmicos/Engenharia social/TP3 - Autenticidade de mensagens e páginas de acesso|Autenticidade de mensagens e páginas de acesso]]
- **Complemento** · [[24 - Fatores humanos, fraude e abuso/Trabalhos acadêmicos/Engenharia social/AT - Comunicação segura sob pressão|Comunicação segura sob pressão]]
- **Projetos relacionados** · [[27 - Segurança de IA e aprendizado de máquina/Aprendizado de máquina/Machine Learning to detect Malicious URLs|ML-URL]] · [[16 - Engenharia de detecção e threat hunting/Telemetria e logs/Log Analysis|Log-Analyzer]]
- **Simulação fictícia** · [O e-mail da diretoria](https://gds-defence-labs.booships.chatgpt.site/#lab/fraude)

[[00 - Início e mapas/Projetos|Índice de projetos]] · [[00 - Início e mapas/Projetos do GitHub.base|Base do GitHub]] · [[24 - Fatores humanos, fraude e abuso/Mapa - Fatores humanos, fraude e abuso|Mapa da área]] · [[24 - Fatores humanos, fraude e abuso/Fraude e abuso/Mapa mental - Fraude e abuso|Mapa da pasta]]
<!-- fim-github-gds -->

<!-- gds-git:fontes -->
## Código do GitHub

### phishing_detector.py

[`phishing_detector.py`](https://github.com/gds-domingues/Phishing_Domain_Detector/blob/a50ad6c78157cdb7e4a00271a0611283a27ce13f/phishing_detector.py) · `0c310dfc4217`

[[#^gh-5f8dbac61d84a2|Ver o bloco já presente nesta nota]]
<!-- fim-gds-git:fontes -->


<b>Overview</b>

This project aims to detect potential phishing domains by analyzing various characteristics of the domain, such as its registration date and similarity to known legitimate domains. The script uses Python libraries to extract domain information, perform WHOIS lookups, and compare domains to detect suspicious activity.

<b>Features</b>

- <b>Domain Extraction:</b> Extracts the base domain from a given URL.
- <b>WHOIS Lookup:</b> Retrieves domain registration details to check the domain age.
- <b>Similarity Check:</b> Compares the domain with a list of known legitimate domains to detect potential phishing attempts.

<b>Requirements</b>

The project requires the following Python libraries:

- <code>requests</code>
- <code>beautifulsoup4</code>
- <code>tldextract</code>
- <code>python-whois</code>
- <code>fuzzywuzzy</code>

You can install these libraries using <code>pip</code> and the <code>requirements.txt</code> file provided.

<b>Installation</b>

1. <b>Clone the Repository:</b>
   ```txt
   git clone https://github.com/yourusername/phishing-domain-detection.git
   cd phishing-domain-detection

   ```

<b>Install Dependencies:</b>

Make sure you have pip installed. Then run: bash Copy code pip install -r requirements.txt Usage Update the Script: Replace the placeholder URL in phishing\_detection.py with the URL you want to check.

<b>Run the Script:</b>

Execute the script using Python:

bash Copy code python phishing\_detection.py The script will analyze the URL and print whether the domain might be a phishing domain based on its registration date and similarity to known legitimate domains.

<b>Customization</b>

Legitimate Domains: Modify the legit\_domains list in phishing\_detection.py to include more legitimate domains relevant to your needs. Detection Criteria: Adjust thresholds and conditions in the is\_domain\_suspicious and is\_similar\_to\_legit\_domain functions to refine detection accuracy. Contributing Feel free to open issues or submit pull requests if you have suggestions for improvements or fixes.

```py
import tldextract
import whois
from datetime import datetime
from fuzzywuzzy import fuzz

# Define your list of legitimate domains
legit_domains = ['google.com', 'facebook.com', 'twitter.com']

def extract_domain(url):
    """Extract the base domain from a URL."""
    ext = tldextract.extract(url)
    return f"{ext.domain}.{ext.suffix}"

def get_domain_info(domain):
    """Retrieve WHOIS information for a given domain."""
    try:
        w = whois.whois(domain)
        return w
    except Exception as e:
        print(f"Error retrieving WHOIS info for {domain}: {e}")
        return None

def is_domain_suspicious(domain_info):
    """Check if the domain is suspicious based on its registration age."""
    if domain_info and domain_info.creation_date:
        if isinstance(domain_info.creation_date, list):
            creation_date = domain_info.creation_date[0]
        else:
            creation_date = domain_info.creation_date
        age = (datetime.now() - creation_date).days
        return age < 30  # Example threshold for new domains
    return False

def is_similar_to_legit_domain(domain, legit_domains):
    """Check if the domain is similar to any known legitimate domains."""
    for legit in legit_domains:
        similarity = fuzz.ratio(domain, legit)
        if similarity > 80:  # Example threshold for similarity
            return True
    return False

def detect_phishing(url):
    """Detect if a given URL might be a phishing domain."""
    domain = extract_domain(url)
    print(f"Checking domain: {domain}")

    domain_info = get_domain_info(domain)
    
    if is_domain_suspicious(domain_info):
        print(f"[ALERT] {domain} might be a phishing domain: Newly registered")
    
    if is_similar_to_legit_domain(domain, legit_domains):
        print(f"[ALERT] {domain} might be a phishing domain: Similar to legitimate domain")
    
    if not (is_domain_suspicious(domain_info) or is_similar_to_legit_domain(domain, legit_domains)):
        print(f"{domain} seems to be normal.")

# Example usage
if __name__ == "__main__":
    url_to_check = 'http://goog1e.com'  # Replace with the URL you want to check
    detect_phishing(url_to_check)

```

^gh-5f8dbac61d84a2

This Python script is designed to detect potential phishing domains by checking if a given URL is suspicious or similar to well-known legitimate domains. Here’s a breakdown of each part:

1. <b>Imports</b>:
   - <code>tldextract</code>: Used to extract the base domain (e.g., <code>google.com</code>) from a URL.
   - <code>whois</code>: Retrieves WHOIS information, providing domain details like registration date.
   - <code>datetime</code>: Allows for date comparisons, specifically calculating domain age.
   - <code>fuzzywuzzy</code>: Contains functions to measure string similarity, helping to identify domains that look like legitimate ones.
2. <b>Legitimate Domains</b>:
   - A list, <code>legit_domains</code>, holds well-known domains to compare against for similarity checks (e.g., <code>google.com</code>, <code>facebook.com</code>).
3. <b>Functions</b>:
   - <code>extract_domain(url)</code>: Extracts and returns the base domain from a given URL (like <code>google.com</code> from <code>http://www.google.com</code>).
   - <code>get_domain_info(domain)</code>: Uses the <code>whois</code> library to retrieve WHOIS information about a domain. If an error occurs, it returns <code>None</code>.
   - <code>is_domain_suspicious(domain_info)</code>: Checks if a domain’s registration age is suspiciously new (default threshold is less than 30 days).
   - <code>is_similar_to_legit_domain(domain, legit_domains)</code>: Uses fuzzy matching to check if the domain is similar to any in <code>legit_domains</code>, with a similarity threshold of 80%.
   - <code>detect_phishing(url)</code>: Main function to check a URL. It:
     - Extracts the domain.
     - Retrieves WHOIS info and checks if the domain is newly registered.
     - Checks for similarity with legitimate domains.
     - Alerts if the domain meets any phishing criteria.
4. <b>Example Usage</b>:
   - The script runs <code>detect_phishing</code> on a sample URL, <code>http://goog1e.com</code>, which is likely a phishing domain designed to resemble <code>google.com</code>.

The program alerts if the URL:

- Is newly registered (possibly indicating a quick setup for phishing).
- Is similar to a legitimate domain name, which is a common tactic in phishing.

This approach helps identify potential phishing sites based on their registration age and similarity to trusted domains.

## Propriedades no Notion

- **Tags** — ["Python tool"]

Área: [[Mapa - Fatores humanos, fraude e abuso]]. [Original no Notion](https://app.notion.com/p/1c3b843c69aa8105abd2f63666e2da3b)
