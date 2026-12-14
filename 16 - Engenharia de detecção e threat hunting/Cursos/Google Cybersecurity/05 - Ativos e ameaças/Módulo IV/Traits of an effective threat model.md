---
tipo: curso
notion_id: 1c3b843c69aa816ca2bde59993b5aca3
fonte_url: https://app.notion.com/p/1c3b843c69aa816ca2bde59993b5aca3
titulo_original: Traits of an effective threat model
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
- Google Cybersecurity Certificate
- Assets, Threats, and Vulnerabilities V
- Module IV
tags_originais: []
ultima_edicao_origem: '2025-03-27T17:39:00.836Z'
tags:
- area/engenharia-de-deteccao-e-threat-hunting
- tipo/curso
- origem/gds-defence
- tema/modelagem-de-ameacas
- estudo/aula
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Google Cybersecurity Certificate/Assets, Threats, and Vulnerabilities V/Module IV/Traits of an effective threat model 1c3b843c69aa816ca2bde59993b5aca3.md
cobertura_conteudo: completa
responsavel: gds_area_16
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
areas_de_origem:
- 05 - Arquitetura e engenharia de segurança
papel_estudo: aula
curso: Google Cybersecurity Certificate
modulo: 05 - Ativos e ameaças · Módulo IV
areas_relacionadas:
- area/arquitetura-e-engenharia-de-seguranca
---
# Traits of an effective threat model

