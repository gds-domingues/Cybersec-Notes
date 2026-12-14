---
tipo: curso
notion_id: 1c3b843c69aa8196bb87de4deb1c9f6a
fonte_url: https://app.notion.com/p/1c3b843c69aa8196bb87de4deb1c9f6a
titulo_original: WHOIS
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
- WHOIS
ultima_edicao_origem: '2025-03-27T17:41:51.992Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/seguranca-web
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/Information Gathering - Web Edition/Info Gathering Notes/WHOIS 1c3b843c69aa8196bb87de4deb1c9f6a.md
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
# WHOIS

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#Information Gathering - Web Edition|Bug Bounty Course]]

Tags: WHOIS
Página: 2

**WHOIS: Um Protocolo de Consulta e Resposta**

WHOIS é um protocolo de consulta e resposta amplamente utilizado, projetado para acessar bancos de dados que armazenam informações sobre recursos de internet registrados. Principalmente associado a nomes de domínio, o WHOIS também pode fornecer detalhes sobre blocos de endereços IP e sistemas autônomos. Pense nisso como uma grande lista telefônica da internet, permitindo que você descubra quem possui ou é responsável por vários ativos online.

### Exemplo de Consulta WHOIS

```bash
WHOIS
Gabriel D@htb[/htb]$ whois inlanefreight.com
```

```
Domain Name: inlanefreight.com
Registry Domain ID: 2420436757_DOMAIN_COM-VRSN
Registrar WHOIS Server: whois.registrar.amazon
Registrar URL: https://registrar.amazon.com
Updated Date: 2023-07-03T01:11:15Z
Creation Date: 2019-08-05T22:43:09Z
```

Cada registro WHOIS geralmente contém as seguintes informações:

| Campo | Descrição |
| --- | --- |
| Nome do Domínio | O próprio nome do domínio (ex: example.com) |
| Registrador | A empresa onde o domínio foi registrado (ex: GoDaddy, Namecheap) |
| Contato do Registrante | A pessoa ou organização que registrou o domínio |
| Contato Administrativo | A pessoa responsável por gerenciar o domínio |
| Contato Técnico | A pessoa que lida com questões técnicas relacionadas ao domínio |
| Datas de Criação e Expiração | Quando o domínio foi registrado e quando está programado para expirar |
| Servidores de Nome | Servidores que traduzem o nome do domínio em um endereço IP |

### História do WHOIS

A história do WHOIS está intrinsecamente ligada à visão e dedicação de Elizabeth Feinler, uma cientista da computação que desempenhou um papel fundamental na formação da internet primitiva.

Nos anos 1970, Feinler e sua equipe no Centro de Informação de Rede do Instituto de Pesquisa de Stanford (NIC) reconheceram a necessidade de um sistema para rastrear e gerenciar o crescente número de recursos de rede na ARPANET, o precursor da internet moderna. A solução deles foi a criação do diretório WHOIS, um banco de dados rudimentar, mas inovador, que armazenava informações sobre usuários de rede, nomes de host e nomes de domínio.

### Importância do WHOIS para o Reconhecimento Web

Os dados do WHOIS servem como um tesouro de informações para testadores de penetração durante a fase de reconhecimento de uma avaliação. Ele oferece insights valiosos sobre a presença digital da organização-alvo e possíveis vulnerabilidades:

1. **Identificação de Pessoal Chave**: Os registros WHOIS frequentemente revelam os nomes, endereços de email e números de telefone dos indivíduos responsáveis por gerenciar o domínio. Essas informações podem ser usadas para ataques de engenharia social ou para identificar alvos potenciais para campanhas de phishing.
2. **Descoberta da Infraestrutura de Rede**: Detalhes técnicos como servidores de nome e endereços IP fornecem pistas sobre a infraestrutura de rede do alvo. Isso pode ajudar testadores de penetração a identificar possíveis pontos de entrada ou configurações incorretas.
3. **Análise de Dados Históricos**: Acessar registros históricos do WHOIS por meio de serviços como WhoisFreaks pode revelar mudanças na propriedade, informações de contato ou detalhes técnicos ao longo do tempo. Isso pode ser útil para rastrear a evolução da presença digital do alvo.

### Exemplos de Utilização WHOIS

| Técnica | Descrição | Exemplo | Ferramentas |
| --- | --- | --- | --- |
| **Consulta WHOIS** | Recupera informações sobre registro de domínio e detalhes técnicos. | Realizar uma consulta WHOIS em um domínio para obter informações de contato e técnicos. | Comando whois, serviços online |
| **Análise de Infraestrutura** | Identificação de servidores de nome e endereços IP associados ao domínio. | Verificar servidores de nome para mapear a infraestrutura de rede do alvo. | whois, dig |
| **Engenharia Social** | Uso de dados de contato para ataques direcionados. | Utilizar informações de contato do WHOIS para elaborar ataques de phishing. | whois, ferramentas de OSINT |
| **Rastreamento Histórico** | Análise de registros WHOIS antigos para monitorar mudanças na propriedade do domínio. | Usar serviços como WhoisFreaks para acessar registros históricos e analisar mudanças. | WhoisFreaks, WHOIS XML API |

Compreender o protocolo WHOIS fornece uma porta de entrada para acessar informações vitais sobre registros de domínio, detalhes de propriedade e a infraestrutura digital dos alvos. Este conhecimento fundamental prepara o terreno para métodos de reconhecimento mais avançados que exploraremos a seguir.
