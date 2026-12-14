---
tipo: documentação
tags:
- area/manutencao
- tipo/documentacao
cobertura_conteudo: completa
responsavel: gds_area_90
estado_pendencia: sem_pendencias_identificadas
pendencias: []
---
# Prompt mestre

Crie no meu Obsidian uma base de conhecimento em Segurança da Informação, em português do Brasil. Use o projeto GDS Defence do meu Notion como acervo inicial e a base Suporte UFSCar como referência de navegação. Quero usar a base tanto para estudar uma área do zero quanto para encontrar rapidamente uma tecnologia, vulnerabilidade, controle, investigação ou referência.

## 1. Distribua o acervo por assunto

A regra principal é que cada página importada do GDS Defence deve ficar diretamente na pasta do assunto que ela ensina. Registre a origem no YAML da nota. Evite criar uma pasta “Acervo GDS Defence” ou reproduzir toda a árvore do Notion dentro do vault.

Cada nota deve ter um único arquivo principal. Quando servir a várias áreas, inclua `[[wikilinks]]` nos índices correspondentes. Escolha a pasta pela pergunta que a nota responde. Use estes exemplos para orientar a classificação:

- Uma ficha sobre uma CVE fica em `Inteligência de vulnerabilidades/CVEs`. Uma nota sobre como detectar seus efeitos fica em `Engenharia de detecção` e aponta para a ficha.
- Uma explicação sobre a classe de falha “controle de acesso quebrado” fica em `Segurança de aplicações`. Uma política de revisão periódica de acessos fica em `Identidade e acesso`.
- Uma investigação sobre persistência observada em um incidente fica em `Forense digital` se o foco for a análise de vestígios, ou em `Resposta a incidentes` se o foco for a decisão de contenção.
- Um tutorial de Python sobre manipulação de arquivos fica em `Programação e automação`. Um analisador de logs escrito em Python fica junto ao assunto que ele resolve e recebe a tag `tecnologia/python`.
- Livros, projetos, artigos, aulas e ferramentas também ficam junto ao tema. Use a propriedade `tipo` para reuni-los em catálogos transversais.

## 2. Conecte Notion e Obsidian via MCP

Use o MCP do Notion para ler a página GDS Defence, ID `1c3b843c-69aa-80da-a0bd-d378e47eece7`, incluindo a base `Conteúdo`, suas subpáginas e bases descendentes.

Examine em modo de leitura o vault `Base_Conhecimento_Suporte_Ufscar`. Observe como a página inicial, os índices, as tags e os links ajudam a encontrar uma nota. Adapte as convenções úteis ao novo projeto.

Crie um vault separado chamado `GDS Defence - Segurança da Informação` e configure a integração MCP com o Obsidian para esse destino. Confirme a conexão criando e relendo a nota inicial. Se a configuração depender de uma ação manual, informe o passo específico. Salve este prompt em `90 - Manutenção/Prompt mestre.md`.

## 3. Use uma estrutura ampla que possa crescer

Adote a árvore abaixo como ponto de partida. Os itens após cada pasta indicam subpastas temáticas. Crie as pastas principais e abra as subpastas à medida que houver conteúdo. Mantenha os assuntos previstos no índice da área, mesmo quando ainda forem lacunas. Se o inventário revelar uma disciplina que a árvore não cobre, acrescente-a e registre o critério usado.