[[16 - Engenharia de detecção e threat hunting/Cursos/Google Cybersecurity/00 - Curso - Google Cybersecurity Certificate#05 - Ativos e ameaças · Módulo IV|Google Cybersecurity Certificate]]  ·  [[05 - Arquitetura e engenharia de segurança/Mapa - Arquitetura e engenharia de segurança|Arquitetura e engenharia de segurança]]

**Modelagem de Ameaças e Segurança de Aplicações: Um Guia Abrangente**

**Introdução**

A modelagem de ameaças é o processo de identificar ativos, suas vulnerabilidades e como cada um está exposto a ameaças. É uma abordagem estratégica que combina várias atividades de segurança, como gerenciamento de vulnerabilidades, análise de ameaças e resposta a incidentes. As equipes de segurança comumente realizam esses exercícios para garantir que seus sistemas estejam adequadamente protegidos. Uma outra utilização da modelagem de ameaças é encontrar proativamente maneiras de reduzir riscos para qualquer sistema ou processo de negócios.

---

**Importância da Segurança de Aplicações**

As aplicações tornaram-se parte essencial do sucesso de muitas organizações. Por exemplo, aplicações baseadas na web permitem que clientes de qualquer parte do mundo se conectem a negócios, parceiros e outros clientes.

Aplicações móveis também alteraram a maneira como as pessoas acessam o mundo digital. Smartphones são frequentemente a principal forma de troca de dados entre usuários e um negócio. A quantidade de dados processados por aplicações torna a segurança delas fundamental para reduzir o risco para todos conectados.

Por exemplo, considere uma aplicação que usa bibliotecas de log Java com a vulnerabilidade Log4Shell (CVE-2021-44228). Se não for corrigida, essa vulnerabilidade pode permitir execução remota de código que um invasor pode usar para obter acesso total ao seu sistema de qualquer lugar do mundo. Se explorada, uma vulnerabilidade crítica como essa pode impactar milhões de dispositivos.

---

**Defendendo a Camada de Aplicação**

Defender a camada de aplicação requer testes adequados para descobrir fraquezas que podem levar a riscos. A modelagem de ameaças é uma das principais maneiras de garantir que uma aplicação atenda aos requisitos de segurança. Uma equipe DevSecOps, que significa desenvolvimento, segurança e operações, geralmente realiza essas análises.

Um processo típico de modelagem de ameaças é realizado em um ciclo:

1. **Definir o escopo**
2. **Identificar ameaças**
3. **Caracterizar o ambiente**
4. **Analisar ameaças**
5. **Mitigar riscos**
6. **Avaliar descobertas**

Idealmente, a modelagem de ameaças deve ser realizada antes, durante e após o desenvolvimento de uma aplicação. No entanto, conduzir uma análise de software completa leva tempo e recursos. Tudo, desde a arquitetura da aplicação até seus propósitos de negócios, deve ser avaliado. Como resultado, vários frameworks de modelagem de ameaças foram desenvolvidos ao longo dos anos para tornar o processo mais suave.

Observação: A modelagem de ameaças deve ser incorporada em cada estágio do ciclo de vida de desenvolvimento de software, ou SDLC.

---

**Frameworks Comuns**

Ao realizar a modelagem de ameaças, existem vários métodos que podem ser usados, como:

1. **STRIDE**
2. **PASTA**
3. **Trike**
4. **VAST**

Organizações podem usar qualquer um desses para reunir inteligência e tomar decisões para melhorar sua postura de segurança. No final, o modelo "certo" depende da situação e dos tipos de riscos que uma aplicação pode enfrentar.

**STRIDE**

STRIDE é um framework de modelagem de ameaças desenvolvido pela Microsoft. É comumente usado para identificar vulnerabilidades em seis vetores específicos de ataque. O acrônimo representa cada um desses vetores: spoofing, tampering, repudiation, information disclosure, denial of service e elevation of privilege.

**PASTA**

O Processo de Simulação de Ataque e Análise de Ameaças (PASTA) é um processo de modelagem de ameaças centrado em riscos, desenvolvido por dois líderes da OWASP e apoiado por uma empresa de cibersegurança chamada VerSprite. Seu foco principal é descobrir evidências de ameaças viáveis e representar essas informações como um modelo. O design baseado em evidências do PASTA pode ser aplicado ao modelar ameaças em uma aplicação ou no ambiente que a suporta. Seu processo de sete estágios consiste em várias atividades que incorporam artefatos de segurança relevantes do ambiente, como relatórios de avaliação de vulnerabilidades.

**Trike**

Trike é uma metodologia e ferramenta de código aberto que adota uma abordagem centrada em segurança para a modelagem de ameaças. É comumente usado para se concentrar em permissões de segurança, casos de uso de aplicativos, modelos de privilégios e outros elementos que suportam um ambiente seguro.

**VAST**

O framework de modelagem de ameaças Visual, Ágil e Simples (VAST) faz parte de uma plataforma automatizada de modelagem de ameaças chamada ThreatModeler®. Muitas equipes de segurança optam por usar o VAST como uma maneira de automatizar e simplificar suas avaliações de modelagem de ameaças.

---

**Participação na Modelagem de Ameaças**

A modelagem de ameaças é frequentemente realizada por profissionais experientes em segurança, mas quase nunca é feita sozinha. Isso é especialmente verdadeiro quando se trata de segurança de aplicações. Os programas são sistemas complexos responsáveis por lidar com muitos dados e processar uma variedade de comandos de usuários e outros sistemas.

Uma das chaves para a modelagem de ameaças é fazer as perguntas certas:

1. O que estamos trabalhando?
2. Que tipos de coisas podem dar errado?
3. O que estamos fazendo a respeito?
4. Já abordamos tudo?
5. Fizemos um bom trabalho?

Leva tempo e prática para aprender a trabalhar com coisas como diagramas de fluxo de dados e árvores de ataque. No entanto, qualquer pessoa pode aprender a ser um modelador de ameaças eficaz. Independentemente do seu nível de experiência, participar desses exercícios sempre começa simplesmente fazendo as perguntas certas.

---

**Conclusões Importantes**

Muitas pessoas dependem de aplicações de software em seu dia a dia. Tornar seguras as aplicações que as pessoas usam nunca foi tão importante. A modelagem de ameaças é uma das principais maneiras de determinar se os controles de segurança estão em vigor para proteger a privacidade dos dados. Desenvolver as habilidades necessárias para liderar uma atividade de modelagem de ameaças é uma questão de prática. No entanto, mesmo um analista de segurança com pouca experiência pode ser um contribuinte valioso para o processo. Tudo começa aplicando uma mentalidade de atacante e pensando criticamente sobre como os dados são manipulados.

---

**Recursos para Mais Informações:**

1. Modelagem de Ameaças da OWASP

Essas informações fornecem uma compreensão abrangente da modelagem de ameaças, frameworks comuns e o papel crucial da segurança de aplicações. Explore os recursos adicionais fornecidos para aprofundar seu entendimento sobre esses tópicos.
