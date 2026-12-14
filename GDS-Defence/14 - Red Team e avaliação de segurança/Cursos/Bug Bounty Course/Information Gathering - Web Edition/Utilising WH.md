---
tipo: curso
notion_id: 1c3b843c69aa812a912bd1e875b73a8f
fonte_url: https://app.notion.com/p/1c3b843c69aa812a912bd1e875b73a8f
titulo_original: Utilising WH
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
ultima_edicao_origem: '2025-03-27T17:41:51.994Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/seguranca-web
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/Information Gathering - Web Edition/Info Gathering Notes/Utilising WH 1c3b843c69aa812a912bd1e875b73a8f.md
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
# Utilising WH

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#Information Gathering - Web Edition|Bug Bounty Course]]

Tags: WHOIS
Página: 3

**Vamos considerar três cenários para ilustrar o valor dos dados WHOIS.**

### Cenário 1: Investigação de Phishing

Um gateway de segurança de e-mail sinaliza um e-mail suspeito enviado a vários funcionários de uma empresa. O e-mail alega ser do banco da empresa e solicita que os destinatários cliquem em um link para atualizar suas informações de conta. Um analista de segurança investiga o e-mail e começa realizando uma consulta WHOIS no domínio vinculado no e-mail.

O registro WHOIS revela o seguinte:

| Campo | Informação |
| --- | --- |
| Data de Registro | O domínio foi registrado há poucos dias |
| Registrante | As informações do registrante estão ocultas atrás de um serviço de privacidade |
| Servidores de Nome | Os servidores de nome estão associados a um provedor de hospedagem conhecido por atividades maliciosas |

Esta combinação de fatores levanta sinais de alerta significativos para o analista. A data recente de registro, as informações ocultas do registrante e a hospedagem suspeita sugerem fortemente uma campanha de phishing. O analista prontamente alerta o departamento de TI da empresa para bloquear o domínio e avisa os funcionários sobre o golpe.

Uma investigação mais aprofundada no provedor de hospedagem e nos endereços IP associados pode revelar domínios adicionais de phishing ou infraestrutura usada pelo ator da ameaça.

### Cenário 2: Análise de Malware

Um pesquisador de segurança está analisando uma nova cepa de malware que infectou vários sistemas dentro de uma rede. O malware se comunica com um servidor remoto para receber comandos e exfiltrar dados roubados. Para obter insights sobre a infraestrutura do ator da ameaça, o pesquisador realiza uma consulta WHOIS no domínio associado ao servidor de comando e controle (C2).

O registro WHOIS revela:

| Campo | Informação |
| --- | --- |
| Registrante | O domínio está registrado para um indivíduo usando um serviço de e-mail gratuito conhecido por anonimato |
| Localização | O endereço do registrante está em um país com alta prevalência de crimes cibernéticos |
| Registrador | O domínio foi registrado por meio de um registrador com histórico de políticas de abuso frouxas |

Com base nessas informações, o pesquisador conclui que o servidor C2 provavelmente está hospedado em um servidor comprometido ou "à prova de balas". O pesquisador então usa os dados WHOIS para identificar o provedor de hospedagem e notificá-lo sobre a atividade maliciosa.

### Cenário 3: Relatório de Inteligência de Ameaças

Uma empresa de cibersegurança rastreia as atividades de um grupo sofisticado de atores de ameaças conhecido por atacar instituições financeiras. Analistas coletam dados WHOIS sobre vários domínios associados às campanhas passadas do grupo para compilar um relatório abrangente de inteligência de ameaças.

Ao analisar os registros WHOIS, os analistas descobrem os seguintes padrões:

| Padrão | Descrição |
| --- | --- |
| Datas de Registro | Os domínios foram registrados em clusters, muitas vezes pouco antes de ataques importantes |
| Registrantes | Os registrantes usam vários pseudônimos e identidades falsas |
| Servidores de Nome | Os domínios frequentemente compartilham os mesmos servidores de nome, sugerindo uma infraestrutura comum |
| Histórico de Remoção | Muitos domínios foram removidos após ataques, indicando intervenções anteriores de aplicação da lei ou segurança |

Esses insights permitem que os analistas criem um perfil detalhado das táticas, técnicas e procedimentos (TTPs) do ator da ameaça. O relatório inclui indicadores de comprometimento (IOCs) baseados nos dados WHOIS, que outras organizações podem usar para detectar e bloquear ataques futuros.

### Utilizando WHOIS

Antes de usar o comando `whois`, você precisará garantir que ele esteja instalado no seu sistema Linux. É uma utilidade disponível através de gerenciadores de pacotes Linux e, se não estiver instalado, pode ser instalado com:

```bash
Gabriel D@htb[/htb]$ sudo apt update
Gabriel D@htb[/htb]$ sudo apt install whois -y
```

