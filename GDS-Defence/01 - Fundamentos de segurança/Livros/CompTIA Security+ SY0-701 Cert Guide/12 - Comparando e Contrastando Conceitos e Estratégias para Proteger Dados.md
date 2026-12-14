---
tipo: referência
notion_id: 1c3b843c69aa813e8609e02c4a3ab19d
fonte_url: https://app.notion.com/p/1c3b843c69aa813e8609e02c4a3ab19d
titulo_original: Comparando e Contrastando Conceitos e Estratégias para Proteger Dados
caminho_original:
- GDS Defence
- Conteúdo
- 'Biblioteca '
- Biblioteca
- 'CompTIA Security+ SY0-701 Cert Guide '
- Capítulos
tags_originais:
- Arquitetura de Segurança
ultima_edicao_origem: '2025-03-27T17:39:22.949Z'
tags:
- area/fundamentos-de-seguranca
- tipo/referencia
- origem/gds-defence
- estudo/capitulo
- tema/principios-de-seguranca
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Biblioteca/Biblioteca/CompTIA Security+ SY0-701 Cert Guide/Capítulos/Comparando e Contrastando Conceitos e Estratégias  1c3b843c69aa813e8609e02c4a3ab19d.md
cobertura_conteudo: completa
responsavel: gds_area_01
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Validar tecnicamente conteúdo, exemplos e gabaritos com a fonte original; rever destino temático quando o conteúdo não for específico de hardware/firmware.
areas_de_origem:
- 25 - Hardware, firmware e sistemas embarcados
papel_estudo: capitulo
obra: CompTIA Security+ SY0-701 Cert Guide
capitulo: 12
areas_relacionadas:
- area/hardware-firmware-e-sistemas-embarcados
ordem_leitura: 24
---
# 12 - Comparando e Contrastando Conceitos e Estratégias para Proteger Dados

[[01 - Fundamentos de segurança/Livros/CompTIA Security+ SY0-701 Cert Guide/00 - Índice - CompTIA Security+ SY0-701 Cert Guide|CompTIA Security+ SY0-701 Cert Guide]]  ·  [[01 - Fundamentos de segurança/Livros/CompTIA Security+ SY0-701 Cert Guide/Questionários/12 - Questões de revisão|Prática]]  ·  [[01 - Fundamentos de segurança/Livros/CompTIA Security+ SY0-701 Cert Guide/11 - Compreendendo Métodos de Teste de Segurança e Avaliação de Vulnerabilidades|← Anterior]]  ·  [[01 - Fundamentos de segurança/Livros/CompTIA Security+ SY0-701 Cert Guide/13 - Compreendendo a Importância da Resiliência e Recuperação na Arquitetura de Segurança|Próximo →]]

Parte: 3
Capítulo: 12
Status: Done
Tags: Arquitetura de Segurança

Este capítulo aborda os seguintes tópicos relacionados ao Objetivo 3.3 (Comparar e contrastar conceitos e estratégias para proteger dados) do exame de certificação CompTIA Security+ SY0-701:

- Tipos de dados
- Classificações de dados
- Considerações gerais sobre dados
- Métodos para proteger dados

Este capítulo examina em profundidade a segurança de dados e discute vários tipos de dados, como dados regulados, segredos comerciais e propriedade intelectual, destacando a necessidade de compreender o que está sendo protegido. Ele abrange a prática de classificar dados com base em sua sensibilidade e impacto, discute os diferentes estados em que os dados existem e aborda questões especializadas, como a soberania dos dados e geolocalização. O capítulo também explora uma variedade de métodos para proteger dados, desde criptografia até configurações de permissões, fornecendo um recurso abrangente para aprimorar a segurança de dados nas organizações.

### Tópicos Fundamentais

**Tipos de Dados**

Na segurança de dados, compreender a variedade de tipos de dados é essencial para uma proteção eficaz e conformidade. É fundamental entender o que está sendo protegido, já que diferentes tipos de dados possuem níveis de sensibilidade distintos e estão sujeitos a diretrizes regulatórias específicas. Saber essas distinções auxilia na implementação de medidas de segurança adequadas:

**Tipos de Dados**

