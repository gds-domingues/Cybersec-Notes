---
tipo: trabalho-academico
titulo_original: Projeto de Bloco —  TP5
arquivo_origem: 99 - Anexos/Projeto_de_Bloco___TP5.zip
sha256_origem: 8f7962d8d9336dd7411ad9ed03202ad125504d1bde99b4e87d31e873c77ac31b
estado_documento: material-importado
quantidade_arquivos: 1
areas_relacionadas:
- area/seguranca-de-dados-e-privacidade
- area/resposta-a-incidentes
tags:
- area/fatores-humanos-fraude-e-abuso
- tipo/trabalho-academico
- origem/anexo
- estudo/trabalho
- tema/fraude-e-abuso
- tema/privacidade
- tema/resposta-a-incidentes
cobertura_conteudo: completa
responsavel: gds_area_24
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar tecnicamente conceitos e recomendações de engenharia social/phishing e cotejar com a fonte original para confirmar escopo.
id_pratica: gds-24-f81563d2d6
titulo_pratica: Resposta a fraude e proteção de dados
origem_pratica: Proposta de estudo adaptada do material acadêmico. Consulte o enunciado original para os requisitos e critérios oficiais.
competencias_importadas:
- area/forense-digital
- area/fatores-humanos-fraude-e-abuso
- tema/privacidade
- tema/seguranca-web
competencias:
- Avaliar impacto de fraude
- Revisar consentimento
pre_requisitos:
- Gestão de privacidade
- Resposta a incidentes
entrega_esperada: Plano de melhoria após um caso fictício de fraude com dados pessoais.
criterios_avaliacao:
- Relaciona falhas de governança a medidas de proteção e treinamento.
- Define como acompanhar permissões, consentimento e ações corretivas.
papel_estudo: trabalho
disciplina: Projeto de bloco - Engenharia social
etapa: TP5
temas_anteriores:
- tema/seguranca-web
areas_importadas:
- area/forense-digital
- area/fatores-humanos-fraude-e-abuso
areas_de_origem:
- 11 - Segurança de dados e privacidade
- 19 - Resposta a incidentes
area_principal: 24 - Fatores humanos, fraude e abuso
ordem_etapa: 50
---
# Projeto de bloco - Engenharia social · TP5 - Resposta a fraude e proteção de dados

[[00 - Início e mapas/Faculdade/Disciplina - Projeto de bloco - Engenharia social|Projeto de bloco - Engenharia social]]  ·  [[24 - Fatores humanos, fraude e abuso/Trabalhos acadêmicos/Projeto de bloco - Engenharia social/Mapas/Mapa mental - TP5 - Resposta a fraude e proteção de dados|Mapa mental]]

Pacote original: [[99 - Anexos/Projeto_de_Bloco___TP5.zip]]. Arquivos internos: 1. SHA-256: 8f7962d8d9336dd7411ad9ed03202ad125504d1bde99b4e87d31e873c77ac31b.

## Mapas relacionados

- Área principal · [[24 - Fatores humanos, fraude e abuso/Mapa - Fatores humanos, fraude e abuso|Fatores humanos, fraude e abuso]]
- Conexões · [[11 - Segurança de dados e privacidade/Mapa - Segurança de dados e privacidade|Segurança de dados e privacidade]]  ·  [[19 - Resposta a incidentes/Mapa - Resposta a incidentes|Resposta a incidentes]]

Os originais extraídos estão sob 99 - Anexos/Extraídos/Projeto_de_Bloco___TP5. Binários não foram executados.

## Arquivos

- main.tex → 99 - Anexos/Extraídos/Projeto_de_Bloco___TP5/main.tex (15651 bytes, SHA-256 1e825e24be92951118a55072fde8fe008b6f1ea80bf490fee9cace0a15d06eab)

## main.tex

\titleGM % Título gerado pelo comando personalizado
 % Geração automática do índice

## Introdução