A maneira mais simples de acessar dados WHOIS é através da ferramenta de linha de comando `whois`. Vamos realizar uma consulta WHOIS em `facebook.com`:

```bash
Gabriel D@htb[/htb]$ whois facebook.com
```

```
   Domain Name: FACEBOOK.COM
   Registry Domain ID: 2320948_DOMAIN_COM-VRSN
   Registrar WHOIS Server: whois.registrarsafe.com
   Registrar URL: http://www.registrarsafe.com
   Updated Date: 2024-04-24T19:06:12Z
   Creation Date: 1997-03-29T05:00:00Z
   Registry Expiry Date: 2033-03-30T04:00:00Z
   Registrar: RegistrarSafe, LLC
   Registrar IANA ID: 3237
   Registrar Abuse Contact Email: abusecomplaints@registrarsafe.com
   Registrar Abuse Contact Phone: +1-650-308-7004
   Domain Status: clientDeleteProhibited https://icann.org/epp#clientDeleteProhibited
   Domain Status: clientTransferProhibited https://icann.org/epp#clientTransferProhibited
   Domain Status: clientUpdateProhibited https://icann.org/epp#clientUpdateProhibited
   Domain Status: serverDeleteProhibited https://icann.org/epp#serverDeleteProhibited
   Domain Status: serverTransferProhibited https://icann.org/epp#serverTransferProhibited
   Domain Status: serverUpdateProhibited https://icann.org/epp#serverUpdateProhibited
   Name Server: A.NS.FACEBOOK.COM
   Name Server: B.NS.FACEBOOK.COM
   Name Server: C.NS.FACEBOOK.COM
   Name Server: D.NS.FACEBOOK.COM
   DNSSEC: unsigned
   URL of the ICANN Whois Inaccuracy Complaint Form: https://www.icann.org/wicf/
>>> Last update of whois database: 2024-06-01T11:24:10Z <<<

Registry Registrant ID:
Registrant Name: Domain Admin
Registrant Organization: Meta Platforms, Inc.
```

A saída do WHOIS para `facebook.com` revela vários detalhes importantes:

**Registro do Domínio:**

| Campo | Informação |
| --- | --- |
| Registrador | RegistrarSafe, LLC |
| Data de Criação | 1997-03-29 |
| Data de Expiração | 2033-03-30 |

Esses detalhes indicam que o domínio está registrado com a RegistrarSafe, LLC, e tem estado ativo por um período considerável, sugerindo sua legitimidade e presença online estabelecida. A data de expiração distante reforça ainda mais sua longevidade.

**Proprietário do Domínio:**

| Campo | Informação |
| --- | --- |
| Organização Registrante | Meta Platforms, Inc. |
| Contato Registrante/Admin/Técnico | Domain Admin |

Estas informações identificam a Meta Platforms, Inc. como a organização por trás de `facebook.com`, e "Domain Admin" como o ponto de contato para questões relacionadas ao domínio. Isto é consistente com a expectativa de que o Facebook, uma plataforma de mídia social proeminente, seja de propriedade da Meta Platforms, Inc.

**Status do Domínio:**

| Status | Descrição |
| --- | --- |
| clientDeleteProhibited | Proibido de ser deletado pelo cliente |
| clientTransferProhibited | Proibido de ser transferido pelo cliente |
| clientUpdateProhibited | Proibido de ser atualizado pelo cliente |
| serverDeleteProhibited | Proibido de ser deletado pelo servidor |
| serverTransferProhibited | Proibido de ser transferido pelo servidor |
| serverUpdateProhibited | Proibido de ser atualizado pelo servidor |

Esses status indicam que o domínio está protegido contra alterações, transferências ou exclusões não autorizadas, tanto do lado do cliente quanto do servidor. Isso destaca uma forte ênfase na segurança e controle sobre o domínio.

**Servidores de Nome:**

Servidores de Nome

---

A.NS.FACEBOOK.COM

---

B.NS.FACEBOOK.COM

---

C.NS.FACEBOOK.COM

---

D.NS.FACEBOOK.COM

---

Esses servidores de nome estão todos dentro do domínio `facebook.com`, sugerindo que a Meta Platforms, Inc. gerencia sua infraestrutura de DNS. É uma prática comum para grandes organizações manterem controle e confiabilidade sobre sua resolução de DNS.

### Conclusão

A saída WHOIS para `facebook.com` está alinhada com as expectativas de um domínio bem estabelecido e seguro de propriedade de uma grande organização como a Meta Platforms, Inc. Embora o registro WHOIS forneça informações de contato para questões relacionadas ao domínio, ele pode não ser diretamente útil na identificação de funcionários individuais ou vulnerabilidades específicas. Isso destaca a necessidade de combinar dados WHOIS com outras técnicas de reconhecimento para entender completamente a presença digital do alvo.
