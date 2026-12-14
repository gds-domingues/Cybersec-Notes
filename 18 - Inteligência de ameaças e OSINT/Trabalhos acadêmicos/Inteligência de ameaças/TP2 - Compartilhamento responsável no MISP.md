---
tipo: trabalho-academico
titulo_original: Threat Inletigence TP2
arquivo_origem: 99 - Anexos/Threat_Inletigence_TP2.zip
sha256_origem: 523b3e6c071ae8a05b7ad2f8719557b45ce141de7e594a41f6388b1c6c7fb6ef
estado_documento: material-importado
quantidade_arquivos: 1
areas_relacionadas:
- area/seguranca-de-dados-e-privacidade
tags:
- area/inteligencia-de-ameacas-e-osint
- tipo/trabalho-academico
- origem/anexo
- estudo/trabalho
- tema/inteligencia-de-ameacas
- tema/privacidade
classificacao_revisada: true
cobertura_conteudo: completa
responsavel: gds_area_18
estado_pendencia: sem_pendencias_identificadas
pendencias: []
id_pratica: gds-18-aaf10cda14
titulo_pratica: Compartilhamento responsável no MISP
origem_pratica: Proposta de estudo adaptada do material acadêmico. Consulte o enunciado original para os requisitos e critérios oficiais.
competencias_importadas:
- area/inteligencia-de-ameacas-e-osint
- area/blue-team-e-operacoes-de-seguranca
- area/resposta-a-incidentes
- area/governanca-riscos-e-conformidade
- tema/threat-intelligence
competencias:
- Organizar indicadores
- Classificar compartilhamento
pre_requisitos:
- Inteligência de ameaças
- Confidencialidade
entrega_esperada: Ficha de evento com objetos relacionados e justificativa do público autorizado.
criterios_avaliacao:
- Explica o vínculo entre cada objeto e o evento principal.
- Escolhe o nível de compartilhamento considerando origem e sensibilidade.
papel_estudo: trabalho
disciplina: Inteligência de ameaças
etapa: TP2
areas_importadas:
- area/inteligencia-de-ameacas-e-osint
- area/blue-team-e-operacoes-de-seguranca
- area/resposta-a-incidentes
- area/governanca-riscos-e-conformidade
areas_de_origem:
- 11 - Segurança de dados e privacidade
area_principal: 18 - Inteligência de ameaças e OSINT
ordem_etapa: 20
---
# Inteligência de ameaças · TP2 - Compartilhamento responsável no MISP

[[00 - Início e mapas/Faculdade/Disciplina - Inteligência de ameaças|Inteligência de ameaças]]  ·  [[18 - Inteligência de ameaças e OSINT/Trabalhos acadêmicos/Inteligência de ameaças/Mapas/Mapa mental - TP2 - Compartilhamento responsável no MISP|Mapa mental]]

Pacote original: [[99 - Anexos/Threat_Inletigence_TP2.zip]]. Arquivos internos: 1. SHA-256: 523b3e6c071ae8a05b7ad2f8719557b45ce141de7e594a41f6388b1c6c7fb6ef.

## Mapas relacionados

- Área principal · [[18 - Inteligência de ameaças e OSINT/Mapa - Inteligência de ameaças e OSINT|Inteligência de ameaças e OSINT]]
- Conexões · [[11 - Segurança de dados e privacidade/Mapa - Segurança de dados e privacidade|Segurança de dados e privacidade]]

Os originais extraídos estão sob 99 - Anexos/Extraídos/Threat_Inletigence_TP2. Binários não foram executados.

## Arquivos

- main.tex → 99 - Anexos/Extraídos/Threat_Inletigence_TP2/main.tex (7240 bytes, SHA-256 411dac2508c2210c97265591f4aeb0202451eb32144a2219bce747dac1a4b302)

## main.tex

\titleGM % Título gerado pelo comando personalizado
 % Geração automática do índice

## Criação de Eventos no MISP

Nesta etapa, foram criados eventos fictícios no MISP com base em um cenário simulado de incidente de segurança, com o objetivo de exercitar a modelagem de ameaças, organização de atributos e aplicação de boas práticas de Threat Intelligence.

### Descrição do Cenário

O cenário simulado consiste em uma campanha de *spear-phishing* direcionada a colaboradores de uma empresa fictícia do setor financeiro. Os e-mails continham um anexo malicioso disfarçado de documento corporativo, cujo objetivo era executar um malware que se comunicava com uma infraestrutura de comando e controle (C2) externa.

