---
tipo: curso
notion_id: 1c3b843c69aa812ea896dcd13d9d3778
fonte_url: https://app.notion.com/p/1c3b843c69aa812ea896dcd13d9d3778
titulo_original: Subdomains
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
ultima_edicao_origem: '2025-03-27T17:41:51.994Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- tema/protocolos-de-rede
- tecnologia/dns
- estudo/aula
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/Information Gathering - Web Edition/Info Gathering Notes/Subdomains 1c3b843c69aa812ea896dcd13d9d3778.md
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
# Subdomains

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#Information Gathering - Web Edition|Bug Bounty Course]]

Tags: DNS
Página: 6

### Exploração de Registros DNS e Subdomínios

Ao explorar registros DNS, temos focado principalmente no domínio principal (por exemplo, example.com) e suas informações associadas. No entanto, abaixo da superfície deste domínio principal reside uma potencial rede de subdomínios. Estes subdomínios são extensões do domínio principal, frequentemente criados para organizar e separar diferentes seções ou funcionalidades de um site. Por exemplo, uma empresa pode usar blog.example.com para seu blog, shop.example.com para sua loja online, ou mail.example.com para seus serviços de e-mail.

### Por que isso é importante para o reconhecimento web?

Os subdomínios frequentemente hospedam informações e recursos valiosos que não estão diretamente vinculados ao site principal. Isso pode incluir:

- **Ambientes de Desenvolvimento e Staging**: Empresas frequentemente usam subdomínios para testar novos recursos ou atualizações antes de implantá-los no site principal. Devido a medidas de segurança relaxadas, esses ambientes às vezes contêm vulnerabilidades ou expõem informações sensíveis.
- **Portais de Login Ocultos**: Subdomínios podem hospedar painéis administrativos ou outras páginas de login que não são destinadas a serem acessíveis publicamente. Atacantes em busca de acesso não autorizado podem considerá-los como alvos atraentes.
- **Aplicações Legadas**: Aplicações web mais antigas e esquecidas podem residir em subdomínios, potencialmente contendo software desatualizado com vulnerabilidades conhecidas.
- **Informações Sensíveis**: Subdomínios podem inadvertidamente expor documentos confidenciais, dados internos ou arquivos de configuração que poderiam ser valiosos para atacantes.

### Enumeração de Subdomínios

A enumeração de subdomínios é o processo de identificar sistematicamente e listar esses subdomínios. Do ponto de vista DNS, os subdomínios são geralmente representados por registros A (ou AAAA para IPv6), que mapeiam o nome do subdomínio para seu endereço IP correspondente. Além disso, registros CNAME podem ser usados para criar aliases para subdomínios, apontando-os para outros domínios ou subdomínios. Existem duas abordagens principais para a enumeração de subdomínios:

### 1. Enumeração Ativa de Subdomínios

Isso envolve interagir diretamente com os servidores DNS do domínio-alvo para descobrir subdomínios. Um método é tentar uma transferência de zona DNS, onde um servidor mal configurado pode inadvertidamente vazar uma lista completa de subdomínios. No entanto, devido a medidas de segurança mais rigorosas, isso raramente é bem-sucedido.

Uma técnica ativa mais comum é a enumeração por força bruta, que envolve testar sistematicamente uma lista de nomes potenciais de subdomínio contra o domínio-alvo. Ferramentas como dnsenum, ffuf e gobuster podem automatizar esse processo, usando wordlists de nomes comuns de subdomínios ou listas geradas sob medida com base em padrões específicos.

### 2. Enumeração Passiva de Subdomínios

Isso depende de fontes externas de informações para descobrir subdomínios sem consultar diretamente os servidores DNS do alvo. Um recurso valioso são os logs de Transparência de Certificados (CT), repositórios públicos de certificados SSL/TLS. Esses certificados frequentemente incluem uma lista de subdomínios associados em seus campos Subject Alternative Name (SAN), fornecendo uma mina de ouro de alvos potenciais.

Outra abordagem passiva envolve o uso de motores de busca como Google ou DuckDuckGo. Ao empregar operadores de busca especializados (por exemplo, site:), é possível filtrar resultados para mostrar apenas subdomínios relacionados ao domínio-alvo.

Além disso, vários bancos de dados e ferramentas online agregam dados DNS de múltiplas fontes, permitindo pesquisar subdomínios sem interagir diretamente com o alvo.

Cada um desses métodos tem suas vantagens e desvantagens. A enumeração ativa oferece mais controle e potencial para descoberta abrangente, mas pode ser mais detectável. A enumeração passiva é mais furtiva, mas pode não descobrir todos os subdomínios existentes. Combinar ambas as abordagens proporciona uma estratégia de enumeração de subdomínios mais completa e eficaz.