| Pasta principal | Subpastas temáticas previstas |
|---|---|
| `00 - Início e mapas` | Comece aqui, mapa geral, trilhas por função, glossário, catálogos por tipo |
| `01 - Fundamentos de segurança` | Princípios de segurança, ativos e ameaças, modelos de confiança, controles, fundamentos de computação |
| `02 - Redes e telecomunicações` | TCP/IP, DNS e roteamento, segmentação, firewalls e proxies, VPN, redes sem fio, telecomunicações |
| `03 - Sistemas e endpoints` | Windows, Linux, macOS, dispositivos móveis, virtualização, hardening, administração segura |
| `04 - Programação e automação` | Linguagens, estruturas de dados, scripting, APIs, Git, testes, revisão de código, automação de tarefas |
| `05 - Arquitetura e engenharia de segurança` | Requisitos, desenho seguro, fronteiras de confiança, modelagem de ameaças, Zero Trust, padrões de arquitetura |
| `06 - Identidade e acesso` | Autenticação, autorização, diretórios, federação, SSO, MFA, PAM, identidades de serviço, ciclo de vida de acessos |
| `07 - Criptografia e confiança digital` | Primitivas, protocolos, PKI, certificados, assinaturas, gestão de chaves, HSM, criptografia pós-quântica |
| `08 - Segurança de aplicações e produtos` | Web, APIs, aplicações móveis e desktop, segurança de memória, lógica de negócio, revisão de segurança, ciclo de vida do produto |
| `09 - Nuvem e plataformas` | AWS, Azure, GCP, SaaS, contêineres, Kubernetes, serverless, postura de segurança e responsabilidade compartilhada |
| `10 - DevSecOps e cadeia de software` | CI/CD, infraestrutura como código, dependências, segredos, SBOM, assinatura de artefatos, segurança de builds |
| `11 - Segurança de dados e privacidade` | Classificação, bancos de dados, proteção em trânsito e em repouso, DLP, retenção, descarte, engenharia de privacidade |
| `12 - Gestão de vulnerabilidades e exposição` | Inventário, superfície de exposição, avaliação, priorização, correção, exceções, verificação e métricas |
| `13 - Inteligência de vulnerabilidades` | Fichas de CVEs, classes CWE, severidade CVSS, boletins de fabricantes, histórico e impacto de exploits, correções e mitigações |
| `14 - Red Team e avaliação de segurança` | Escopo e regras de engajamento, planejamento de avaliações, objetivos de controle, documentação de evidências, relatórios de achados |
| `15 - Blue Team e operações de segurança` | SOC, coleta de logs, SIEM, EDR, triagem, gestão de casos, playbooks operacionais e melhoria de processos |
| `16 - Engenharia de detecção e threat hunting` | Fontes de telemetria, hipóteses de caça, lógica de detecção, qualidade de sinais, falsos positivos, cobertura e validação |
| `17 - Purple Team e validação de controles` | Planejamento colaborativo, objetivos de aprendizagem, matrizes de cobertura, evidências de detecção, lacunas e ações de melhoria |
| `18 - Inteligência de ameaças e OSINT` | Ciclo de inteligência, avaliação de fontes, indicadores, comportamentos observados, campanhas, inteligência estratégica e operacional |
| `19 - Resposta a incidentes` | Preparação, análise, contenção, erradicação, recuperação, comunicação de crise e lições aprendidas |
| `20 - Forense digital` | Preservação e cadeia de custódia, discos, sistemas de arquivos, memória, redes, dispositivos móveis, nuvem e linhas do tempo |
| `21 - Análise de malware e engenharia reversa` | Formatos de executáveis, análise estática e comportamental, artefatos, classificação, indicadores defensivos e relatórios |
| `22 - Governança, riscos e conformidade` | Estratégia, políticas, gestão de riscos, frameworks, legislação, auditoria, evidências, terceiros, indicadores e gestão do programa |
| `23 - Continuidade e resiliência` | Análise de impacto, dependências críticas, backups, restauração, recuperação de desastres, exercícios e continuidade operacional |
| `24 - Fatores humanos, fraude e abuso` | Conscientização, cultura de segurança, prevenção de engenharia social, ameaças internas, fraude digital e proteção de usuários |
| `25 - Hardware, firmware e sistemas embarcados` | Arquiteturas de hardware, inicialização segura, firmware, raízes de confiança, IoT, interfaces físicas e ciclo de atualização |
| `26 - OT, ICS e sistemas ciberfísicos` | Automação industrial, SCADA, redes industriais, segurança operacional, infraestrutura crítica, ambientes automotivos e médicos |
| `27 - Segurança de IA e aprendizado de máquina` | Dados e modelos, avaliação de riscos, aplicações com LLMs, agentes, controles de acesso, monitoramento e governança de IA |
| `28 - Segurança física e ambiental` | Controle de acesso físico, proteção de instalações, datacenters, energia, climatização, mídias e descarte de equipamentos |
| `90 - Manutenção` | Prompt mestre, convenções, modelos de nota, ferramenta de tags, inventário de importação, conflitos e pendências |
| `99 - Anexos` | Imagens, diagramas, PDFs e outros arquivos referenciados pelas notas |

