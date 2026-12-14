---
tipo: curso
notion_id: 1c3b843c69aa814e8cf7edf9ea50490c
fonte_url: https://app.notion.com/p/1c3b843c69aa814e8cf7edf9ea50490c
titulo_original: Pyramid of Pain
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
- Frameworks de Defesa Cibernética
- Tópicos
tags_originais:
- Framwork
ultima_edicao_origem: '2025-03-27T17:47:12.838Z'
tags:
- area/blue-team-e-operacoes-de-seguranca
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/inteligencia-de-ameacas
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Frameworks de Defesa Cibernética/Tópicos/Pyramid of Pain 1c3b843c69aa814e8cf7edf9ea50490c.md
cobertura_conteudo: completa
responsavel: gds_area_15
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica e cotejar a unidade com a fonte original, atualizando versões de ferramentas, frameworks ou normas quando aplicável.
notion_ids_associados:
- 1c3b843c69aa814daf63eb0478b2c7a9
fontes_associadas:
- https://app.notion.com/p/1c3b843c69aa814daf63eb0478b2c7a9
caminhos_notion_associados:
- GDS Defence / Cursos / 30 Dias de CyberSec / Frameworks defensivos
observacoes_de_origem:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
areas_de_origem:
- 22 - Governança, riscos e conformidade
- 03 - Sistemas e endpoints
cursos_associados:
- 30 Dias de CyberSec
papel_estudo: aula
curso: Frameworks de Defesa Cibernética
modulo: Aulas e materiais
areas_relacionadas:
- area/governanca-riscos-e-conformidade
---
# Pyramid of Pain