A partir desse cenário, foram criados cinco eventos distintos no MISP, representando variações da mesma campanha ao longo do tempo.

### Eventos Criados

Cada evento foi preenchido com os seguintes campos básicos:

    
- **Título:** Campanha de Phishing -- Julho 2025;
    
- **Data:** conforme o dia simulado do incidente;
    
- **Tipo de ameaça:** Phishing / Malware;
    
- **Classificação:** Organização interna;
    
- **Tags:** MITRE ATT\&CK (ex: attack.t1566.001 -- Spearphishing Attachment).

### Atributos Adicionados

Em cada evento foram adicionados, no mínimo, os seguintes atributos:

    
- **Endereço IP malicioso:** utilizado como servidor de C2;
    
- **Hash SHA256:** referente ao arquivo malicioso anexado ao e-mail;
    
- **Domínio suspeito:** usado para hospedagem do payload;
    
- **Endereço de e-mail:** remetente utilizado no spear-phishing;
    
- **URL de C2:** endpoint utilizado para comunicação após a infecção.

Esses atributos foram classificados adequadamente quanto ao tipo, categoria e nível de distribuição.

% ==============================
% Parte 2 – Expansão do Evento com Objetos
% ==============================

## Expansão do Evento com Objetos MISP

Após a criação dos eventos iniciais, foi realizada a expansão dos mesmos por meio da utilização de objetos MISP, permitindo maior contextualização e estruturação da informação.

### Objetos Utilizados

Foram adicionados pelo menos dois objetos por evento, incluindo:

    
- Objeto file: contendo metadados do arquivo malicioso, como nome, tamanho, tipo MIME, hash SHA256 e data de compilação;
    
- Objeto email: com informações do e-mail de spear-phishing, incluindo remetente, destinatário, assunto, corpo e anexos.

### Relacionamentos e Referências

Foram criados relacionamentos entre atributos e objetos, como:

    
- O arquivo malicioso relacionado à URL de C2;
    
- O e-mail relacionado ao domínio suspeito;
    
- Associação entre eventos distintos da mesma campanha fictícia.

Além disso, foram incluídas referências a fontes fictícias e links internos entre eventos para simular campanhas correlatas.

Essa abordagem demonstrou como a simples adição de objetos transforma indicadores isolados em inteligência mais compreensível e acionável.

% ==============================
% Parte 3 – Compartilhamento e Delegação
% ==============================

## Compartilhamento e Delegação de Eventos

Nesta fase, os eventos foram preparados para compartilhamento controlado entre organizações fictícias.

### Configuração de Compartilhamento

Os eventos foram configurados como compartilháveis com uma organização fictícia parceira, simulando um ambiente colaborativo de Threat Intelligence.

Também foi testada a funcionalidade de delegação de eventos para outras instâncias MISP, de forma simulada, avaliando o fluxo de colaboração entre equipes.

### Classificação com TLP

Foram aplicadas tags de classificação baseadas no *Traffic Light Protocol*, incluindo:

    
- **TLP:WHITE:** informações públicas;
    
- **TLP:AMBER:** informações sensíveis para compartilhamento restrito;
    
- **TLP:RED:** informações críticas, de uso interno.

### Reflexão sobre Compartilhamento

Em um contexto real, o compartilhamento adequado desses eventos pode:

    
- Ajudar outras organizações a detectar campanhas semelhantes;
    
- Reduzir o tempo de resposta a incidentes;
    
- Fortalecer a colaboração entre equipes de segurança.

Por outro lado, o compartilhamento irrestrito pode expor informações sensíveis, reforçando a importância de políticas claras de classificação e acesso.

% ==============================
% Considerações Finais da Atividade
% ==============================

## Aprendizados

Com essa simulação, foi possível compreender melhor:

    
- A importância da estruturação correta de eventos no MISP;
    
- O valor agregado pelo uso de objetos e relacionamentos;
    
- O papel das tags e do TLP no controle de disseminação da informação;
    
- Como perfis de agentes de ameaça podem ser inferidos a partir de padrões de ataque.

A atividade reforçou que o MISP não é apenas um repositório de indicadores, mas uma plataforma colaborativa de inteligência, onde o papel do analista é fundamental para transformar dados brutos em conhecimento útil para a defesa.
