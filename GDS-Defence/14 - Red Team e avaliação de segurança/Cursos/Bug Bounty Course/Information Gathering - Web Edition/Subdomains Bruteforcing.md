---
tipo: curso
notion_id: 1c3b843c69aa8108953ef9f94c56787a
fonte_url: https://app.notion.com/p/1c3b843c69aa8108953ef9f94c56787a
titulo_original: Subdomains Bruteforcing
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
- DNS
ultima_edicao_origem: '2025-03-27T17:41:51.993Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- tema/protocolos-de-rede
- tecnologia/dns
- estudo/aula
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/Information Gathering - Web Edition/Info Gathering Notes/Subdomains Bruteforcing 1c3b843c69aa8108953ef9f94c56787a.md
cobertura_conteudo: completa
responsavel: gds_area_14
estado_pendencia: sem_pendencias_identificadas
pendencias: []
papel_estudo: aula
curso: Bug Bounty Course
modulo: Information Gathering - Web Edition
---
# Subdomains Bruteforcing

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#Information Gathering - Web Edition|Bug Bounty Course]]

Tags: DNS
Página: 7

### Enumeração Brute-Force de Subdomínios

A enumeração Brute-Force de Subdomínios é uma técnica poderosa de descoberta ativa de subdomínios que utiliza listas predefinidas de nomes potenciais de subdomínios. Esta abordagem testa sistematicamente esses nomes contra o domínio-alvo para identificar subdomínios válidos. Ao usar wordlists cuidadosamente elaboradas, é possível aumentar significativamente a eficiência e eficácia dos esforços de descoberta de subdomínios.

### O processo se divide em quatro etapas:

1. **Seleção da Wordlist**: O processo começa com a seleção de uma wordlist contendo nomes potenciais de subdomínios. Estas wordlists podem ser:
    - **Gerais**: Contêm uma ampla gama de nomes comuns de subdomínios (por exemplo, dev, staging, blog, mail, admin, test). Esta abordagem é útil quando você não conhece as convenções de nomenclatura do alvo.
    - **Direcionadas**: Focadas em indústrias específicas, tecnologias ou padrões de nomenclatura relevantes para o alvo. Esta abordagem é mais eficiente e reduz as chances de falsos positivos.
    - **Personalizadas**: Você pode criar sua própria wordlist com base em palavras-chave específicas, padrões ou inteligência coletada de outras fontes.
2. **Iteração e Consulta**: Um script ou ferramenta itera através da wordlist, anexando cada palavra ou frase ao domínio principal (por exemplo, example.com) para criar nomes potenciais de subdomínios (por exemplo, dev.example.com, staging.example.com).
3. **Consulta DNS**: Uma consulta DNS é realizada para cada subdomínio potencial para verificar se ele resolve para um endereço IP. Isso é tipicamente feito usando o tipo de registro A ou AAAA.
4. **Filtragem e Validação**: Se um subdomínio resolve com sucesso, ele é adicionado a uma lista de subdomínios válidos. Passos adicionais de validação podem ser realizados para confirmar a existência e funcionalidade do subdomínio (por exemplo, tentando acessá-lo através de um navegador web).

Existem várias ferramentas disponíveis que se destacam na enumeração brute-force:

### Ferramentas de Enumeração de Subdomínios

- **dnsenum**: Ferramenta abrangente de enumeração DNS que suporta ataques de dicionário e brute-force para descobrir subdomínios.
- **fierce**: Ferramenta fácil de usar para descoberta recursiva de subdomínios, com detecção de curingas e interface intuitiva.
- **dnsrecon**: Ferramenta versátil que combina múltiplas técnicas de reconhecimento DNS e oferece formatos de saída personalizáveis.
- **amass**: Ferramenta mantida ativamente focada na descoberta de subdomínios, conhecida por sua integração com outras ferramentas e extensas fontes de dados.
- **assetfinder**: Ferramenta simples, porém eficaz, para encontrar subdomínios usando várias técnicas, ideal para varreduras rápidas e leves.
- **puredns**: Ferramenta poderosa e flexível de brute-forcing DNS, capaz de resolver e filtrar resultados de forma eficaz.

### Exemplo de Uso do dnsenum

O `dnsenum` é uma ferramenta versátil de linha de comando escrita em Perl. É um conjunto de ferramentas abrangente para reconhecimento DNS, fornecendo várias funcionalidades para reunir informações sobre a infraestrutura DNS de um domínio-alvo e subdomínios potenciais. A ferramenta oferece várias funções principais:

- **Enumeração de Registros DNS**: dnsenum pode recuperar vários registros DNS, incluindo A, AAAA, NS, MX e registros TXT, fornecendo uma visão abrangente da configuração DNS do alvo.
- **Tentativas de Transferência de Zona**: A ferramenta tenta automaticamente transferências de zona de servidores de nomes descobertos. Embora a maioria dos servidores seja configurada para evitar transferências de zona não autorizadas, uma tentativa bem-sucedida pode revelar uma riqueza de informações DNS.
- **Brute-Forcing de Subdomínios**: dnsenum suporta a enumeração por brute-force de subdomínios usando uma wordlist. Isso envolve testar sistematicamente nomes potenciais de subdomínios contra o domínio-alvo para identificar os válidos.
- **Scraping do Google**: A ferramenta pode raspar resultados de busca do Google para encontrar subdomínios adicionais que podem não estar listados diretamente nos registros DNS.
- **Reverse Lookup**: dnsenum pode realizar pesquisas de DNS reverso para identificar domínios associados a um determinado endereço IP, potencialmente revelando outros sites hospedados no mesmo servidor.
- **Consultas WHOIS**: A ferramenta também pode realizar consultas WHOIS para reunir informações sobre propriedade de domínio e detalhes de registro.

Vamos ver o `dnsenum` em ação demonstrando como enumerar subdomínios para nosso alvo, inlanefreight.com. Nesta demonstração, usaremos a wordlist subdomains-top1million-5000.txt do SecLists, que contém os 5000 subdomínios mais comuns.

```bash
dnsenum --enum inlanefreight.com -f /usr/share/seclists/Discovery/DNS/subdomains-top1million-5000.txt -r
```

Neste comando:

- `dnsenum --enum inlanefreight.com`: Especificamos o domínio-alvo que queremos enumerar, junto com um atalho para algumas opções de ajuste `-enum`.
- `f /usr/share/seclists/Discovery/DNS/subdomains-top1million-5000.txt`: Indicamos o caminho para a wordlist do SecLists que usaremos para brute-forcing. Ajuste o caminho se sua instalação do SecLists for diferente.
- `r`: Esta opção permite a enumeração recursiva por brute-forcing de subdomínios, ou seja, se dnsenum encontrar um subdomínio, ele tentará então enumerar subdomínios desse subdomínio.

Espero que isso ajude a entender melhor a enumeração de subdomínios e como ferramentas como dnsenum podem ser utilizadas para descobrir subdomínios de forma eficaz.