- **Dados Regulados:** Dados regulados estão sujeitos a leis e regulamentações devido à sua sensibilidade. Por exemplo, registros médicos são regulados pela Lei de Portabilidade e Responsabilidade de Seguro de Saúde (HIPAA) nos Estados Unidos, que exige controles rigorosos sobre o armazenamento e a transmissão desses dados.
- **Segredo Comercial:** Um segredo comercial é uma informação confidencial que dá a uma empresa uma vantagem competitiva sobre outras no setor. Um algoritmo proprietário usado para análise de dados pode ser considerado um segredo comercial, e sua divulgação não autorizada pode prejudicar gravemente a empresa.
- **Propriedade Intelectual (IP):** Propriedade Intelectual inclui obras criativas, invenções e designs protegidos por direitos legais, como patentes, direitos autorais ou marcas registradas. Se um engenheiro de software desenvolver um código exclusivo para uma empresa, esse código pode ser considerado protegido por direitos autorais, assim como o aplicativo de software.
- **Informação Legal:** Dados diretamente relacionados a processos ou obrigações legais se enquadram na categoria de informações legais. Contratos assinados ou acordos de funcionários, por exemplo, são documentos legais que exigem procedimentos específicos de manuseio e armazenamento.
- **Informações Financeiras:** Informações financeiras incluem todos os dados sobre as operações financeiras de uma organização, como balanços patrimoniais, demonstrações de resultados, relatórios de fluxo de caixa, registros fiscais e históricos de transações. Em muitas jurisdições, as informações financeiras estão sujeitas a regulamentações rigorosas, como a Lei Sarbanes-Oxley (SOX) nos Estados Unidos, que exige controles estritos sobre a integridade e a confidencialidade dos dados financeiros. A Lei Gramm-Leach-Bliley (GLBA) exige que instituições financeiras expliquem suas práticas de compartilhamento de informações aos clientes e protejam dados sensíveis. A conformidade com o Padrão de Segurança de Dados do Setor de Cartões de Pagamento (PCI DSS) também é essencial para organizações que lidam com transações de cartão de crédito. Acesso não autorizado ou divulgação de informações financeiras podem levar a repercussões legais e prejudicar gravemente a reputação e a confiança dos stakeholders.
- **Dados Legíveis por Humanos e Não Legíveis por Humanos:** Dados legíveis por humanos são compreensíveis sem a ajuda de uma máquina (por exemplo, um documento de texto ou um livro). Dados não legíveis por humanos, por outro lado, só podem ser compreendidos com a ajuda de software ou hardware específico (por exemplo, código de máquina ou arquivos criptografados).

---

**Classificações de Dados**

A classificação de dados é a prática de categorizar dados em vários tipos com base em seu nível de sensibilidade, requisitos de acessibilidade e o impacto que o acesso não autorizado poderia ter em uma organização ou indivíduos. A classificação adequada ajuda na gestão eficaz de dados e na aplicação de controles de segurança, garantindo que cada tipo de dado seja tratado adequadamente com base em sua importância e perfil de risco.

Para proteger um ativo, uma organização primeiro precisa entender o quão importante ele é. Por exemplo, a divulgação não autorizada do código-fonte de um produto pode ter um impacto maior na organização do que a divulgação de um guia de configuração pública. O primeiro passo na implementação de um processo de controle de acesso é classificar os ativos ou dados com base no potencial de dano que uma violação da confidencialidade, integridade ou disponibilidade desse ativo ou dado poderia causar.

Aqui estão algumas etiquetas de classificação de dados comumente usadas no setor comercial:

- **Confidencial ou Proprietário:** O acesso não autorizado a informações confidenciais ou proprietárias pode causar grandes danos a uma organização. Exemplos de informações ou ativos que poderiam receber esse tipo de classificação incluem código-fonte e segredos comerciais.
- **Sensível:** O acesso não autorizado a dados sensíveis pode causar algum dano à organização. Exemplos de informações ou ativos que poderiam receber essa classificação são e-mails internos e informações financeiras.
- **Público:** Dados públicos são informações abertamente disponíveis que podem ser acessadas livremente sem causar danos ou apresentar riscos se expostas. Eles não requerem o mesmo nível de controles de segurança rigorosos como dados sensíveis ou restritos. Por exemplo, comunicados de imprensa de uma agência governamental destinados à distribuição ampla são categorizados como dados públicos. O acesso ou disseminação não autorizada dessas informações não causaria impacto negativo significativo.
- **Restrito:** Dados restritos exigem o mais alto nível de medidas de segurança para proteger sua integridade, confidencialidade e disponibilidade. Devido à sua natureza sensível ou suas obrigações legais rigorosas, dados restritos exigem controles específicos para mitigar o risco de acesso não autorizado e o consequente dano financeiro, legal ou reputacional. Por exemplo, registros médicos de pacientes em um hospital geralmente são acessíveis apenas para profissionais médicos e alguns funcionários administrativos selecionados. Criptografar esses registros adiciona uma camada extra de segurança, e a divulgação não autorizada pode resultar em consequências legais e violar a privacidade do paciente. Portanto, dados restritos normalmente passam por criptografia e são acessíveis apenas a um grupo seleto de indivíduos autorizados dentro de uma organização.
- **Privado:** O acesso não autorizado a dados privados pode causar grandes danos à organização. Exemplos de informações ou ativos que poderiam receber essa classificação são informações de recursos humanos (por exemplo, salários de funcionários) e registros médicos.
- **Crítico:** Dados críticos são essenciais para a continuidade das operações de uma organização. A perda desse tipo de dado resultaria em perdas monetárias significativas para a organização.

Cada organização pode adotar um esquema de classificação ligeiramente diferente, mas é essencial que todas as áreas dentro da organização o utilizem de forma consistente. Para cada etiqueta, deve haver uma definição clara indicando quando ela deve ser aplicada e qual seria o dano causado pelo acesso não autorizado. Como a classificação de dados pode estar relacionada a tempos específicos ou outros fatores contextuais, o processo de classificação de ativos deve incluir informações sobre como alterar a classificação dos dados.

---

**Considerações Gerais sobre Dados**

Considerações gerais sobre dados abrangem os aspectos mais amplos de gestão e segurança de dados que se aplicam a diferentes tipos de dados e classificações. Essas considerações geralmente incluem, mas não se limitam a estados de dados, procedimentos de manuseio e medidas de segurança. Compreender esses aspectos fundamentais garante que uma organização possa proteger eficazmente seus ativos de dados.

**Estados dos Dados**

Compreender os diferentes estados em que os dados podem existir — especificamente, dados em repouso, dados em trânsito e dados em uso — é crucial para implementar medidas de segurança adequadas. Por exemplo, as estratégias para proteger os registros arquivados de funcionários de uma empresa, considerados dados em repouso, diferem significativamente das estratégias para proteger um e-mail contendo informações sensíveis sobre um projeto, caracterizado como dados em trânsito.

- **Dados em Repouso:** Dados em repouso não estão simplesmente inativos; são informações armazenadas em bancos de dados, sistemas de arquivos ou mídias de armazenamento. Um pendrive USB em sua mesa? Dados em repouso. Um disco rígido externo usado para fazer backup de arquivos? Também dados em repouso. Relatórios financeiros arquivados de uma organização armazenados em um servidor seguro são outro exemplo de dados em repouso. Embora os dados em repouso não estejam sendo usados ativamente, eles ainda exigem medidas de segurança, como algoritmos de criptografia fortes, para mitigar riscos como acesso não autorizado ou roubo de dados.
- **Dados em Trânsito:** Dados em trânsito referem-se a dados que estão se movendo de um local para outro, seja pela Internet ou por redes privadas. Quando um funcionário envia um e-mail com detalhes confidenciais de um cliente para outro departamento, esse e-mail é considerado dados em trânsito. Durante essa movimentação ativa, os dados estão vulneráveis a interceptação não autorizada, portanto, métodos como o TLS (Transport Layer Security) são essenciais para proteger esses dados.
- **Dados em Uso:** Quando os dados estão sendo acessados, processados ou manipulados, eles são classificados como dados em uso. Suponha que um prestador de serviços de saúde visualize os registros médicos de um paciente em seu sistema; esses dados estão suscetíveis a ameaças em tempo real, como visualização não autorizada. Medidas eficazes, como controles de acesso baseados em funções ou monitoramento em tempo real, garantem que apenas indivíduos autorizados possam interagir com esses dados.

**Soberania de Dados**