Este relatório apresenta uma simulação prática de um ataque de engenharia social, seguido da análise crítica das vulnerabilidades exploradas e da proposta de políticas e controles de privacidade destinados a mitigar ameaças semelhantes. O projeto parte da premissa de que a conscientização sobre segurança da informação, aliada à implementação de políticas eficazes de proteção de dados, é essencial para prevenir ataques direcionados, especialmente aqueles que envolvem manipulação psicológica, como o phishing.

Para ilustrar as falhas que podem ser exploradas por atacantes, foi desenvolvido um cenário fictício no qual um agente malicioso tenta enganar uma consultora de criptomoedas com a promessa de recebimento de tokens falsos da stablecoin USDT (Tether), visando obter Bitcoin real em troca. Este tipo de ataque, além de ser tecnicamente simples, explora vulnerabilidades humanas, como a confiança excessiva, o senso de urgência e o desejo de lucro rápido.

A simulação inclui a construção de uma página de phishing visualmente idêntica à plataforma legítima de troca de criptomoedas, acompanhada de um e-mail cuidadosamente redigido que utiliza técnicas clássicas de pretexting para ganhar a confiança da vítima.

### Cenário de Ataque - Phishing direcionado

O alvo desta simulação é uma consultora de investimentos em criptomoedas, ficticiamente nomeada como **Mariana Torres**. Mariana é conhecida por atuar de forma independente, assessorando clientes sobre alocação de criptoativos, mantendo perfis públicos em redes como LinkedIn, Twitter e fóruns especializados como o Reddit.

O atacante, assumindo a identidade de um investidor institucional fictício chamado **Daniel Lacerda**, envia um e-mail com o seguinte conteúdo:

quote

Assunto: Proposta de Parceria - Recebimento de USDT para conversão em BTC

Prezada Mariana,

Meu nome é Daniel Lacerda, sou representante do fundo internacional de investimentos digitais "Nexa Crypto Capital". Encontramos seu perfil no LinkedIn e ficamos impressionados com sua atuação no mercado de criptoativos.

Estamos em processo de expansão para o mercado brasileiro e buscamos especialistas locais para nos auxiliar na conversão de USDT para BTC com rapidez e segurança. Inicialmente, gostaríamos de enviar uma quantia simbólica de USDT (500,00) como teste, para posterior envio de volumes maiores.

Para isso, pedimos que acesse o painel exclusivo de recebimento no link abaixo e conecte sua carteira:

