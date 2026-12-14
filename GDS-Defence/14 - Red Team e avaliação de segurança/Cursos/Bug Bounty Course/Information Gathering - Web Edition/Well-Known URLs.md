---
tipo: curso
notion_id: 1c3b843c69aa81689c5be56f320dad2c
fonte_url: https://app.notion.com/p/1c3b843c69aa81689c5be56f320dad2c
titulo_original: Well-Known URLs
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
ultima_edicao_origem: '2025-03-27T17:41:51.992Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/seguranca-web
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/Information Gathering - Web Edition/Info Gathering Notes/Well-Known URLs 1c3b843c69aa81689c5be56f320dad2c.md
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
# Well-Known URLs

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#Information Gathering - Web Edition|Bug Bounty Course]]

Tags: Crawling
Página: 14

### Explorando .well-known: Padrão para Metadados Críticos em Websites

O padrão .well-known, definido no RFC 8615, atua como um diretório padronizado dentro do domínio raiz de um website. Essa localização designada, tipicamente acessível via caminho /.well-known/ em um servidor web, centraliza os metadados críticos de um site, incluindo arquivos de configuração e informações relacionadas aos seus serviços, protocolos e mecanismos de segurança.

### Funcionamento do .well-known

Ao estabelecer um local consistente para esses dados, o .well-known simplifica o processo de descoberta e acesso para várias partes interessadas, incluindo navegadores web, aplicativos e ferramentas de segurança. Esse método otimizado permite que clientes localizem e recuperem automaticamente arquivos de configuração específicos construindo a URL apropriada. Por exemplo, para acessar a política de segurança de um website, um cliente faria uma requisição para [https://example.com/.well-known/security.txt](https://example.com/.well-known/security.txt).

### Registro de URIs no IANA

A Internet Assigned Numbers Authority (IANA) mantém um registro de URIs .well-known, cada um servindo a um propósito específico definido por várias especificações e padrões. Abaixo está uma tabela destacando alguns exemplos notáveis:

| URI Sufixo | Descrição | Status | Referência |
| --- | --- | --- | --- |
| security.txt | Contém informações de contato para pesquisadores de segurança relatarem vulnerabilidades. | Permanente | RFC 9116 |
| .well-known/change-password | Fornece um URL padrão para direcionar usuários a uma página de troca de senha. | Provisório | [https://w3c.github.io/webappsec-change-password-url/#the-change-password-well-known-uri](https://w3c.github.io/webappsec-change-password-url/#the-change-password-well-known-uri) |
| openid-configuration | Define detalhes de configuração para OpenID Connect, uma camada de identidade sobre o protocolo OAuth 2.0. | Permanente | [http://openid.net/specs/openid-connect-discovery-1_0.html](http://openid.net/specs/openid-connect-discovery-1_0.html) |
| assetlinks.json | Usado para verificar a propriedade de ativos digitais (por exemplo, aplicativos) associados a um domínio. | Permanente | [https://github.com/google/digitalassetlinks/blob/master/well-known/specification.md](https://github.com/google/digitalassetlinks/blob/master/well-known/specification.md) |
| mta-sts.txt | Especifica a política para SMTP MTA Strict Transport Security (MTA-STS) para melhorar a segurança de e-mails. | Permanente | RFC 8461 |

Esta é apenas uma amostra dos muitos URIs .well-known registrados no IANA. Cada entrada no registro oferece diretrizes específicas e requisitos para implementação, garantindo uma abordagem padronizada para aproveitar o mecanismo .well-known em várias aplicações.

### Reconhecimento Web e .well-known

No reconhecimento web, os URIs .well-known podem ser inestimáveis para descobrir endpoints e detalhes de configuração que podem ser testados durante um teste de penetração. Um URI especialmente útil é openid-configuration.

O URI openid-configuration faz parte do protocolo de descoberta OpenID Connect, uma camada de identidade construída sobre o protocolo OAuth 2.0. Quando um aplicativo cliente deseja usar OpenID Connect para autenticação, ele pode recuperar a configuração do provedor OpenID Connect acessando o endpoint [https://example.com/.well-known/openid-configuration](https://example.com/.well-known/openid-configuration). Este endpoint retorna um documento JSON contendo metadados sobre os endpoints do provedor, métodos de autenticação suportados, emissão de tokens e mais:

```json
{
  "issuer": "https://example.com",
  "authorization_endpoint": "https://example.com/oauth2/authorize",
  "token_endpoint": "https://example.com/oauth2/token",
  "userinfo_endpoint": "https://example.com/oauth2/userinfo",
  "jwks_uri": "https://example.com/oauth2/jwks",
  "response_types_supported": ["code", "token", "id_token"],
  "subject_types_supported": ["public"],
  "id_token_signing_alg_values_supported": ["RS256"],
  "scopes_supported": ["openid", "profile", "email"]
}
```

As informações obtidas no endpoint openid-configuration oferecem múltiplas oportunidades de exploração:

- **Descoberta de Endpoints:**
    - **Authorization Endpoint:** Identificação da URL para solicitações de autorização de usuários.
    - **Token Endpoint:** Localização da URL onde os tokens são emitidos.
    - **Userinfo Endpoint:** Localização do endpoint que fornece informações do usuário.
    - **JWKS URI:** O jwks_uri revela o conjunto de chaves JSON Web Key (JWKS), detalhando as chaves criptográficas usadas pelo servidor.
    - **Scopes e Response Types Suportados:** Compreender quais escopos e tipos de resposta são suportados ajuda a mapear a funcionalidade e limitações da implementação OpenID Connect.
    - **Detalhes de Algoritmo:** Informações sobre algoritmos de assinatura suportados podem ser cruciais para entender as medidas de segurança implementadas.

Explorar o registro do IANA e experimentar os diversos URIs .well-known é uma abordagem inestimável para descobrir oportunidades adicionais de reconhecimento web. Como demonstrado com o endpoint openid-configuration acima, esses URIs padronizados proporcionam acesso estruturado a metadados críticos e detalhes de configuração, permitindo que profissionais de segurança mapeiem abrangentemente o cenário de segurança de um website.