A soberania de dados refere-se aos requisitos legais e regulamentares que se aplicam aos dados com base em onde foram coletados ou processados. Essas leis geralmente determinam que os dados devem permanecer dentro das fronteiras do país onde foram originados. Por exemplo, a GDPR (Regulamento Geral de Proteção de Dados) na União Europeia (UE) exige que empresas armazenem os dados de cidadãos europeus dentro das fronteiras da UE, a menos que um nível equivalente de proteção seja garantido em outra jurisdição. A não conformidade com essas regulamentações pode resultar em penalidades severas, incluindo multas substanciais.

---

**Geolocalização**

A geolocalização é o processo de identificar ou estimar a localização geográfica de um objeto ou pessoa no mundo real, com base em informações digitais, como coordenadas de GPS. Esse conceito se estende além do Sistema de Posicionamento Global (GPS) convencional para incluir outras tecnologias e métodos, como marcação por GPS, geofencing e serviços de localização baseados em IP.

No contexto empresarial, o uso da geolocalização pode trazer vantagens, como a personalização de ofertas com base na localização do cliente, mas também levanta preocupações de segurança, especialmente em cenários BYOD (bring your own device) onde os funcionários utilizam dispositivos pessoais. Para proteger a privacidade e a segurança, muitas organizações optam por desativar recursos de geolocalização, incluindo o GPS, sempre que possível.

---

**Métodos para Proteger Dados**

O cenário da cibersegurança exige uma abordagem multifacetada para proteger dados. Os vários métodos frequentemente se sobrepõem e se complementam, criando uma postura de segurança robusta e em camadas. Vamos explorar alguns dos principais métodos de proteção de dados:

- **Restrições Geográficas:** Limitar o acesso aos dados com base na localização geográfica de um usuário ajuda a cumprir leis locais, reduzir o risco de ataques cibernéticos e proteger informações sensíveis. Por exemplo, uma instituição financeira dos EUA pode bloquear o acesso aos seus servidores a partir de países onde não opera, minimizando o risco de ataques cibernéticos internacionais.
- **Criptografia:** Criptografar dados transforma informações legíveis em um formato codificado, que só pode ser revertido para a forma original com uma chave de descriptografia. Se um usuário não autorizado interceptar um e-mail criptografado, ele não conseguirá entender o conteúdo sem a chave correta, garantindo a segurança das informações sensíveis durante a transmissão.
- **Hashing:** O hashing converte dados em uma sequência fixa de caracteres e é comumente usado para verificar a integridade dos dados. No armazenamento de senhas, por exemplo, algoritmos de hashing produzem valores hash em vez das senhas reais. Quando um usuário tenta fazer login, o sistema compara o valor hash da senha inserida com o hash armazenado, protegendo a senha original de exposição direta.
- **Mascaramento de Dados:** O mascaramento substitui dados específicos em um banco de dados por valores fictícios, mas estruturalmente semelhantes. Por exemplo, os quatro últimos dígitos de um número de CPF podem estar visíveis, enquanto o restante aparece como asteriscos. Esse método é frequentemente usado em atendimentos ao cliente, onde o pessoal precisa de acesso limitado aos dados do cliente.
- **Tokenização:** Na tokenização, informações sensíveis, como números de cartão de crédito, são substituídas por um valor "token" que não tem significado fora de contexto. Se um tokenizador substitui um número de cartão por uma sequência como "ABCD-EFGH-IJKL-MNOP", a segurança é reforçada porque o token em si não revela informações sensíveis em caso de violação de dados.
- **Obfuscação:** A obfuscação dificulta a compreensão dos dados sem comprometer sua funcionalidade. No caso de código-fonte, a obfuscação transforma o código em uma versão que é difícil de entender, fornecendo uma camada adicional de segurança contra manipulações não autorizadas.
- **Segmentação de Redes:** A segmentação envolve a divisão de uma rede em várias seções para isolar dados ou recursos. Por exemplo, em um ambiente corporativo, registros de RH sensíveis são mantidos em um segmento de rede separado, limitando o acesso cruzado e reduzindo o risco de violações internas.

---

**Restrições de Permissão**

Restrições de permissão especificam quem pode fazer o quê dentro de um sistema ou rede. Em um hospital, por exemplo, médicos podem ter acesso completo aos registros dos pacientes, enquanto o pessoal administrativo pode ter permissão apenas para visualizar detalhes de contato. Essas restrições limitam o potencial de acesso não autorizado ou modificação de dados sensíveis.