[https://painel-nexa-crypto.com/recebimento](https://painel-nexa-crypto.com/recebimento)

Assim que a conexão for concluída, nosso sistema enviará os USDT automaticamente.

Aguardamos sua confirmação.

Atenciosamente,

Daniel Lacerda

Nexa Crypto Capital

quote

A página indicada no link é uma réplica da interface do site https://www.trustwallet.com, desenvolvida para capturar a *seed phrase* ou as credenciais de login da carteira da vítima.

## Análise das Falhas de Privacidade que Permitiram o Ataque

A efetividade do ataque de phishing descrito anteriormente se deu não apenas pela sofisticação da engenharia social, mas principalmente por falhas críticas nas práticas de privacidade e segurança da informação da organização-alvo. Esta seção identifica e detalha essas falhas, classificando-as por categoria e impacto.

### Ausência de Política de Verificação de Contatos Externos

A consultora não dispunha de uma política formal ou procedimento para verificação da identidade de novos contatos que propõem parcerias financeiras. Isso permitiu que o atacante utilizasse um domínio personalizado e uma identidade falsa sem gerar desconfiança imediata.

**Consequência:** A ausência de critérios objetivos para validar a legitimidade de remetentes resultou na abertura do e-mail malicioso e no clique no link fraudulento.

### Falta de Treinamento em Reconhecimento de Phishing

Não havia qualquer registro ou evidência de treinamentos periódicos em engenharia social ou simulações de ataques para testar a capacidade de resposta da consultora frente a tentativas de fraude digital.

    
- **Sinais ignorados:**
    

        
- Domínio semelhante, mas não oficial
        
- Pressão sutil para ação imediata
        
- Promessa de ganho sem justificativa sólida
    

**Consequência:** O desconhecimento de boas práticas básicas favoreceu a execução bem-sucedida do ataque.

### Ausência de Gestão de Consentimento (Consent Management Platform - CMP)

A interação com o sistema falso ocorreu sem que houvesse qualquer mecanismo de mediação ou verificação de consentimento sobre o fornecimento de dados sensíveis, como a *seed phrase*.

**Impacto:** 

    
- A consultora inseriu informações críticas sem qualquer alerta de segurança.
    
- Nenhuma política local de proteção de dados foi aplicada na verificação da origem da solicitação.

### Política de Privacidade Inexistente ou Ineficiente

A inexistência de um documento claro e aplicável de política de privacidade impediu a consultora de entender limites, responsabilidades e riscos associados ao compartilhamento de dados com terceiros.

**Problemas observados:**

    
- Nenhuma distinção entre dados compartilháveis e confidenciais
    
- Falta de critérios para armazenamento e destruição de dados recebidos

### 5. Rastreabilidade Deficiente de Informações

Após o ataque, a consultora não possuía ferramentas ou práticas para rastrear quais dados foram compartilhados, quando e com quem. Isso dificultou a resposta e o entendimento do impacto da exposição.

table[h!]
\centering
tabular|l|p8cm|
\hline
**Falha Identificada** & **Descrição e Impacto** 

\hline
Verificação de Identidade & Contato com domínio falso não foi verificado antes da interação 

\hline
Treinamento Inexistente & Consultora não foi treinada para reconhecer elementos típicos de phishing 

\hline
Falta de CMP & Nenhuma etapa intermediária entre o contato externo e o fornecimento de dados 

\hline
Política de Privacidade & Ausente ou mal implementada, sem diretrizes de compartilhamento 

\hline
Ausência de Rastreabilidade & Incapacidade de auditar o que foi exposto após o incidente 

\hline
tabular
Falhas de Privacidade que Favoreceram o Sucesso do Ataque
table

## Proposta Detalhada de Políticas de Proteção de Dados e Mitigação de Ataques Futuros

Com base na análise das falhas de privacidade que permitiram o sucesso do ataque de phishing, esta seção apresenta propostas específicas de políticas e controles de proteção de dados. Cada proposta visa mitigar diretamente os riscos identificados e fortalecer a postura de segurança da organização.

### Implementação de um Programa de Treinamento em Engenharia Social

    
- **Objetivo:** Capacitar os colaboradores para reconhecerem tentativas de phishing, vishing, baiting e outras técnicas de engenharia social.
    
- **Periodicidade:** Treinamentos semestrais, com simulações práticas e testes de reconhecimento.
    
- **Ferramentas sugeridas:** KnowBe4, PhishER, simuladores internos com relatórios.

**Benefício:** Redução significativa de interações perigosas com e-mails e mensagens falsas, aumentando a resiliência humana contra ataques.

### Política de Verificação de Contatos Externos (KYC - Know Your Contact)

    
- **Objetivo:** Estabelecer um processo padrão para validar contatos e domínios antes de qualquer compartilhamento de dados.
    
- **Procedimento:** 
    

        
- Validação de domínio (verificação DNS, reputação WHOIS)
        
- Confirmação em múltiplos canais (ex: videoconferência + e-mail corporativo)
        
- Protocolo mínimo para identificação da entidade parceira
    

**Benefício:** Evita a aceitação de interações com entidades falsas ou domínios maliciosos.

### Adoção de uma Plataforma de Gerenciamento de Consentimento (CMP)

    
- **Objetivo:** Garantir que todo fornecimento de dados sensíveis passe por validações técnicas e jurídicas.
    
- **Funcionalidades esperadas:**
    

        
- Alertas de segurança antes da inserção de dados críticos
        
- Painel de histórico de consentimentos
        
- Expiração automática de acessos concedidos
    

    
- **Ferramentas recomendadas:** OneTrust, Cookiebot, Didomi

**Benefício:** Cria uma camada intermediária de controle que impede a entrega impulsiva de dados a terceiros.

### Elaboração e Divulgação de uma Política de Privacidade Clara

    
- **Objetivo:** Estabelecer critérios explícitos para coleta, uso, retenção e compartilhamento de dados.
    
- **Conteúdo sugerido:**
    

        
- Classificação de dados (público, restrito, confidencial)
        
- Regras de minimização de dados
        
- Procedimento para revogação de consentimento
    

**Benefício:** Promove maior consciência e responsabilidade no tratamento de informações pessoais e sensíveis.

### 5. Mecanismos de Rastreabilidade e Auditoria de Dados

    
- **Objetivo:** Permitir que o titular de dados saiba o ciclo de vida das informações compartilhadas.
    
- **Mecanismos:**
    

        
- Logs de acessos e exportações de dados
        
- Alertas sobre usos fora do padrão
        
- Dashboard de histórico de interações
    

**Benefício:** Em caso de incidente, é possível identificar com precisão o ponto de vazamento e os dados comprometidos.

1em

### 6. Mapeamento entre Falhas e Políticas Corretivas

table[h!]
\centering
tabular|p5cm|p8cm|
\hline
**Falha Identificada** & **Política Proposta** 

\hline
Falta de treinamento & Programa contínuo de capacitação contra engenharia social 

\hline
Ausência de verificação de contatos & Política de validação e autenticação de contatos externos 

\hline
Sem CMP para controle de dados & Adoção de CMP para consentimento e uso de dados sensíveis 

\hline
Política de privacidade fraca ou inexistente & Criação e divulgação de política estruturada e acessível 

\hline
Sem rastreabilidade de ações & Implementação de logs, trilhas de auditoria e alertas 

\hline
tabular
Correlação entre falhas e políticas de mitigação
table

## Conclusão

Este relatório apresentou um experimento completo de engenharia social, com ênfase na simulação de um ataque de phishing direcionado a uma consultora de criptomoedas. Através de uma abordagem dual — atuando tanto como **agente atacante** quanto como **defensor da privacidade** — foi possível compreender, de forma prática e crítica, as fragilidades humanas e organizacionais que permitem a ocorrência de ataques cibernéticos bem-sucedidos.

O ataque foi executado por meio da **clonagem de uma página legítima**, aliado a um pretexto cuidadosamente construído com base no contexto da vítima. Utilizando técnicas de persuasão e engenharia social, foi possível simular a coleta de dados sensíveis, como credenciais de acesso. Esse cenário refletiu uma realidade comum em ambientes corporativos: a ausência de processos maduros de proteção de dados e conscientização.

A análise das falhas revelou problemas recorrentes, como:

    
- Falta de treinamentos contínuos sobre engenharia social;
    
- Ausência de mecanismos robustos para verificação de contatos e links externos;
    
- Inexistência de plataformas para gestão de consentimento (CMP);
    
- Políticas de privacidade frágeis ou desconhecidas pelos colaboradores;
    
- Carência de trilhas de auditoria e rastreabilidade de dados.

Com base nessas vulnerabilidades, foi proposta a implementação de um conjunto de **políticas de proteção de dados** eficazes, que, se adotadas corretamente, podem reduzir significativamente o risco de ataques semelhantes. Dentre elas, destacam-se: treinamentos periódicos, políticas de verificação de identidade, uso de CMPs, maior transparência nas políticas de privacidade e rastreabilidade de interações com dados sensíveis.

### Recomendações Finais

    
- **Cultura de segurança da informação:** O fator humano é o elo mais frágil — investir em cultura é tão essencial quanto em tecnologia.
    
- **Simulações contínuas:** Ataques simulados (como phishing e vishing) devem ser realizados regularmente para avaliar e treinar os usuários.
    
- **Integração entre segurança e privacidade:** As áreas de segurança da informação e proteção de dados devem atuar em conjunto, garantindo uma abordagem holística.
    
- **Acompanhamento regulatório:** As políticas devem estar alinhadas à LGPD e outras legislações de proteção de dados vigentes.

**Em suma**, este projeto demonstrou que, ao aliar técnicas ofensivas com ações defensivas bem fundamentadas, é possível compreender os desafios da cibersegurança em profundidade e construir ambientes mais seguros, éticos e resilientes. A prevenção de ataques de engenharia social deve ser uma prioridade contínua e estratégica em qualquer organização.