[[15 - Blue Team e operações de segurança/Cursos/Frameworks de Defesa Cibernética/00 - Curso - Frameworks de Defesa Cibernética#Aulas e materiais|Frameworks de Defesa Cibernética]]  ·  [[22 - Governança, riscos e conformidade/Mapa - Governança, riscos e conformidade|Governança, riscos e conformidade]]

Também em [[01 - Fundamentos de segurança/Cursos/30 Dias de CyberSec/00 - Curso - 30 Dias de CyberSec|30 Dias de CyberSec]]

Tags: Framwork

# Introdução

Esse conceito bem conhecido está sendo aplicado a soluções de cibersegurança como Cisco Security, SentinelOne e SOCRadar para melhorar a eficácia da CTI (Inteligência de Ameaças Cibernéticas), caça a ameaças e exercícios de resposta a incidentes.

Entender o conceito da Pirâmide da Dor como um Caçador de Ameaças, Respondedor de Incidentes ou Analista de SOC é importante.

Você está pronto para explorar o que se esconde dentro da Pirâmide da Dor?

# Hash Values (Trivial)

De acordo com a Microsoft, o valor hash é um valor numérico de comprimento fixo que identifica exclusivamente os dados. Um valor hash é o resultado de um algoritmo de hashing. Abaixo estão alguns dos algoritmos de hashing mais comuns:

- **MD5 (Message Digest, definido pelo RFC 1321)** - foi desenvolvido por Ron Rivest em 1992 e é uma função hash criptográfica amplamente usada com um valor hash de 128 bits. Os hashes MD5 NÃO são considerados criptograficamente seguros. Em 2011, o IETF publicou o RFC 6151, "Considerações de Segurança Atualizadas para o MD5 e os Algoritmos HMAC-MD5", que mencionou vários ataques contra hashes MD5, incluindo a colisão de hash.
- **SHA-1 (Secure Hash Algorithm 1, definido pelo RFC 3174)** - foi inventado pela Agência de Segurança Nacional dos Estados Unidos em 1995. Quando dados são inseridos no Algoritmo de Hashing SHA-1, ele produz uma string de valor hash de 160 bits como um número hexadecimal de 40 dígitos. O NIST descontinuou o uso do SHA-1 em 2011 e proibiu seu uso para assinaturas digitais no final de 2013, por ser suscetível a ataques de força bruta. Em vez disso, o NIST recomenda a migração do SHA-1 para algoritmos de hash mais fortes nas famílias SHA-2 e SHA-3.
- **SHA-2 (Secure Hash Algorithm 2)** - o Algoritmo de Hashing SHA-2 foi desenvolvido pelo Instituto Nacional de Padrões e Tecnologia (NIST) e pela Agência de Segurança Nacional (NSA) em 2001 para substituir o SHA-1. O SHA-2 possui muitas variantes, sendo a mais comum o SHA-256. O algoritmo SHA-256 retorna um valor hash de 256 bits como um número hexadecimal de 64 dígitos.

Um hash não é considerado criptograficamente seguro se dois arquivos possuem o mesmo valor hash ou digest.

Profissionais de segurança geralmente usam valores hash para obter informações sobre uma amostra específica de malware, um arquivo malicioso ou suspeito e como uma maneira de identificar e referenciar exclusivamente o artefato malicioso.

Você provavelmente já leu relatórios sobre ransomware, onde pesquisadores de segurança fornecem os hashes relacionados aos arquivos maliciosos ou suspeitos usados no final do relatório. Você pode conferir The DFIR Report e os blogs FireEye Threat Research para ver um exemplo.

Várias ferramentas online podem ser usadas para buscar hashes, como VirusTotal e Metadefender Cloud - OPSWAT.

- **VirusTotal:**
    
    ![[99 - Anexos/GDS Defence/attachments/664429e0-c552-4166-ae62-5b3c5c99c3d0/image.png]]
    

Abaixo do hash na captura de tela acima, você pode ver o nome do arquivo. Neste caso, é "m_croetian.wnry".

![[99 - Anexos/GDS Defence/attachments/04e71e3e-d752-4dd3-a47a-e8bcb0aaa847/image.png]]

- **MetaDefender Cloud - OPSWAT:**

Como você deve ter notado, é muito fácil identificar um arquivo malicioso se tivermos o hash em nosso arsenal. No entanto, para um invasor, modificar um arquivo mudando apenas um único bit é trivial, o que produziria um valor hash diferente. Com tantas variações e instâncias conhecidas de malware ou ransomware, a caça de ameaças usando hashes de arquivos como IOC (Indicadores de Comprometimento) pode se tornar difícil.

Vamos dar uma olhada em um exemplo de como você pode alterar o valor hash de um arquivo simplesmente anexando uma string ao final do arquivo usando echo:

**Hash do Arquivo (Antes da Modificação)**

```powershell
PS C:\Users\THM\Downloads> Get-FileHash .\OpenVPN_2.5.1_I601_amd64.msi -Algorithm MD5
Algorithm Hash                             Path
_________ ____                             ____
MD5       D1A008E3A606F24590A02B853E955CF7 C:\Users\THM\Downloads\OpenVPN_2.5.1_I601_amd64.ms
```

**Hash do Arquivo (Após a Modificação)**

```powershell
PS C:\Users\THM\Downloads> echo "AppendTheHash" >> .\OpenVPN_2.5.1_I601_amd64.msi
PS C:\Users\THM\Downloads> Get-FileHash .\OpenVPN_2.5.1_I601_amd64.msi -Algorithm MD5
Algorithm Hash                             Path
_________ ____                             ____
MD5       9D52B46F5DE41B73418F8E0DACEC5E9F C:\Users\THM\Downloads\0
```

# IP Address (Easy)

Você deve ter aprendido a importância de um endereço IP na sala "O que é Rede?". Um endereço IP é usado para identificar qualquer dispositivo conectado a uma rede. Esses dispositivos variam de desktops a servidores e até câmeras de CFTV! Dependemos dos endereços IP para enviar e receber informações pela rede. Mas não vamos nos aprofundar na estrutura e funcionalidade do endereço IP. Como parte da Pirâmide da Dor, avaliaremos como os endereços IP são usados como indicadores.

Na Pirâmide da Dor, os endereços IP são indicados com a cor verde. Você pode estar se perguntando por que e o que essa cor verde representa.

Do ponto de vista da defesa, o conhecimento dos endereços IP que um adversário utiliza pode ser valioso. Uma tática comum de defesa é bloquear, descartar ou negar solicitações de entrada de endereços IP no seu perímetro ou firewall externo. Essa tática muitas vezes não é infalível, pois é simples para um adversário experiente contornar isso usando um novo endereço IP público.

Conexões de IP maliciosas (app.any.run):

![[99 - Anexos/GDS Defence/attachments/37cee424-0046-4ca1-8f38-24b071f9379e/image.png]]

**ATENÇÃO!** Não tente interagir com os endereços IP mostrados acima.

Uma das maneiras pelas quais um adversário pode dificultar o bloqueio de IP com sucesso é usando Fast Flux.

De acordo com a Akamai, Fast Flux é uma técnica de DNS usada por botnets para ocultar atividades de phishing, proxy web, entrega de malware e comunicação de malware por trás de hosts comprometidos que atuam como proxies. O propósito de usar a rede Fast Flux é tornar a comunicação entre o malware e seu servidor de comando e controle (C&C) mais difícil de ser descoberta pelos profissionais de segurança.

Assim, o conceito principal de uma rede Fast Flux é ter múltiplos endereços IP associados a um nome de domínio que está em constante mudança. A Palo Alto criou um ótimo cenário fictício para explicar o Fast Flux: "Fast Flux 101: Como os Cibercriminosos Melhoram a Resiliência de Sua Infraestrutura para Evitar Detecção e Desmantelamento pela Aplicação da Lei."

# Domain Names (Simple)

Vamos subir na Pirâmide da Dor e passar para Nomes de Domínio. Você pode ver a transição das cores - de verde para azul-petróleo.

Os nomes de domínio podem ser vistos como uma simples associação de um endereço IP a uma sequência de texto. Um nome de domínio pode conter um domínio e um domínio de nível superior (evilcorp.com) ou um subdomínio seguido de um domínio e um domínio de nível superior (tryhackme.evilcorp.com). No entanto, não entraremos em detalhes sobre como o Sistema de Nomes de Domínio (DNS) funciona. Você pode aprender mais sobre DNS na sala "DNS em Detalhe".

Nomes de Domínio podem ser um pouco mais difíceis para o atacante mudar, pois eles provavelmente precisarão comprar o domínio, registrá-lo e modificar os registros DNS. Infelizmente para os defensores, muitos provedores de DNS têm padrões frouxos e oferecem APIs que facilitam ainda mais para o atacante a troca de domínios.

**Domínios maliciosos de infraestrutura C2 (Command and Control) do Sodinokibi:**

![[99 - Anexos/GDS Defence/attachments/a25e87d6-3465-4c2e-b000-7237c99ebc1a/image.png]]

![[99 - Anexos/GDS Defence/attachments/f4e55575-b46a-4350-a99f-ce66d43bab3b/image.png]]

Consegue identificar algo malicioso na captura de tela acima? Agora, compare com a visão do site legítimo abaixo:

![[99 - Anexos/GDS Defence/attachments/7ba65b52-c1b4-4666-a484-2ea8ec200b29/image.png]]

Este é um exemplo de um ataque Punycode usado por atacantes para redirecionar os usuários para um domínio malicioso que parece legítimo à primeira vista.

O que é Punycode? Segundo a Wandera, "Punycode é uma forma de converter palavras que não podem ser escritas em ASCII em uma codificação Unicode ASCII."

O que você viu no URL acima é adıdas.de, que tem o Punycode [http://xn--addas-o4a.de/](http://xn--addas-o4a.de/)

Os navegadores Internet Explorer, Google Chrome, Microsoft Edge e Apple Safari agora são bastante eficientes em traduzir os caracteres ofuscados para o nome de domínio completo em Punycode.

Para detectar domínios maliciosos, podem ser usados logs de proxy ou logs de servidor web.

Os atacantes geralmente escondem os domínios maliciosos sob encurtadores de URLs. Um encurtador de URL é uma ferramenta que cria uma URL curta e única que redirecionará para o site específico especificado durante a configuração inicial do link do encurtador. Segundo a Cofense, os atacantes usam os seguintes serviços de encurtamento de URL para gerar links maliciosos:

- bit.ly
- goo.gl
- ow.ly
- s.id
- smarturl.it
- tiny.pl
- tinyurl.com
- x.co

Você pode ver o site real para o qual o link encurtado está redirecionando ao adicionar um "+" a ele (veja os exemplos abaixo). Digite o URL encurtado na barra de endereço do navegador e adicione os caracteres acima para ver o URL de redirecionamento.

**NOTA:** Os exemplos de links encurtados abaixo são inexistentes.

![[99 - Anexos/GDS Defence/attachments/4540ad7c-70ea-4f10-9520-dc72f74f961d/image.png]]

**Visualizando Conexões no Any.run:**

Como o Any.run é um serviço de sandbox que executa a amostra, podemos revisar qualquer conexão, como solicitações HTTP, solicitações DNS ou processos que se comunicam com um endereço IP. Para isso, podemos olhar a guia "networking" localizada logo abaixo da captura de tela da máquina.

Observe: você deve ser extremamente cauteloso ao visitar qualquer um dos endereços IP ou solicitações HTTP feitas em um relatório. Afinal, esses são comportamentos da amostra de malware - então provavelmente estão fazendo algo perigoso!

**Solicitações HTTP:**

Esta guia mostra as solicitações HTTP registradas desde a execução da amostra. Isso pode ser útil para ver quais recursos estão sendo recuperados de um servidor web, como um dropper ou um callback.

![[99 - Anexos/GDS Defence/attachments/e6cb6a50-3f8d-45fb-8826-139a5560d8a1/image.png]]

**Conexões:**

Esta guia mostra todas as comunicações feitas desde a execução da amostra. Isso pode ser útil para verificar se um processo se comunica com outro host. Por exemplo, isso pode ser tráfego C2, upload/download de arquivos via FTP, etc.

![[99 - Anexos/GDS Defence/attachments/631d35c8-0f6a-45eb-8978-3806fc52c0f3/image.png]]

**Solicitações DNS:**

Esta guia mostra as solicitações DNS feitas desde a execução da amostra. O malware costuma fazer solicitações DNS para verificar a conectividade com a internet (ou seja, se ele não consegue acessar a internet/chamar o C&C, provavelmente está em sandbox ou é inútil).

![[99 - Anexos/GDS Defence/attachments/bf10d929-a583-4792-85d8-a72c09cc44fe/image.png]]

# Host Artifacts (Annoying)

Vamos dar mais um passo em direção à zona amarela.

Neste nível, o atacante ficará um pouco mais incomodado e frustrado se você conseguir detectar o ataque. O atacante precisará voltar a esse nível de detecção e mudar suas ferramentas e metodologias de ataque. Isso é muito demorado para o atacante e, provavelmente, ele precisará gastar mais recursos em suas ferramentas de adversário.

Artefatos de host são os rastros ou observáveis que os atacantes deixam no sistema, como valores de registro, execução de processos suspeitos, padrões de ataque ou IOCs (Indicadores de Comprometimento), arquivos deixados por aplicativos maliciosos ou qualquer coisa exclusiva da ameaça atual.

![[99 - Anexos/GDS Defence/attachments/65eada4f-ad7d-4bea-a00b-9730bdf4bd3e/image.png]]

**Execução de processo suspeito a partir do Word:**

![[99 - Anexos/GDS Defence/attachments/cbbff7ae-ea61-431e-b414-01752500de22/image.png]]

# Network Artifacts (Annoying)

Artefatos de Rede também pertencem à zona amarela na Pirâmide da Dor. Isso significa que, se você conseguir detectar e responder à ameaça, o atacante precisará de mais tempo para voltar e mudar suas táticas ou modificar as ferramentas, o que lhe dá mais tempo para responder e detectar novas ameaças ou remediar as existentes.

Um artefato de rede pode ser uma string de agente de usuário, informações de C2 ou padrões de URI seguidos por solicitações HTTP POST. Um atacante pode usar uma string de User-Agent que ainda não foi observada em seu ambiente ou que parece fora do comum. O User-Agent é definido pelo RFC2616 como o campo de cabeçalho de solicitação que contém informações sobre o agente de usuário que originou a solicitação.

Artefatos de rede podem ser detectados em arquivos PCAP do Wireshark (arquivos que contêm os dados dos pacotes de uma rede) usando um analisador de protocolo de rede como o TShark ou explorando o registro de IDS (Sistema de Detecção de Intrusão) de uma fonte como o Snort.

**Solicitações HTTP POST contendo strings suspeitas:**

![[99 - Anexos/GDS Defence/attachments/8cbb6256-2092-44dc-9a65-5f579e0f8642/image.png]]

Vamos usar o TShark para filtrar as strings de User-Agent com o seguinte comando:

```bash
tshark --Y http.request -T fields -e http.host -e http.user_agent -r analysis_file.pcap
```

![[99 - Anexos/GDS Defence/attachments/b5af9fba-fbfb-4bf7-b660-bbaf0e266bf8/image.png]]

Essas são as strings de User-Agent mais comuns encontradas para o Trojan Emotet Downloader.

Se você conseguir detectar as strings de User-Agent personalizadas que o atacante está usando, poderá bloqueá-las, criando mais obstáculos e tornando a tentativa de comprometer a rede mais frustrante para ele.

# Tools (Challenging)

Parabéns! Chegamos à parte mais desafiadora para os adversários!

Neste estágio, aprimoramos nossas capacidades de detecção contra os artefatos. O atacante provavelmente desistirá de tentar invadir sua rede ou voltará e tentará criar uma nova ferramenta que cumpra o mesmo propósito. Será "game over" para os atacantes, pois eles precisariam investir algum dinheiro para construir uma nova ferramenta (se forem capazes disso), encontrar uma ferramenta com o mesmo potencial ou até mesmo fazer algum treinamento para aprender a ser proficiente em uma determinada ferramenta.

Os atacantes utilizam ferramentas para criar documentos maliciosos com macros (maldocs) para tentativas de spearphishing, uma backdoor para estabelecer uma infraestrutura C2 (Command and Control), arquivos .EXE e .DLL personalizados, payloads ou quebradores de senha.

**Um Trojan deixou o suspeito "Stealer.exe" na pasta Temp:**

![[99 - Anexos/GDS Defence/attachments/b7790c81-b03d-4671-85a1-8743059c06e0/image.png]]

**A execução do binário suspeito:**

![[99 - Anexos/GDS Defence/attachments/e3ef4001-1d12-4c31-8730-f1770cee8e35/image.png]]

Assinaturas de antivírus, regras de detecção e regras YARA podem ser ótimas armas para você usar contra os atacantes neste estágio.

MalwareBazaar e Malshare são bons recursos que fornecem acesso a amostras, feeds maliciosos e resultados de YARA - todos esses podem ser muito úteis para caça a ameaças e resposta a incidentes.

Para regras de detecção, a plataforma SOC Prime Threat Detection Marketplace é excelente, onde profissionais de segurança compartilham suas regras de detecção para diferentes tipos de ameaças, incluindo as últimas CVEs que estão sendo exploradas em campo pelos adversários.

Hashing difuso (fuzzy hashing) também é uma ferramenta poderosa contra as ferramentas dos atacantes. O hashing difuso ajuda a realizar uma análise de similaridade - correspondendo dois arquivos com pequenas diferenças com base nos valores de hash difuso. Um dos exemplos de hashing difuso é o uso de SSDeep; no site oficial do SSDeep, você pode encontrar uma explicação completa sobre hashing difuso.

**Exemplo de SSDeep no VirusTotal:**

![[99 - Anexos/GDS Defence/attachments/5c449a32-6fb5-483c-b861-e337cc2b2e00/image.png]]

# TTPs (Tough)

Ainda não acabou. Mas boas notícias, chegamos ao estágio final ou ao ápice da Pirâmide da Dor!

TTPs significa Táticas, Técnicas e Procedimentos. Isso inclui toda a Matriz MITRE ATT&CK, ou seja, todos os passos realizados por um adversário para atingir seu objetivo, desde tentativas de phishing até persistência e exfiltração de dados.

Se você conseguir detectar e responder rapidamente aos TTPs, praticamente não dará chance para que os adversários revidem. Por exemplo, se você detectar um ataque Pass-the-Hash usando o Monitoramento de Logs de Eventos do Windows e remediá-lo, poderá identificar rapidamente o host comprometido e interromper o movimento lateral dentro da sua rede. Nesse ponto, o atacante teria duas opções:

1. Voltar, fazer mais pesquisas e treinamentos e reconfigurar suas ferramentas personalizadas
2. Desistir e encontrar outro alvo

A opção 2 certamente parece menos dispendiosa em termos de tempo e recursos.

# Conclusão

Agora você aprendeu o conceito da Pirâmide da Dor. Talvez seja hora de aplicá-lo na prática. Por favor, acesse o Site Estático para realizar o exercício.

Você pode escolher qualquer APT (Grupos de Ameaça Persistente Avançada) como outro exercício. Um bom lugar para procurar é o FireEye Advanced Persistent Threat Groups. Quando determinar o Grupo APT que deseja pesquisar, encontre seus indicadores e pergunte a si mesmo: "O que posso fazer ou que regras de detecção e abordagem posso criar para detectar a atividade do adversário?" e "Onde essa atividade ou detecção se encaixa na Pirâmide da Dor?"

Como afirma David Bianco, "a quantidade de dor que você causa a um adversário depende dos tipos de indicadores que você é capaz de utilizar".

# **Perguntas**

**O que é a Pirâmide da Dor e como ela é aplicada na cibersegurança?⁠[^origem]⁠**

**Quais são os três algoritmos de hashing mais comuns mencionados no texto e qual deles é considerado o mais seguro?⁠[^origem]⁠**

**Por que os endereços IP são considerados "fáceis" na Pirâmide da Dor e como os atacantes podem contornar o bloqueio de IP?⁠[^origem]⁠**

**O que é um ataque Punycode e como ele é usado por atacantes?⁠[^origem]⁠**

**Quais são alguns exemplos de artefatos de host e como eles podem ser detectados?⁠[^origem]⁠**

**Como os artefatos de rede podem ser detectados e qual é a importância das strings de User-Agent nesse contexto?⁠[^origem]⁠**

**Por que as ferramentas dos atacantes são consideradas "desafiadoras" na Pirâmide da Dor e quais são algumas estratégias para detectá-las?⁠[^origem]⁠**

**O que é hashing difuso e como ele pode ser útil na detecção de ferramentas de ataque?⁠[^origem]⁠**

**O que significa TTP e por que é considerado o nível mais difícil na Pirâmide da Dor?⁠[^origem]⁠**

**Como a detecção eficaz de TTPs pode impactar as ações de um atacante?⁠[^origem]⁠**

[^origem]: Referência indicada pela [página original do Notion](https://app.notion.com/p/1c3b843c69aa814e8cf7edf9ea50490c). A exportação remetia à própria página.