Use as pastas para responder “onde esta nota mora?” e as trilhas para responder “em que ordem devo estudar?”. Por exemplo, uma trilha de Segurança em Nuvem pode começar por redes, passar por IAM e terminar em investigação de logs de nuvem, apontando para as três pastas.

## 4. Importe o GDS Defence com rastreabilidade

1. Faça um inventário recursivo. Percorra páginas, subpáginas, bases, registros e resultados paginados. Identifique cada objeto pelo ID do Notion para reconhecer visualizações repetidas da mesma base.
2. Leia o conteúdo antes de classificar. Use título, página pai e tags originais como contexto. Para títulos genéricos como “Capítulo 1” ou “Material de Suporte”, acrescente o assunto ou a obra ao nome do arquivo e preserve o título original no YAML.
3. Converta cada página acessível em Markdown, preservando texto, autoria, listas, tabelas, referências e blocos compatíveis. Transforme páginas que funcionam como sumários em índices com links para as notas nos seus destinos temáticos.
4. Salve anexos com nomes estáveis, atualize os links e registre itens inacessíveis. Para materiais sobre exploits, documente a vulnerabilidade, as versões afetadas, o impacto, os sinais observáveis, a correção e a referência de origem. Mantenha o tratamento didático voltado à compreensão do risco e à defesa.
5. Preserve no YAML o `notion_id`, a `fonte_url`, o `titulo_original`, o `caminho_original`, as `tags_originais` e a `ultima_edicao_origem`. Use esses campos em importações futuras para reconhecer mudanças e preservar edições locais.
6. Se uma página não puder ser classificada com segurança, registre a dúvida na fila de revisão, com o link original e os destinos candidatos. Resolva a pendência quando o contexto permitir.

## 5. Construa os mapas e a ferramenta de tags

Crie uma ferramenta reutilizável que leia o YAML das notas, sugira tags a partir de um vocabulário controlado, reconheça sinônimos e gere índices clicáveis. Inclua um modo de prévia e preserve tags manuais. Documente como atualizar o vocabulário e executar a ferramenta novamente.

Use dimensões independentes, como `area/forense`, `tema/autenticacao`, `tecnologia/windows`, `tipo/estudo-de-caso`, `nivel/intermediario` e `origem/gds-defence`. Priorize tags que ajudem a recuperar conjuntos de notas. Identificadores específicos, como o número de uma CVE, podem ser propriedades pesquisáveis.

Crie `Comece aqui.md`, um mapa geral e um índice por área. Cada índice deve apresentar uma pergunta central, os pré-requisitos, uma sequência de leitura e conexões com outras áreas. Escreva a relação junto ao link. Por exemplo: “Consulte Cadeia de custódia antes de transferir a imagem de disco para análise”. Use esses links para dar significado ao grafo do Obsidian.

Inclua pelo menos um percurso transversal baseado no conteúdo encontrado. Um exemplo é acompanhar uma vulnerabilidade desde o boletim e a priorização até a correção, a detecção e o registro da evidência de controle. Identifique claramente lacunas e textos editoriais produzidos durante a organização.

## 6. Verifique a entrega

Compare o inventário do Notion com os arquivos criados. Confira se cada página importada tem um destino temático, se os links internos resolvem, se os anexos estão acessíveis e se cada nota pode ser alcançada a partir de um índice. Informe quantas páginas foram importadas integralmente, parcialmente ou ficaram pendentes, com os respectivos motivos.

Entregue o caminho do vault e os links para a nota inicial, o mapa geral, a ferramenta de tags, o prompt mestre e o relatório de importação. Mostre três exemplos reais no formato “página do Notion → pasta escolhida → trilhas em que aparece”, para que eu possa avaliar a organização.
