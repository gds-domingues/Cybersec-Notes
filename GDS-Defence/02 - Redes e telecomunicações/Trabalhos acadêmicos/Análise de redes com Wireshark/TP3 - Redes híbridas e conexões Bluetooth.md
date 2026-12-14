---
tipo: trabalho-academico
titulo_original: Análise Técnica de Redes e Reconstrução de Ataques com Wireshark —  TP3
arquivo_origem: 99 - Anexos/Análise_Técnica_de_Redes_e_Reconstrução_de_Ataques_com_Wireshark___TP3.zip
sha256_origem: 02e3a2ae8abf82fd76d7664f4e419d4632bcdb98b76e542bf4f1f2ed6629d77e
estado_documento: material-importado
quantidade_arquivos: 2
areas_relacionadas:
- area/blue-team-e-operacoes-de-seguranca
tags:
- area/redes-e-telecomunicacoes
- tipo/trabalho-academico
- origem/anexo
- tecnologia/wireshark
- tecnologia/docker
- estudo/trabalho
- tema/analise-de-trafego
- tema/redes-sem-fio
classificacao_revisada: true
cobertura_conteudo: completa
responsavel: gds_area_02
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
id_pratica: gds-02-8338115970
titulo_pratica: Redes híbridas e conexões Bluetooth
origem_pratica: Proposta de estudo adaptada do material acadêmico. Consulte o enunciado original para os requisitos e critérios oficiais.
competencias_importadas:
- area/redes-e-telecomunicacoes
- area/engenharia-de-deteccao-e-threat-hunting
- area/forense-digital
- tema/dfir
competencias:
- Correlacionar fluxos
- Reconstruir eventos
pre_requisitos:
- Protocolos de rede
- Noções de virtualização
entrega_esperada: Linha do tempo com evidências de nuvem, máquinas virtuais e Bluetooth.
criterios_avaliacao:
- Identifica o ponto de observação e o fuso de cada registro.
- Distingue eventos relacionados de coincidências temporais.
papel_estudo: trabalho
disciplina: Análise de redes com Wireshark
etapa: TP3
temas_anteriores:
- tema/dfir
areas_importadas:
- area/redes-e-telecomunicacoes
- area/engenharia-de-deteccao-e-threat-hunting
- area/forense-digital
areas_de_origem:
- 15 - Blue Team e operações de segurança
area_principal: 02 - Redes e telecomunicações
ordem_etapa: 30
---
# Análise de redes com Wireshark · TP3 - Redes híbridas e conexões Bluetooth

[[00 - Início e mapas/Faculdade/Disciplina - Análise de redes com Wireshark|Análise de redes com Wireshark]]  ·  [[02 - Redes e telecomunicações/Trabalhos acadêmicos/Análise de redes com Wireshark/TP3 - Materiais/Mapa mental - TP3 - Redes híbridas e conexões Bluetooth|Mapa mental]]  ·  [[02 - Redes e telecomunicações/Trabalhos acadêmicos/Análise de redes com Wireshark/TP3 - Materiais/PDF - TP3 - Redes híbridas e Bluetooth - 108 páginas|PDF]]

Pacote original: [[99 - Anexos/Análise_Técnica_de_Redes_e_Reconstrução_de_Ataques_com_Wireshark___TP3.zip]]. Arquivos internos: 2. SHA-256: 02e3a2ae8abf82fd76d7664f4e419d4632bcdb98b76e542bf4f1f2ed6629d77e.

## Mapas relacionados

- Área principal · [[02 - Redes e telecomunicações/Mapa - Redes e telecomunicações|Redes e telecomunicações]]
- Conexões · [[15 - Blue Team e operações de segurança/Mapa - Blue Team e operações de segurança|Blue Team e operações de segurança]]

Os originais extraídos estão sob 99 - Anexos/Extraídos/Análise_Técnica_de_Redes_e_Reconstrução_de_Ataques_com_Wireshark___TP3. Binários não foram executados.

## Arquivos

- main.tex → 99 - Anexos/Extraídos/Análise_Técnica_de_Redes_e_Reconstrução_de_Ataques_com_Wireshark___TP3/main.tex (337459 bytes, SHA-256 5761bb97807e2f510ec6709c2651a4c750c5d224ffef6b30d0de1f61f0d0f24e)
- new.tex → 99 - Anexos/Extraídos/Análise_Técnica_de_Redes_e_Reconstrução_de_Ataques_com_Wireshark___TP3/new.tex (0 bytes, SHA-256 e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855)

## main.tex

pageanchor=false
\titleGM
 
roman
pageanchor=true

 
arabic

## Ambientes Virtualizados e Cloud: AWS e Hypervisors

A presente atividade concentra-se na investigação de ambientes
virtualizados e infraestruturas computacionais em nuvem sob a
perspectiva da forense computacional, considerando as particularidades
relacionadas à aquisição, preservação, identificação e análise de
evidências digitais.

O crescimento da utilização de infraestruturas virtualizadas,
containers e serviços de computação em nuvem modificou
significativamente os procedimentos tradicionais de investigação
forense. Diferentemente dos ambientes convencionais, nos quais
o investigador frequentemente possui acesso físico aos dispositivos,
os ambientes em nuvem introduzem diferentes camadas de abstração,
isolamento, gerenciamento e compartilhamento de recursos.

Para o desenvolvimento da atividade, foi especificado um laboratório
virtualizado baseado em Docker, destinado à reprodução controlada
de comunicações entre sistemas, à geração de tráfego, à captura
de pacotes e à representação dos mecanismos de observabilidade
disponibilizados pela Amazon Web Services (AWS).

Os resultados numéricos e registros apresentados nesta atividade
correspondem a um cenário experimental simulado, elaborado para
possibilitar a reprodução posterior dos procedimentos e a geração
dos respectivos artefatos digitais.

### forense\_tradicional\_vs\_cloud.txt

#### Forense computacional em ambientes tradicionais

A forense computacional tradicional caracteriza-se pela investigação
de sistemas nos quais existe acesso físico ou administrativo direto
aos dispositivos envolvidos em determinado incidente de segurança.

Nesse modelo, a aquisição de evidências pode envolver a análise de
discos rígidos, unidades SSD, memória RAM, interfaces de rede,
sistemas operacionais e dispositivos de armazenamento removíveis.

A investigação normalmente compreende as seguintes etapas:

    
- Identificação dos dispositivos relevantes;
    
- Isolamento do ambiente investigado;
    
- Aquisição de dados voláteis;
    
- Aquisição de imagens forenses de armazenamento;
    
- Cálculo de hashes criptográficos;
    
- Preservação das evidências originais;
    
- Análise das cópias de trabalho;
    
- Reconstrução cronológica dos acontecimentos;
    
- Documentação dos resultados.

A captura de tráfego pode ser realizada diretamente nas interfaces
físicas ou mediante recursos externos de monitoramento, tais como:

    
- Portas SPAN configuradas em switches gerenciáveis;
    
- Network TAPs;
    
- Interfaces configuradas em modo promíscuo;
    
- Sensores IDS e IPS;
    
- Ferramentas como Wireshark, tcpdump e TShark.

Uma das principais vantagens desse modelo consiste na possibilidade
de controlar diretamente o processo de aquisição. Entretanto,
intervenções inadequadas podem modificar o estado do equipamento
e comprometer a integridade das evidências.

#### Forense computacional em ambientes virtualizados

Em ambientes virtualizados, os sistemas operacionais são executados
sobre uma camada de abstração denominada *hypervisor*.

Essa camada permite que diferentes máquinas virtuais compartilhem
recursos físicos, mantendo ambientes computacionais logicamente
isolados.

A investigação forense passa a considerar não somente os artefatos
existentes no interior de cada máquina virtual, mas também os
artefatos produzidos pela própria infraestrutura de virtualização.

Entre os principais elementos de interesse encontram-se:

    
- Discos virtuais VMDK, VHDX e QCOW2;
    
- Snapshots de máquinas virtuais;
    
- Arquivos de configuração;
    
- Logs do hypervisor;
    
- Interfaces de rede virtuais;
    
- Switches virtuais;
    
- Estados de memória;
    
- Registros de migração de máquinas virtuais;
    
- Registros de criação, suspensão e exclusão de instâncias.

Uma característica relevante desses ambientes corresponde à
possibilidade de existência de comunicações entre máquinas virtuais
que não atravessam uma interface física de rede.

Consequentemente, a captura realizada exclusivamente na interface
física do servidor pode não visualizar determinados fluxos
internos.

Esse comportamento exige que a instrumentação forense seja
posicionada em pontos estratégicos da infraestrutura virtual.

#### Forense computacional em ambientes cloud

A computação em nuvem acrescenta novas camadas de abstração,
automação e gerenciamento à infraestrutura virtualizada.

Em ambientes como AWS, Google Cloud Platform e Microsoft Azure,
o acesso direto ao hardware físico normalmente não está disponível
ao cliente.

A investigação depende, portanto, dos mecanismos de observabilidade,
interfaces de programação, serviços gerenciados e permissões
disponibilizados pelo provedor.

Na AWS, destacam-se os seguintes recursos:

    
- Amazon EC2;
    
- Amazon Elastic Block Store (EBS);
    
- Amazon Virtual Private Cloud (VPC);
    
- VPC Flow Logs;
    
- VPC Traffic Mirroring;
    
- Amazon CloudWatch;
    
- AWS CloudTrail;
    
- AWS Identity and Access Management (IAM);
    
- Amazon Simple Storage Service (S3).

A utilização desses recursos permite investigar eventos relacionados
à comunicação de rede, alterações de infraestrutura, autenticação,
modificações de permissões e atividades realizadas por identidades
humanas ou automatizadas.

Entretanto, a aquisição depende das permissões concedidas,
da configuração dos serviços de auditoria, das políticas de retenção
e das limitações técnicas impostas pelo provedor.

#### Comparação entre os ambientes

table[H]
\centering
\small
tabularx\textwidth
|p2.7cm|X|X|X|
\hline
**Característica** &
**Tradicional** &
**Virtualizado** &
**Cloud** 

\hline

Acesso físico &
Disponível em muitos cenários &
Disponível ao administrador do host &
Normalmente restrito ao provedor 

\hline

Aquisição de disco &
Imagem física ou lógica &
Cópia de disco virtual &
Snapshots e exportações autorizadas 

\hline

Aquisição de memória &
Ferramentas locais &
Guest ou hypervisor compatível &
Dependente do sistema convidado
e dos recursos disponíveis 

\hline

Captura de rede &
Interface física, TAP ou SPAN &
Interfaces e switches virtuais &
Mirroring, agentes e registros de fluxo 

\hline

Registro administrativo &
Logs locais &
Logs do hypervisor &
CloudTrail e serviços equivalentes 

\hline

Isolamento &
Físico ou lógico &
Máquinas virtuais &
Contas, redes, identidades e instâncias 

\hline

Volatilidade &
Variável &
Elevada &
Elevada em recursos efêmeros 

\hline

Cadeia de custódia &
Controle direto &
Dependência da plataforma &
Dependência de APIs, permissões e auditoria 

\hline

Responsabilidade &
Organização investigada &
Organização e administrador &
Responsabilidade compartilhada 

\hline

tabularx
Comparação dos modelos de investigação forense.
tab:comparacao_forense
table

#### Modelo de responsabilidade compartilhada

Nos ambientes em nuvem, a investigação também depende da divisão
de responsabilidades entre o provedor e o consumidor do serviço.

O provedor mantém a responsabilidade pela infraestrutura física,
enquanto o cliente possui responsabilidades relacionadas aos
recursos, dados e configurações sob seu controle.

table[H]
\centering
\small
tabularx\textwidth|p4.5cm|X|X|
\hline
**Componente** &
**Provedor** &
**Cliente EC2** 

\hline
Segurança física & Responsável & Sem controle direto 

\hline
Hardware físico & Responsável & Sem controle direto 

\hline
Hypervisor gerenciado & Responsável & Acesso restrito 

\hline
Sistema operacional convidado & Infraestrutura de suporte &
Configuração e manutenção 

\hline
Aplicações & Infraestrutura de suporte & Responsável 

\hline
Dados armazenados & Proteção da infraestrutura &
Classificação e proteção dos dados 

\hline
Permissões IAM & Disponibilização do serviço &
Gerenciamento das permissões 

\hline
Logs e evidências & Disponibilização de recursos &
Configuração, coleta e preservação 

\hline
tabularx
Responsabilidade compartilhada em um cenário AWS EC2.
table

Dessa forma, a investigação em nuvem exige conhecimentos adicionais
relacionados à arquitetura do provedor, gerenciamento de
identidades, automação, APIs e governança de dados.

### metodos\_captura\_aws.txt

A Amazon Web Services disponibiliza diferentes mecanismos de
observabilidade que podem ser empregados de forma complementar
durante uma investigação forense.

Esses mecanismos apresentam diferentes níveis de granularidade,
permitindo desde a análise de metadados de comunicação até a
inspeção de pacotes individuais.

#### VPC Flow Logs

O VPC Flow Logs permite registrar informações relacionadas aos
fluxos de comunicação associados às interfaces de rede de uma VPC.

A habilitação pode ocorrer em diferentes níveis:

    
- Virtual Private Cloud;
    
- Subnet;
    
- Elastic Network Interface (ENI).

Os registros representam informações agregadas sobre os fluxos
observados, não constituindo uma captura integral de pacotes.

Entre os campos relevantes para a investigação encontram-se:

table[H]
\centering
\small
tabularx\textwidth|p4cm|X|
\hline
**Campo** & **Descrição** 

\hline
version & Versão do formato do registro 

\hline
account-id & Identificador da conta AWS 

\hline
interface-id & Identificador da interface de rede 

\hline
srcaddr & Endereço IP de origem 

\hline
dstaddr & Endereço IP de destino 

\hline
srcport & Porta de origem 

\hline
dstport & Porta de destino 

\hline
protocol & Número do protocolo IP 

\hline
packets & Quantidade de pacotes 

\hline
bytes & Quantidade de bytes 

\hline
start & Início do intervalo em Unix Timestamp 

\hline
end & Final do intervalo em Unix Timestamp 

\hline
action & Classificação ACCEPT ou REJECT 

\hline
log-status & Estado do registro produzido 

\hline
tabularx
Principais campos dos registros VPC Flow Logs.
table

Os identificadores numéricos dos protocolos permitem determinar
a natureza do tráfego registrado.

table[H]
\centering
tabular|c|c|
\hline
**Identificador** & **Protocolo** 

\hline
1 & ICMP 

6 & TCP 

17 & UDP 

47 & GRE 

50 & ESP 

51 & AH 

58 & ICMPv6 

\hline
tabular
Identificadores de protocolos IP.
table

Configuração mediante AWS CLI

A configuração de um Flow Log destinado ao CloudWatch Logs pode
ser realizada por meio do seguinte comando:

```bash
aws ec2 create-flow-logs \
  --resource-type VPC \
  --resource-ids "$VPC_ID" \
  --traffic-type ALL \
  --log-destination-type cloud-watch-logs \
  --log-group-name /forense/vpc-flow-logs \
  --deliver-logs-permission-arn "$ROLE_ARN" \
  --max-aggregation-interval 60
```
O comando pressupõe a existência de uma VPC autorizada, um
grupo de logs e uma função IAM com as permissões necessárias
para publicação dos registros.

Os parâmetros possuem as seguintes finalidades:

    
- resource-type: define o tipo de recurso;
    
- resource-ids: identifica a VPC monitorada;
    
- traffic-type ALL: inclui tráfego aceito e rejeitado;
    
- log-destination-type: define o destino dos logs;
    
- log-group-name: identifica o grupo de armazenamento;
    
- deliver-logs-permission-arn: especifica a função IAM;
    
- max-aggregation-interval: define o intervalo máximo
    configurado de agregação dos registros.

Resultados simulados

Para o cenário experimental, foram definidos três registros
representativos de comunicação.

table[H]
\centering
\scriptsize
tabularx\textwidth|X|X|c|c|r|r|c|
\hline
**Origem** &
**Destino** &
**Porta** &
**Proto.** &
**Pacotes** &
**Bytes** &
**Ação** 

\hline
10.10.0.10 & 10.10.0.20 & 8080 & TCP & 7 & 490 & ACCEPT 

\hline
10.10.0.20 & 10.10.0.10 & 49152 & TCP & 6 & 864 & ACCEPT 

\hline
10.10.0.10 & 10.10.0.20 & 22 & TCP & 3 & 180 & REJECT 

\hline
tabularx
Exemplo sintético de registros de fluxo.
table

Os dois primeiros registros representam uma comunicação
bidirecional com um servidor HTTP disponibilizado na porta 8080.

O terceiro registro representa uma tentativa de comunicação
com a porta TCP 22 rejeitada por um controle de rede hipotético.

A rejeição isolada não constitui comprovação de comprometimento.
Entretanto, a repetição de eventos semelhantes pode justificar
investigação adicional.

A principal limitação do VPC Flow Logs consiste na ausência
do conteúdo integral dos pacotes.

Consequentemente, não é possível reconstruir diretamente, somente
a partir desses registros, o conteúdo de uma requisição HTTP,
um arquivo transferido ou o conteúdo transportado por uma sessão
de aplicação.

Também existem categorias de tráfego que não são registradas,
incluindo determinadas comunicações com serviços de infraestrutura
da própria AWS.

#### AWS Traffic Mirroring

O Traffic Mirroring corresponde a um mecanismo de replicação
de tráfego associado às interfaces de rede compatíveis da AWS.

Seu funcionamento é semelhante, conceitualmente, ao espelhamento
de portas realizado em switches físicos.

A arquitetura é composta por quatro elementos fundamentais:

    
- **Traffic Mirror Source:** interface de origem
    cujo tráfego será monitorado;

    
- **Traffic Mirror Target:** recurso responsável
    pelo recebimento dos pacotes espelhados;

    
- **Traffic Mirror Filter:** conjunto de regras
    que determina quais comunicações serão copiadas;

    
- **Traffic Mirror Session:** associação entre
    origem, destino e filtro de monitoramento.

Encapsulamento VXLAN

O tráfego selecionado é transportado mediante encapsulamento
VXLAN, permitindo o encaminhamento da cópia dos pacotes ao
coletor forense.

O transporte utiliza a porta UDP 4789.

A estrutura lógica de encapsulamento pode ser representada
da seguinte maneira:

center

minipage0.85\textwidth
\centering
**Ethernet externa** 
[2mm]
$\downarrow$ 
[2mm]
**Cabeçalho IP externo** 
[2mm]
$\downarrow$ 
[2mm]
**UDP -- Porta 4789** 
[2mm]
$\downarrow$ 
[2mm]
**Cabeçalho VXLAN -- VNI** 
[2mm]
$\downarrow$ 
[2mm]
**Quadro Ethernet interno** 
[2mm]
$\downarrow$ 
[2mm]
**IP e protocolo de transporte originais** 
[2mm]
$\downarrow$ 
[2mm]
**Dados da aplicação**
minipage

center

O cabeçalho externo permite o transporte da cópia até o
destino configurado, enquanto a estrutura interna preserva
as informações da comunicação original selecionada.

O identificador VNI permite distinguir redes ou sessões
lógicas, entretanto não deve ser utilizado isoladamente como
mecanismo de autenticação ou atribuição de origem.

Aplicações forenses

O Traffic Mirroring possibilita:

    
- Reconstrução de sessões TCP;
    
- Inspeção de protocolos de aplicação;
    
- Identificação de comunicações anômalas;
    
- Alimentação de sistemas IDS;
    
- Análise de transferências não criptografadas;
    
- Investigação de movimentação lateral;
    
- Correlação de eventos com registros administrativos;
    
- Preservação de comunicações em arquivos PCAP.

Entretanto, o espelhamento não elimina mecanismos criptográficos
presentes nas comunicações originais.

Quando uma sessão utiliza TLS, o conteúdo da aplicação permanece
criptografado, salvo quando existem mecanismos adicionais e
autorizados de obtenção das chaves ou registros de sessão.

#### Amazon CloudWatch

O Amazon CloudWatch corresponde a uma plataforma de
monitoramento e observabilidade destinada à centralização
de logs, métricas, alarmes e indicadores operacionais.

Diferentemente do Traffic Mirroring, o CloudWatch não constitui,
por si só, um mecanismo de captura integral de pacotes.

Sua contribuição forense consiste principalmente na associação
entre eventos de aplicação, comportamento operacional e registros
de segurança.

A investigação pode utilizar:

    
- CloudWatch Logs;
    
- CloudWatch Logs Insights;
    
- CloudWatch Metrics;
    
- CloudWatch Alarms;
    
- CloudWatch Agent.

O agente unificado pode coletar registros produzidos pelo sistema
operacional e pelas aplicações, desde que adequadamente configurado.

Exemplo de configuração do agente

```bash
  "agent": 
    "metrics_collection_interval": 60
  ,
  "logs": 
    "logs_collected": 
      "files": 
        "collect_list": [
          
            "file_path": "/var/log/auth.log",
            "log_group_name": "/forense/auth",
            "log_stream_name": "instance_id"
          ,
          
            "file_path": "/var/log/nginx/access.log",
            "log_group_name": "/forense/nginx",
            "log_stream_name": "instance_id"
          
        ]
      
    
  

```
O exemplo considera uma distribuição Linux que utiliza o arquivo
/var/log/auth.log e possui o servidor Nginx instalado.

Diferentes distribuições podem utilizar arquivos alternativos
ou armazenamento de eventos mediante o *systemd-journald*.

A configuração associa os arquivos locais a grupos de logs
distintos, facilitando a correlação temporal e a identificação
da instância responsável por cada evento.

Consulta mediante CloudWatch Logs Insights

A seguinte consulta pode ser aplicada a registros de Flow Logs
no formato padrão:

```bash
fields @timestamp, @message
| parse @message "* * * * * * * * * * * * * *"
  as version, accountId, interfaceId,
     srcAddr, dstAddr, srcPort, dstPort,
     protocol, packets, bytes,
     startTime, endTime, action, logStatus
| filter action = "REJECT"
| stats count(*) as registros by srcAddr, dstAddr, dstPort
| sort registros desc
```
A consulta realiza as seguintes operações:

    
- Seleciona os registros existentes;
    
- Separa os campos conforme o formato padrão;
    
- Filtra os eventos classificados como REJECT;
    
- Agrupa os registros por origem, destino e porta;
    
- Ordena os resultados pela quantidade de registros.

A quantidade de registros agregados não deve ser confundida
com a quantidade de pacotes individuais.

#### Comparação dos mecanismos AWS

table[H]
\centering
\small
tabularx\textwidth|p3.1cm|X|X|X|
\hline
**Característica** &
**Flow Logs** &
**Traffic Mirroring** &
**CloudWatch** 

\hline

Dados coletados &
Metadados de fluxo &
Pacotes selecionados &
Logs e métricas 

\hline

Payload &
Não &
Quando capturado, sujeito à criptografia &
Dependente do log 

\hline

Reconstrução TCP &
Não diretamente &
Possível &
Não diretamente 

\hline

Identificação de rejeições &
Sim, nos fluxos registrados &
Limitada pelos pontos de captura &
Mediante registros associados 

\hline

Geração de PCAP &
Não &
Mediante coletor &
Não nativamente 

\hline

Análise histórica &
Sim &
Dependente da retenção &
Sim 

\hline

Volume de armazenamento &
Relativamente menor &
Potencialmente elevado &
Variável 

\hline

Aplicação principal &
Mapeamento de fluxos &
Inspeção de comunicações &
Correlação de eventos 

\hline
tabularx
Comparação dos mecanismos de observabilidade da AWS.
table

A utilização conjunta desses mecanismos proporciona maior
visibilidade investigativa do que sua utilização isolada.

### hypervisors\_captura.txt

#### Conceito de hypervisor

O hypervisor corresponde à camada responsável pela criação,
execução, gerenciamento e isolamento de máquinas virtuais.

Sua função consiste em intermediar a utilização dos recursos
físicos entre diferentes sistemas operacionais convidados.

Entre os recursos virtualizados encontram-se:

    
- Processadores;
    
- Memória RAM;
    
- Dispositivos de armazenamento;
    
- Interfaces de rede;
    
- Controladores de entrada e saída;
    
- Dispositivos periféricos.

Os hypervisors são tradicionalmente classificados em dois
grupos principais.

#### Hypervisor Tipo 1

Os hypervisors Tipo 1, também denominados *bare-metal*,
são arquiteturas nas quais a camada de virtualização opera
diretamente sobre os recursos de hardware, sem depender de um
sistema operacional hospedeiro convencional para executar
as máquinas virtuais.

Entre os exemplos encontram-se:

    
- VMware ESXi;
    
- Microsoft Hyper-V;
    
- Xen;
    
- KVM, integrado ao kernel Linux.

Embora o KVM utilize o kernel Linux, sua classificação como
Tipo 1 decorre da integração das funções de virtualização
ao próprio kernel, com suporte de componentes em espaço de usuário.

A arquitetura pode ser representada da seguinte forma:

center

minipage0.8\textwidth
\centering
**Máquinas Virtuais** 
[2mm]
VM 1 1cm VM 2 1cm VM 3 
[3mm]
$\downarrow$ 
[3mm]
**Hypervisor Tipo 1** 
[3mm]
$\downarrow$ 
[3mm]
**Hardware físico**
minipage

center

Essa arquitetura permite a implementação de mecanismos de
monitoramento em switches virtuais, interfaces virtuais
e sistemas administrativos da infraestrutura.

#### Hypervisor Tipo 2

Os hypervisors Tipo 2 são executados como aplicações sobre
um sistema operacional hospedeiro.

Entre os exemplos encontram-se:

    
- Oracle VirtualBox;
    
- VMware Workstation;
    
- VMware Fusion.

Sua arquitetura pode ser representada por:

center

minipage0.8\textwidth
\centering
**Máquinas Virtuais** 
[3mm]
$\downarrow$ 
[3mm]
**Hypervisor Tipo 2** 
[3mm]
$\downarrow$ 
[3mm]
**Sistema Operacional Hospedeiro** 
[3mm]
$\downarrow$ 
[3mm]
**Hardware físico**
minipage

center

Nesse modelo, o processo de investigação também deve considerar
os artefatos produzidos pelo sistema operacional hospedeiro,
incluindo processos, arquivos temporários, registros de execução
e interfaces de rede virtualizadas.

#### Impacto dos modos de rede na captura

Os modos de configuração da rede virtual influenciam diretamente
a visibilidade disponível ao investigador.

table[H]
\centering
\small
tabularx\textwidth|p3cm|X|X|
\hline
**Modo** &
**Funcionamento** &
**Impacto forense** 

\hline

NAT &
Compartilhamento de conectividade mediante tradução de endereços &
Pode exigir correlação entre endereços internos e traduzidos 

\hline

Bridge &
Integração lógica da VM à rede externa &
Facilita identificação do endereço da máquina virtual 

\hline

Host-only &
Comunicação restrita ao host e às VMs associadas &
Exige monitoramento da interface virtual correspondente 

\hline

Internal Network &
Comunicação restrita ao segmento virtual configurado &
Pode não produzir tráfego na interface física 

\hline

Virtual Switch &
Comutação de quadros entre interfaces virtuais &
Permite instrumentação e espelhamento quando suportados 

\hline
tabularx
Impacto dos modos de rede sobre a aquisição forense.
table

#### Análise de interfaces virtuais em Linux

Em sistemas Linux utilizados como hosts de virtualização,
a identificação das interfaces pode ser iniciada mediante
os seguintes comandos:

```bash
ip -br address

ip -d link show

bridge link

bridge fdb show
```
Os comandos permitem identificar:

    
- Interfaces físicas e virtuais;
    
- Endereços IP associados;
    
- Bridges existentes;
    
- Interfaces vinculadas aos bridges;
    
- Endereços MAC conhecidos pela tabela de encaminhamento.

Em um ambiente KVM administrado pelo libvirt, também podem ser
utilizados os seguintes comandos:

```bash
virsh list --all

virsh net-list --all

virsh domiflist vm-forense

virsh domblklist vm-forense

virsh dumpxml vm-forense
```
O comando domiflist identifica as interfaces associadas
à máquina virtual, enquanto domblklist permite identificar
os dispositivos de armazenamento.

O comando dumpxml disponibiliza a configuração da
máquina virtual para análise administrativa e forense.

Exemplo de saída simulada

```bash
 Interface   Type      Source    Model    MAC
 -------------------------------------------------------
 vnet0       network   default   virtio   52:54:00:10:00:10
 vnet1       network   default   virtio   52:54:00:10:00:20
```
A identificação da interface virtual permite selecionar
um ponto de captura mais próximo do sistema investigado.

```bash
sudo tcpdump -i vnet0 -nn -s 0 \
  -w captura_vm_forense.pcap
```
O parâmetro -s 0 solicita a captura com o comprimento
máximo disponibilizado pela ferramenta, evitando a truncagem
intencional dos pacotes pelo parâmetro de snapshot.

#### Diferenças entre virtualização e containers

Embora os containers também empreguem mecanismos de isolamento,
sua arquitetura apresenta diferenças fundamentais em relação
às máquinas virtuais.

O Docker utiliza funcionalidades do kernel do sistema
operacional, especialmente:

    
- Namespaces;
    
- Control Groups (cgroups);
    
- Sistemas de arquivos em camadas;
    
- Interfaces Ethernet virtuais (veth);
    
- Bridges de rede;
    
- Mecanismos de controle de capacidades.

Os containers Linux normalmente compartilham o kernel do host
Linux responsável por sua execução.

Em instalações Docker Desktop sobre outros sistemas operacionais,
esse kernel pode estar localizado em uma máquina virtual
intermediária.

table[H]
\centering
\small
tabularx\textwidth|p3.5cm|X|X|
\hline
**Característica** &
**Máquina virtual** &
**Container** 

\hline
Kernel & Próprio & Compartilhado com o host Linux 

\hline
Isolamento & Virtualização de hardware &
Isolamento de processos e recursos 

\hline
Armazenamento & Disco virtual &
Camadas de imagem e volumes 

\hline
Inicialização & Geralmente mais demorada &
Geralmente mais rápida 

\hline
Artefatos & Discos, snapshots e memória &
Imagens, volumes, logs e metadados 

\hline
Captura & Interface virtual ou hypervisor &
Namespace, veth ou bridge 

\hline
tabularx
Diferenças entre máquinas virtuais e containers.
table

O Docker foi selecionado como plataforma experimental para a
reprodução do tráfego de rede e da encapsulação VXLAN, mas
não substitui integralmente a infraestrutura de virtualização
gerenciada da AWS.

### artefatos\_virtualizados.txt

Artefatos digitais correspondem a estruturas de dados capazes
de preservar informações relevantes para a identificação,
reconstrução e contextualização de acontecimentos.

Em ambientes virtualizados, esses artefatos estão distribuídos
entre o sistema convidado, o host, a infraestrutura de
gerenciamento e os serviços de observabilidade.

#### Snapshots de máquinas virtuais

Snapshots representam estados preservados de determinados
componentes de uma máquina virtual ou volume de armazenamento.

Dependendo da tecnologia e configuração, podem incluir:

    
- Estado dos discos virtuais;
    
- Estado da memória RAM;
    
- Configuração dos dispositivos virtuais;
    
- Estado de execução da máquina virtual;
    
- Metadados temporais.

Nem todos os mecanismos de snapshot incluem memória RAM.

Por exemplo, um snapshot de volume Amazon EBS preserva
informações relacionadas ao armazenamento em bloco,
não correspondendo a uma imagem integral da memória
da instância EC2.

Criação de snapshot de volume EBS

```bash
aws ec2 create-snapshot \
  --volume-id "$VOLUME_ID" \
  --description "Aquisicao forense TP3" \
  --tag-specifications \
  'ResourceType=snapshot,Tags=[
    Key=Purpose,Value=Forensics,
    Key=Case,Value=TP3-ATV1
  ]'
```
O procedimento registra uma descrição e identificadores
associados à investigação.

A criação de snapshots deve considerar a consistência do
sistema de arquivos, a existência de operações de escrita
e a necessidade de preservar o estado operacional do sistema.

Em sistemas que permanecem ativos, a aquisição pode
corresponder a um estado consistente em relação a falhas,
sem necessariamente preservar a consistência lógica de todas
as aplicações.

Metadados do snapshot

```bash
aws ec2 describe-snapshots \
  --snapshot-ids "$SNAPSHOT_ID" \
  --output json > snapshot_metadata.json
```
O arquivo resultante pode conter informações como:

    
- Identificador do snapshot;
    
- Identificador do volume original;
    
- Data e horário de criação;
    
- Estado da operação;
    
- Tamanho do volume;
    
- Informações relacionadas à criptografia;
    
- Identificação da conta proprietária.

#### Logs do hypervisor

Os registros produzidos pelo hypervisor podem auxiliar na
reconstrução da cronologia dos eventos administrativos
relacionados às máquinas virtuais.

table[H]
\centering
\small
tabularx\textwidth|p3cm|X|X|
\hline
**Plataforma** &
**Artefato** &
**Finalidade** 

\hline

VMware ESXi &
vmkernel.log, hostd.log &
Eventos de infraestrutura e gerenciamento 

\hline

KVM/libvirt &
Journal do libvirt e logs QEMU &
Execução e configuração de máquinas virtuais 

\hline

VirtualBox &
VBox.log &
Eventos de execução e configuração 

\hline

Hyper-V &
Windows Event Logs &
Eventos administrativos e operacionais 

\hline

AWS EC2 &
CloudTrail e eventos disponibilizados &
Auditoria das ações acessíveis ao cliente 

\hline
tabularx
Principais registros de ambientes virtualizados.
table

Em um ambiente KVM/libvirt, os registros podem ser consultados
por meio do seguinte procedimento:

```bash
sudo journalctl -u libvirtd \
  --since "2026-12-01 14:00:00 UTC" \
  --until "2026-12-01 15:00:00 UTC" \
  --utc --no-pager
```
Em instalações que utilizam serviços modularizados do libvirt,
a consulta também pode exigir a seleção de unidades como
virtqemud.

#### Metadados de instâncias EC2

As instâncias EC2 possuem informações administrativas
fundamentais para a atribuição de evidências.

Entre os principais metadados encontram-se:

    
- Instance ID;
    
- Instance Type;
    
- Amazon Machine Image (AMI);
    
- Availability Zone;
    
- Região geográfica;
    
- Endereços IP;
    
- Interfaces ENI;
    
- Grupos de segurança;
    
- Identificadores de volumes;
    
- Tags administrativas.

A consulta pode ser realizada mediante uma identidade IAM
autorizada:

```bash
aws ec2 describe-instances \
  --instance-ids "$INSTANCE_ID" \
  --output json > ec2_metadata.json
```
Também é possível consultar informações selecionadas
a partir do próprio sistema convidado utilizando IMDSv2.

```bash
TOKEN=$(curl -fsS -X PUT \
  "http://169.254.169.254/latest/api/token" \
  -H "X-aws-ec2-metadata-token-ttl-seconds: 60")

curl -fsS \
  -H "X-aws-ec2-metadata-token: $TOKEN" \
  http://169.254.169.254/latest/dynamic/instance-identity/document

unset TOKEN
```
O procedimento utiliza um token temporário para consultar
o documento de identidade da instância.

A aquisição deve evitar a coleta desnecessária de credenciais
temporárias, tokens de sessão e outros segredos existentes
nos serviços de metadados.

Representação sintética dos metadados

```bash
  "accountId": "000000000000",
  "instanceId": "i-00000000000000001",
  "instanceType": "m6i.large",
  "privateIp": "10.10.0.10",
  "region": "us-east-1",
  "availabilityZone": "us-east-1a",
  "architecture": "x86_64",
  "pendingTime": "2026-12-01T14:00:00Z"

```
Os identificadores apresentados são fictícios e representam
a estrutura de um documento de identidade de instância.

#### Registros administrativos do CloudTrail

O AWS CloudTrail possibilita a investigação de determinadas
ações executadas na infraestrutura AWS.

Entre os eventos relevantes para o cenário investigado
encontram-se:

    
- RunInstances;
    
- StopInstances;
    
- TerminateInstances;
    
- CreateSnapshot;
    
- DeleteSnapshot;
    
- CreateTrafficMirrorSession;
    
- DeleteTrafficMirrorSession;
    
- AuthorizeSecurityGroupIngress;
    
- RevokeSecurityGroupIngress.

A análise desses registros permite correlacionar alterações
administrativas com os eventos observados nas evidências
de rede.

```bash
aws cloudtrail lookup-events \
  --lookup-attributes \
  AttributeKey=EventName,AttributeValue=CreateSnapshot \
  --start-time 2026-12-01T14:00:00Z \
  --end-time 2026-12-01T15:00:00Z \
  --output json > cloudtrail_snapshots.json
```
A consulta considera eventos de gerenciamento disponíveis
na região selecionada e está sujeita às limitações de
retenção e disponibilidade do serviço.

#### Artefatos específicos de containers

Complementarmente aos artefatos das máquinas virtuais,
foram considerados os registros produzidos pelo Docker.

```bash
docker ps -a --no-trunc

docker inspect ec2-source

docker network inspect cloud-forense

docker image ls --digests

docker logs --timestamps ec2-source

docker diff ec2-source
```
Os comandos permitem identificar:

    
- Containers ativos e finalizados;
    
- Configuração de execução;
    
- Endereços IP e interfaces;
    
- Imagens utilizadas;
    
- Identificadores de conteúdo;
    
- Logs de aplicação;
    
- Alterações na camada gravável do container.

O comando docker diff não substitui uma aquisição
integral do sistema de arquivos, mas pode auxiliar na
identificação preliminar de arquivos adicionados,
modificados ou removidos.

#### Classificação das evidências

table[H]
\centering
\small
tabularx\textwidth|p3.5cm|X|p2.7cm|
\hline
**Artefato** &
**Informações recuperáveis** &
**Volatilidade** 

\hline
Memória RAM & Processos, conexões e estados de execução &
Muito elevada 

\hline
Interfaces virtuais & Comunicações ativas &
Elevada 

\hline
PCAP & Pacotes adquiridos durante o monitoramento &
Persistente após aquisição 

\hline
Logs de containers & Eventos de aplicação &
Dependente da retenção 

\hline
Snapshots de disco & Conteúdo de armazenamento &
Persistente até exclusão 

\hline
Flow Logs & Metadados de comunicação &
Dependente da retenção 

\hline
CloudTrail & Eventos administrativos &
Dependente da configuração 

\hline
Metadados EC2 & Identidade e contexto da instância &
Variável 

\hline
tabularx
Classificação dos artefatos segundo sua volatilidade.
table

A priorização da aquisição deve considerar a volatilidade,
a relevância investigativa e o impacto operacional do
procedimento aplicado.

### aws\_traffic\_mirroring.txt

#### Planejamento do ambiente experimental

Para a reprodução dos mecanismos de espelhamento de tráfego,
foi projetado um ambiente experimental baseado em containers
Docker conectados a uma rede virtual isolada.

O ambiente utiliza três componentes:

    
- **EC2 Source:** representa a instância monitorada
    e realiza requisições HTTP;

    
- **Application Server:** representa um servidor
    de aplicação responsável por responder às requisições;

    
- **Forensic Collector:** representa o destino
    responsável pelo recebimento de pacotes encapsulados
    em VXLAN.

table[H]
\centering
\small
tabularx\textwidth|p3.4cm|p3cm|X|
\hline
**Componente** &
**Endereço IP** &
**Responsabilidade** 

\hline
ec2-source & 10.10.0.10 & Origem da comunicação monitorada 

\hline
application-server & 10.10.0.20 & Serviço HTTP TCP/8080 

\hline
forensic-collector & 10.10.0.30 & Recepção VXLAN UDP/4789 

\hline
Gateway Docker & 10.10.0.1 & Gateway lógico da rede 

\hline
tabularx
Endereçamento do ambiente experimental.
table

#### Ferramentas utilizadas

table[H]
\centering
\small
tabularx\textwidth|p3.5cm|p3cm|X|
\hline
**Ferramenta** &
**Versão adotada** &
**Finalidade** 

\hline
Docker Engine & Estável disponível & Execução dos containers 

\hline
Docker Compose & V2 atualizada & Orquestração do laboratório 

\hline
Ubuntu & 24.04 LTS & Sistema base do laboratório 

\hline
Python & 3.12.x & Serviço HTTP e automação 

\hline
Scapy & Versão estável & Encapsulamento de pacotes 

\hline
tcpdump & Versão do repositório & Aquisição de tráfego 

\hline
TShark & Versão do repositório & Análise de protocolos 

\hline
AWS CLI & 2.x & Configuração da infraestrutura AWS 

\hline
SHA-256 & FIPS 180-4 & Verificação de integridade 

\hline
tabularx
Ferramentas previstas para o laboratório.
table

A utilização de versões efetivamente instaladas deverá ser
confirmada durante a execução mediante a extensão dos
registros de inventário.

Para garantir reprodutibilidade, as versões e os digests das
imagens deverão ser fixados após a construção do ambiente.

#### Arquitetura lógica

center

minipage0.88\textwidth
\centering
**Rede virtual cloud-forense -- 10.10.0.0/24** 
[4mm]

ec2-source 

10.10.0.10 
[2mm]

$\updownarrow$ HTTP/TCP 8080 $\updownarrow$ 
[2mm]

application-server 

10.10.0.20 
[4mm]

\hrule

4mm

**Espelhamento da comunicação em ec2-source** 
[2mm]

$\downarrow$ 
[2mm]

**Encapsulamento VXLAN -- VNI 100** 
[2mm]

$\downarrow$ UDP 4789 
[2mm]

forensic-collector 

10.10.0.30 
[2mm]

$\downarrow$ 
[2mm]

captura\_aws\_mirroring.pcap 
[2mm]

$\downarrow$ 
[2mm]

**Análise e verificação SHA-256**
minipage

center

#### Construção da imagem Docker

O ambiente utiliza uma imagem personalizada contendo
as ferramentas necessárias para geração, aquisição e
análise de tráfego.

Dockerfile

```bash
FROM ubuntu:24.04

ENV DEBIAN_FRONTEND=noninteractive
ENV TZ=UTC

RUN apt-get update && apt-get install -y \
    python3 \
    python3-venv \
    python3-pip \
    tcpdump \
    tshark \
    iproute2 \
    iputils-ping \
    curl \
    ca-certificates \
    coreutils \
    && rm -rf /var/lib/apt/lists/*

RUN python3 -m venv /opt/venv

RUN /opt/venv/bin/pip install \
    --no-cache-dir --upgrade pip scapy

ENV PATH="/opt/venv/bin:$PATH"

WORKDIR /lab

CMD ["sleep", "infinity"]
```
A imagem disponibiliza um ambiente Linux comum aos três
componentes experimentais.

A utilização de um ambiente virtual Python evita conflitos
com o gerenciamento de pacotes da distribuição Linux.

O pacote Scapy permite manipular estruturas de protocolos,
incluindo cabeçalhos Ethernet, IP, UDP e VXLAN.

#### Orquestração mediante Docker Compose

compose.yaml

```bash
services:

  ec2-source:
    build: .
    container_name: ec2-source
    command: sleep infinity
    cap_add:
      - NET_RAW
    volumes:
      - ./scripts:/lab/scripts:ro
      - ./evidencias:/evidencias
    networks:
      cloud-forense:
        ipv4_address: 10.10.0.10

  application-server:
    build: .
    container_name: application-server
    command:
      - python3
      - -u
      - /lab/scripts/http_server.py
    volumes:
      - ./scripts:/lab/scripts:ro
    networks:
      cloud-forense:
        ipv4_address: 10.10.0.20

  forensic-collector:
    build: .
    container_name: forensic-collector
    command: sleep infinity
    cap_add:
      - NET_RAW
    volumes:
      - ./evidencias:/evidencias
    networks:
      cloud-forense:
        ipv4_address: 10.10.0.30

networks:
  cloud-forense:
    name: cloud-forense
    driver: bridge
    internal: true
    ipam:
      config:
        - subnet: 10.10.0.0/24
          gateway: 10.10.0.1
```
A rede foi definida como interna para restringir as
comunicações experimentais ao segmento virtual configurado.

Os containers utilizados para captura recebem a capacidade
NET\_RAW, necessária para operações com sockets
de baixo nível.

Não foi utilizada a opção privileged, evitando
a concessão desnecessária de privilégios abrangentes.

#### Implementação do servidor HTTP

O servidor de aplicação será responsável pela produção
de respostas determinísticas, permitindo a análise
posterior do conteúdo transportado.

http\_server.py

```bash
from http.server import BaseHTTPRequestHandler
from http.server import HTTPServer

import json
from datetime import datetime, timezone

class ForensicHandler(BaseHTTPRequestHandler):

    protocol_version = "HTTP/1.1"

    def do_GET(self):

        if self.path == "/health":
            status = 200
            payload = "status": "healthy"

        elif self.path == "/api/status":
            status = 200
            payload = 
                "service": "forensic-lab",
                "status": "online"
            

        elif self.path == "/api/restricted":
            status = 403
            payload = 
                "error": "access_denied"
            

        else:
            status = 404
            payload = 
                "error": "not_found"
            

        body = json.dumps(payload).encode()

        self.send_response(status)

        self.send_header(
            "Content-Type", "application/json"
        )

        self.send_header(
            "Content-Length", str(len(body))
        )

        self.send_header("Connection", "close")

        self.end_headers()
        self.wfile.write(body)

        event = 
            "timestamp": datetime.now(
                timezone.utc
            ).isoformat(),
            "src_ip": self.client_address[0],
            "method": "GET",
            "path": self.path,
            "status": status
        

        print(json.dumps(event), flush=True)

server = HTTPServer(
    ("0.0.0.0", 8080),
    ForensicHandler
)

server.serve_forever()
```
O servidor disponibiliza três endpoints principais:

table[H]
\centering
\small
tabularx\textwidth|p4cm|c|X|
\hline
**Endpoint** &
**HTTP Status** &
**Finalidade** 

\hline
/health & 200 & Verificação de disponibilidade 

\hline
/api/status & 200 & Consulta de estado do serviço 

\hline
/api/restricted & 403 &
Representação de acesso não autorizado 

\hline
/unknown & 404 &
Requisição a recurso inexistente 

\hline
tabularx
Endpoints experimentais do servidor HTTP.
table

O registro HTTP 403 representa uma rejeição na camada de
aplicação, não devendo ser confundido com um registro
REJECT de um controle de segurança da camada de rede.

#### Implementação do espelhamento VXLAN

Para reproduzir o funcionamento conceitual do Traffic
Mirroring, foi elaborado um programa Python destinado
à captura das comunicações HTTP e ao envio de cópias
encapsuladas para o coletor forense.

mirror.py

```bash
from scapy.all import (
    sniff,
    send,
    Ether,
    IP,
    UDP,
    VXLAN
)

SOURCE = "10.10.0.10"
COLLECTOR = "10.10.0.30"
APPLICATION = "10.10.0.20"

VNI = 100

counter = 0

def mirror_packet(packet):

    global counter

    if not packet.haslayer(Ether):
        return

    if not packet.haslayer(IP):
        return

    inner_frame = Ether(bytes(packet[Ether]))

    mirrored_packet = (
        IP(
            src=SOURCE,
            dst=COLLECTOR
        )
        / UDP(
            sport=55000,
            dport=4789
        )
        / VXLAN(
            flags=0x08,
            vni=VNI
        )
        / inner_frame
    )

    send(
        mirrored_packet,
        verbose=False
    )

    counter += 1

    print(
        f"mirrored=counter "
        f"vni=VNI "
        f"collector=COLLECTOR",
        flush=True
    )

capture_filter = (
    "tcp port 8080 "
    "and host 10.10.0.10 "
    "and host 10.10.0.20"
)

print("Traffic mirroring laboratory started", flush=True)

sniff(
    iface="eth0",
    filter=capture_filter,
    prn=mirror_packet,
    store=False
)
```
O funcionamento do programa pode ser dividido em seis
etapas principais.

    
- Monitoramento da interface eth0 do
    container de origem;

    
- Seleção de pacotes TCP associados à porta 8080;

    
- Preservação do quadro Ethernet observado;

    
- Construção de cabeçalhos externos IP e UDP;

    
- Adição do cabeçalho VXLAN com VNI 100;

    
- Encaminhamento da cópia ao coletor forense.

O filtro restringe a captura às comunicações entre os
componentes autorizados do laboratório.

Como o tráfego de espelhamento utiliza UDP 4789, ele não
corresponde ao filtro TCP 8080, evitando a recaptura
recursiva dos próprios pacotes encapsulados.

A implementação constitui uma reprodução experimental
do transporte VXLAN e não uma implementação completa
do serviço gerenciado da AWS.

Entre as diferenças encontram-se o ponto de aquisição,
o cálculo da porta UDP de origem, o tratamento de carga,
a aplicação de filtros e os mecanismos de atribuição
disponibilizados pela infraestrutura real.

#### Inicialização do ambiente

A estrutura de diretórios prevista para o laboratório é
representada a seguir.

```bash
atividade1/
|-- Dockerfile
|-- compose.yaml
|-- scripts/
|   |-- http_server.py
|   |-- mirror.py
|   |-- gerar_trafego.sh
|   |-- extrair_vxlan.py
|   `-- gerar_flowlogs.py
`-- evidencias/
```
A inicialização poderá ser realizada mediante:

```bash
mkdir -p scripts evidencias

docker compose build --pull

docker compose up -d

docker compose ps

docker network inspect cloud-forense
```
Para registrar o inventário das ferramentas utilizadas,
propõe-se a execução dos seguintes comandos:

```bash
docker version

docker compose version

docker exec ec2-source python3 --version

docker exec ec2-source tcpdump --version

docker exec forensic-collector tshark --version

docker exec ec2-source pip show scapy
```
O inventário permite associar cada aquisição à versão
efetivamente utilizada da ferramenta correspondente.

#### Aquisição dos pacotes espelhados

O coletor forense deverá iniciar a captura antes do início
da geração do tráfego experimental.

```bash
docker exec -it forensic-collector \
  tcpdump -i eth0 -nn -s 0 -U \
  'udp dst port 4789' \
  -w /evidencias/captura_aws_mirroring.pcap
```
Os parâmetros apresentam as seguintes finalidades:

table[H]
\centering
\small
tabularx\textwidth|p3cm|X|
\hline
**Parâmetro** & **Finalidade** 

\hline
-i eth0 & Seleciona a interface monitorada 

\hline
-nn & Desabilita resolução de nomes e portas 

\hline
-s 0 & Solicita comprimento máximo de captura 

\hline
-U & Realiza gravação dos pacotes sem esperar
o preenchimento completo do buffer de saída 

\hline
udp dst port 4789 & Seleciona o tráfego VXLAN 

\hline
-w & Define o arquivo de saída 

\hline
tabularx
Parâmetros empregados na captura de tráfego.
table

Em um segundo terminal, deverá ser iniciada a reprodução
do mecanismo de espelhamento:

```bash
docker exec -it ec2-source \
  python3 /lab/scripts/mirror.py
```
Em um terceiro terminal, poderá ser realizada a
geração controlada das comunicações.

#### Geração de tráfego experimental

Para possibilitar a análise de diferentes condições de
resposta HTTP, foi planejado um conjunto de requisições
controladas.

gerar\_trafego.sh

```bash
#!/bin/sh

set -eu

BASE_URL="http://10.10.0.20:8080"

for endpoint in \
    /health \
    /api/status \
    /api/status \
    /api/restricted \
    /unknown \
    /health
do

    printf "\nRequest: %s\n" "$endpoint"

    curl \
      --silent \
      --show-error \
      --max-time 5 \
      --http1.1 \
      --header "Connection: close" \
      --write-out "\nHTTP status: %http_code\n" \
      "$BASE_URL$endpoint"

    sleep 1

done
```
A execução será realizada no container de origem:

```bash
docker exec ec2-source \
  sh /lab/scripts/gerar_trafego.sh
```
O programa realiza seis requisições HTTP independentes.

Foram incluídos acessos bem-sucedidos, uma tentativa de
acesso a um endpoint restrito e uma consulta a um
recurso inexistente.

Saída esperada da execução

```bash
Request: /health
"status": "healthy"
HTTP status: 200

Request: /api/status
"service": "forensic-lab", "status": "online"
HTTP status: 200

Request: /api/status
"service": "forensic-lab", "status": "online"
HTTP status: 200

Request: /api/restricted
"error": "access_denied"
HTTP status: 403

Request: /unknown
"error": "not_found"
HTTP status: 404

Request: /health
"status": "healthy"
HTTP status: 200
```
Os resultados sintéticos representam o comportamento
determinístico estabelecido pelo servidor experimental.

Após a geração das comunicações, o programa de espelhamento
e o tcpdump deverão ser interrompidos de maneira controlada
para permitir a conclusão da gravação das evidências.

#### Captura de referência

Para validar o processo de espelhamento, também deverá
ser realizada uma captura de referência diretamente na
interface do container monitorado.

```bash
docker exec -it ec2-source \
  tcpdump -i eth0 -nn -s 0 -U \
  'tcp port 8080 and host 10.10.0.20' \
  -w /evidencias/captura_referencia.pcap
```
Esse processo deverá ocorrer simultaneamente à captura
realizada no coletor.

A comparação entre a captura de referência e os pacotes
desencapsulados permite identificar possíveis perdas,
duplicações ou divergências.

A ordem dos pacotes pode variar em decorrência do
processamento paralelo e dos mecanismos de buffering.

#### Desencapsulamento dos pacotes

Após a aquisição, o conteúdo VXLAN deverá ser interpretado
para recuperação dos quadros Ethernet internos.

extrair\_vxlan.py

```bash
from scapy.all import (
    PcapReader,
    PcapWriter,
    Ether,
    UDP,
    VXLAN
)

INPUT = "/evidencias/captura_aws_mirroring.pcap"

OUTPUT = "/evidencias/captura_aws_interna.pcap"

valid_packets = 0
discarded_packets = 0

writer = PcapWriter(
    OUTPUT,
    linktype=1,
    sync=True
)

with PcapReader(INPUT) as reader:

    for packet in reader:

        if not packet.haslayer(UDP):
            discarded_packets += 1
            continue

        if packet[UDP].dport != 4789:
            discarded_packets += 1
            continue

        if packet.haslayer(VXLAN):
            vxlan = packet[VXLAN]
        else:
            vxlan = VXLAN(
                bytes(packet[UDP].payload)
            )

        if vxlan.vni != 100:
            discarded_packets += 1
            continue

        inner = Ether(
            bytes(vxlan.payload)
        )

        inner.time = packet.time

        writer.write(inner)

        valid_packets += 1

writer.close()

print(f"Extracted packets: valid_packets")
print(f"Discarded packets: discarded_packets")
```
O procedimento realiza a leitura sequencial da captura
original, identifica os pacotes VXLAN e preserva seus
quadros internos em um novo arquivo PCAP.

O timestamp atribuído ao quadro extraído corresponde
ao momento de aquisição do pacote encapsulado pelo
coletor, não necessariamente ao instante exato de
transmissão do quadro original.

O arquivo original deverá permanecer preservado,
enquanto o arquivo desencapsulado será classificado
como evidência derivada.

#### Geração de registros de fluxo representativos

Como o ambiente Docker não disponibiliza nativamente
o serviço gerenciado VPC Flow Logs, foi planejado
um programa para gerar registros representativos
a partir dos pacotes desencapsulados.

gerar\_flowlogs.py

```bash
from collections import defaultdict

from scapy.all import (
    PcapReader,
    IP,
    TCP,
    UDP
)

INPUT = "/evidencias/captura_aws_interna.pcap"

OUTPUT = "/evidencias/vpc_flow_logs_simulados.log"

flows = defaultdict(
    lambda: 
        "packets": 0,
        "bytes": 0,
        "start": None,
        "end": None
    
)

with PcapReader(INPUT) as reader:

    for packet in reader:

        if not packet.haslayer(IP):
            continue

        ip = packet[IP]

        if packet.haslayer(TCP):
            src_port = packet[TCP].sport
            dst_port = packet[TCP].dport

        elif packet.haslayer(UDP):
            src_port = packet[UDP].sport
            dst_port = packet[UDP].dport

        else:
            src_port = 0
            dst_port = 0

        timestamp = int(float(packet.time))

        interval = timestamp // 60

        key = (
            interval,
            ip.src,
            ip.dst,
            src_port,
            dst_port,
            ip.proto
        )

        flow = flows[key]

        flow["packets"] += 1
        flow["bytes"] += len(bytes(ip))

        if flow["start"] is None:
            flow["start"] = timestamp

        flow["start"] = min(
            flow["start"],
            timestamp
        )

        flow["end"] = timestamp if (
            flow["end"] is None
        ) else max(
            flow["end"],
            timestamp
        )

with open(OUTPUT, "w") as output:

    for key, flow in sorted(flows.items()):

        _, src, dst, sport, dport, proto = key

        fields = [
            2,
            "000000000000",
            "eni-00000000000000001",
            src,
            dst,
            sport,
            dport,
            proto,
            flow["packets"],
            flow["bytes"],
            flow["start"],
            flow["end"],
            "ACCEPT",
            "OK"
        ]

        output.write(
            " ".join(map(str, fields)) + "\n"
        )

print(f"Generated flow records: len(flows)")
```
O programa agrupa os pacotes de acordo com:

    
- Intervalo temporal de 60 segundos;
    
- Endereço IP de origem;
    
- Endereço IP de destino;
    
- Porta de origem;
    
- Porta de destino;
    
- Protocolo de transporte.

Também são calculados os totais de pacotes, bytes e os
limites temporais dos registros.

A classificação ACCEPT representa uma convenção do
laboratório para as comunicações observadas.

O programa não consegue determinar, exclusivamente
por meio da captura, a decisão administrativa de um
Security Group ou Network ACL real.

Consequentemente, registros REJECT não deverão ser
inferidos automaticamente a partir da ausência de
respostas ou da existência de códigos HTTP de erro.

#### Metodologia de configuração em uma AWS EC2 real

A implementação equivalente em uma infraestrutura
AWS autorizada necessita da configuração de recursos
específicos do provedor.

Os comandos subsequentes representam a metodologia
de configuração, utilizando identificadores previamente
definidos por meio de variáveis de ambiente.

Etapa 1 -- Identificação das interfaces

```bash
aws ec2 describe-network-interfaces \
  --filters "Name=vpc-id,Values=$VPC_ID" \
  --query 'NetworkInterfaces[].
    ENI:NetworkInterfaceId,
    IP:PrivateIpAddress,
    Instance:Attachment.InstanceId
  ' \
  --output table
```
A identificação das interfaces é necessária para determinar
a origem e o destino do espelhamento.

A instância utilizada como origem deverá possuir suporte
ao recurso Traffic Mirroring.

Etapa 2 -- Criação do destino

```bash
TARGET_ID=$(aws ec2 create-traffic-mirror-target \
  --network-interface-id "$ENI_COLLECTOR" \
  --description "Coletor forense TP3" \
  --query \
  'TrafficMirrorTarget.TrafficMirrorTargetId' \
  --output text)
```
A interface do coletor deverá possuir regras de segurança
que permitam o recebimento autorizado de comunicações
UDP destinadas à porta 4789.

Também deverá existir conectividade válida por meio das
tabelas de roteamento associadas.

Etapa 3 -- Criação do filtro

```bash
FILTER_ID=$(aws ec2 create-traffic-mirror-filter \
  --description "Filtro HTTP forense TP3" \
  --query \
  'TrafficMirrorFilter.TrafficMirrorFilterId' \
  --output text)
```
O filtro será utilizado para limitar o escopo da aquisição
às comunicações relevantes.

Etapa 4 -- Configuração do tráfego de saída

```bash
aws ec2 create-traffic-mirror-filter-rule \
  --traffic-mirror-filter-id "$FILTER_ID" \
  --traffic-direction egress \
  --rule-number 100 \
  --rule-action accept \
  --protocol 6 \
  --source-cidr-block 10.10.0.10/32 \
  --destination-cidr-block 10.10.0.20/32 \
  --destination-port-range \
    FromPort=8080,ToPort=8080
```
A regra seleciona as requisições TCP enviadas pela
instância monitorada ao servidor de aplicação.

Etapa 5 -- Configuração do tráfego de entrada

```bash
aws ec2 create-traffic-mirror-filter-rule \
  --traffic-mirror-filter-id "$FILTER_ID" \
  --traffic-direction ingress \
  --rule-number 100 \
  --rule-action accept \
  --protocol 6 \
  --source-cidr-block 10.10.0.20/32 \
  --destination-cidr-block 10.10.0.10/32 \
  --source-port-range \
    FromPort=8080,ToPort=8080
```
A regra complementar seleciona as respostas encaminhadas
pelo servidor de aplicação ao cliente monitorado.

Etapa 6 -- Criação da sessão

```bash
SESSION_ID=$(aws ec2 create-traffic-mirror-session \
  --network-interface-id "$ENI_SOURCE" \
  --traffic-mirror-target-id "$TARGET_ID" \
  --traffic-mirror-filter-id "$FILTER_ID" \
  --session-number 1 \
  --virtual-network-id 100 \
  --description "Sessao forense TP3" \
  --query \
  'TrafficMirrorSession.TrafficMirrorSessionId' \
  --output text)
```
A sessão estabelece a associação entre a interface
monitorada, o destino e as regras de seleção.

A ausência do parâmetro de comprimento dos pacotes
solicita o espelhamento integral dos pacotes selecionados,
sujeito às limitações técnicas do serviço e da MTU.

Etapa 7 -- Verificação administrativa

```bash
aws ec2 describe-traffic-mirror-sessions \
  --traffic-mirror-session-ids "$SESSION_ID" \
  --output json
```
Representação sintética da configuração

```bash
  "NetworkInterfaceId": "eni-00000000000000001",
  "TrafficMirrorTargetId": "tmt-00000000000000001",
  "TrafficMirrorFilterId": "tmf-00000000000000001",
  "TrafficMirrorSessionId": "tms-00000000000000001",
  "SessionNumber": 1,
  "VirtualNetworkId": 100,
  "Description": "Sessao forense TP3"

```
Os identificadores apresentados são representativos e
não correspondem a recursos efetivamente provisionados.

Etapa 8 -- Captura na instância coletora

```bash
ip -br address

sudo tcpdump -i ens5 -nn -s 0 -U \
  'udp dst port 4789' \
  -w captura_aws_mirroring.pcap
```
O nome ens5 representa uma interface hipotética
da instância coletora e deverá ser substituído pelo
nome efetivamente identificado no sistema operacional.

Etapa 9 -- Encerramento da sessão

Após a conclusão da aquisição, a sessão experimental
poderá ser removida mediante:

```bash
aws ec2 delete-traffic-mirror-session \
  --traffic-mirror-session-id "$SESSION_ID"
```
Os recursos auxiliares deverão ser removidos somente
quando não forem utilizados por outras sessões e
após a preservação de seus metadados administrativos.

A remoção evita a manutenção desnecessária de recursos
de monitoramento e a geração de custos adicionais.

#### Análise dos pacotes mediante TShark

A inspeção inicial deverá identificar os protocolos
presentes na captura.

```bash
tshark -r captura_aws_mirroring.pcap \
  -d udp.port==4789,vxlan \
  -q -z io,phs
```
O parâmetro -d estabelece a interpretação
explícita da porta UDP 4789 como VXLAN.

A inspeção dos identificadores de rede virtual pode
ser realizada mediante:

```bash
tshark -r captura_aws_mirroring.pcap \
  -d udp.port==4789,vxlan \
  -Y "vxlan" \
  -T fields \
  -e frame.number \
  -e ip.src \
  -e ip.dst \
  -e vxlan.vni
```
Para simplificar a identificação das comunicações
originais, a análise também deverá utilizar o arquivo
PCAP desencapsulado.

```bash
tshark -r captura_aws_interna.pcap \
  -q -z conv,tcp
```
O comando permite identificar os endpoints envolvidos
nas conversações TCP, assim como os volumes de pacotes
e bytes registrados.

Extração das requisições HTTP

```bash
tshark -r captura_aws_interna.pcap \
  -d tcp.port==8080,http \
  -Y "http.request" \
  -T fields \
  -e frame.number \
  -e frame.time_epoch \
  -e tcp.stream \
  -e ip.src \
  -e ip.dst \
  -e http.request.method \
  -e http.request.uri
```
Extração dos códigos de resposta

```bash
tshark -r captura_aws_interna.pcap \
  -d tcp.port==8080,http \
  -Y "http.response" \
  -T fields \
  -e frame.number \
  -e tcp.stream \
  -e http.response.code
```
A utilização do campo tcp.stream permite
correlacionar as requisições com suas respectivas
respostas dentro da captura analisada.

#### Resultados experimentais representativos

Para a elaboração da análise, foi estabelecida uma captura
sintética de referência contendo seis sessões HTTP.

Os valores a seguir representam um conjunto ilustrativo
coerente com o cenário planejado, devendo ser substituídos
pelos valores efetivamente calculados a partir dos arquivos
PCAP quando estes forem produzidos.

table[H]
\centering
\small
tabularx\textwidth|X|r|
\hline
**Indicador** & **Resultado sintético** 

\hline
Pacotes da captura de referência & 78 

\hline
Pacotes VXLAN recebidos & 78 

\hline
Pacotes internos extraídos & 78 

\hline
Pacotes descartados no desencapsulamento & 0 

\hline
Sessões TCP & 6 

\hline
Requisições HTTP & 6 

\hline
Respostas HTTP & 6 

\hline
Respostas HTTP 200 & 4 

\hline
Respostas HTTP 403 & 1 

\hline
Respostas HTTP 404 & 1 

\hline
Identificador VXLAN & 100 

\hline
tabularx
Resultados sintéticos da aquisição experimental.
table

A taxa ilustrativa de aquisição pode ser calculada mediante:

equation
T_aquisicao =
N_espelhadosN_referencia \times 100
equation

Substituindo os valores do cenário sintético:

equation
T_aquisicao =
7878 \times 100
equation

equation
T_aquisicao = 100\%
equation

A taxa de perda aparente pode ser representada por:

equation
T_perda =
N_referencia-N_espelhados
N_referencia \times 100
equation

equation
T_perda =
78-7878 \times 100
equation

equation
T_perda = 0\%
equation

A igualdade entre as quantidades de pacotes não comprova,
isoladamente, a integridade do espelhamento.

Uma validação mais rigorosa deverá comparar o conteúdo
dos quadros internos, identificando possíveis duplicações,
perdas compensadas ou alterações.

#### Análise da distribuição das respostas HTTP

A distribuição sintética das respostas HTTP foi estabelecida
conforme o comportamento esperado do servidor experimental.

table[H]
\centering
\small
tabularx\textwidth|c|X|r|r|
\hline
**Código** &
**Classificação** &
**Quantidade** &
**Percentual** 

\hline
200 & Requisição bem-sucedida & 4 & 66,67\% 

\hline
403 & Acesso proibido & 1 & 16,67\% 

\hline
404 & Recurso inexistente & 1 & 16,67\% 

\hline
**Total** & & **6** & **100\%** 

\hline
tabularx
Distribuição das respostas HTTP no cenário experimental.
table

A proporção de requisições malsucedidas corresponde a:

equation
T_erro =
N_403+N_404N_requisicoes
\times 100
equation

equation
T_erro =
1+16 \times 100
equation

equation
T_erro \approx 33,33\%
equation

Embora esse percentual represente uma quantidade relevante
de requisições malsucedidas, o pequeno tamanho da amostra
e a geração deliberada dos eventos impedem sua utilização
como indicador estatístico de comprometimento.

#### Estimativa do overhead do encapsulamento

Considerando uma comunicação encapsulada com Ethernet
externo, IPv4 sem opções, UDP e VXLAN, o overhead nominal
pode ser estimado mediante a soma dos respectivos cabeçalhos.

table[H]
\centering
tabular|l|r|
\hline
**Cabeçalho** & **Tamanho** 

\hline
Ethernet externo & 14 bytes 

\hline
IPv4 externo & 20 bytes 

\hline
UDP & 8 bytes 

\hline
VXLAN & 8 bytes 

\hline
**Total nominal** & **50 bytes** 

\hline
tabular
Overhead nominal na representação Ethernet capturada.
table

O valor desconsidera tags VLAN, FCS, opções IP e outras
estruturas adicionais.

Para os 78 quadros do cenário ilustrativo:

equation
O_total = 78 \times 50
equation

equation
O_total = 3900  bytes
equation

A representação capturada em PCAP não corresponde
necessariamente ao volume integral transmitido no meio
físico.

A AWS documenta parâmetros próprios de sobrecarga e MTU,
incluindo uma diferença de 54 bytes para determinados
cenários IPv4, que deverá ser considerada em uma
implantação real.

#### Identificação de eventos de interesse forense

Entre as comunicações previstas no cenário experimental,
destaca-se a requisição destinada ao endpoint:

```bash
GET /api/restricted HTTP/1.1
Host: 10.10.0.20:8080
Connection: close
```
A resposta esperada corresponde a:

```bash
HTTP/1.1 403 Forbidden
Content-Type: application/json
Content-Length: 26
Connection: close

"error": "access_denied"
```
O evento representa uma tentativa de acesso a uma
funcionalidade restrita da aplicação.

A identificação do código HTTP 403 permite verificar
que o servidor respondeu à requisição, mas recusou
a disponibilização do recurso solicitado.

O registro pode ser correlacionado com:

    
- Endereço IP de origem;
    
- Endereço IP de destino;
    
- Porta da aplicação;
    
- Identificador do fluxo TCP;
    
- Horário da requisição;
    
- Código de resposta HTTP;
    
- Logs internos do servidor;
    
- Metadados da instância monitorada.

Em uma investigação real, essas informações poderiam
auxiliar na identificação de tentativas de acesso
indevido, exploração de aplicações ou reconhecimento
de funcionalidades protegidas.

Entretanto, a existência de uma única resposta HTTP 403
não comprova a ocorrência de atividade maliciosa.

#### Reconstrução cronológica dos eventos

A partir do roteiro de geração de tráfego, foi estabelecida
a seguinte linha temporal representativa.

table[H]
\centering
\small
tabularx\textwidth|p2.8cm|X|p2.1cm|
\hline
**Horário UTC** &
**Evento** &
**Resultado** 

\hline
14:00:00 & Inicialização do coletor & Ativo 

\hline
14:00:05 & Inicialização do espelhamento & Ativo 

\hline
14:00:10 & GET /health & HTTP 200 

\hline
14:00:11 & GET /api/status & HTTP 200 

\hline
14:00:12 & GET /api/status & HTTP 200 

\hline
14:00:13 & GET /api/restricted & HTTP 403 

\hline
14:00:14 & GET /unknown & HTTP 404 

\hline
14:00:15 & GET /health & HTTP 200 

\hline
14:00:20 & Encerramento da captura & Finalizado 

\hline
14:00:25 & Desencapsulamento VXLAN & Previsto 

\hline
14:00:30 & Verificação de integridade & Prevista 

\hline
tabularx
Linha temporal sintética dos eventos experimentais.
table

A utilização do horário UTC facilita a correlação entre
artefatos produzidos em diferentes sistemas e regiões.

Os timestamps individuais deverão ser obtidos diretamente
dos arquivos e registros gerados na execução posterior.

#### Preservação dos logs dos containers

Os logs da aplicação deverão ser exportados antes da
remoção do ambiente experimental.

```bash
docker logs --timestamps application-server \
  > evidencias/application_server.log 2>&1

docker logs --timestamps ec2-source \
  > evidencias/ec2_source.log 2>&1

docker inspect ec2-source \
  > evidencias/ec2_source_metadata.json

docker network inspect cloud-forense \
  > evidencias/network_metadata.json
```
Os logs do programa de espelhamento iniciado mediante
docker exec deverão ser registrados separadamente,
pois não são necessariamente incorporados aos logs do
processo principal do container.

#### Validação da integridade das evidências

A preservação das evidências deverá utilizar funções
criptográficas de hash, permitindo detectar alterações
posteriores nos arquivos adquiridos.

Foi selecionado o algoritmo SHA-256.

O procedimento pode ser executado mediante:

```bash
cd evidencias

find . -maxdepth 1 -type f \
  ! -name SHA256SUMS \
  -print0 \
  | sort -z \
  | xargs -0 -r sha256sum \
  > SHA256SUMS
```
A verificação posterior será realizada por:

```bash
sha256sum -c SHA256SUMS
```
Resultado esperado da verificação

```bash
./captura_aws_mirroring.pcap: OK
./captura_aws_interna.pcap: OK
./captura_referencia.pcap: OK
./vpc_flow_logs_simulados.log: OK
./application_server.log: OK
./ec2_source_metadata.json: OK
./network_metadata.json: OK
```
Os valores concretos dos hashes deverão ser calculados
somente após a produção dos respectivos arquivos.

Não foram atribuídos valores SHA-256 fictícios a arquivos
ainda não gerados.

A correspondência dos hashes verifica a integridade dos
arquivos em relação ao manifesto de referência, cuja
própria integridade também deverá ser protegida.

#### Cadeia de custódia

A cadeia de custódia deverá documentar as operações
realizadas sobre cada evidência digital.

table[H]
\centering
\small
tabularx\textwidth|p1.3cm|X|p2.7cm|
\hline
**ID** &
**Artefato** &
**Classificação** 

\hline
EV01 & captura\_aws\_mirroring.pcap &
Aquisição original 

\hline
EV02 & captura\_aws\_interna.pcap &
Evidência derivada 

\hline
EV03 & captura\_referencia.pcap &
Aquisição de referência 

\hline
EV04 & vpc\_flow\_logs\_simulados.log &
Registro derivado 

\hline
EV05 & application\_server.log &
Registro de aplicação 

\hline
EV06 & ec2\_source\_metadata.json &
Metadados 

\hline
EV07 & network\_metadata.json &
Configuração de rede 

\hline
EV08 & SHA256SUMS &
Manifesto de integridade 

\hline
tabularx
Inventário previsto das evidências digitais.
table

A documentação individual deverá conter:

    
- Identificador da evidência;
    
- Descrição do artefato;
    
- Origem dos dados;
    
- Responsável pela aquisição;
    
- Data e horário em UTC;
    
- Ferramenta utilizada;
    
- Versão da ferramenta;
    
- Hash SHA-256;
    
- Local de armazenamento;
    
- Registro de transferências e manipulações.

A aquisição original deverá permanecer preservada,
preferencialmente em armazenamento com controles
de acesso, proteção contra alterações e políticas
de retenção adequadas.

As operações de inspeção, filtragem e desencapsulamento
deverão ocorrer sobre cópias de trabalho.

#### Limitações técnicas identificadas

A reprodução experimental apresenta limitações que
devem ser consideradas na interpretação dos resultados.

    
- O ambiente Docker não reproduz integralmente
    o hypervisor gerenciado pela AWS;

    
- O espelhamento implementado mediante Scapy
    ocorre na interface observada pelo container;

    
- Os registros de fluxo gerados localmente
    não constituem registros oficiais do VPC Flow Logs;

    
- A captura não permite recuperar automaticamente
    o conteúdo de sessões criptografadas;

    
- A disponibilidade da captura depende da carga
    computacional, do buffering e da capacidade do coletor;

    
- O encapsulamento pode introduzir limitações
    relacionadas à MTU e à fragmentação;

    
- O serviço AWS Traffic Mirroring possui categorias
    de tráfego não suportadas, incluindo determinadas
    comunicações ARP, DHCP e serviços de infraestrutura;

    
- Pacotes rejeitados por determinados controles
    de entrada podem não alcançar o ponto de espelhamento;

    
- A aquisição de tráfego não substitui a análise
    de memória, disco, identidades e registros administrativos;

    
- Os indicadores quantitativos apresentados são
    sintéticos e necessitam de validação experimental.

### flag\_atividade1.txt

O indicador textual solicitado para a primeira atividade
corresponde à seguinte expressão:

center

minipage0.9\textwidth
\centering
Ambientes virtualizados e AWS avaliados para captura forense
minipage

center

Durante a geração posterior dos artefatos, o conteúdo
deverá ser preservado exatamente conforme especificado,
sem modificações na capitalização ou inclusão de
informações adicionais.

```bash
printf '%s\n' \
'Ambientes virtualizados e AWS avaliados para captura forense' \
> flag_atividade1.txt
```
#### Verificação dos requisitos da atividade

table[H]
\centering
\small
tabularx\textwidth|X|p3.2cm|
\hline
**Requisito** &
**Estado documental** 

\hline
Comparação entre forense tradicional, virtualizada e cloud &
Documentado 

\hline
Identificação dos mecanismos AWS de captura e observabilidade &
Documentado 

\hline
Descrição dos hypervisors Tipo 1 e Tipo 2 &
Documentado 

\hline
Identificação dos artefatos virtualizados &
Documentado 

\hline
Metodologia AWS Traffic Mirroring &
Documentado 

\hline
Implementação do laboratório Docker &
Código elaborado 

\hline
Geração e análise dos arquivos PCAP &
Execução posterior 

\hline
Validação criptográfica das evidências &
Execução posterior 

\hline
Conteúdo da flag da atividade &
Documentado 

\hline
tabularx
Verificação dos requisitos da Atividade 1.
table

## Captura em Cloud-Native: GCP, Docker e Kubernetes

A evolução das arquiteturas computacionais em direção aos modelos
*cloud-native* introduziu novos desafios relacionados à
aquisição, preservação e análise de evidências digitais.

Diferentemente das infraestruturas tradicionais, os ambientes
baseados em containers e sistemas de orquestração apresentam
características como escalabilidade dinâmica, distribuição de
serviços, compartilhamento de recursos computacionais e elevada
volatilidade dos componentes.

Nesse contexto, a investigação forense exige a compreensão das
diferentes camadas responsáveis pelo processamento, transporte,
armazenamento e registro das informações.

A presente atividade contempla três tecnologias fundamentais:

    
- Docker, como plataforma de execução de containers;
    
- Kubernetes, como plataforma de orquestração;
    
- Google Cloud Platform (GCP), como infraestrutura
    de computação em nuvem.

O ambiente experimental foi projetado para dar continuidade aos
procedimentos estabelecidos na Atividade 1, reutilizando conceitos
de segmentação de rede, captura de pacotes, correlação temporal,
preservação de evidências e análise de registros.

Os resultados apresentados correspondem a um cenário experimental
simulado, cuja reprodução permitirá a geração dos respectivos
artefatos digitais.

% ==================================================
% DOCKER
% ==================================================

### docker\_captura.txt

#### Fundamentos da arquitetura Docker

O Docker utiliza mecanismos de isolamento disponibilizados pelo
kernel Linux para executar aplicações em ambientes denominados
containers.

Ao contrário das máquinas virtuais convencionais, os containers
não necessitam de um kernel independente para cada aplicação,
compartilhando os recursos disponibilizados pelo sistema
operacional responsável por sua execução.

Entre os principais mecanismos empregados encontram-se:

    
- Linux Namespaces;
    
- Control Groups (cgroups);
    
- Overlay File Systems;
    
- Linux Capabilities;
    
- Interfaces Ethernet virtuais;
    
- Bridges de rede;
    
- Mecanismos de filtragem de pacotes;
    
- Sistemas de armazenamento em camadas.

Sob a perspectiva forense, os namespaces apresentam particular
relevância, pois determinam quais recursos podem ser visualizados
pelos processos executados em determinado container.

table[H]
\centering
\small
tabularx\textwidth|p2.5cm|X|X|
\hline
**Namespace** &
**Recurso isolado** &
**Relevância forense** 

\hline

PID &
Identificadores de processos &
Identificação de processos executados no container 

\hline

NET &
Interfaces, rotas e conexões &
Aquisição e análise das comunicações de rede 

\hline

MNT &
Pontos de montagem &
Identificação de arquivos e volumes acessíveis 

\hline

UTS &
Hostname e domínio &
Identificação lógica do ambiente 

\hline

IPC &
Comunicação entre processos &
Investigação de mecanismos de comunicação local 

\hline

USER &
Identificadores de usuários &
Análise de privilégios e permissões 

\hline

CGROUP &
Visibilidade dos grupos de controle &
Contextualização dos recursos associados aos processos 

\hline

tabularx
Namespaces Linux e sua relevância forense.
tab:docker_namespaces
table

#### Arquitetura de comunicação entre containers

Em uma instalação convencional do Docker sobre Linux, os
containers conectados a uma rede do tipo bridge utilizam
interfaces Ethernet virtuais denominadas *veth pairs*.

Cada par possui duas extremidades:

    
- Uma extremidade localizada no namespace de rede
    do container;

    
- Uma extremidade localizada no namespace de rede
    do sistema hospedeiro.

A comunicação entre containers pode ocorrer por meio de uma
bridge virtual responsável pelo encaminhamento dos quadros
Ethernet.

center

minipage0.88\textwidth
\centering

**Container Cliente** 
[2mm]

Processo de aplicação 
[2mm]

$\downarrow$ 
[2mm]

Interface eth0 -- Namespace do cliente 
[2mm]

$\downarrow$ 
[2mm]

Interface veth -- Host Linux 
[2mm]

$\downarrow$ 
[2mm]

**Docker Bridge** 
[2mm]

$\downarrow$ 
[2mm]

Interface veth -- Host Linux 
[2mm]

$\downarrow$ 
[2mm]

Interface eth0 -- Namespace do servidor 
[2mm]

$\downarrow$ 
[2mm]

**Container Servidor**

minipage

center

A arquitetura demonstra que determinadas comunicações podem
ocorrer integralmente dentro do sistema hospedeiro, sem
atravessar sua interface física de rede.

Consequentemente, uma captura realizada exclusivamente na
interface física pode não apresentar visibilidade suficiente
sobre os fluxos internos.

#### Pontos de aquisição de evidências

A captura de tráfego em ambientes Docker pode ser realizada
em diferentes pontos da infraestrutura.

table[H]
\centering
\small
tabularx\textwidth|p3cm|X|X|
\hline
**Ponto de captura** &
**Visibilidade** &
**Limitação** 

\hline

Interface eth0 do container &
Comunicações do namespace monitorado &
Não observa outros namespaces diretamente 

\hline

Interface veth no host &
Tráfego associado ao container &
Exige identificação correta da interface 

\hline

Bridge Docker &
Tráfego observado na rede virtual &
A visibilidade depende do encaminhamento
e do ponto de aquisição 

\hline

Interface física &
Comunicações externas ao host &
Pode não observar tráfego interno 

\hline

Namespace compartilhado &
Comunicações do container investigado &
Exige permissões administrativas adequadas 

\hline

tabularx
Pontos de aquisição de tráfego em ambientes Docker.
table

Para a presente atividade, foi selecionada a captura diretamente
na interface eth0 do container cliente.

Essa abordagem permite associar os pacotes adquiridos ao
namespace de rede responsável pela comunicação investigada.

#### Planejamento do ambiente experimental

O laboratório foi projetado utilizando três componentes:

    
- **forensic-client:** responsável pela geração
    das requisições HTTP;

    
- **forensic-server:** responsável pelo
    processamento das requisições e geração de logs;

    
- **forensic-collector:** responsável pela
    aquisição complementar de evidências mediante
    compartilhamento autorizado do namespace do cliente.

Foi definida uma rede independente daquela utilizada na
Atividade 1, evitando conflitos de endereçamento.

table[H]
\centering
\small
tabularx\textwidth|p3.8cm|p3cm|X|
\hline
**Componente** &
**Endereço IP** &
**Finalidade** 

\hline

forensic-client &
10.20.0.10 &
Geração de tráfego HTTP 

\hline

forensic-server &
10.20.0.20 &
Servidor de aplicação TCP/8080 

\hline

forensic-collector &
Compartilhado &
Aquisição no namespace do cliente 

\hline

Gateway &
10.20.0.1 &
Gateway lógico da rede Docker 

\hline

Rede cloud-native &
10.20.0.0/24 &
Segmento experimental isolado 

\hline

tabularx
Endereçamento do laboratório Docker.
table

#### Estrutura de diretórios

A organização dos arquivos foi definida conforme a seguinte
estrutura:

```bash
Atividade_2/
|
|-- Docker/
|   |-- Dockerfile
|   |-- compose.yaml
|   |-- server.py
|   |-- gerar_trafego.sh
|   |-- capturar_docker.sh
|
|-- Kubernetes/
|   |-- kind-config.yaml
|   |-- namespace.yaml
|   |-- server.yaml
|   |-- client.yaml
|   |-- service.yaml
|   |-- capturar_kubernetes.sh
|
|-- Evidencias/
|   |-- captura_docker_container.pcap
|   |-- captura_kubernetes.pcap
|   |-- container_stdout.log
|   |-- container_stderr.log
|   |-- docker_events.jsonl
|   |-- docker_inspect.json
|   |-- kubernetes_logs.txt
|   |-- SHA256SUMS
|
|-- Documentacao/
    |-- docker_captura.txt
    |-- kubernetes_captura.txt
    |-- gcp_captura_metodologia.txt
    |-- container_logs_analise.txt
    |-- comparativo_cloud_captura.md
    |-- flag_atividade2.txt
```
#### Construção da imagem Docker

Para manter a compatibilidade com o laboratório anterior,
foi selecionado o Ubuntu 24.04 LTS como sistema operacional
base.

A imagem deverá disponibilizar ferramentas de diagnóstico,
captura, análise de protocolos e execução de aplicações Python.

Dockerfile

```bash
FROM ubuntu:24.04

ENV DEBIAN_FRONTEND=noninteractive

RUN apt-get update && apt-get install -y \
    python3 \
    python3-venv \
    tcpdump \
    tshark \
    iproute2 \
    iputils-ping \
    curl \
    jq \
    procps \
    coreutils \
    ca-certificates \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /lab

COPY server.py /lab/server.py
COPY gerar_trafego.sh /lab/gerar_trafego.sh

RUN chmod +x /lab/gerar_trafego.sh

CMD ["sleep", "infinity"]
```
A instalação das ferramentas possui as seguintes finalidades:

table[H]
\centering
\small
tabularx\textwidth|p3.5cm|X|
\hline
**Ferramenta** & **Finalidade** 

\hline

Python 3 & Implementação do servidor HTTP 

\hline

tcpdump & Aquisição de pacotes de rede 

\hline

TShark & Análise automatizada de protocolos 

\hline

iproute2 & Identificação de interfaces e rotas 

\hline

curl & Geração controlada de requisições HTTP 

\hline

jq & Processamento de registros JSON 

\hline

procps & Identificação de processos 

\hline

coreutils & Operações sobre arquivos e cálculo de hashes 

\hline

tabularx
Ferramentas empregadas no laboratório Docker.
table

As versões efetivamente instaladas deverão ser registradas
durante a construção da imagem.

```bash
docker version
docker compose version
docker image ls --digests

python3 --version
tcpdump --version
tshark --version
curl --version
```
#### Orquestração mediante Docker Compose

O Docker Compose permite definir declarativamente os serviços,
redes, volumes e configurações necessárias para a execução
do laboratório.

compose.yaml

```bash
services:

  forensic-server:
    build: .
    image: forensic-cloud-native:tp3
    container_name: forensic-server
    command:
      - python3
      - -u
      - /lab/server.py

    networks:
      cloud-native:
        ipv4_address: 10.20.0.20

    logging:
      driver: json-file
      options:
        max-size: "10m"
        max-file: "3"

  forensic-client:
    image: forensic-cloud-native:tp3
    container_name: forensic-client

    command:
      - sleep
      - infinity

    cap_drop:
      - ALL

    cap_add:
      - NET_RAW

    volumes:
      - ../Evidencias:/evidencias

    networks:
      cloud-native:
        ipv4_address: 10.20.0.10

    depends_on:
      - forensic-server

  forensic-collector:
    image: forensic-cloud-native:tp3
    container_name: forensic-collector

    command:
      - sleep
      - infinity

    network_mode: "service:forensic-client"

    cap_drop:
      - ALL

    cap_add:
      - NET_RAW

    volumes:
      - ../Evidencias:/evidencias

    depends_on:
      - forensic-client

networks:

  cloud-native:
    name: cloud-native
    driver: bridge
    internal: true

    ipam:
      config:
        - subnet: 10.20.0.0/24
          gateway: 10.20.0.1
```
A configuração internal: true foi empregada para
restringir a conectividade externa da rede experimental.

O compartilhamento do namespace mediante a configuração
network\_mode permite que o coletor visualize as
interfaces e comunicações disponíveis ao cliente.

A capacidade NET\_RAW permite a abertura de sockets
necessários à aquisição de pacotes.

Não foi empregado o modo privilegiado, evitando a concessão
indiscriminada de capacidades administrativas.

#### Implementação do servidor HTTP

O servidor foi projetado para produzir respostas HTTP
determinísticas e registros estruturados em formato JSON.

Foram definidos endpoints destinados à representação de
operações legítimas, tentativas de acesso não autorizado
e consultas a recursos inexistentes.

table[H]
\centering
\small
tabularx\textwidth|p4cm|c|X|
\hline
**Endpoint** &
**HTTP** &
**Comportamento** 

\hline

/health &
200 &
Verificação de disponibilidade 

\hline

/api/status &
200 &
Consulta legítima ao serviço 

\hline

/api/data &
200 &
Consulta a dados fictícios 

\hline

/admin &
403 &
Acesso administrativo negado 

\hline

/api/restricted &
403 &
Recurso protegido 

\hline

/unknown &
404 &
Recurso inexistente 

\hline

tabularx
Endpoints disponibilizados pelo servidor experimental.
table

server.py

```bash
import json
import sys

from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler
from http.server import ThreadingHTTPServer

ROUTES = 
    "/health": (
        200,
        "status": "healthy"
    ),

    "/api/status": (
        200,
        "service": "cloud-native",
         "status": "online"
    ),

    "/api/data": (
        200,
        "classification": "synthetic",
         "records": [1, 2, 3, 4, 5]
    ),

    "/admin": (
        403,
        "error": "access_denied"
    ),

    "/api/restricted": (
        403,
        "error": "access_denied"
    )

class Handler(BaseHTTPRequestHandler):

    protocol_version = "HTTP/1.1"

    def do_GET(self):

        status, payload = ROUTES.get(
            self.path,
            (404, "error": "not_found")
        )

        body = json.dumps(payload).encode()

        self.send_response(status)

        self.send_header(
            "Content-Type",
            "application/json"
        )

        self.send_header(
            "Content-Length",
            str(len(body))
        )

        self.send_header(
            "Connection",
            "close"
        )

        self.end_headers()

        self.wfile.write(body)

        self.close_connection = True

        event = 
            "timestamp": datetime.now(
                timezone.utc
            ).isoformat(),

            "source_ip": self.client_address[0],
            "source_port": self.client_address[1],
            "method": "GET",
            "path": self.path,
            "status": status,
            "response_bytes": len(body),

            "user_agent": self.headers.get(
                "User-Agent", "-"
            ),

            "request_id": self.headers.get(
                "X-Request-ID", "-"
            ),

            "severity": (
                "WARNING" if status == 403
                else "INFO"
            )
        

        output = (
            sys.stderr if status == 403
            else sys.stdout
        )

        print(
            json.dumps(event),
            file=output,
            flush=True
        )

    def log_message(self, format, *args):
        pass

if __name__ == "__main__":

    server = ThreadingHTTPServer(
        ("0.0.0.0", 8080),
        Handler
    )

    server.serve_forever()
```
A aplicação permite estabelecer uma relação entre as evidências
de rede e os registros produzidos pelo serviço.

Cada requisição recebe um identificador definido pelo cliente
mediante o cabeçalho X-Request-ID.

Esse identificador facilita a correlação entre o conteúdo
observado no arquivo PCAP e o registro correspondente
produzido pela aplicação.

Os eventos classificados com código HTTP 403 são encaminhados
ao fluxo de erro padrão, enquanto os demais eventos são
encaminhados à saída padrão.

Essa decisão foi adotada especificamente para o laboratório,
não representando uma regra obrigatória de implementação
de servidores HTTP.

#### Inicialização do ambiente

A construção e inicialização dos containers deverá ocorrer
mediante os seguintes comandos:

```bash
mkdir -p ../Evidencias

docker compose build forensic-server

docker compose up -d

docker compose ps

docker network inspect cloud-native

docker exec forensic-client ip -br address

docker exec forensic-client ip route
```
Uma representação esperada da configuração de rede do
container cliente encontra-se a seguir:

```bash
lo       UNKNOWN   127.0.0.1/8
eth0     UP        10.20.0.10/24
```
A conectividade com o servidor poderá ser verificada por
meio de uma requisição HTTP.

```bash
docker exec forensic-client \
  curl -fsS http://10.20.0.20:8080/health
```
Resposta esperada:

```bash
"status": "healthy"
```
A verificação deverá ser realizada antes do início da
aquisição principal, evitando a inclusão de requisições
preliminares no conjunto experimental.

#### Identificação do namespace de rede

A identificação do processo principal associado ao container
pode ser realizada mediante o comando docker inspect.

```bash
PID=$(docker inspect \
  --format '.State.Pid' \
  forensic-client)

echo "$PID"
```
Em um host Linux com acesso direto ao Docker Engine, o
namespace correspondente poderá ser inspecionado utilizando
a ferramenta nsenter.

```bash
sudo nsenter -t "$PID" -n ip -br address

sudo nsenter -t "$PID" -n ip route

sudo nsenter -t "$PID" -n ss -tunap
```
Esse procedimento permite investigar o namespace de rede
sem a necessidade de instalar ferramentas adicionais
diretamente no sistema investigado.

Em ambientes Docker Desktop, a execução deverá considerar
que o Docker Engine pode estar localizado em uma máquina
virtual intermediária.

#### Geração controlada de tráfego

Foi definido um conjunto de dez requisições HTTP destinado
à representação de operações normais e eventos de interesse
forense.

gerar\_trafego.sh

```bash
#!/bin/bash

set -euo pipefail

SERVER="$1:-http://10.20.0.20:8080"

PATHS=(
  "/health"
  "/api/status"
  "/api/data"
  "/api/data"
  "/admin"
  "/admin"
  "/api/restricted"
  "/unknown"
  "/api/status"
  "/health"
)

INDEX=0

for ENDPOINT in "$PATHS[@]"; do

    INDEX=$((INDEX + 1))

    REQUEST_ID=$(printf "REQ-%03d" "$INDEX")

    printf '%s %s %s\n' \
      "$(date -u +%FT%TZ)" \
      "$REQUEST_ID" \
      "$ENDPOINT"

    curl \
      --silent \
      --show-error \
      --http1.1 \
      --max-time 5 \
      -H "Connection: close" \
      -H "X-Request-ID: $REQUEST_ID" \
      -A "TP3-Forensic-Lab/1.0" \
      -w '\nHTTP_STATUS=%http_code\n' \
      "$SERVER$ENDPOINT"

    sleep 1

done
```
A distribuição das requisições foi estabelecida conforme
a tabela a seguir.

table[H]
\centering
\small
tabularx\textwidth|c|p3cm|X|c|
\hline
**Ordem** &
**Identificador** &
**Recurso** &
**HTTP** 

\hline

1 & REQ-001 & /health & 200 

\hline
2 & REQ-002 & /api/status & 200 

\hline
3 & REQ-003 & /api/data & 200 

\hline
4 & REQ-004 & /api/data & 200 

\hline
5 & REQ-005 & /admin & 403 

\hline
6 & REQ-006 & /admin & 403 

\hline
7 & REQ-007 & /api/restricted & 403 

\hline
8 & REQ-008 & /unknown & 404 

\hline
9 & REQ-009 & /api/status & 200 

\hline
10 & REQ-010 & /health & 200 

\hline

tabularx
Sequência experimental de requisições HTTP.
tab:docker_requisicoes
table

As requisições administrativas foram incluídas para representar
eventos potencialmente suspeitos em um ambiente controlado.

A presença de respostas HTTP 403, entretanto, não constitui
isoladamente evidência de comprometimento.

#### Captura diretamente na interface do container

A aquisição principal deverá ser realizada mediante a
ferramenta tcpdump, executada diretamente no container cliente.

```bash
docker exec forensic-client \
  tcpdump \
  -i eth0 \
  -p \
  -nn \
  -s 0 \
  -U \
  -Z root \
  -w /evidencias/captura_docker_container.pcap \
  'tcp port 8080'
```
Os parâmetros empregados possuem as seguintes finalidades:

table[H]
\centering
\small
tabularx\textwidth|p3cm|X|
\hline
**Parâmetro** & **Finalidade** 

\hline

-i eth0 &
Seleciona a interface de rede monitorada 

\hline

-p &
Evita a ativação do modo promíscuo 

\hline

-nn &
Desabilita a resolução de nomes e portas 

\hline

-s 0 &
Solicita o comprimento máximo de captura 

\hline

-U &
Reduz o atraso na gravação dos pacotes 

\hline

-Z root &
Mantém o usuário de execução para gravação
no volume experimental 

\hline

-w &
Define o arquivo de saída 

\hline

tcp port 8080 &
Restringe a aquisição ao serviço investigado 

\hline

tabularx
Parâmetros utilizados na aquisição com tcpdump.
table

A opção -Z root foi adotada para evitar conflitos
de escrita no volume compartilhado do laboratório.

Em ambientes de produção, recomenda-se a utilização de um
usuário dedicado à aquisição, com permissões estritamente
necessárias.

Após o início da captura, a geração de tráfego deverá
ser realizada em um segundo terminal.

```bash
docker exec forensic-client \
  bash /lab/gerar_trafego.sh
```
Após a conclusão das dez requisições, a aquisição deverá
ser interrompida mediante o sinal SIGINT, permitindo que
a ferramenta finalize corretamente o arquivo PCAP.

#### Automatização do procedimento de captura

Para facilitar a reprodução do experimento, foi definido
um script responsável pela inicialização da captura,
geração de tráfego e encerramento da aquisição.

capturar\_docker.sh

```bash
#!/bin/bash

set -euo pipefail

CONTAINER="forensic-client"

PCAP="/evidencias/captura_docker_container.pcap"

docker exec "$CONTAINER" sh -c '
    tcpdump -i eth0 -p -nn -s 0 -U -Z root \
      -w /evidencias/captura_docker_container.pcap \
      "tcp port 8080" \
      > /tmp/tcpdump.stdout \
      2> /tmp/tcpdump.stderr &

    echo $! > /tmp/tp3-tcpdump.pid
'

stop_capture() 

    docker exec "$CONTAINER" sh -c '
        if test -f /tmp/tp3-tcpdump.pid; then
            kill -INT "$(cat /tmp/tp3-tcpdump.pid)" \
              2>/dev/null || true
        fi
    ' || true

trap stop_capture EXIT

READY=0

for i in $(seq 1 20); do

    if docker exec "$CONTAINER" \
      grep -q "listening on" /tmp/tcpdump.stderr; then

        READY=1
        break

    fi

    sleep 1

done

if [ "$READY" -ne 1 ]; then

    docker exec "$CONTAINER" \
      cat /tmp/tcpdump.stderr

    exit 1

fi

docker exec "$CONTAINER" \
  bash /lab/gerar_trafego.sh

sleep 2

stop_capture

for i in $(seq 1 20); do

    if docker exec "$CONTAINER" \
      grep -q "packets captured" /tmp/tcpdump.stderr; then

        break

    fi

    sleep 1

done

docker exec "$CONTAINER" \
  cat /tmp/tcpdump.stderr

docker exec "$CONTAINER" \
  test -s "$PCAP"

docker exec "$CONTAINER" \
  sha256sum "$PCAP"

trap - EXIT
```
O script incorpora uma etapa de verificação da inicialização
do tcpdump, reduzindo a possibilidade de geração de tráfego
antes do estabelecimento do ponto de captura.

#### Aquisição complementar por namespace compartilhado

Uma abordagem alternativa consiste na execução da ferramenta
de captura no container coletor.

```bash
docker exec forensic-collector \
  tcpdump -i eth0 -p -nn -s 0 -U -Z root \
  -w /evidencias/captura_namespace.pcap \
  'tcp port 8080'
```
Como o coletor compartilha o namespace de rede do cliente,
as interfaces observadas correspondem ao mesmo contexto
de comunicação.

Essa abordagem apresenta vantagens relacionadas à separação
entre a aplicação investigada e as ferramentas responsáveis
pela aquisição.

Entretanto, o compartilhamento do namespace deve ser
devidamente autorizado e documentado, uma vez que representa
uma alteração no contexto operacional do ambiente.

#### Análise preliminar do arquivo PCAP

Após a aquisição, o arquivo deverá ser analisado mediante
TShark e ferramentas complementares.

```bash
capinfos captura_docker_container.pcap

tshark \
  -r captura_docker_container.pcap \
  -q -z io,phs

tshark \
  -r captura_docker_container.pcap \
  -q -z conv,tcp
```
A hierarquia de protocolos permite identificar os protocolos
observados, enquanto a análise de conversações TCP possibilita
a identificação dos pares de comunicação.

Para interpretar explicitamente a porta 8080 como HTTP,
foi definida a seguinte configuração de decodificação:

```bash
tshark \
  -r captura_docker_container.pcap \
  -d tcp.port==8080,http \
  -Y "http.request"
```
A extração das requisições pode ser automatizada:

```bash
tshark \
  -r captura_docker_container.pcap \
  -d tcp.port==8080,http \
  -Y "http.request" \
  -T fields \
  -E header=y \
  -E separator=, \
  -e frame.number \
  -e frame.time_epoch \
  -e ip.src \
  -e ip.dst \
  -e tcp.stream \
  -e http.request.method \
  -e http.request.uri \
  -e http.user_agent
```
A extração dos códigos de resposta HTTP deverá ocorrer
mediante o seguinte procedimento:

```bash
tshark \
  -r captura_docker_container.pcap \
  -d tcp.port==8080,http \
  -Y "http.response" \
  -T fields \
  -e http.response.code \
  | sort | uniq -c
```
Resultado sintético esperado

```bash
6 200
3 403
1 404
```
A distribuição corresponde à sequência experimental de
requisições previamente definida.

#### Filtros de investigação

Foram selecionados filtros destinados à identificação
de eventos específicos.

table[H]
\centering
\small
tabularx\textwidth|X|X|
\hline
**Filtro Wireshark** &
**Finalidade** 

\hline

ip.addr == 10.20.0.10 &
Comunicações associadas ao cliente 

\hline

tcp.port == 8080 &
Tráfego do serviço HTTP 

\hline

http.request &
Requisições HTTP 

\hline

http.response.code == 403 &
Respostas de acesso negado 

\hline

http.response.code == 404 &
Consultas a recursos inexistentes 

\hline

http.request.uri contains "/admin" &
Consultas ao recurso administrativo 

\hline

tcp.analysis.retransmission &
Possíveis retransmissões TCP 

\hline

tcp.flags.reset == 1 &
Segmentos de reinicialização TCP 

\hline

tabularx
Filtros aplicáveis à investigação do tráfego Docker.
table

#### Resultados experimentais de referência

Para a avaliação do procedimento, foi definido o seguinte
conjunto sintético de resultados.

table[H]
\centering
\small
tabularx\textwidth|X|c|
\hline
**Indicador** & **Valor de referência** 

\hline

Requisições HTTP & 10 

\hline

Respostas HTTP & 10 

\hline

Sessões TCP esperadas & 10 

\hline

Respostas HTTP 200 & 6 

\hline

Respostas HTTP 403 & 3 

\hline

Respostas HTTP 404 & 1 

\hline

Pacotes descartados pelo coletor & A verificar 

\hline

Quantidade total de pacotes & A verificar 

\hline

Tamanho do arquivo PCAP & A verificar 

\hline

tabularx
Indicadores de referência da aquisição Docker.
table

A quantidade total de pacotes não foi fixada previamente,
pois pode variar em função da implementação TCP, do
comportamento do kernel, da segmentação e das características
da interface virtual.

A proporção de respostas de acesso negado corresponde a:

equation
P_403 =
N_403N_total
\times 100
equation

Substituindo os valores:

equation
P_403 =
310\times 100 = 30\%
equation

Analogamente, a proporção de requisições bem-sucedidas
corresponde a:

equation
P_200 =
610\times 100 = 60\%
equation

A proporção de consultas a recursos inexistentes corresponde
a 10\% do conjunto experimental.

Esses indicadores representam a distribuição planejada
das requisições, não uma medição de incidentes reais.

#### Preservação da evidência

A preservação do arquivo deverá ser realizada mediante
o cálculo de um hash criptográfico SHA-256.

```bash
cd ../Evidencias

sha256sum captura_docker_container.pcap \
  > docker_SHA256SUMS

sha256sum -c docker_SHA256SUMS
```
A análise deverá ser realizada sobre uma cópia de trabalho.

```bash
mkdir -p trabalho

cp captura_docker_container.pcap \
   trabalho/captura_docker_container.pcap
```
O arquivo original deverá permanecer preservado, evitando
alterações não documentadas.

% ==================================================
% KUBERNETES
% ==================================================

### kubernetes\_captura.txt

#### Fundamentos da arquitetura Kubernetes

O Kubernetes corresponde a uma plataforma de orquestração
destinada ao gerenciamento automatizado de aplicações
executadas em containers.

Sua arquitetura permite distribuir aplicações entre
diferentes nós computacionais, gerenciando aspectos como
escalabilidade, disponibilidade, descoberta de serviços
e recuperação de falhas.

Entre seus principais componentes encontram-se:

    
- Kubernetes API Server;
    
- etcd;
    
- Scheduler;
    
- Controller Manager;
    
- Kubelet;
    
- Container Runtime;
    
- Container Network Interface (CNI);
    
- Pods;
    
- Services;
    
- Deployments.

table[H]
\centering
\small
tabularx\textwidth|p3.5cm|X|X|
\hline
**Componente** &
**Responsabilidade** &
**Relevância forense** 

\hline

API Server &
Interface administrativa do cluster &
Auditoria de operações administrativas 

\hline

etcd &
Armazenamento do estado do cluster &
Configurações e estados persistidos 

\hline

Scheduler &
Distribuição dos Pods &
Identificação do nó de execução 

\hline

Kubelet &
Gerenciamento local dos Pods &
Eventos operacionais e estados 

\hline

Container Runtime &
Execução dos containers &
Logs, imagens e metadados 

\hline

CNI &
Conectividade entre Pods &
Interfaces, rotas e fluxos de rede 

\hline

Pod &
Unidade de execução &
Processos, comunicações e registros 

\hline

Service &
Abstração de acesso aos Pods &
Mapeamento de serviços e destinos 

\hline

tabularx
Componentes Kubernetes e sua relevância forense.
table

#### Modelo de comunicação entre Pods

Os Pods constituem unidades fundamentais de execução
no Kubernetes.

Containers pertencentes ao mesmo Pod normalmente
compartilham o namespace de rede, incluindo endereços IP
e interfaces.

A comunicação entre Pods distintos depende da implementação
de rede utilizada pelo cluster.

center

minipage0.88\textwidth
\centering

**Pod Cliente** 
[2mm]

Container de aplicação 
[2mm]

$\downarrow$ 
[2mm]

Namespace de rede do Pod 
[2mm]

$\downarrow$ 
[2mm]

**Interface virtual / CNI** 
[2mm]

$\downarrow$ 
[2mm]

Rede do nó Kubernetes 
[2mm]

$\downarrow$ 
[2mm]

Rede interna do cluster 
[2mm]

$\downarrow$ 
[2mm]

**Pod Servidor** 
[2mm]

Aplicação HTTP -- TCP/8080

minipage

center

Dependendo da implementação CNI, o tráfego pode ser
transportado mediante roteamento direto, bridges,
encapsulamento VXLAN ou outros mecanismos.

Consequentemente, o investigador deverá identificar
a arquitetura efetivamente utilizada antes de selecionar
o ponto de aquisição.

#### Seleção da plataforma experimental

Para a implementação do cluster local, foi selecionada
a ferramenta *Kubernetes in Docker* (kind).

Essa ferramenta permite executar nós Kubernetes utilizando
containers Docker, facilitando a reprodução do laboratório
sem a necessidade de provisionamento de máquinas virtuais
independentes.

table[H]
\centering
\small
tabularx\textwidth|p3cm|X|
\hline
**Tecnologia** & **Finalidade** 

\hline

Docker Engine & Execução dos nós do cluster 

\hline

kind & Criação do cluster Kubernetes local 

\hline

kubectl & Administração do cluster 

\hline

containerd & Runtime utilizado nos nós kind 

\hline

CNI & Comunicação entre os Pods 

\hline

tcpdump & Aquisição de tráfego 

\hline

TShark & Análise dos arquivos PCAP 

\hline

tabularx
Tecnologias empregadas no laboratório Kubernetes.
table

As versões deverão ser registradas mediante:

```bash
docker version

kind version

kubectl version --client

kubectl version
```
#### Configuração do cluster

Foi definida uma arquitetura composta por um nó de
controle e dois nós de execução.

kind-config.yaml

```bash
kind: Cluster
apiVersion: kind.x-k8s.io/v1alpha4

networking:

  podSubnet: "10.244.0.0/16"

  serviceSubnet: "10.96.0.0/12"

nodes:

  - role: control-plane

  - role: worker

  - role: worker
```
A utilização de dois nós de execução permite investigar
comunicações entre Pods localizados em diferentes nós
do cluster.

A criação deverá ocorrer mediante:

```bash
kind create cluster \
  --name forensic-lab \
  --config kind-config.yaml
```
A validação inicial deverá ser realizada mediante:

```bash
kubectl cluster-info

kubectl get nodes -o wide

kubectl get pods -A -o wide

kubectl get services -A
```
Representação esperada dos nós

```bash
NAME                         STATUS   ROLES
forensic-lab-control-plane   Ready    control-plane
forensic-lab-worker          Ready    <none>
forensic-lab-worker2         Ready    <none>
```
#### Importação da imagem experimental

A imagem construída no laboratório Docker deverá ser
reutilizada no cluster Kubernetes.

```bash
kind load docker-image \
  forensic-cloud-native:tp3 \
  --name forensic-lab
```
A reutilização da imagem permite manter a consistência
entre as aplicações executadas nos dois ambientes.

#### Criação do namespace experimental

Para separar logicamente os recursos utilizados na
investigação, foi definido um namespace exclusivo.

namespace.yaml

```bash
apiVersion: v1
kind: Namespace

metadata:

  name: forensic-lab

  labels:
    purpose: forensic-analysis
```
A criação deverá ocorrer mediante:

```bash
kubectl apply -f namespace.yaml
```
#### Implementação do Pod servidor

O servidor deverá ser executado no primeiro nó de
trabalho do cluster.

server.yaml

```bash
apiVersion: v1
kind: Pod

metadata:

  name: forensic-server

  namespace: forensic-lab

  labels:
    app: forensic-server

spec:

  nodeSelector:
    kubernetes.io/hostname: forensic-lab-worker

  containers:

    - name: server

      image: forensic-cloud-native:tp3

      imagePullPolicy: Never

      command:
        - python3
        - -u
        - /lab/server.py

      ports:

        - containerPort: 8080

      readinessProbe:

        httpGet:
          path: /health
          port: 8080

        initialDelaySeconds: 2
        periodSeconds: 5

      securityContext:

        allowPrivilegeEscalation: false

        capabilities:
          drop:
            - ALL
```
A utilização do parâmetro nodeSelector permite
determinar o nó responsável pela execução do Pod.

A configuração imagePullPolicy: Never determina
que a imagem previamente importada seja utilizada,
evitando consultas desnecessárias a registries externos.

#### Implementação do Pod cliente

O Pod cliente deverá ser executado no segundo nó de
trabalho.

client.yaml

```bash
apiVersion: v1
kind: Pod

metadata:

  name: forensic-client

  namespace: forensic-lab

  labels:
    app: forensic-client

spec:

  nodeSelector:
    kubernetes.io/hostname: forensic-lab-worker2

  containers:

    - name: client

      image: forensic-cloud-native:tp3

      imagePullPolicy: Never

      command:
        - sleep
        - infinity

      securityContext:

        allowPrivilegeEscalation: false

        capabilities:

          drop:
            - ALL

          add:
            - NET_RAW

      volumeMounts:

        - name: evidence
          mountPath: /evidencias

  volumes:

    - name: evidence
      emptyDir: 
```
O volume emptyDir permite armazenar temporariamente
as evidências produzidas no Pod.

Entretanto, esse volume não constitui armazenamento
forense permanente, uma vez que seu conteúdo poderá
ser perdido com a remoção do Pod.

Por esse motivo, os arquivos deverão ser exportados
imediatamente após a aquisição.

#### Criação do Service

Foi definido um Service do tipo ClusterIP para disponibilizar
o servidor HTTP dentro da rede interna do cluster.

service.yaml

```bash
apiVersion: v1
kind: Service

metadata:

  name: forensic-service

  namespace: forensic-lab

spec:

  type: ClusterIP

  selector:
    app: forensic-server

  ports:

    - name: http

      protocol: TCP

      port: 8080

      targetPort: 8080
```
A utilização do Service permite que o cliente acesse a
aplicação por meio de um nome DNS interno, independentemente
do endereço IP atribuído ao Pod servidor.

#### Inicialização dos recursos

Os recursos deverão ser inicializados mediante:

```bash
kubectl apply -f namespace.yaml

kubectl apply -f server.yaml

kubectl apply -f client.yaml

kubectl apply -f service.yaml

kubectl wait \
  --for=condition=Ready \
  pod/forensic-server \
  -n forensic-lab \
  --timeout=120s

kubectl wait \
  --for=condition=Ready \
  pod/forensic-client \
  -n forensic-lab \
  --timeout=120s
```
A configuração poderá ser inspecionada utilizando:

```bash
kubectl get pods \
  -n forensic-lab \
  -o wide

kubectl get services \
  -n forensic-lab

kubectl get endpointslices \
  -n forensic-lab
```
Representação sintética do endereçamento

table[H]
\centering
\small
tabularx\textwidth|p3.5cm|p3cm|X|
\hline
**Recurso** &
**IP ilustrativo** &
**Localização** 

\hline

forensic-server &
10.244.1.2 &
forensic-lab-worker 

\hline

forensic-client &
10.244.2.2 &
forensic-lab-worker2 

\hline

forensic-service &
10.96.100.10 &
ClusterIP 

\hline

tabularx
Representação do endereçamento Kubernetes.
table

Os endereços apresentados são ilustrativos e deverão
ser substituídos pelos valores efetivamente atribuídos
durante a criação do cluster.

#### Identificação das interfaces de rede

A inspeção das interfaces deverá ser realizada diretamente
nos Pods.

```bash
kubectl exec \
  -n forensic-lab \
  forensic-client \
  -- ip -br address

kubectl exec \
  -n forensic-lab \
  forensic-client \
  -- ip route

kubectl exec \
  -n forensic-lab \
  forensic-server \
  -- ip -br address
```
A investigação complementar dos nós poderá ocorrer
mediante:

```bash
docker exec forensic-lab-worker \
  ip -br address

docker exec forensic-lab-worker2 \
  ip -br address

docker exec forensic-lab-worker \
  ip route

docker exec forensic-lab-worker2 \
  ip route
```
Esse procedimento permite identificar os segmentos
responsáveis pela comunicação entre os Pods e os nós
do cluster.

#### Aquisição de tráfego entre Pods

A aquisição deverá ser realizada diretamente na interface
eth0 do Pod cliente.

```bash
kubectl exec \
  -n forensic-lab \
  forensic-client \
  -- tcpdump \
     -i eth0 \
     -p \
     -nn \
     -s 0 \
     -U \
     -Z root \
     -w /evidencias/captura_kubernetes.pcap \
     'tcp port 8080'
```
Em um segundo terminal, deverá ser iniciada a geração
das requisições experimentais.

```bash
kubectl exec \
  -n forensic-lab \
  forensic-client \
  -- bash /lab/gerar_trafego.sh \
     http://forensic-service:8080
```
A comunicação ocorrerá entre Pods executados em
diferentes nós do cluster.

A utilização do Service introduz uma camada adicional
de abstração, responsável por direcionar a comunicação
ao endpoint correspondente.

#### Exportação da evidência

Após o encerramento da captura, o arquivo deverá ser
exportado para o sistema responsável pela preservação.

```bash
kubectl cp \
  forensic-lab/forensic-client:\
/evidencias/captura_kubernetes.pcap \
  ../Evidencias/captura_kubernetes.pcap
```
Uma alternativa que não depende do mecanismo de
arquivamento utilizado pelo comando kubectl cp
consiste na leitura direta do arquivo.

```bash
kubectl exec \
  -n forensic-lab \
  forensic-client \
  -- cat /evidencias/captura_kubernetes.pcap \
  > ../Evidencias/captura_kubernetes.pcap
```
O procedimento não deverá utilizar a opção de terminal
interativo, evitando possíveis alterações na representação
binária do arquivo.

#### Verificação da integridade da transferência

A integridade deverá ser verificada mediante a comparação
dos hashes calculados antes e depois da exportação.

```bash
kubectl exec \
  -n forensic-lab \
  forensic-client \
  -- sha256sum \
     /evidencias/captura_kubernetes.pcap
```
No sistema responsável pela preservação:

```bash
sha256sum ../Evidencias/captura_kubernetes.pcap
```
A condição esperada é:

equation
H_Pod = H_Host
equation

Na qual:

    
- $H_Pod$ representa o hash calculado
    no interior do Pod;

    
- $H_Host$ representa o hash calculado
    após a exportação da evidência.

A igualdade dos hashes indica que não foram identificadas
alterações no conteúdo binário durante a transferência.

#### Captura complementar de consultas DNS

O Kubernetes utiliza mecanismos de descoberta de serviços
baseados em DNS.

A comunicação com o Service poderá produzir consultas
relacionadas ao nome interno:

```bash
forensic-service.forensic-lab.svc.cluster.local
```
A captura complementar poderá incluir tráfego DNS.

```bash
kubectl exec \
  -n forensic-lab \
  forensic-client \
  -- tcpdump -i eth0 -p -nn -s 0 -U -Z root \
     -w /evidencias/kubernetes_dns.pcap \
     'port 53 or tcp port 8080'
```
A análise deverá considerar que mecanismos de cache DNS
podem reduzir a quantidade de consultas efetivamente
observadas.

```bash
tshark \
  -r kubernetes_dns.pcap \
  -Y "dns" \
  -T fields \
  -e frame.time_epoch \
  -e ip.src \
  -e ip.dst \
  -e dns.qry.name \
  -e dns.a
```
A correlação entre consultas DNS e conexões TCP pode
auxiliar na reconstrução das relações entre serviços
distribuídos.

#### Análise dos resultados

A análise das requisições deverá utilizar os mesmos
critérios estabelecidos no laboratório Docker.

```bash
tshark \
  -r captura_kubernetes.pcap \
  -d tcp.port==8080,http \
  -Y "http.request" \
  -T fields \
  -e ip.src \
  -e ip.dst \
  -e tcp.stream \
  -e http.request.uri
```
Os códigos de resposta poderão ser contabilizados
mediante:

```bash
tshark \
  -r captura_kubernetes.pcap \
  -d tcp.port==8080,http \
  -Y "http.response" \
  -T fields \
  -e http.response.code \
  | sort | uniq -c
```
Resultado de referência

table[H]
\centering
\small
tabularx\textwidth|X|c|
\hline
**Indicador** & **Valor esperado** 

\hline

Pods experimentais & 2 

\hline

Nós de execução envolvidos & 2 

\hline

Services investigados & 1 

\hline

Requisições HTTP experimentais & 10 

\hline

Respostas HTTP 200 & 6 

\hline

Respostas HTTP 403 & 3 

\hline

Respostas HTTP 404 & 1 

\hline

tabularx
Resultados de referência do laboratório Kubernetes.
table

As requisições de verificação de disponibilidade produzidas
pela *readiness probe* não integram as dez requisições
experimentais.

A identificação dessas verificações deverá considerar o
endereço de origem, o User-Agent e a ausência dos
identificadores experimentais REQ-001 a REQ-010.

#### Aquisição de metadados Kubernetes

Complementarmente ao arquivo PCAP, deverão ser preservadas
informações administrativas do cluster.

```bash
kubectl get pods \
  -n forensic-lab \
  -o json > kubernetes_pods.json

kubectl get services \
  -n forensic-lab \
  -o json > kubernetes_services.json

kubectl get nodes \
  -o json > kubernetes_nodes.json

kubectl get events \
  -n forensic-lab \
  -o json > kubernetes_events.json

kubectl get endpointslices \
  -n forensic-lab \
  -o json > kubernetes_endpoints.json
```
Esses artefatos permitem contextualizar os endereços IP,
identificadores de Pods, nós de execução e configurações
de serviço existentes durante o período investigado.

A preservação dos metadados apresenta particular relevância
em razão da possibilidade de recriação dos Pods e
consequente alteração de seus endereços IP.

% ==================================================
% GOOGLE CLOUD PLATFORM
% ==================================================

### gcp\_captura\_metodologia.txt

#### Fundamentos da investigação forense no GCP

O Google Cloud Platform disponibiliza serviços de
infraestrutura, armazenamento, virtualização, gerenciamento
de identidades e execução de aplicações distribuídas.

Assim como observado na AWS, a investigação forense
depende dos mecanismos de observabilidade e das permissões
disponibilizadas pelo provedor.

Entre os serviços relevantes encontram-se:

    
- Compute Engine;
    
- Virtual Private Cloud;
    
- Google Kubernetes Engine;
    
- Cloud Logging;
    
- Cloud Monitoring;
    
- Cloud Audit Logs;
    
- VPC Flow Logs;
    
- Packet Mirroring;
    
- Cloud Storage;
    
- Identity and Access Management.

A metodologia desenvolvida concentra-se nos mecanismos
VPC Flow Logs e Packet Mirroring.

Esses recursos apresentam características complementares
para a identificação de fluxos de comunicação e aquisição
de pacotes.

#### GCP VPC Flow Logs

O VPC Flow Logs permite registrar informações relacionadas
a fluxos de comunicação observados na infraestrutura
de rede do Google Cloud.

Os registros são produzidos mediante mecanismos de
amostragem e agregação.

Consequentemente, não devem ser interpretados como
representações integrais de todos os pacotes transmitidos.

Entre os campos de interesse forense encontram-se:

table[H]
\centering
\small
tabularx\textwidth|p4.5cm|X|
\hline
**Campo** & **Finalidade** 

\hline

connection.src\_ip &
Endereço IP de origem 

\hline

connection.dest\_ip &
Endereço IP de destino 

\hline

connection.src\_port &
Porta de origem 

\hline

connection.dest\_port &
Porta de destino 

\hline

connection.protocol &
Identificador do protocolo IP 

\hline

bytes\_sent &
Quantidade de bytes representada pelo registro 

\hline

packets\_sent &
Quantidade de pacotes representada pelo registro 

\hline

start\_time &
Início do intervalo registrado 

\hline

end\_time &
Final do intervalo registrado 

\hline

reporter &
Perspectiva de observação do fluxo 

\hline

src\_instance &
Metadados da instância de origem, quando disponíveis 

\hline

dest\_instance &
Metadados da instância de destino, quando disponíveis 

\hline

tabularx
Campos relevantes dos registros GCP VPC Flow Logs.
table

#### Arquitetura experimental proposta para o GCP

Foi definida uma infraestrutura conceitual composta por
uma rede VPC, uma sub-rede e três instâncias.

table[H]
\centering
\small
tabularx\textwidth|p3.5cm|p3cm|X|
\hline
**Componente** &
**Endereço** &
**Finalidade** 

\hline

forensic-vpc &
-- &
Rede virtual experimental 

\hline

forensic-subnet &
10.30.0.0/24 &
Segmentação dos recursos 

\hline

gcp-client &
10.30.0.10 &
Origem das comunicações 

\hline

gcp-server &
10.30.0.20 &
Servidor HTTP 

\hline

gcp-collector &
10.30.0.30 &
Coletor de tráfego espelhado 

\hline

tabularx
Arquitetura conceitual do laboratório GCP.
table

A infraestrutura foi definida metodologicamente, não
tendo sido provisionada em uma conta real do Google Cloud.

#### Configuração de variáveis administrativas

A configuração deverá considerar um projeto autorizado
e previamente preparado para a utilização dos serviços.

```bash
export PROJECT_ID="PROJETO_AUTORIZADO"

export REGION="us-central1"

export ZONE="us-central1-a"

export NETWORK="forensic-vpc"

export SUBNET="forensic-subnet"

gcloud config set project "$PROJECT_ID"
```
A identificação da conta e do projeto deverá ser
preservada como parte dos registros administrativos.

```bash
gcloud config list

gcloud auth list

gcloud version
```
#### Criação da rede experimental

A rede poderá ser criada mediante:

```bash
gcloud compute networks create "$NETWORK" \
  --subnet-mode=custom
```
A criação da sub-rede deverá considerar a habilitação
dos registros de fluxo.

```bash
gcloud compute networks subnets create "$SUBNET" \
  --network="$NETWORK" \
  --region="$REGION" \
  --range=10.30.0.0/24 \
  --enable-flow-logs \
  --logging-aggregation-interval=interval-5-sec \
  --logging-flow-sampling=1.0 \
  --logging-metadata=include-all
```
A configuração de amostragem secundária igual a 1.0
não elimina os mecanismos de amostragem primária
existentes na infraestrutura.

Portanto, não representa garantia de observação de
todos os pacotes transmitidos.

#### Habilitação em uma sub-rede existente

Caso a sub-rede já exista, a configuração poderá ser
alterada mediante:

```bash
gcloud compute networks subnets update "$SUBNET" \
  --region="$REGION" \
  --enable-flow-logs \
  --logging-aggregation-interval=interval-5-sec \
  --logging-flow-sampling=1.0 \
  --logging-metadata=include-all
```
A configuração deverá ser posteriormente inspecionada.

```bash
gcloud compute networks subnets describe "$SUBNET" \
  --region="$REGION" \
  --format=json > gcp_subnet_metadata.json
```
#### Consulta dos registros mediante Cloud Logging

Os registros de fluxo podem ser consultados mediante
a interface Cloud Logging.

Um filtro destinado à identificação das comunicações
associadas ao servidor experimental pode ser representado
da seguinte forma:

```bash
resource.type="gce_subnetwork"

log_id("compute.googleapis.com/vpc_flows")

jsonPayload.connection.dest_ip="10.30.0.20"

jsonPayload.connection.dest_port=8080
```
A consulta mediante Google Cloud CLI poderá ser realizada
utilizando:

```bash
gcloud logging read \
  'log_id("compute.googleapis.com/vpc_flows")
   AND jsonPayload.connection.dest_ip="10.30.0.20"
   AND jsonPayload.connection.dest_port=8080' \
  --freshness=1h \
  --limit=1000 \
  --format=json \
  > gcp_flow_logs.json
```
Para uma investigação formal, recomenda-se a utilização
de intervalos temporais absolutos, devidamente registrados
em UTC.

#### Representação sintética de um registro de fluxo

```bash
  "connection": 
    "src_ip": "10.30.0.10",
    "dest_ip": "10.30.0.20",
    "src_port": 49152,
    "dest_port": 8080,
    "protocol": 6
  ,

  "bytes_sent": "840",

  "packets_sent": "8",

  "start_time": "2026-12-01T15:00:10Z",

  "end_time": "2026-12-01T15:00:11Z",

  "reporter": "SRC"

```
O registro representa uma comunicação TCP originada
na instância cliente e destinada ao servidor HTTP.

Os valores são sintéticos e possuem finalidade
exclusivamente demonstrativa.

A identificação de códigos de resposta HTTP, como 200,
403 ou 404, não pode ser realizada diretamente a partir
desse conjunto de metadados de fluxo.

Para essa finalidade, torna-se necessária a correlação
com registros de aplicação ou evidências de pacotes.

#### GCP Packet Mirroring

O Packet Mirroring permite copiar tráfego de rede
associado a recursos selecionados e encaminhá-lo
a uma infraestrutura responsável pela inspeção.

Sua utilização apresenta relevância para:

    
- Monitoramento de comunicações;
    
- Investigação de incidentes;
    
- Análise de protocolos;
    
- Identificação de comportamentos anômalos;
    
- Alimentação de sensores IDS;
    
- Preservação de pacotes;
    
- Correlação com registros administrativos.

A arquitetura utiliza uma política de espelhamento
associada a recursos monitorados e a um destino coletor.

O destino é normalmente implementado mediante um
balanceador de carga interno compatível, configurado
para atuar como coletor de Packet Mirroring.

center

minipage0.88\textwidth
\centering

**Google Cloud VPC** 
[4mm]

Instância gcp-client 
[2mm]

$\updownarrow$ Comunicação original $\updownarrow$ 
[2mm]

Instância gcp-server 
[4mm]

\hrule

4mm

**Política de Packet Mirroring** 
[2mm]

Seleção de instâncias, protocolos e direção 
[2mm]

$\downarrow$ 
[2mm]

**Internal Passthrough Network Load Balancer** 
[2mm]

$\downarrow$ 
[2mm]

Instância coletora 
[2mm]

$\downarrow$ 
[2mm]

tcpdump / IDS / Análise forense 
[2mm]

$\downarrow$ 
[2mm]

**Arquivo PCAP**

minipage

center

Diferentemente da implementação experimental de
encapsulamento VXLAN desenvolvida na Atividade 1,
a metodologia GCP deverá considerar os mecanismos
específicos de entrega de tráfego do Packet Mirroring.

Não se deve presumir que ambos os provedores apresentem
o mesmo formato de encapsulamento no coletor.

#### Componentes da infraestrutura coletora

A infraestrutura deverá possuir:

    
- Instâncias responsáveis pela coleta;

    
- Grupo de instâncias associado aos coletores;

    
- Health check compatível;

    
- Backend service regional;

    
- Forwarding rule configurada como coletor
    de espelhamento;

    
- Política de Packet Mirroring;

    
- Regras de firewall compatíveis com o
    funcionamento da infraestrutura.

A criação da política pressupõe que esses componentes
tenham sido previamente configurados.

#### Criação da política de espelhamento

Considerando uma forwarding rule denominada
forensic-mirror-ilb, a política poderá ser
representada mediante:

```bash
gcloud compute packet-mirrorings create \
  forensic-mirror-policy \
  --region="$REGION" \
  --network="$NETWORK" \
  --collector-ilb=forensic-mirror-ilb \
  --mirrored-tags=forensic-source \
  --filter-protocols=tcp \
  --filter-direction=BOTH
```
As instâncias monitoradas deverão possuir a tag
forensic-source.

A política seleciona comunicações TCP nas direções
de entrada e saída dos recursos monitorados.

A configuração não restringe isoladamente a aquisição
à porta TCP 8080, sendo necessário aplicar um filtro
complementar no coletor quando essa restrição for
desejada.

#### Inspeção da política

A identificação e preservação da configuração poderão
ser realizadas mediante:

```bash
gcloud compute packet-mirrorings list

gcloud compute packet-mirrorings describe \
  forensic-mirror-policy \
  --region="$REGION" \
  --format=json \
  > gcp_packet_mirroring_metadata.json
```
A preservação desses registros permite identificar
quais recursos e protocolos estavam associados
à política durante o período investigado.

#### Captura na instância coletora

A identificação das interfaces deverá ocorrer
antes do início da aquisição.

```bash
ip -br address

ip route

sudo tcpdump -D
```
Considerando que a interface identificada seja
ens4, a aquisição poderá ser realizada mediante:

```bash
sudo tcpdump \
  -i ens4 \
  -nn \
  -s 0 \
  -U \
  -w captura_gcp_mirroring.pcap \
  'tcp port 8080'
```
O nome da interface deverá ser substituído pelo
valor efetivamente identificado na instância coletora.

#### Preservação dos registros administrativos

A investigação deverá considerar também os eventos
administrativos registrados pelo Cloud Audit Logs.

```bash
gcloud logging read \
  'log_id("cloudaudit.googleapis.com/activity")
   AND protoPayload.serviceName="compute.googleapis.com"' \
  --freshness=24h \
  --limit=1000 \
  --format=json \
  > gcp_audit_logs.json
```
Esses registros podem auxiliar na identificação de:

    
- Criação de instâncias;
    
- Alteração de regras de firewall;
    
- Modificação de configurações de rede;
    
- Criação de políticas de espelhamento;
    
- Alteração de recursos administrativos;
    
- Exclusão de componentes da infraestrutura.

A correlação entre registros administrativos e
evidências de rede permite contextualizar mudanças
ocorridas durante o período investigado.

#### Limitações metodológicas

A investigação baseada em recursos GCP deverá considerar:

    
- Amostragem dos registros de fluxo;
    
- Intervalos de agregação;
    
- Permissões administrativas;
    
- Configuração de retenção;
    
- Possibilidade de descarte de pacotes;
    
- Capacidade da infraestrutura coletora;
    
- Criptografia dos protocolos de aplicação;
    
- Custos associados ao armazenamento e processamento;
    
- Restrições regionais e arquiteturais;
    
- Volatilidade dos recursos monitorados.

A utilização conjunta de Packet Mirroring, VPC Flow Logs,
Cloud Logging e Cloud Audit Logs proporciona diferentes
perspectivas sobre os eventos investigados.

% ==================================================
% LOGS DE CONTAINERS
% ==================================================

### container\_logs\_analise.txt

#### Fundamentos da análise de logs

Os registros produzidos por containers constituem
artefatos fundamentais para a investigação de
aplicações distribuídas.

Esses registros podem representar eventos relacionados
ao funcionamento das aplicações, erros operacionais,
requisições recebidas, alterações administrativas
e comportamentos potencialmente suspeitos.

Em ambientes Docker, destacam-se três fontes principais:

    
- Saída padrão da aplicação, denominada stdout;

    
- Saída de erro padrão, denominada stderr;

    
- Registros administrativos produzidos pelo
    Docker Engine e pelo runtime.

table[H]
\centering
\small
tabularx\textwidth|p3cm|X|X|
\hline
**Fonte** &
**Conteúdo** &
**Relevância forense** 

\hline

stdout &
Eventos operacionais da aplicação &
Reconstrução de atividades legítimas 

\hline

stderr &
Erros e alertas produzidos pela aplicação &
Identificação de falhas e eventos relevantes 

\hline

Docker Events &
Eventos administrativos &
Criação, execução e alterações de containers 

\hline

Docker Inspect &
Configuração e estado do container &
Identificação de recursos e privilégios 

\hline

Runtime Logs &
Eventos internos da plataforma &
Diagnóstico de falhas operacionais 

\hline

tabularx
Principais fontes de registros em containers.
table

#### Identificação do mecanismo de logging

A identificação do driver de logging deverá ser realizada
mediante:

```bash
docker info --format '.LoggingDriver'

docker inspect forensic-server \
  --format 'json .HostConfig.LogConfig'

docker inspect forensic-server \
  --format '.LogPath'
```
O ambiente experimental utiliza explicitamente o driver
json-file.

Esse driver armazena registros associados à saída
padrão e à saída de erro em uma estrutura JSON.

#### Aquisição de stdout e stderr

Os registros deverão ser exportados separadamente.

```bash
docker logs \
  --timestamps \
  forensic-server \
  > ../Evidencias/container_stdout.log \
  2> ../Evidencias/container_stderr.log
```
A separação pressupõe que o container não tenha sido
configurado com um terminal TTY que combine os fluxos.

A preservação complementar dos registros originais
do driver de logging permite manter informações
relacionadas à origem de cada evento.

```bash
LOG_PATH=$(docker inspect \
  --format '.LogPath' \
  forensic-server)

sudo cp "$LOG_PATH" \
  ../Evidencias/container_runtime_raw.jsonl
```
O acesso direto ao caminho de armazenamento pressupõe
um host Linux com acesso ao sistema de arquivos
do Docker Engine.

Em ambientes Docker Desktop, esse caminho pode estar
localizado na máquina virtual responsável pela execução
do runtime.

A aquisição de um arquivo de log ativo deverá considerar
a possibilidade de alterações concorrentes e rotação
durante o procedimento.

#### Representação de um registro legítimo

```bash
  "timestamp": "2026-12-01T15:00:10Z",
  "source_ip": "10.20.0.10",
  "method": "GET",
  "path": "/health",
  "status": 200,
  "request_id": "REQ-001",
  "severity": "INFO"

```
O registro representa uma consulta legítima destinada
à verificação de disponibilidade do serviço.

#### Representação de um evento suspeito

```bash
  "timestamp": "2026-12-01T15:00:14Z",
  "source_ip": "10.20.0.10",
  "method": "GET",
  "path": "/admin",
  "status": 403,
  "request_id": "REQ-005",
  "severity": "WARNING"

```
O evento representa uma tentativa de acesso a um
recurso administrativo protegido.

A resposta HTTP 403 indica que o servidor recusou
a operação solicitada.

Entretanto, a identificação de uma tentativa de
acesso negado não permite concluir isoladamente
que houve exploração de vulnerabilidades ou
comprometimento da aplicação.

#### Identificação de padrões temporais

A repetição de consultas a recursos protegidos
pode representar um comportamento de interesse
para a investigação.

Foi definido o seguinte conjunto de eventos
sintéticos.

table[H]
\centering
\small
tabularx\textwidth|p2.1cm|p2.3cm|X|c|
\hline
**Hora UTC** &
**Identificador** &
**Recurso** &
**HTTP** 

\hline

15:00:10 & REQ-001 & /health & 200 

\hline

15:00:11 & REQ-002 & /api/status & 200 

\hline

15:00:12 & REQ-003 & /api/data & 200 

\hline

15:00:13 & REQ-004 & /api/data & 200 

\hline

15:00:14 & REQ-005 & /admin & 403 

\hline

15:00:15 & REQ-006 & /admin & 403 

\hline

15:00:16 & REQ-007 & /api/restricted & 403 

\hline

15:00:17 & REQ-008 & /unknown & 404 

\hline

15:00:18 & REQ-009 & /api/status & 200 

\hline

15:00:19 & REQ-010 & /health & 200 

\hline

tabularx
Linha temporal sintética dos eventos de aplicação.
table

A sequência permite identificar três tentativas
consecutivas de acesso a recursos protegidos,
seguidas de uma consulta a um recurso inexistente.

Esse comportamento é compatível com uma hipótese
de reconhecimento de recursos de aplicação.

No contexto experimental, entretanto, os eventos
foram intencionalmente definidos para validar
os mecanismos de investigação.

#### Processamento automatizado dos registros

Para facilitar a análise, foi especificado um
script Python destinado ao processamento dos
registros estruturados.

analisar\_logs.py

```bash
import json

from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path

BASE = Path("../Evidencias")

FILES = [
    BASE / "container_stdout.log",
    BASE / "container_stderr.log"
]

events = []
invalid = 0

for file in FILES:

    with file.open(
        encoding="utf-8"
    ) as stream:

        for line in stream:

            start = line.find("")

            if start < 0:
                invalid += 1
                continue

            try:

                event = json.loads(
                    line[start:]
                )

                event["log_source"] = file.name

                events.append(event)

            except json.JSONDecodeError:

                invalid += 1

events.sort(
    key=lambda e: e["timestamp"]
)

status_count = Counter(
    event["status"]
    for event in events
)

source_count = Counter(
    event["source_ip"]
    for event in events
)

denied = defaultdict(list)

for event in events:

    if event["status"] == 403:

        denied[event["source_ip"]].append(
            event
        )

alerts = []

for source, attempts in denied.items():

    for index, current in enumerate(attempts):

        now = datetime.fromisoformat(
            current["timestamp"].replace(
                "Z", "+00:00"
            )
        )

        window = []

        for previous in attempts[:index + 1]:

            before = datetime.fromisoformat(
                previous["timestamp"].replace(
                    "Z", "+00:00"
                )
            )

            elapsed = (
                now - before
            ).total_seconds()

            if 0 <= elapsed <= 10:

                window.append(previous)

        if len(window) >= 3:

            alerts.append(
                "source_ip": source,

                "classification":
                    "repeated_denied_access",

                "window_seconds": 10,

                "attempts": len(window),

                "request_ids": [
                    item["request_id"]
                    for item in window
                ]
            )

report = 
    "total_events": len(events),

    "invalid_lines": invalid,

    "http_status": dict(status_count),

    "source_addresses": dict(source_count),

    "alerts": alerts

print(
    json.dumps(
        report,
        indent=2,
        ensure_ascii=False
    )
)
```
O script realiza as seguintes operações:

    
- Leitura dos registros stdout e stderr;

    
- Identificação das estruturas JSON;

    
- Preservação da identificação da fonte;

    
- Ordenação cronológica dos eventos;

    
- Contabilização dos códigos HTTP;

    
- Agrupamento por endereço IP;

    
- Identificação de respostas HTTP 403;

    
- Avaliação de janelas temporais;

    
- Geração de alertas estruturados.

O critério experimental considera três ou mais respostas
HTTP 403 provenientes do mesmo endereço IP dentro de
uma janela de dez segundos.

Esse limiar foi definido exclusivamente para a validação
do laboratório, devendo ser ajustado conforme o
comportamento normal de ambientes reais.

#### Resultado sintético da análise automatizada

```bash
  "total_events": 10,

  "invalid_lines": 0,

  "http_status": 
    "200": 6,
    "403": 3,
    "404": 1
  ,

  "source_addresses": 
    "10.20.0.10": 10
  ,

  "alerts": [
    
      "source_ip": "10.20.0.10",

      "classification":
        "repeated_denied_access",

      "window_seconds": 10,

      "attempts": 3,

      "request_ids": [
        "REQ-005",
        "REQ-006",
        "REQ-007"
      ]
    
  ]

```
O resultado representa a saída esperada do processamento
dos dez eventos experimentais, considerando que os
arquivos de entrada contenham exclusivamente os
registros correspondentes à janela de aquisição.

#### Correlação entre logs e evidências PCAP

A correlação entre registros de aplicação e evidências
de rede permite verificar a consistência das informações
observadas em diferentes fontes.

Os principais elementos de correlação são:

    
- Endereço IP de origem;
    
- Endereço IP de destino;
    
- Porta de origem;
    
- Porta de destino;
    
- Timestamp;
    
- Método HTTP;
    
- Recurso solicitado;
    
- Código de resposta;
    
- Identificador da requisição.

center

minipage0.88\textwidth
\centering

**Arquivo PCAP** 
[2mm]

IP, porta, timestamp e conteúdo HTTP 
[3mm]

$\downarrow$ 
[3mm]

Identificação do fluxo TCP 
[3mm]

$\downarrow$ 
[3mm]

Extração da requisição HTTP 
[3mm]

$\downarrow$ 
[3mm]

Identificação do X-Request-ID 
[3mm]

$\downarrow$ 
[3mm]

**Correlação com stdout e stderr** 
[3mm]

$\downarrow$ 
[3mm]

Validação do recurso e código de resposta 
[3mm]

$\downarrow$ 
[3mm]

**Reconstrução cronológica**

minipage

center

A presença do cabeçalho X-Request-ID permite
reduzir ambiguidades relacionadas à associação de
eventos temporalmente próximos.

Para visualizar os cabeçalhos HTTP:

```bash
tshark \
  -r captura_docker_container.pcap \
  -d tcp.port==8080,http \
  -Y "http.request" \
  -V
```
A inspeção do conteúdo deverá permitir a identificação
dos cabeçalhos experimentais associados às requisições.

#### Matriz de correlação

table[H]
\centering
\small
tabularx\textwidth|p2.2cm|X|c|X|
\hline
**Evento** &
**Recurso** &
**HTTP** &
**Fonte complementar** 

\hline

REQ-001 & /health & 200 & stdout 

\hline

REQ-002 & /api/status & 200 & stdout 

\hline

REQ-003 & /api/data & 200 & stdout 

\hline

REQ-004 & /api/data & 200 & stdout 

\hline

REQ-005 & /admin & 403 & stderr 

\hline

REQ-006 & /admin & 403 & stderr 

\hline

REQ-007 & /api/restricted & 403 & stderr 

\hline

REQ-008 & /unknown & 404 & stdout 

\hline

REQ-009 & /api/status & 200 & stdout 

\hline

REQ-010 & /health & 200 & stdout 

\hline

tabularx
Matriz experimental de correlação entre PCAP e logs.
table

A taxa de correlação poderá ser calculada mediante:

equation
T_correlacao =
N_correlacionados
N_esperados
\times 100
equation

Considerando o cenário de referência:

equation
T_correlacao =
1010\times 100 = 100\%
equation

O valor representa a meta de correlação estabelecida
para o laboratório, devendo ser confirmado após
a aquisição efetiva das evidências.

#### Aquisição de eventos administrativos Docker

Os eventos administrativos podem ser coletados
mediante o comando docker events.

```bash
docker events \
  --since "2026-12-01T14:55:00Z" \
  --until "2026-12-01T15:10:00Z" \
  --format 'json .' \
  > ../Evidencias/docker_events.jsonl
```
O intervalo deverá ser substituído pela janela temporal
efetivamente utilizada na execução.

Entre os eventos relevantes encontram-se:

table[H]
\centering
\small
tabularx\textwidth|p3cm|X|
\hline
**Evento** & **Significado** 

\hline

create & Criação de container 

\hline

start & Inicialização do container 

\hline

stop & Interrupção do container 

\hline

die & Encerramento do processo principal 

\hline

exec\_create & Criação de uma execução adicional 

\hline

exec\_start & Inicialização de execução adicional 

\hline

exec\_die & Encerramento de execução adicional 

\hline

connect & Associação a uma rede 

\hline

disconnect & Remoção de associação de rede 

\hline

destroy & Exclusão do container 

\hline

tabularx
Eventos administrativos relevantes do Docker.
table

A coleta deverá ocorrer preferencialmente durante o
experimento, uma vez que o histórico de eventos
disponibilizado pelo Docker Engine possui limitações.

#### Aquisição de metadados e alterações

Os metadados deverão ser preservados mediante:

```bash
docker inspect forensic-server \
  > ../Evidencias/docker_inspect.json

docker inspect forensic-client \
  > ../Evidencias/docker_client_inspect.json

docker network inspect cloud-native \
  > ../Evidencias/docker_network.json

docker diff forensic-server \
  > ../Evidencias/docker_filesystem_diff.txt

docker image inspect forensic-cloud-native:tp3 \
  > ../Evidencias/docker_image_metadata.json
```
A análise deverá considerar a possibilidade de
existência de informações sensíveis nos metadados,
incluindo variáveis de ambiente e configurações
de aplicações.

#### Análise de logs Kubernetes

No Kubernetes, os registros de containers podem
ser consultados mediante o comando kubectl logs.

```bash
kubectl logs \
  -n forensic-lab \
  forensic-server \
  --timestamps \
  > ../Evidencias/kubernetes_logs.txt
```
Caso o container tenha sido reiniciado, os registros
da execução anterior poderão estar disponíveis mediante:

```bash
kubectl logs \
  -n forensic-lab \
  forensic-server \
  --previous \
  --timestamps
```
A disponibilidade desses registros depende da
existência de uma execução anterior e das políticas
de retenção do runtime.

O comando convencional kubectl logs não
deve ser interpretado como garantia de separação
entre stdout e stderr.

Quando necessária, essa distinção deverá considerar
os registros originais do runtime e suas permissões
de acesso.

#### Formato de logs do Container Runtime Interface

Os registros de containers em ambientes Kubernetes
podem ser armazenados conforme o formato CRI.

Uma representação conceitual encontra-se a seguir:

```bash
2026-12-01T15:00:10Z stdout F "status":200
2026-12-01T15:00:14Z stderr F "status":403
```
Os componentes representam:

    
- Timestamp do evento;

    
- Identificação do fluxo stdout ou stderr;

    
- Indicador de registro completo ou parcial;

    
- Conteúdo produzido pela aplicação.

Em ambientes Linux, os registros podem estar associados
a diretórios como:

```bash
/var/log/pods/

/var/log/containers/
```
A identificação dos caminhos efetivos deverá considerar
a configuração do Kubelet e do runtime.

#### Classificação dos eventos investigados

table[H]
\centering
\small
tabularx\textwidth|p3cm|X|X|
\hline
**Evento** &
**Classificação** &
**Interpretação** 

\hline

Consulta /health &
Informativo &
Verificação de disponibilidade 

\hline

Consulta /api/status &
Informativo &
Consulta operacional 

\hline

Consulta /api/data &
Informativo &
Acesso a dados experimentais 

\hline

Consulta /admin &
Atenção &
Tentativa de acesso administrativo negada 

\hline

Consulta /api/restricted &
Atenção &
Tentativa de acesso a recurso protegido 

\hline

Consulta /unknown &
Informativo ou atenção &
Possível erro ou reconhecimento de recursos 

\hline

Três respostas 403 &
Alerta experimental &
Padrão de acessos negados consecutivos 

\hline

tabularx
Classificação dos eventos observados no cenário.
table

#### Hipóteses investigativas

A sequência de eventos permite estabelecer diferentes
hipóteses:

    
- Tentativas legítimas realizadas por um usuário
    sem privilégios administrativos;

    
- Erro de configuração de uma aplicação cliente;

    
- Execução de testes automatizados;

    
- Reconhecimento de recursos de aplicação;

    
- Tentativas de acesso a funcionalidades restritas.

A diferenciação entre essas hipóteses exige evidências
complementares, incluindo contexto administrativo,
identidade do usuário, histórico de atividades e
características da aplicação.

No cenário experimental, os eventos correspondem
à execução controlada do gerador de tráfego.

Não foram estabelecidas evidências de exploração
bem-sucedida, alteração indevida de arquivos ou
exfiltração de informações.

% ==================================================
% COMPARATIVO CONSOLIDADO
% ==================================================

### comparativo\_cloud\_captura.md

#### Comparação das arquiteturas investigadas

As tecnologias analisadas nas Atividades 1 e 2 apresentam
diferentes mecanismos de isolamento, gerenciamento e
observabilidade.

Enquanto Docker e Kubernetes concentram-se na execução
e orquestração de aplicações, AWS e GCP disponibilizam
infraestruturas mais abrangentes de computação em nuvem.

A investigação deverá considerar essas diferenças
arquiteturais para selecionar adequadamente as fontes
de evidência.

table[H]
\centering
\scriptsize
tabularx\textwidth|p2.5cm|X|X|X|X|
\hline
**Critério** &
**Docker** &
**Kubernetes** &
**AWS** &
**GCP** 

\hline

Unidade principal &
Container &
Pod &
Instância EC2 &
Instância Compute Engine 

\hline

Isolamento &
Namespaces &
Namespaces e Pods &
Virtualização &
Virtualização 

\hline

Gerenciamento &
Docker Engine &
Control Plane &
APIs AWS &
APIs GCP 

\hline

Rede &
Bridge e veth &
CNI e Services &
VPC e ENI &
VPC e interfaces virtuais 

\hline

Captura &
tcpdump &
tcpdump no Pod ou nó &
Traffic Mirroring &
Packet Mirroring 

\hline

Registros de fluxo &
Ferramentas adicionais &
Dependente da implementação &
VPC Flow Logs &
VPC Flow Logs 

\hline

Logs de aplicação &
Docker Logs &
kubectl logs &
CloudWatch Logs &
Cloud Logging 

\hline

Auditoria &
Docker Events &
Audit Logs &
CloudTrail &
Cloud Audit Logs 

\hline

Volatilidade &
Elevada &
Muito elevada &
Variável &
Variável 

\hline

tabularx
Comparação arquitetural das plataformas investigadas.
table

#### Comparação dos mecanismos de captura

table[H]
\centering
\scriptsize
tabularx\textwidth|p2.6cm|X|X|X|X|
\hline
**Característica** &
**Docker** &
**Kubernetes** &
**AWS** &
**GCP** 

\hline

Ponto de aquisição &
Namespace ou bridge &
Pod, CNI ou nó &
ENI selecionada &
Recurso monitorado 

\hline

Captura integral &
Possível &
Possível &
Conforme filtro e coletor &
Conforme política e coletor 

\hline

Payload &
Disponível quando capturado &
Disponível quando capturado &
Disponível no tráfego espelhado &
Disponível no tráfego espelhado 

\hline

Formato PCAP &
tcpdump &
tcpdump &
Coletor externo &
Coletor externo 

\hline

Tráfego interno &
Visível no ponto adequado &
Dependente do ponto de aquisição &
Conforme origem selecionada &
Conforme recurso selecionado 

\hline

Criptografia &
Não removida &
Não removida &
Não removida &
Não removida 

\hline

Amostragem &
Não obrigatória &
Dependente da ferramenta &
Flow Logs agregados &
Flow Logs amostrados 

\hline

tabularx
Comparação dos mecanismos de aquisição de rede.
table

#### Comparação dos artefatos disponíveis

table[H]
\centering
\scriptsize
tabularx\textwidth|p2.8cm|X|X|X|X|
\hline
**Artefato** &
**Docker** &
**Kubernetes** &
**AWS** &
**GCP** 

\hline

PCAP &
Sim &
Sim &
Via coletor &
Via coletor 

\hline

Logs de aplicação &
stdout/stderr &
Logs CRI &
CloudWatch &
Cloud Logging 

\hline

Metadados &
docker inspect &
API Kubernetes &
EC2 API &
Compute API 

\hline

Eventos administrativos &
Docker Events &
Audit Logs &
CloudTrail &
Cloud Audit Logs 

\hline

Estado de armazenamento &
Volumes e camadas &
Volumes e PVCs &
Snapshots EBS &
Snapshots de disco 

\hline

Configuração de rede &
Network Inspect &
CNI e Services &
VPC e ENI &
VPC e sub-redes 

\hline

Identidade &
Usuários e processos &
Service Accounts &
IAM &
Cloud IAM 

\hline

tabularx
Comparação dos artefatos forenses disponíveis.
table

#### Comparação entre registros de fluxo AWS e GCP

table[H]
\centering
\small
tabularx\textwidth|p3.3cm|X|X|
\hline
**Característica** &
**AWS VPC Flow Logs** &
**GCP VPC Flow Logs** 

\hline

Natureza &
Metadados agregados de fluxo &
Metadados amostrados e agregados 

\hline

Endereços IP &
Disponíveis &
Disponíveis 

\hline

Portas &
Disponíveis &
Disponíveis 

\hline

Protocolos &
Disponíveis &
Disponíveis 

\hline

Contagem de bytes &
Disponível &
Disponível 

\hline

Contagem de pacotes &
Disponível &
Disponível 

\hline

Decisão de acesso &
Campo ACCEPT ou REJECT &
Não possui equivalência direta
no registro padrão 

\hline

Payload &
Não disponível &
Não disponível 

\hline

Destino dos registros &
CloudWatch, S3 ou Firehose &
Cloud Logging e destinos de exportação 

\hline

tabularx
Comparação dos mecanismos VPC Flow Logs.
table

Os registros de fluxo dos dois provedores permitem
identificar relações de comunicação, mas não devem
ser considerados substitutos de arquivos PCAP.

#### Comparação entre Traffic Mirroring e Packet Mirroring

table[H]
\centering
\small
tabularx\textwidth|p3.2cm|X|X|
\hline
**Característica** &
**AWS Traffic Mirroring** &
**GCP Packet Mirroring** 

\hline

Origem &
ENIs compatíveis &
Recursos selecionados pela política 

\hline

Configuração &
Source, target, filter e session &
Política de espelhamento 

\hline

Destino &
ENI ou destino compatível &
Infraestrutura coletora associada
a balanceador interno 

\hline

Transporte &
Encapsulamento VXLAN &
Entrega conforme arquitetura
do Packet Mirroring 

\hline

Filtragem &
Regras de espelhamento &
Protocolos, CIDRs e direção 

\hline

Análise &
Coletor e ferramentas externas &
Coletor e ferramentas externas 

\hline

Geração de PCAP &
Mediante ferramenta de aquisição &
Mediante ferramenta de aquisição 

\hline

tabularx
Comparação dos mecanismos de espelhamento AWS e GCP.
table

#### Matriz qualitativa de capacidades forenses

Foi estabelecida uma matriz qualitativa para representar
as capacidades de investigação das plataformas.

A classificação utiliza três níveis:

    
- **Alta:** capacidade diretamente disponível
    mediante configuração apropriada;

    
- **Média:** capacidade dependente de
    instrumentação complementar;

    
- **Baixa:** capacidade limitada pela
    arquitetura ou pelo acesso disponível.

table[H]
\centering
\small
tabularx\textwidth|X|c|c|c|c|
\hline
**Capacidade** &
**Docker** &
**K8s** &
**AWS** &
**GCP** 

\hline

Captura localizada &
Alta & Alta & Alta & Alta 

\hline

Captura distribuída &
Média & Alta & Alta & Alta 

\hline

Acesso ao host físico &
Alta & Média & Baixa & Baixa 

\hline

Auditoria administrativa &
Média & Alta & Alta & Alta 

\hline

Centralização de logs &
Média & Alta & Alta & Alta 

\hline

Preservação de disco &
Média & Média & Alta & Alta 

\hline

Identificação de recursos &
Alta & Alta & Alta & Alta 

\hline

Automação de aquisição &
Alta & Alta & Alta & Alta 

\hline

tabularx
Matriz qualitativa de capacidades forenses.
table

A classificação representa uma avaliação arquitetural
qualitativa, não um benchmark de desempenho ou uma
medição quantitativa das plataformas.

O acesso ao host Docker pressupõe uma instalação
autogerenciada, enquanto o acesso aos nós Kubernetes
depende do modelo de implantação utilizado.

#### Metodologia consolidada de investigação

Com base nos mecanismos estudados, foi definida uma
metodologia aplicável à investigação de ambientes
cloud-native.

center

minipage0.9\textwidth
\centering

**1. Identificação do incidente** 
[2mm]

$\downarrow$ 
[2mm]

**2. Delimitação do escopo autorizado** 
[2mm]

$\downarrow$ 
[2mm]

**3. Identificação da arquitetura** 
[2mm]

Containers, Pods, instâncias e redes 
[2mm]

$\downarrow$ 
[2mm]

**4. Preservação de dados voláteis** 
[2mm]

Processos, conexões e metadados 
[2mm]

$\downarrow$ 
[2mm]

**5. Seleção dos pontos de aquisição** 
[2mm]

Interfaces, namespaces e espelhamento 
[2mm]

$\downarrow$ 
[2mm]

**6. Aquisição de evidências** 
[2mm]

PCAP, logs e registros administrativos 
[2mm]

$\downarrow$ 
[2mm]

**7. Verificação de integridade** 
[2mm]

SHA-256 e cadeia de custódia 
[2mm]

$\downarrow$ 
[2mm]

**8. Correlação de eventos** 
[2mm]

Rede, aplicação e infraestrutura 
[2mm]

$\downarrow$ 
[2mm]

**9. Reconstrução cronológica** 
[2mm]

$\downarrow$ 
[2mm]

**10. Documentação dos resultados**

minipage

center

A metodologia considera a volatilidade dos recursos
e a necessidade de preservar informações antes que
ocorram alterações administrativas, reinicializações
ou exclusões.

#### Cadeia de custódia dos artefatos

Os artefatos produzidos deverão ser identificados
individualmente.

table[H]
\centering
\scriptsize
tabularx\textwidth|p1.4cm|X|p2.7cm|X|
\hline
**ID** &
**Artefato** &
**Origem** &
**Finalidade** 

\hline

AT2-EV01 &
captura\_docker\_container.pcap &
Docker &
Comunicações do container 

\hline

AT2-EV02 &
captura\_kubernetes.pcap &
Kubernetes &
Comunicações entre Pods 

\hline

AT2-EV03 &
container\_stdout.log &
Aplicação &
Eventos operacionais 

\hline

AT2-EV04 &
container\_stderr.log &
Aplicação &
Eventos de acesso negado 

\hline

AT2-EV05 &
docker\_events.jsonl &
Docker Engine &
Eventos administrativos 

\hline

AT2-EV06 &
docker\_inspect.json &
Docker Engine &
Metadados do container 

\hline

AT2-EV07 &
kubernetes\_logs.txt &
Kubernetes &
Registros da aplicação 

\hline

AT2-EV08 &
kubernetes\_pods.json &
API Kubernetes &
Metadados dos Pods 

\hline

AT2-EV09 &
SHA256SUMS &
Sistema coletor &
Verificação de integridade 

\hline

tabularx
Inventário previsto das evidências da Atividade 2.
table

#### Geração do manifesto de integridade

O manifesto deverá ser produzido após a finalização
dos arquivos de evidência.

```bash
cd Atividade_2/Evidencias

find . -maxdepth 1 \
  -type f \
  ! -name SHA256SUMS \
  -print0 \
  | sort -z \
  | xargs -0 sha256sum \
  > SHA256SUMS
```
A validação poderá ser realizada mediante:

```bash
sha256sum -c SHA256SUMS
```
Os hashes deverão ser calculados sobre os arquivos
efetivamente gerados, não sendo apropriada a
atribuição antecipada de valores criptográficos.

#### Avaliação consolidada dos resultados

Os cenários experimentais Docker e Kubernetes foram
projetados para reproduzir a mesma sequência de
comunicações.

table[H]
\centering
\small
tabularx\textwidth|X|c|c|c|
\hline
**Indicador planejado** &
**Docker** &
**Kubernetes** &
**Total** 

\hline

Requisições HTTP &
10 & 10 & 20 

\hline

Respostas HTTP 200 &
6 & 6 & 12 

\hline

Respostas HTTP 403 &
3 & 3 & 6 

\hline

Respostas HTTP 404 &
1 & 1 & 2 

\hline

Alertas experimentais &
1 & 1 & 2 

\hline

Arquivos PCAP principais &
1 & 1 & 2 

\hline

tabularx
Consolidação dos resultados experimentais previstos.
table

A utilização da mesma aplicação e sequência de
requisições permite comparar os procedimentos
de aquisição independentemente das diferenças
arquiteturais existentes entre Docker e Kubernetes.

A quantidade de pacotes, o tamanho das evidências
e as características temporais deverão ser avaliados
após a execução dos respectivos laboratórios.

% ==================================================
% FLAG
% ==================================================

### flag\_atividade2.txt

A flag solicitada para a Atividade 2 corresponde
à identificação textual do objetivo estabelecido
para a investigação dos ambientes cloud-native.

center

minipage0.88\textwidth
\centering

**FLAG -- ATIVIDADE 2**

0.4cm

Captura em GCP Docker e Kubernetes implementada

minipage

center

O arquivo flag\_atividade2.txt deverá conter
exclusivamente a seguinte expressão:

```bash
Captura em GCP Docker e Kubernetes implementada
```
A expressão corresponde à flag definida pelo enunciado
da atividade. Sua inclusão no relatório não substitui
a execução e validação dos procedimentos experimentais.

 

## Investigação de Comunicações Bluetooth

A utilização de tecnologias de comunicação sem fio em
dispositivos móveis, sistemas embarcados, equipamentos
industriais e dispositivos pertencentes à Internet das
Coisas ampliou significativamente a quantidade de
evidências digitais associadas às comunicações Bluetooth.

Diferentemente das comunicações convencionais baseadas
na pilha TCP/IP, o Bluetooth apresenta uma arquitetura
própria de protocolos, mecanismos de descoberta,
estabelecimento de conexões, autenticação, negociação
de serviços e transferência de informações.

A investigação forense dessas comunicações exige a
compreensão tanto dos mecanismos implementados pelo
controlador Bluetooth quanto dos protocolos responsáveis
pela comunicação entre aplicações.

A presente atividade contempla:

    
- Investigação da pilha de protocolos Bluetooth;
    
- Análise das operações do controlador;
    
- Aquisição e preservação de capturas Bluetooth;
    
- Investigação de transferências de informações;
    
- Identificação dos perfis A2DP, HFP e OBEX;
    
- Análise de comportamentos de interesse forense;
    
- Correlação temporal de eventos;
    
- Preservação da integridade das evidências.

A metodologia combina procedimentos reproduzíveis
em ambiente Linux, análise de capturas públicas
e cenários experimentais de referência.

% ==================================================
% PILHA DE PROTOCOLOS
% ==================================================

### bluetooth\_pilha\_protocolos.txt

#### Fundamentos da tecnologia Bluetooth

O Bluetooth constitui uma tecnologia de comunicação
sem fio destinada ao estabelecimento de conexões de
curto alcance entre dispositivos eletrônicos.

Sua operação ocorre na faixa de frequência ISM de
2,4 GHz, compartilhada com outras tecnologias de
comunicação sem fio.

A especificação contempla diferentes modalidades
de comunicação, destacando-se:

    
- Bluetooth Basic Rate (BR);
    
- Bluetooth Enhanced Data Rate (EDR);
    
- Bluetooth Low Energy (BLE).

Bluetooth BR e EDR são frequentemente agrupados
sob a denominação Bluetooth Classic.

O Bluetooth Low Energy foi desenvolvido com foco
na redução do consumo energético, permitindo sua
utilização em dispositivos alimentados por baterias,
sensores e equipamentos de pequeno porte.

table[H]
\centering
\small
tabularx\textwidth|p3.2cm|X|X|
\hline

**Característica** &
**Bluetooth Classic** &
**Bluetooth Low Energy** 

\hline

Faixa de frequência &
2,4 GHz &
2,4 GHz 

\hline

Quantidade de canais &
79 &
40 

\hline

Espaçamento entre canais &
1 MHz &
2 MHz 

\hline

Consumo energético &
Geralmente superior &
Projetado para menor consumo 

\hline

Descoberta &
Inquiry e Page &
Advertising e Scanning 

\hline

Aplicações comuns &
Áudio, telefonia e transferência de arquivos &
Sensores, dispositivos IoT e wearables 

\hline

Protocolos relevantes &
L2CAP, RFCOMM, SDP e AVDTP &
L2CAP, ATT, GATT e SMP 

\hline

Evidências forenses &
Conexões, serviços, áudio e arquivos &
Advertising, atributos, sensores e notificações 

\hline

tabularx
Comparação entre Bluetooth Classic e BLE.
tab:bluetooth_classic_ble
table

A distinção entre essas modalidades apresenta relevância
forense, pois influencia os mecanismos de aquisição,
os protocolos observados e a interpretação dos
artefatos produzidos.

#### Organização da pilha de protocolos

A arquitetura Bluetooth pode ser dividida em dois
grandes componentes:

    
- **Host:** responsável pela implementação
    dos protocolos superiores, gerenciamento de serviços
    e comunicação com aplicações;

    
- **Controller:** responsável pela execução
    das operações de enlace e comunicação por radiofrequência.

A comunicação entre esses componentes ocorre mediante
a Host Controller Interface (HCI).

center

minipage0.9\textwidth

\centering

**Aplicações e serviços** 
[3mm]

A2DP -- HFP -- OPP -- Serviços GATT 
[3mm]

$\downarrow$ 
[3mm]

**Protocolos de nível superior** 
[3mm]

AVDTP -- RFCOMM -- SDP -- OBEX -- ATT 
[3mm]

$\downarrow$ 
[3mm]

**L2CAP** 
[3mm]

Multiplexação e canais lógicos 
[3mm]

$\downarrow$ 
[3mm]

\hrule

3mm

**Host Controller Interface -- HCI** 
[3mm]

Comandos, eventos e transporte de dados 
[3mm]

\hrule

3mm

$\downarrow$ 
[3mm]

**Controlador Bluetooth** 
[3mm]

BR/EDR Baseband -- LE Link Layer 
[3mm]

$\downarrow$ 
[3mm]

**Camada física** 
[3mm]

Comunicação por radiofrequência em 2,4 GHz

minipage

center

A representação apresenta uma organização simplificada
da arquitetura.

Nem todos os tipos de tráfego atravessam necessariamente
o protocolo L2CAP. Comunicações síncronas SCO e eSCO,
por exemplo, podem utilizar caminhos distintos para
transporte de áudio.

#### Host Controller Interface -- HCI

A Host Controller Interface constitui a interface
padronizada responsável pela comunicação entre o
host e o controlador Bluetooth.

Por intermédio dessa interface, o sistema operacional
pode solicitar operações administrativas e receber
informações sobre o estado do controlador.

Entre as principais operações encontram-se:

    
- Inicialização do controlador;
    
- Identificação das capacidades suportadas;
    
- Configuração de parâmetros;
    
- Descoberta de dispositivos;
    
- Estabelecimento de conexões;
    
- Autenticação;
    
- Configuração de criptografia;
    
- Transporte de dados;
    
- Encerramento de conexões.

O tráfego HCI apresenta diferentes categorias.

table[H]
\centering
\small
tabularx\textwidth|c|p3.1cm|X|
\hline

**Tipo H4** &
**Categoria** &
**Descrição** 

\hline

0x01 &
HCI Command &
Comandos enviados pelo host ao controlador 

\hline

0x02 &
ACL Data &
Transporte de dados assíncronos 

\hline

0x03 &
Synchronous Data &
Transporte síncrono de informações 

\hline

0x04 &
HCI Event &
Eventos enviados pelo controlador ao host 

\hline

0x05 &
ISO Data &
Transporte de dados isócronos 

\hline

tabularx
Tipos de pacotes no transporte HCI H4.
table

Sob a perspectiva forense, os eventos HCI permitem
reconstruir alterações de estado, tentativas de conexão,
eventos de autenticação e operações administrativas.

A captura realizada nessa interface não corresponde
necessariamente à captura integral das transmissões
por radiofrequência.

#### Estrutura dos comandos HCI

Os comandos HCI possuem um identificador denominado
opcode.

Esse identificador é composto por dois campos:

    
- Opcode Group Field (OGF);
    
- Opcode Command Field (OCF).

A relação entre esses campos pode ser representada por:

equation
Opcode = (OGF \ll 10) \; | \; OCF
equation

Na representação binária, o OGF ocupa seis bits,
enquanto o OCF ocupa dez bits.

table[H]
\centering
\small
tabularx\textwidth|c|p3.4cm|X|
\hline

**Opcode** &
**Comando** &
**Finalidade** 

\hline

0x0C03 &
Reset &
Reinicialização do controlador 

\hline

0x1001 &
Read Local Version Information &
Identificação da versão do controlador 

\hline

0x1009 &
Read BD ADDR &
Consulta ao endereço público local 

\hline

0x0401 &
Inquiry &
Descoberta Bluetooth Classic 

\hline

0x0405 &
Create Connection &
Solicitação de conexão Classic 

\hline

0x0406 &
Disconnect &
Encerramento de conexão 

\hline

0x200B &
LE Set Scan Parameters &
Configuração da descoberta BLE legada 

\hline

0x200C &
LE Set Scan Enable &
Ativação ou desativação da descoberta BLE legada 

\hline

tabularx
Exemplos de comandos HCI relevantes para investigação.
table

A identificação desses comandos permite associar
determinados eventos à intenção operacional do host.

Entretanto, a emissão de um comando não garante
que a operação tenha sido concluída com sucesso.

Para essa confirmação, torna-se necessária a
investigação dos eventos correspondentes.

#### Logical Link Control and Adaptation Protocol

O Logical Link Control and Adaptation Protocol
(L2CAP) constitui uma camada responsável pelo
transporte e multiplexação de protocolos superiores.

Entre suas principais funcionalidades encontram-se:

    
- Multiplexação de protocolos;
    
- Identificação de canais lógicos;
    
- Estabelecimento de canais;
    
- Segmentação e remontagem, quando aplicável;
    
- Negociação de parâmetros;
    
- Controle de fluxo em modos específicos;
    
- Adaptação dos dados às características do enlace.

A estrutura básica de um pacote L2CAP pode ser
representada da seguinte maneira:

center
tabular|c|c|c|
\hline

**Length** &
**Channel ID** &
**Payload** 

\hline

2 bytes &
2 bytes &
Comprimento variável 

\hline

tabular
center

O Channel Identifier (CID) permite identificar
o canal lógico associado ao pacote.

table[H]
\centering
\small
tabularx\textwidth|c|X|
\hline

**CID** &
**Finalidade** 

\hline

0x0001 &
Canal de sinalização BR/EDR 

\hline

0x0002 &
Canal de comunicação connectionless 

\hline

0x0004 &
Attribute Protocol em LE 

\hline

0x0005 &
Canal de sinalização LE 

\hline

0x0006 &
Security Manager Protocol em LE 

\hline

0x0040 em diante &
Faixa utilizada para canais dinâmicos,
conforme o transporte 

\hline

tabularx
Identificadores de canais L2CAP.
table

A investigação dos identificadores de canal permite
distinguir comunicações administrativas, operações
de descoberta e transferências associadas aos
protocolos superiores.

#### Radio Frequency Communication -- RFCOMM

O RFCOMM constitui um protocolo destinado à
emulação de comunicações seriais sobre Bluetooth.

Seu funcionamento baseia-se na disponibilização
de canais lógicos capazes de transportar fluxos
de dados semelhantes àqueles empregados em
interfaces seriais tradicionais.

Entre suas aplicações encontram-se:

    
- Serial Port Profile (SPP);
    
- Comunicação com dispositivos embarcados;
    
- Sinalização de telefonia;
    
- Comandos AT;
    
- Perfis de transferência de objetos;
    
- Equipamentos industriais.

A investigação do RFCOMM pode permitir a identificação
de comandos, mensagens de aplicação e informações
transferidas entre dispositivos.

Entre os tipos de quadro relevantes encontram-se:

table[H]
\centering
\small
tabularx\textwidth|p2.4cm|X|
\hline

**Quadro** &
**Finalidade** 

\hline

SABM &
Solicitação de estabelecimento do modo balanceado 

\hline

UA &
Confirmação não numerada 

\hline

DISC &
Solicitação de desconexão 

\hline

DM &
Indicação de modo desconectado 

\hline

UIH &
Transporte de informações 

\hline

tabularx
Tipos de quadro RFCOMM.
table

Sob a perspectiva forense, os quadros de estabelecimento
e desconexão auxiliam na delimitação temporal das sessões.

Os quadros responsáveis pelo transporte de informações
podem apresentar conteúdo específico da aplicação,
quando disponível na captura.

#### Service Discovery Protocol -- SDP

O Service Discovery Protocol (SDP) permite identificar
os serviços disponibilizados por dispositivos
Bluetooth Classic.

A descoberta ocorre mediante consultas a registros
de serviços, responsáveis por armazenar informações
como:

    
- Identificadores UUID;
    
- Classes de serviço;
    
- Protocolos utilizados;
    
- Canais RFCOMM;
    
- Descritores de perfil;
    
- Nome do serviço;
    
- Versão do perfil.

Um dispositivo pode consultar os serviços
disponibilizados por outro dispositivo antes de
estabelecer uma comunicação de nível superior.

table[H]
\centering
\small
tabularx\textwidth|c|X|
\hline

**UUID de 16 bits** &
**Serviço ou classe de perfil** 

\hline

0x1101 &
Serial Port 

\hline

0x1105 &
OBEX Object Push 

\hline

0x1106 &
OBEX File Transfer 

\hline

0x110A &
Audio Source 

\hline

0x110B &
Audio Sink 

\hline

0x110D &
Advanced Audio Distribution 

\hline

0x111E &
Handsfree 

\hline

0x111F &
Handsfree Audio Gateway 

\hline

tabularx
Identificadores de serviços Bluetooth relevantes.
table

A identificação de determinado UUID em uma resposta
SDP indica a existência de informações relacionadas
ao serviço anunciado.

Essa observação não comprova, isoladamente,
a utilização efetiva do serviço.

#### Attribute Protocol -- ATT

O Attribute Protocol constitui um protocolo
responsável pelo acesso a atributos mantidos
por um servidor Bluetooth.

Cada atributo possui elementos como:

    
- Identificador numérico denominado handle;
    
- Identificador de tipo UUID;
    
- Valor associado;
    
- Permissões de acesso.

O ATT permite a realização de operações de
leitura, escrita, descoberta, notificação
e indicação.

table[H]
\centering
\small
tabularx\textwidth|c|p3.7cm|X|
\hline

**Opcode** &
**Operação** &
**Finalidade** 

\hline

0x01 &
Error Response &
Comunicação de falha 

\hline

0x02 &
Exchange MTU Request &
Solicitação de negociação da MTU 

\hline

0x03 &
Exchange MTU Response &
Resposta à negociação 

\hline

0x08 &
Read By Type Request &
Consulta de atributos por tipo 

\hline

0x09 &
Read By Type Response &
Resposta à consulta por tipo 

\hline

0x0A &
Read Request &
Leitura de atributo 

\hline

0x0B &
Read Response &
Resposta contendo valor lido 

\hline

0x10 &
Read By Group Type Request &
Descoberta de grupos de atributos 

\hline

0x11 &
Read By Group Type Response &
Resposta à descoberta 

\hline

0x12 &
Write Request &
Solicitação de escrita 

\hline

0x13 &
Write Response &
Confirmação de escrita 

\hline

0x1B &
Handle Value Notification &
Notificação sem confirmação ATT 

\hline

0x1D &
Handle Value Indication &
Indicação que exige confirmação 

\hline

0x1E &
Handle Value Confirmation &
Confirmação de indicação 

\hline

0x52 &
Write Command &
Escrita sem resposta ATT 

\hline

tabularx
Operações do protocolo ATT.
table

Essas operações constituem importantes elementos
para investigação de dispositivos BLE.

A observação de uma operação de escrita pode
representar uma alteração de configuração,
envio de comando ou transferência de dados.

Sua interpretação depende do significado do
atributo e do protocolo da aplicação.

#### Generic Attribute Profile -- GATT

O Generic Attribute Profile define um modelo
hierárquico de organização dos atributos acessados
mediante ATT.

A estrutura é composta por:

    
- Serviços;
    
- Características;
    
- Descritores;
    
- Valores.

center

minipage0.85\textwidth
\centering

**Servidor GATT** 
[3mm]

$\downarrow$ 
[3mm]

**Serviço** 
[2mm]

UUID do serviço 
[3mm]

$\downarrow$ 
[3mm]

**Característica** 
[2mm]

UUID, propriedades e handle 
[3mm]

$\downarrow$ 
[3mm]

**Valor da característica** 
[3mm]

$\downarrow$ 
[3mm]

**Descritores e permissões**

minipage

center

A organização hierárquica permite estruturar
informações disponibilizadas por sensores,
dispositivos móveis e equipamentos embarcados.

Entre os serviços padronizados encontram-se:

table[H]
\centering
\small
tabularx\textwidth|c|p3.5cm|X|
\hline

**UUID** &
**Serviço** &
**Informação associada** 

\hline

0x1800 &
Generic Access &
Características de acesso e identificação 

\hline

0x1801 &
Generic Attribute &
Gerenciamento da estrutura GATT 

\hline

0x180A &
Device Information &
Informações do dispositivo 

\hline

0x180D &
Heart Rate &
Informações de frequência cardíaca 

\hline

0x180F &
Battery Service &
Estado de carga da bateria 

\hline

0x181A &
Environmental Sensing &
Informações ambientais 

\hline

tabularx
Exemplos de serviços GATT padronizados.
table

A identificação desses serviços pode revelar
características funcionais do dispositivo.

Entretanto, a associação de um serviço à identidade
de determinada pessoa exige evidências externas
complementares.

#### Security Manager Protocol -- SMP

O Security Manager Protocol é utilizado no contexto
Bluetooth Low Energy para operações relacionadas
ao estabelecimento de segurança.

Entre suas funcionalidades encontram-se:

    
- Negociação de requisitos de segurança;
    
- Pareamento;
    
- Seleção de métodos de associação;
    
- Estabelecimento de chaves;
    
- Distribuição de material criptográfico;
    
- Gerenciamento de identidade.

A análise de mensagens SMP pode permitir identificar
parâmetros negociados durante determinado
procedimento de pareamento.

Os métodos de associação incluem:

    
- Just Works;
    
- Passkey Entry;
    
- Numeric Comparison, quando aplicável;
    
- Out-of-Band.

A utilização do método Just Works não constitui
isoladamente evidência de comprometimento,
mas representa uma associação sem proteção
autenticada contra ataques de intermediário.

A avaliação depende dos requisitos de segurança
da aplicação e das capacidades dos dispositivos.

#### Papéis desempenhados pelos dispositivos

Os dispositivos Bluetooth podem desempenhar
diferentes papéis durante a comunicação.

table[H]
\centering
\small
tabularx\textwidth|p3cm|X|
\hline

**Papel** &
**Responsabilidade** 

\hline

Broadcaster &
Transmissão de advertising sem exigir conexão 

\hline

Observer &
Recepção de advertising 

\hline

Central &
Estabelecimento e gerenciamento de conexão LE 

\hline

Peripheral &
Disponibilização de conectividade LE 

\hline

GATT Client &
Solicitação de operações sobre atributos 

\hline

GATT Server &
Disponibilização dos atributos 

\hline

A2DP Source &
Origem do fluxo de áudio 

\hline

A2DP Sink &
Destino do fluxo de áudio 

\hline

Hands-Free &
Dispositivo responsável pela interface de telefonia 

\hline

Audio Gateway &
Dispositivo responsável pela intermediação
dos serviços de telefonia 

\hline

tabularx
Papéis desempenhados pelos dispositivos Bluetooth.
table

Os papéis Central e Peripheral não devem ser
considerados equivalentes aos papéis GATT Client
e GATT Server.

Essas classificações pertencem a diferentes
aspectos da arquitetura.

#### Relevância forense da pilha de protocolos

table[H]
\centering
\small
tabularx\textwidth|p2.2cm|X|X|
\hline

**Camada** &
**Evidência disponível** &
**Aplicação forense** 

\hline

HCI &
Comandos e eventos &
Reconstrução das operações do controlador 

\hline

L2CAP &
Canais e sinalização &
Identificação de sessões lógicas 

\hline

RFCOMM &
Comunicações seriais &
Investigação de comandos e aplicações 

\hline

SDP &
Registros de serviços &
Identificação de funcionalidades 

\hline

ATT &
Operações sobre atributos &
Investigação de leitura e escrita 

\hline

GATT &
Estrutura de serviços &
Contextualização funcional dos dados 

\hline

SMP &
Negociação de segurança &
Avaliação de pareamento e autenticação 

\hline

OBEX &
Objetos e metadados &
Investigação de transferências 

\hline

AVDTP &
Configuração de áudio &
Identificação de sessões multimídia 

\hline

tabularx
Relevância forense dos protocolos Bluetooth.
table

% ==================================================
% CONTROLADOR BLUETOOTH
% ==================================================

### bluetooth\_controlador.txt

#### Preparação do ambiente de análise

Para a investigação do controlador Bluetooth,
foi definido um ambiente Linux baseado na
distribuição Ubuntu 24.04 LTS.

A escolha permite manter consistência com
os laboratórios anteriores.

O ambiente dispõe das seguintes ferramentas:

table[H]
\centering
\small
tabularx\textwidth|p3cm|X|
\hline

**Ferramenta** &
**Finalidade** 

\hline

BlueZ &
Implementação da pilha Bluetooth Linux 

\hline

bluetoothctl &
Gerenciamento interativo de dispositivos 

\hline

btmon &
Monitoramento da interface HCI 

\hline

btmgmt &
Gerenciamento de controladores Bluetooth 

\hline

Wireshark &
Inspeção gráfica das capturas 

\hline

TShark &
Processamento automatizado de capturas 

\hline

Editcap &
Conversão de formatos de captura 

\hline

Capinfos &
Investigação de metadados dos arquivos 

\hline

Python 3 &
Automatização da análise 

\hline

Git &
Aquisição e identificação dos repositórios 

\hline

SHA-256 &
Verificação de integridade 

\hline

tabularx
Ferramentas empregadas na investigação Bluetooth.
table

A instalação poderá ser realizada mediante:

```bash
sudo apt update

sudo apt install -y \
  bluez \
  bluetooth \
  rfkill \
  usbutils \
  wireshark \
  tshark \
  git \
  curl \
  python3 \
  python3-venv \
  jq \
  coreutils
```
As versões efetivamente disponibilizadas deverão
ser registradas.

```bash
bluetoothctl --version

btmon --version

tshark --version

editcap --version

python3 --version

git --version
```
A identificação das versões apresenta relevância
para a reprodução dos procedimentos, considerando
que alterações nos dissectors podem influenciar
a interpretação dos pacotes.

#### Separação entre captura física e análise offline

A investigação foi organizada em dois ambientes
complementares.

O primeiro corresponde ao sistema responsável
pela interação com o controlador Bluetooth.

O segundo corresponde ao ambiente responsável
pela análise offline dos arquivos de evidência.

center

minipage0.9\textwidth
\centering

**Ambiente de aquisição** 
[2mm]

Linux + BlueZ + Controlador Bluetooth 
[3mm]

$\downarrow$ 
[3mm]

btmon / Wireshark 
[3mm]

$\downarrow$ 
[3mm]

**Captura original** 
[3mm]

$\downarrow$ 
[3mm]

Preservação e cálculo SHA-256 
[3mm]

$\downarrow$ 
[3mm]

**Ambiente de análise Docker** 
[3mm]

TShark + Capinfos + Editcap + Python 
[3mm]

$\downarrow$ 
[3mm]

Extração de eventos e protocolos 
[3mm]

$\downarrow$ 
[3mm]

**Relatório de investigação**

minipage

center

A separação permite que as ferramentas de análise
sejam executadas em um ambiente reproduzível,
sem conceder acesso desnecessário ao hardware
Bluetooth.

No contexto da análise offline, o Docker não
necessita de acesso ao dispositivo USB Bluetooth,
ao namespace de rede do host ou ao serviço D-Bus.

#### Identificação do controlador físico

A identificação inicial do controlador deverá
ocorrer mediante:

```bash
lsusb

rfkill list

bluetoothctl list

sudo btmgmt info
```
A ferramenta lsusb permite identificar
dispositivos conectados ao barramento USB.

A ferramenta rfkill permite verificar
restrições administrativas ou físicas relacionadas
aos dispositivos de comunicação sem fio.

A ferramenta bluetoothctl permite
identificar os controladores reconhecidos
pela pilha BlueZ.

O comando btmgmt info permite consultar
informações administrativas e capacidades
dos controladores disponíveis.

#### Representação experimental do controlador

Para fins de documentação, foi definido o seguinte
controlador ilustrativo.

```bash
Controller: hci0

Address: 02:00:00:00:30:01

Powered: yes

Discoverable: no

Pairable: yes

Supported technologies:

    BR/EDR
    LE
    Secure Connections
```
Os valores apresentados são sintéticos e não
correspondem à identificação de um equipamento
físico efetivamente examinado.

#### Consulta ao serviço Bluetooth

O estado do serviço deverá ser consultado mediante:

```bash
systemctl status bluetooth

systemctl is-active bluetooth

journalctl -u bluetooth \
  --since "10 minutes ago"
```
Os registros do serviço podem apresentar
informações relacionadas à inicialização,
indisponibilidade de controladores e falhas
de comunicação com dispositivos.

A aquisição desses registros deverá ocorrer
antes de eventuais reinicializações do serviço.

#### Operações administrativas

A ferramenta bluetoothctl disponibiliza uma
interface para gerenciamento das principais
operações Bluetooth.

```bash
bluetoothctl
```
No ambiente interativo, poderão ser executados:

```bash
list

show

devices

power on

scan on
```
Após o período autorizado de descoberta:

```bash
scan off

devices
```
Cada comando representa uma operação administrativa
que pode produzir eventos observáveis na interface
HCI.

table[H]
\centering
\small
tabularx\textwidth|p3.5cm|X|
\hline

**Comando** &
**Finalidade** 

\hline

list &
Identificação dos controladores 

\hline

show &
Consulta ao estado do controlador 

\hline

devices &
Identificação dos dispositivos conhecidos 

\hline

power on &
Ativação administrativa do controlador 

\hline

scan on &
Inicialização da descoberta 

\hline

scan off &
Encerramento da descoberta 

\hline

info &
Consulta aos metadados de dispositivo conhecido 

\hline

tabularx
Operações administrativas do controlador.
table

A execução de comandos que modifiquem o estado
do controlador deverá ser restrita ao ambiente
experimental autorizado.

Em uma investigação de equipamento apreendido,
qualquer alteração de estado deverá ser
previamente avaliada e documentada.

#### Monitoramento mediante btmon

A ferramenta btmon permite observar comandos
e eventos associados à infraestrutura Bluetooth
Linux.

A captura poderá ser inicializada mediante:

```bash
sudo btmon -i hci0
```
Para armazenamento em arquivo:

```bash
sudo btmon \
  -i hci0 \
  -w captura_controlador.btsnoop
```
A aquisição deverá ocorrer antes do início
das operações experimentais.

Em um segundo terminal:

```bash
bluetoothctl show

bluetoothctl scan on

sleep 15

bluetoothctl scan off
```
O encerramento do btmon deverá ocorrer
de forma controlada, preservando a evidência
produzida.

O arquivo gerado corresponde a um registro
no formato Bluetooth snoop, não necessariamente
ao formato libpcap tradicional.

#### Eventos HCI relevantes

table[H]
\centering
\small
tabularx\textwidth|c|p3.8cm|X|
\hline

**Código** &
**Evento** &
**Relevância** 

\hline

0x01 &
Inquiry Complete &
Encerramento da descoberta Classic 

\hline

0x02 &
Inquiry Result &
Identificação de dispositivos 

\hline

0x03 &
Connection Complete &
Resultado de conexão Classic 

\hline

0x05 &
Disconnection Complete &
Encerramento de conexão 

\hline

0x06 &
Authentication Complete &
Resultado de autenticação 

\hline

0x08 &
Encryption Change &
Alteração do estado de criptografia 

\hline

0x0E &
Command Complete &
Conclusão de comando 

\hline

0x0F &
Command Status &
Estado inicial de processamento de comando 

\hline

0x3E &
LE Meta Event &
Eventos específicos de Bluetooth LE 

\hline

tabularx
Eventos HCI de interesse forense.
table

A distinção entre Command Status e Command Complete
é importante para a correta reconstrução dos eventos.

Determinados comandos assíncronos podem produzir
uma confirmação inicial e, posteriormente,
um evento correspondente ao resultado da operação.

#### Análise dos códigos de estado

Os eventos HCI podem disponibilizar códigos
indicativos do resultado de determinadas operações.

table[H]
\centering
\small
tabularx\textwidth|c|p4cm|X|
\hline

**Código** &
**Significado** &
**Interpretação forense** 

\hline

0x00 &
Success &
Operação concluída com sucesso 

\hline

0x04 &
Page Timeout &
Falha durante tentativa de estabelecimento
de conexão Classic 

\hline

0x05 &
Authentication Failure &
Falha no procedimento de autenticação 

\hline

0x06 &
PIN or Key Missing &
Material de autenticação indisponível 

\hline

0x08 &
Connection Timeout &
Expiração da conexão 

\hline

0x0C &
Command Disallowed &
Operação não permitida no estado atual 

\hline

0x13 &
Remote User Terminated Connection &
Encerramento iniciado remotamente 

\hline

0x16 &
Connection Terminated by Local Host &
Encerramento iniciado localmente 

\hline

tabularx
Códigos HCI relevantes para diagnóstico e investigação.
table

Um código de falha não representa necessariamente
atividade maliciosa.

Falhas podem resultar de incompatibilidade,
indisponibilidade, interferência, credenciais
ausentes ou alterações de configuração.

#### Identificação dos handles de conexão

O controlador utiliza identificadores denominados
connection handles para associar operações
a conexões específicas.

Esses identificadores permitem correlacionar:

    
- Estabelecimento de conexão;
    
- Pacotes ACL;
    
- Operações L2CAP;
    
- Autenticação;
    
- Alterações de criptografia;
    
- Encerramento de conexão.

Um connection handle possui validade contextual
associada à conexão e ao controlador que o atribuiu.

Após o encerramento de uma conexão, determinados
identificadores podem ser reutilizados.

Portanto, a associação forense deverá considerar
simultaneamente o handle, os timestamps e os
eventos de estabelecimento e desconexão.

% ==================================================
% AQUISICAO DAS CAPTURAS PUBLICAS
% ==================================================

### captura\_bluetooth.pcap

#### Seleção das fontes de evidência

Para ampliar a diversidade dos protocolos
investigados, foram selecionadas fontes públicas
de capturas Bluetooth mantidas em repositórios
de software e documentação técnica.

A utilização de capturas previamente disponibilizadas
permite investigar comunicações independentemente
da disponibilidade imediata de hardware especializado.

A primeira fonte corresponde ao repositório:

center
<https://github.com/Meshers/pyshark-analyser>
center

O repositório disponibiliza arquivos Bluetooth
HCI snoop destinados ao processamento com
ferramentas de análise de protocolos.

Foram identificados os seguintes arquivos:

    
- btsnoop\_hci\_samsung\_1.log;
    
- btsnoop\_hci\_samsung\_2.log;
    
- btsnoop\_hci\_smartron.log.

A segunda fonte corresponde ao repositório:

center
<https://github.com/homewsn/bsniffhub>
center

Esse projeto contempla processamento de capturas
Bluetooth Low Energy produzidas por diferentes
mecanismos de aquisição.

O arquivo de exemplo indicado na documentação
corresponde a:

```bash
input/input.pcap
```
Complementarmente, foram consideradas as capturas
de referência disponibilizadas na documentação
do Wireshark.

center
<https://wiki.wireshark.org/Bluetooth>
center

Entre os exemplos documentados encontram-se:

    
- l2ping.cap;
    
- Bluetooth1.cap;
    
- tcpdumpBluetooth.pcap.

Esses arquivos não deverão ser apresentados
como capturas produzidas diretamente pelo
responsável pelo presente trabalho.

Sua procedência deverá permanecer registrada
durante todo o processo de investigação.

#### Organização dos artefatos

A estrutura de diretórios foi definida conforme:

```bash
Atividade_3/
|
|-- Laboratorio/
|   |-- Dockerfile
|   |-- adquirir_capturas.sh
|   |-- analisar_bluetooth.sh
|   |-- analisar_eventos.py
|   |-- correlacionar_eventos.py
|
|-- Evidencias/
|   |-- Originais/
|   |   |-- btsnoop_hci_samsung_1.log
|   |   |-- btsnoop_hci_samsung_2.log
|   |   |-- btsnoop_hci_smartron.log
|   |   |-- ble_referencia.pcap
|   |
|   |-- Trabalho/
|   |   |-- captura_bluetooth.pcap
|   |   |-- samsung_2.pcap
|   |   |-- smartron.pcap
|   |   |-- ble_referencia.pcapng
|   |
|   |-- Analise/
|   |   |-- metadados_capturas.txt
|   |   |-- protocolos.txt
|   |   |-- eventos_hci.csv
|   |   |-- comandos_hci.csv
|   |   |-- l2cap.csv
|   |   |-- att.csv
|   |   |-- a2dp.txt
|   |   |-- hfp.txt
|   |   |-- obex.txt
|   |   |-- timeline.csv
|   |   |-- relatorio_automatizado.json
|   |
|   |-- procedencia.tsv
|   |-- SHA256SUMS
|
|-- Documentacao/
    |-- bluetooth_pilha_protocolos.txt
    |-- bluetooth_controlador.txt
    |-- bluetooth_transferencia.txt
    |-- bluetooth_forense.txt
    |-- flag_atividade3.txt
```
Os arquivos originais deverão permanecer separados
dos arquivos convertidos e dos resultados de análise.

#### Aquisição automatizada dos artefatos

Foi especificado um script responsável pela
aquisição dos repositórios, identificação
das revisões e preservação das capturas.

adquirir\_capturas.sh

```bash
#!/bin/bash

set -euo pipefail

ROOT="$(pwd)"

BASE="$ROOT/Evidencias"

SRC="$ROOT/fontes_publicas"

mkdir -p "$SRC"

mkdir -p "$BASE/Originais"

mkdir -p "$BASE/Trabalho"

mkdir -p "$BASE/Analise"

if [ ! -d "$SRC/pyshark-analyser/.git" ]; then

    git clone \
      https://github.com/Meshers/pyshark-analyser.git \
      "$SRC/pyshark-analyser"

fi

if [ ! -d "$SRC/bsniffhub/.git" ]; then

    git clone \
      https://github.com/homewsn/bsniffhub.git \
      "$SRC/bsniffhub"

fi

REV_HCI=$(git -C \
  "$SRC/pyshark-analyser" rev-parse HEAD)

REV_BLE=$(git -C \
  "$SRC/bsniffhub" rev-parse HEAD)

printf 'arquivo\tfonte\trevisao\tdata_utc\n' \
  > "$BASE/procedencia.tsv"

for FILE in \
  btsnoop_hci_samsung_1.log \
  btsnoop_hci_samsung_2.log \
  btsnoop_hci_smartron.log
do

    test -s "$SRC/pyshark-analyser/$FILE"

    cp "$SRC/pyshark-analyser/$FILE" \
       "$BASE/Originais/$FILE"

    printf '%s\t%s\t%s\t%s\n' \
      "$FILE" \
      "github.com/Meshers/pyshark-analyser" \
      "$REV_HCI" \
      "$(date -u +%FT%TZ)" \
      >> "$BASE/procedencia.tsv"

done

BLE_FILE="$SRC/bsniffhub/input/input.pcap"

if [ -s "$BLE_FILE" ]; then

    cp "$BLE_FILE" \
       "$BASE/Originais/ble_referencia.pcap"

    printf '%s\t%s\t%s\t%s\n' \
      "ble_referencia.pcap" \
      "github.com/homewsn/bsniffhub" \
      "$REV_BLE" \
      "$(date -u +%FT%TZ)" \
      >> "$BASE/procedencia.tsv"

else

    echo "Captura BLE de exemplo indisponivel." >&2

fi

cd "$BASE"

find Originais -type f -print0 \
  | sort -z \
  | xargs -0 sha256sum \
  > SHA256SUMS

sha256sum -c SHA256SUMS
```
O script permite registrar a revisão exata do
repositório correspondente aos arquivos adquiridos.

Essa identificação é importante porque o conteúdo
de um repositório pode sofrer alterações
posteriormente.

Caso determinado arquivo não esteja disponível,
essa condição deverá permanecer registrada,
sem substituição silenciosa por uma captura
de origem desconhecida.

#### Identificação do formato original

A extensão de um arquivo não constitui evidência
suficiente de seu formato binário.

Um arquivo com extensão .log pode
representar uma captura Bluetooth snoop.

Analogamente, um arquivo com extensão
.pcap pode conter dados armazenados
em outro formato suportado pelas ferramentas.

A identificação deverá ocorrer mediante:

```bash
file Evidencias/Originais/*

capinfos Evidencias/Originais/*

xxd -l 32 \
  Evidencias/Originais/btsnoop_hci_samsung_1.log
```
O formato Bluetooth snoop apresenta um
identificador inicial característico.

```bash
62 74 73 6e 6f 6f 70 00
```
A interpretação ASCII corresponde a:

```bash
btsnoop
```
Essa identificação deverá ser complementada
pela validação estrutural realizada pelo
Capinfos e pelo TShark.

#### Container destinado à análise offline

A análise dos arquivos será realizada mediante
uma imagem Docker independente.

Dockerfile

```bash
FROM ubuntu:24.04

ENV DEBIAN_FRONTEND=noninteractive

RUN apt-get update && apt-get install -y \
    tshark \
    wireshark-common \
    bluez \
    python3 \
    python3-venv \
    jq \
    coreutils \
    file \
    xxd \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /lab

CMD ["bash"]
```
A construção da imagem deverá ocorrer mediante:

```bash
docker build \
  -t bluetooth-forense:tp3 \
  -f Laboratorio/Dockerfile .
```
A inicialização deverá preservar a restrição
de escrita sobre as evidências originais.

```bash
docker run --rm -it \
  --network none \
  --cap-drop ALL \
  --security-opt no-new-privileges \
  -v "$(pwd)/Evidencias/Originais:/originais:ro" \
  -v "$(pwd)/Evidencias/Trabalho:/trabalho" \
  -v "$(pwd)/Evidencias/Analise:/analise" \
  -v "$(pwd)/Laboratorio:/scripts:ro" \
  bluetooth-forense:tp3
```
A execução não utiliza conectividade externa.

O diretório contendo as evidências originais
é disponibilizado exclusivamente para leitura.

A análise offline de arquivos PCAP não requer
capacidades administrativas associadas à
captura de pacotes.

#### Conversão das capturas Bluetooth HCI

O arquivo principal solicitado pelo enunciado
será produzido a partir da captura pública
selecionada como evidência HCI primária.

A conversão deverá utilizar a ferramenta
Editcap.

```bash
editcap \
  -F pcap \
  /originais/btsnoop_hci_samsung_1.log \
  /trabalho/captura_bluetooth.pcap
```
As capturas complementares poderão ser
convertidas mediante:

```bash
editcap \
  -F pcap \
  /originais/btsnoop_hci_samsung_2.log \
  /trabalho/samsung_2.pcap

editcap \
  -F pcap \
  /originais/btsnoop_hci_smartron.log \
  /trabalho/smartron.pcap
```
Caso o encapsulamento original não seja
representável adequadamente em libpcap,
deverá ser preservada uma cópia em PCAPNG.

```bash
editcap \
  -F pcapng \
  /originais/btsnoop_hci_samsung_1.log \
  /trabalho/captura_bluetooth.pcapng
```
A conversão altera a representação binária
do arquivo de captura.

Por esse motivo, o hash do arquivo convertido
não deverá ser presumido como equivalente
ao hash do original.

#### Preservação dos metadados

Os metadados das capturas deverão ser
extraídos mediante Capinfos.

```bash
capinfos \
  /originais/btsnoop_hci_samsung_1.log \
  > /analise/metadados_original.txt

capinfos \
  /trabalho/captura_bluetooth.pcap \
  > /analise/metadados_convertido.txt
```
Entre os indicadores relevantes encontram-se:

    
- Formato de captura;
    
- Encapsulamento;
    
- Quantidade de pacotes;
    
- Comprimento capturado;
    
- Tamanho do arquivo;
    
- Primeiro timestamp;
    
- Último timestamp;
    
- Duração da captura;
    
- Taxa média de pacotes;
    
- Hash criptográfico.

A duração da captura pode ser representada por:

equation
T_captura =
t_final - t_inicial
equation

A taxa média de pacotes corresponde a:

equation
R_pacotes =
N_pacotes
T_captura
equation

Esses indicadores deverão ser calculados
a partir dos valores efetivamente extraídos
dos arquivos.

#### Validação da conversão

A quantidade de pacotes do arquivo original
deverá ser comparada com aquela apresentada
pelo arquivo convertido.

```bash
tshark \
  -r /originais/btsnoop_hci_samsung_1.log \
  -T fields \
  -e frame.number \
  | wc -l

tshark \
  -r /trabalho/captura_bluetooth.pcap \
  -T fields \
  -e frame.number \
  | wc -l
```
A condição esperada para uma conversão
integral corresponde a:

equation
N_original =
N_convertido
equation

Entretanto, a igualdade entre as quantidades
não demonstra isoladamente equivalência
entre todos os metadados.

Também deverão ser avaliados os timestamps,
a representação das direções, os comprimentos
e o encapsulamento dos pacotes.

#### Identificação da hierarquia de protocolos

A hierarquia de protocolos será extraída mediante:

```bash
tshark \
  -r /trabalho/captura_bluetooth.pcap \
  -q \
  -z io,phs \
  > /analise/protocolos.txt
```
Complementarmente, poderá ser realizada
a contabilização das ocorrências de cada
dissector.

```bash
tshark \
  -r /trabalho/captura_bluetooth.pcap \
  -T fields \
  -e frame.protocols \
  | tr ':' '\n' \
  | sort \
  | uniq -c \
  | sort -nr
```
Um mesmo quadro pode conter múltiplos protocolos.

Consequentemente, a soma das ocorrências dos
protocolos pode ser superior à quantidade
total de quadros.

#### Inventário dos arquivos selecionados

table[H]
\centering
\scriptsize
tabularx\textwidth|p1.5cm|X|p2.5cm|X|
\hline

**ID** &
**Arquivo** &
**Origem** &
**Finalidade** 

\hline

BT-EV01 &
btsnoop\_hci\_samsung\_1.log &
GitHub &
Captura HCI principal 

\hline

BT-EV02 &
btsnoop\_hci\_samsung\_2.log &
GitHub &
Captura HCI complementar 

\hline

BT-EV03 &
btsnoop\_hci\_smartron.log &
GitHub &
Comparação entre dispositivos 

\hline

BT-EV04 &
ble\_referencia.pcap &
GitHub &
Investigação BLE complementar 

\hline

BT-EV05 &
captura\_bluetooth.pcap &
Conversão de BT-EV01 &
Análise principal 

\hline

BT-EV06 &
procedencia.tsv &
Coletor &
Identificação das fontes 

\hline

BT-EV07 &
SHA256SUMS &
Coletor &
Verificação de integridade 

\hline

tabularx
Inventário previsto das evidências Bluetooth.
table

% ==================================================
% TRANSFERENCIA DE INFORMACOES
% ==================================================

### bluetooth\_transferencia.txt

#### Fundamentos da transferência de informações

Os mecanismos de transferência Bluetooth
dependem dos protocolos e perfis associados
à aplicação.

Enquanto determinadas aplicações utilizam
atributos GATT para transferência de pequenas
quantidades de informação, outras utilizam
canais dedicados ao transporte de áudio,
comandos ou objetos.

Foram selecionados três perfis ou famílias
de protocolos de particular interesse:

    
- Advanced Audio Distribution Profile;
    
- Hands-Free Profile;
    
- Perfis de transferência baseados em OBEX.

A investigação contempla a identificação
dos mecanismos de descoberta, estabelecimento
de sessão e transferência de informações.

#### Advanced Audio Distribution Profile -- A2DP

O Advanced Audio Distribution Profile
constitui um perfil destinado à distribuição
de áudio de maior qualidade entre dispositivos
Bluetooth.

Sua arquitetura estabelece dois papéis
principais:

    
- A2DP Source;
    
- A2DP Sink.

O Source corresponde ao dispositivo responsável
pela origem do fluxo de áudio.

O Sink corresponde ao dispositivo responsável
pela recepção do fluxo.

O transporte e a sinalização utilizam o
Audio/Video Distribution Transport Protocol
(AVDTP).

center

minipage0.85\textwidth
\centering

**Dispositivo de origem** 
[2mm]

Aplicação multimídia 
[2mm]

$\downarrow$ 
[2mm]

Codificação de áudio 
[2mm]

$\downarrow$ 
[2mm]

**A2DP Source** 
[2mm]

$\downarrow$ 
[2mm]

AVDTP / L2CAP 
[2mm]

$\downarrow$ 
[2mm]

Enlace Bluetooth BR/EDR 
[2mm]

$\downarrow$ 
[2mm]

**A2DP Sink** 
[2mm]

Decodificação e reprodução

minipage

center

A sinalização AVDTP pode permitir a
identificação das etapas relacionadas
à negociação e ao controle do fluxo.

table[H]
\centering
\small
tabularx\textwidth|c|p3.5cm|X|
\hline

**ID** &
**Operação AVDTP** &
**Finalidade** 

\hline

0x01 &
Discover &
Identificação dos endpoints 

\hline

0x02 &
Get Capabilities &
Consulta às capacidades 

\hline

0x03 &
Set Configuration &
Definição dos parâmetros 

\hline

0x04 &
Get Configuration &
Consulta à configuração 

\hline

0x05 &
Reconfigure &
Alteração da configuração 

\hline

0x06 &
Open &
Abertura do transporte 

\hline

0x07 &
Start &
Inicialização do fluxo 

\hline

0x08 &
Close &
Encerramento do transporte 

\hline

0x09 &
Suspend &
Suspensão do fluxo 

\hline

0x0A &
Abort &
Interrupção da sessão 

\hline

tabularx
Operações de sinalização AVDTP.
table

#### Filtros de investigação A2DP

A identificação inicial das comunicações
associadas ao perfil poderá utilizar:

```bash
bta2dp || btavdtp
```
A identificação complementar do codec SBC
poderá ocorrer mediante:

```bash
sbc
```
A análise automatizada deverá utilizar:

```bash
tshark \
  -r captura_bluetooth.pcap \
  -Y "bta2dp || btavdtp || sbc" \
  -V \
  > a2dp.txt
```
A investigação deverá considerar:

    
- Existência de negociação de codec;
    
- Parâmetros de configuração;
    
- Identificadores dos endpoints;
    
- Eventos de abertura;
    
- Eventos de inicialização;
    
- Suspensão;
    
- Encerramento;
    
- Erros de sinalização.

A presença de sinalização AVDTP não comprova
necessariamente que um fluxo completo de
áudio tenha sido registrado.

#### Representação de uma sessão A2DP

Para contextualização da metodologia,
foi definido um cenário sintético de
negociação AVDTP.

table[H]
\centering
\small
tabularx\textwidth|c|p3.5cm|X|
\hline

**Ordem** &
**Evento** &
**Interpretação** 

\hline

1 &
Discover &
Identificação de endpoints 

\hline

2 &
Get Capabilities &
Consulta aos codecs suportados 

\hline

3 &
Set Configuration &
Definição da configuração utilizada 

\hline

4 &
Open &
Abertura do transporte 

\hline

5 &
Start &
Solicitação de início do fluxo 

\hline

6 &
Media Data &
Transferência de dados multimídia 

\hline

7 &
Suspend &
Suspensão temporária 

\hline

8 &
Close &
Encerramento da sessão 

\hline

tabularx
Sequência conceitual de uma sessão A2DP.
table

A tabela representa uma sequência de referência,
não a enumeração de quadros efetivamente
observados nos arquivos públicos.

#### Hands-Free Profile -- HFP

O Hands-Free Profile permite a integração
entre dispositivos de telefonia e equipamentos
responsáveis por funcionalidades de áudio
e controle de chamadas.

Sua arquitetura utiliza dois papéis principais:

    
- Hands-Free (HF);
    
- Audio Gateway (AG).

A sinalização do perfil utiliza comandos AT
transportados mediante RFCOMM.

O transporte de áudio pode utilizar conexões
síncronas SCO ou eSCO.

center

minipage0.88\textwidth
\centering

**Audio Gateway** 
[2mm]

Dispositivo responsável pela telefonia 
[4mm]

$\updownarrow$ 
[2mm]

**Canal RFCOMM** 
[2mm]

Comandos AT e sinalização 
[4mm]

$\updownarrow$ 
[2mm]

**Hands-Free** 
[2mm]

Dispositivo de controle e áudio 
[4mm]

\hrule

3mm

Canal SCO/eSCO para transporte de voz

minipage

center

A identificação de comandos AT pode permitir
reconstruir operações de negociação de
funcionalidades e estados relacionados
a serviços de telefonia.

table[H]
\centering
\small
tabularx\textwidth|p3.3cm|X|
\hline

**Comando ou evento** &
**Finalidade** 

\hline

AT+BRSF &
Negociação de funcionalidades suportadas 

\hline

AT+CIND &
Consulta aos indicadores do dispositivo 

\hline

AT+CMER &
Configuração de notificações de eventos 

\hline

AT+BAC &
Comunicação dos codecs disponíveis 

\hline

AT+BCS &
Confirmação de seleção de codec 

\hline

AT+CHUP &
Solicitação de encerramento de chamada 

\hline

RING &
Notificação de chamada recebida 

\hline

OK &
Confirmação de comando 

\hline

ERROR &
Indicação de falha 

\hline

tabularx
Comandos e eventos associados ao perfil HFP.
table

A interpretação deverá considerar a direção
da comunicação, o papel desempenhado pelos
dispositivos e o estado da sessão.

#### Filtros de investigação HFP

A identificação poderá ser realizada mediante:

```bash
bthfp || btrfcomm || bthci_sco
```
Esse filtro inclui protocolos que também
podem estar associados a outras aplicações.

Portanto, a presença de RFCOMM ou SCO
não é suficiente para comprovar isoladamente
a utilização do perfil HFP.

A extração detalhada poderá ocorrer mediante:

```bash
tshark \
  -r captura_bluetooth.pcap \
  -Y "bthfp || btrfcomm || bthci_sco" \
  -V \
  > hfp.txt
```
A pesquisa complementar de comandos poderá
utilizar:

```bash
btrfcomm && frame contains "AT+BRSF"
```
```bash
btrfcomm && frame contains "AT+CIND"
```
```bash
btrfcomm && frame contains "AT+CMER"
```
A ausência de correspondência pode resultar
da inexistência da operação, segmentação,
captura incompleta ou limitações do ponto
de aquisição.

#### Representação de uma negociação HFP

A sequência conceitual pode ser representada por:

```bash
HF -> AG: AT+BRSF=20

AG -> HF: +BRSF: 33

AG -> HF: OK

HF -> AG: AT+CIND=?

AG -> HF: +CIND: [...]

AG -> HF: OK

HF -> AG: AT+CIND?

AG -> HF: +CIND: [...]

AG -> HF: OK

HF -> AG: AT+CMER=3,0,0,1

AG -> HF: OK
```
Os valores e mensagens apresentados representam
um exemplo sintético da sinalização HFP.

Sua finalidade consiste em demonstrar a
interpretação dos comandos durante a
investigação.

#### Object Exchange Protocol -- OBEX

O Object Exchange Protocol constitui um
protocolo destinado à transferência de
objetos entre dispositivos.

No contexto Bluetooth, pode integrar
diferentes perfis de comunicação.

Entre os principais encontram-se:

    
- Object Push Profile (OPP);
    
- File Transfer Profile (FTP);
    
- Phone Book Access Profile (PBAP);
    
- Message Access Profile (MAP).

O protocolo pode transportar metadados
relacionados a nomes de arquivos, tipos
de conteúdo, comprimentos e dados binários.

A investigação forense apresenta particular
interesse na diferenciação entre uma
solicitação de transferência e a efetiva
conclusão da operação.

table[H]
\centering
\small
tabularx\textwidth|c|p3cm|X|
\hline

**Código** &
**Operação** &
**Finalidade** 

\hline

0x80 &
CONNECT &
Estabelecimento da sessão 

\hline

0x81 &
DISCONNECT &
Encerramento da sessão 

\hline

0x02 &
PUT &
Envio parcial de objeto 

\hline

0x82 &
PUT Final &
Etapa final do envio 

\hline

0x03 &
GET &
Solicitação de objeto 

\hline

0x83 &
GET Final &
Solicitação com indicação final 

\hline

0x85 &
SETPATH &
Alteração do contexto de caminho 

\hline

0xFF &
ABORT &
Interrupção da operação 

\hline

0x90 &
Continue &
Solicitação de continuidade 

\hline

0xA0 &
Success &
Indicação de sucesso 

\hline

tabularx
Operações e respostas OBEX.
table

#### Cabeçalhos OBEX de interesse forense

table[H]
\centering
\small
tabularx\textwidth|c|p3cm|X|
\hline

**ID** &
**Cabeçalho** &
**Finalidade** 

\hline

0x01 &
Name &
Nome associado ao objeto 

\hline

0x42 &
Type &
Tipo do objeto 

\hline

0xC3 &
Length &
Comprimento informado 

\hline

0x44 &
Time &
Informação temporal em formato ISO 

\hline

0x48 &
Body &
Conteúdo parcial do objeto 

\hline

0x49 &
End of Body &
Indicação do conteúdo final 

\hline

0xCB &
Connection ID &
Identificação da sessão 

\hline

tabularx
Cabeçalhos OBEX relevantes para análise forense.
table

A presença do cabeçalho Name pode auxiliar
na identificação de um objeto.

Entretanto, nomes de arquivos não constituem
identificadores únicos e podem ser alterados
ou reutilizados.

A integridade de um objeto eventualmente
reconstruído deverá ser verificada mediante
funções hash criptográficas.

#### Filtros de investigação OBEX

A identificação inicial deverá utilizar:

```bash
obex
```
A extração detalhada poderá ocorrer mediante:

```bash
tshark \
  -r captura_bluetooth.pcap \
  -Y "obex" \
  -V \
  > obex.txt
```
Para identificação complementar de serviços
relacionados:

```bash
btsdp || obex
```
A presença do SDP será utilizada como
elemento contextual relacionado à descoberta
dos serviços.

A efetiva transferência deverá ser confirmada
mediante mensagens OBEX correspondentes.

#### Metodologia de investigação de objetos

center

minipage0.9\textwidth
\centering

**Descoberta de serviço OBEX** 
[2mm]

$\downarrow$ 
[2mm]

Identificação do canal de transporte 
[2mm]

$\downarrow$ 
[2mm]

Estabelecimento da sessão 
[2mm]

$\downarrow$ 
[2mm]

Identificação dos cabeçalhos do objeto 
[2mm]

$\downarrow$ 
[2mm]

Identificação da sequência PUT ou GET 
[2mm]

$\downarrow$ 
[2mm]

Verificação de Body e End of Body 
[2mm]

$\downarrow$ 
[2mm]

Verificação da resposta final 
[2mm]

$\downarrow$ 
[2mm]

Avaliação da integridade e completude 
[2mm]

$\downarrow$ 
[2mm]

**Documentação da transferência**

minipage

center

A recuperação de objetos somente poderá
ser considerada completa quando a evidência
disponibilizar os segmentos necessários
à reconstrução.

Um conjunto incompleto de mensagens não
deverá ser apresentado como um arquivo
integralmente recuperado.

#### Investigação complementar de operações GATT

Além dos perfis Bluetooth Classic, a investigação
contemplará comunicações BLE associadas
a operações ATT e serviços GATT.

A identificação das operações de leitura
poderá ocorrer mediante:

```bash
btatt.opcode == 0x0a ||
btatt.opcode == 0x0b
```
A identificação das operações de escrita:

```bash
btatt.opcode == 0x12 ||
btatt.opcode == 0x13 ||
btatt.opcode == 0x52
```
A investigação de notificações e indicações:

```bash
btatt.opcode == 0x1b ||
btatt.opcode == 0x1d ||
btatt.opcode == 0x1e
```
A extração dos atributos poderá ocorrer mediante:

```bash
tshark \
  -r ble_referencia.pcap \
  -Y "btatt" \
  -T fields \
  -E header=y \
  -E separator=, \
  -E quote=d \
  -e frame.number \
  -e frame.time_epoch \
  -e btatt.opcode \
  -e btatt.handle \
  -e btatt.value \
  > att.csv
```
A interpretação dos valores dependerá
dos UUIDs, características e formatos
definidos pelo serviço.

#### Interpretação de um atributo GATT

Como exemplo conceitual, considere-se
uma característica Battery Level,
identificada pelo UUID 0x2A19.

Um valor hexadecimal correspondente a:

```bash
4B
```
Pode ser convertido para representação
decimal mediante:

equation
(4B)_16 = 4 \times 16 + 11 = 75
equation

Quando associado efetivamente à característica
Battery Level, esse valor representa
75\% de carga.

Entretanto, a mesma sequência hexadecimal
em uma característica proprietária poderá
possuir significado completamente distinto.

Consequentemente, a interpretação do payload
depende da contextualização semântica do atributo.

#### Comparação dos mecanismos de transferência

table[H]
\centering
\scriptsize
tabularx\textwidth|p2.2cm|X|X|X|X|
\hline

**Critério** &
**A2DP** &
**HFP** &
**OBEX** &
**GATT** 

\hline

Finalidade &
Distribuição de áudio &
Telefonia e controle &
Transferência de objetos &
Acesso a atributos 

\hline

Protocolo principal &
AVDTP &
RFCOMM &
OBEX &
ATT 

\hline

Tipo de informação &
Áudio codificado &
Comandos e voz &
Arquivos e objetos &
Valores e notificações 

\hline

Metadados &
Codec e configuração &
Estados e capacidades &
Nome, tipo e tamanho &
UUID e handle 

\hline

Evento de interesse &
Start e Suspend &
Comandos e erros &
PUT e GET &
Read e Write 

\hline

Evidência potencial &
Sessões multimídia &
Operações de telefonia &
Transferências de dados &
Alterações de atributos 

\hline

tabularx
Comparação dos mecanismos de comunicação investigados.
table

% ==================================================
% INVESTIGACAO FORENSE
% ==================================================

### bluetooth\_forense.txt

#### Metodologia de investigação forense

A investigação das comunicações Bluetooth
foi estruturada com foco na preservação
de evidências, identificação de protocolos,
correlação de eventos e avaliação contextual
de possíveis anomalias.

A análise deverá distinguir três categorias:

    
- Fatos diretamente observáveis
    nos arquivos de evidência;

    
- Inferências fundamentadas
    nas informações extraídas;

    
- Hipóteses que dependem de
    confirmação complementar.

Essa distinção reduz o risco de atribuição
indevida de comportamentos maliciosos
a eventos operacionais legítimos.

#### Identificação das capacidades do TShark

Antes da extração automatizada, deverá
ser verificada a disponibilidade dos
protocolos e campos necessários.

```bash
tshark -G protocols \
  | grep -Ei \
  'bluetooth|obex|rfcomm|avdtp|a2dp|hands.free'

tshark -G fields \
  > campos_tshark.txt
```
A identificação dos campos permite
adequar os comandos à versão efetivamente
instalada.

Por exemplo:

```bash
tshark -G fields \
  | grep -E 'bthci_cmd\.|bthci_evt\.'

tshark -G fields \
  | grep -E 'btatt\.|btl2cap\.'
```
Caso determinado campo não esteja disponível,
a extração deverá ser ajustada sem substituir
seu valor por informação presumida.

#### Extração automatizada das evidências

Foi definido um script destinado à geração
dos principais arquivos de análise.

analisar\_bluetooth.sh

```bash
#!/bin/bash

set -euo pipefail

INPUT="$1:-/trabalho/captura_bluetooth.pcap"

OUTPUT="$2:-/analise"

mkdir -p "$OUTPUT"

test -s "$INPUT"

tshark -G protocols \
  > "$OUTPUT/protocolos_suportados.txt"

tshark -G fields \
  > "$OUTPUT/campos_suportados.txt"

capinfos "$INPUT" \
  > "$OUTPUT/metadados_capturas.txt"

tshark \
  -r "$INPUT" \
  -q -z io,phs \
  > "$OUTPUT/protocolos.txt"

tshark \
  -r "$INPUT" \
  -T fields \
  -E header=y \
  -E separator=, \
  -E quote=d \
  -E occurrence=f \
  -e frame.number \
  -e frame.time_epoch \
  -e frame.len \
  -e frame.protocols \
  -e _ws.col.Info \
  > "$OUTPUT/timeline.csv"

tshark \
  -r "$INPUT" \
  -Y "bthci_cmd" \
  -T fields \
  -E header=y \
  -E separator=, \
  -E quote=d \
  -E occurrence=f \
  -e frame.number \
  -e frame.time_epoch \
  -e bthci_cmd.opcode \
  -e _ws.col.Info \
  > "$OUTPUT/comandos_hci.csv"

tshark \
  -r "$INPUT" \
  -Y "bthci_evt" \
  -T fields \
  -E header=y \
  -E separator=, \
  -E quote=d \
  -E occurrence=f \
  -e frame.number \
  -e frame.time_epoch \
  -e bthci_evt.code \
  -e bthci_evt.status \
  -e bthci_evt.reason \
  -e _ws.col.Info \
  > "$OUTPUT/eventos_hci.csv"

tshark \
  -r "$INPUT" \
  -Y "btl2cap" \
  -T fields \
  -E header=y \
  -E separator=, \
  -E quote=d \
  -E occurrence=f \
  -e frame.number \
  -e frame.time_epoch \
  -e btl2cap.cid \
  -e _ws.col.Info \
  > "$OUTPUT/l2cap.csv"

tshark \
  -r "$INPUT" \
  -Y "btatt" \
  -T fields \
  -E header=y \
  -E separator=, \
  -E quote=d \
  -E occurrence=f \
  -e frame.number \
  -e frame.time_epoch \
  -e btatt.opcode \
  -e btatt.handle \
  -e _ws.col.Info \
  > "$OUTPUT/att.csv"

tshark \
  -r "$INPUT" \
  -Y "bta2dp || btavdtp || sbc" \
  -V > "$OUTPUT/a2dp.txt"

tshark \
  -r "$INPUT" \
  -Y "bthfp || btrfcomm || bthci_sco" \
  -V > "$OUTPUT/hfp.txt"

tshark \
  -r "$INPUT" \
  -Y "obex" \
  -V > "$OUTPUT/obex.txt"

tshark \
  -r "$INPUT" \
  -Y "btsmp" \
  -V > "$OUTPUT/smp.txt"

sha256sum "$INPUT" \
  > "$OUTPUT/hash_captura.txt"
```
O resultado consiste em um conjunto de
arquivos estruturados e registros detalhados
destinados à investigação.

Um arquivo de resultado vazio deverá ser
interpretado como ausência de correspondência
ao filtro utilizado, e não como demonstração
de impossibilidade de utilização do protocolo
pelo dispositivo investigado.

#### Indicadores de interesse forense

Os principais indicadores selecionados
foram organizados em categorias.

table[H]
\centering
\small
tabularx\textwidth|p3.5cm|X|X|
\hline

**Indicador** &
**Possível interpretação** &
**Explicação alternativa** 

\hline

Falhas de autenticação &
Tentativas de acesso não concluídas &
Chaves ausentes ou pareamento inválido 

\hline

Conexões repetidas &
Comportamento automatizado &
Instabilidade de conexão 

\hline

Erros L2CAP &
Falha na negociação &
Incompatibilidade entre dispositivos 

\hline

Escritas ATT &
Alteração de parâmetros &
Operação legítima da aplicação 

\hline

Transferências OBEX &
Movimentação de objetos &
Compartilhamento autorizado 

\hline

Desativação de criptografia &
Possível redução de proteção &
Mudança legítima do estado de conexão 

\hline

Consultas SDP frequentes &
Reconhecimento de serviços &
Descoberta normal de funcionalidades 

\hline

Notificações excessivas &
Comportamento anômalo &
Transmissão normal de sensores 

\hline

tabularx
Indicadores Bluetooth e interpretações possíveis.
table

A classificação de determinado comportamento
como suspeito deverá considerar o contexto
operacional, frequência, direção, serviços
envolvidos e comportamento esperado.

#### Investigação de falhas de autenticação

A identificação de eventos de autenticação
poderá utilizar o seguinte filtro:

```bash
bthci_evt.code == 0x06
```
A identificação específica de falhas:

```bash
bthci_evt.code == 0x06 &&
bthci_evt.status == 0x05
```
A extração automatizada poderá ocorrer mediante:

```bash
tshark \
  -r captura_bluetooth.pcap \
  -Y "bthci_evt.code == 0x06 &&
      bthci_evt.status == 0x05" \
  -V
```
A investigação deverá considerar os
eventos imediatamente anteriores e
posteriores às falhas identificadas.

A inexistência desse evento específico
não exclui a ocorrência de falhas relacionadas
ao pareamento BLE, que podem ser registradas
em outros protocolos e eventos.

#### Investigação de falhas no protocolo SMP

A identificação de mensagens SMP poderá
ser realizada mediante:

```bash
btsmp
```
A mensagem Pairing Failed possui opcode
0x05.

O filtro correspondente pode ser aplicado
quando o campo estiver disponível na
versão utilizada:

```bash
btsmp.opcode == 0x05
```
A ocorrência deverá ser interpretada
em conjunto com o motivo de falha
apresentado na mensagem.

#### Investigação de encerramentos de conexão

Os eventos responsáveis pela indicação
de desconexão possuem código HCI 0x05.

```bash
bthci_evt.code == 0x05
```
Os encerramentos associados a timeout
poderão ser investigados mediante:

```bash
bthci_evt.code == 0x05 &&
bthci_evt.reason == 0x08
```
Os eventos deverão ser correlacionados
com os respectivos handles e eventos
de estabelecimento de conexão.

#### Investigação das operações ATT

A análise das operações de escrita
apresenta relevância para a investigação
de alterações de estado em dispositivos
Bluetooth Low Energy.

```bash
btatt.opcode == 0x12 ||
btatt.opcode == 0x52
```
A identificação de respostas de erro
poderá ocorrer mediante:

```bash
btatt.opcode == 0x01
```
Para cada evento de interesse, deverão
ser identificados:

    
- Número do quadro;
    
- Timestamp;
    
- Handle do atributo;
    
- Opcode;
    
- Direção da comunicação;
    
- Valor associado, quando disponível;
    
- Resultado da operação.

Uma operação de escrita não deverá
ser automaticamente classificada como
alteração não autorizada.

A autorização depende de informações
externas relacionadas ao contexto
de utilização do dispositivo.

#### Processamento automatizado dos eventos

Foi desenvolvido um procedimento de
referência para contabilização dos
eventos HCI e operações ATT.

O processamento utiliza os arquivos
CSV produzidos anteriormente.

analisar\_eventos.py

```bash
import csv
import json

from collections import Counter
from pathlib import Path

BASE = Path("/analise")

def read_csv(name):

    path = BASE / name

    if not path.exists():

        return []

    with path.open(
        encoding="utf-8",
        newline=""
    ) as stream:

        return list(csv.DictReader(stream))

def parse_number(value):

    if value is None:

        return None

    value = value.strip()

    if not value:

        return None

    try:

        return int(value, 0)

    except ValueError:

        try:

            return int(value, 10)

        except ValueError:

            return None

timeline = read_csv("timeline.csv")

commands = read_csv("comandos_hci.csv")

events = read_csv("eventos_hci.csv")

att = read_csv("att.csv")

protocol_count = Counter()

command_count = Counter()

event_count = Counter()

att_count = Counter()

failures = []

disconnects = []

writes = []

for row in timeline:

    protocols = row.get(
        "frame.protocols", ""
    ).split(":")

    for protocol in set(protocols):

        if protocol:

            protocol_count[protocol] += 1

for row in commands:

    opcode = parse_number(
        row.get("bthci_cmd.opcode")
    )

    if opcode is not None:

        command_count[
            f"0xopcode:04x"
        ] += 1

for row in events:

    code = parse_number(
        row.get("bthci_evt.code")
    )

    status = parse_number(
        row.get("bthci_evt.status")
    )

    reason = parse_number(
        row.get("bthci_evt.reason")
    )

    if code is not None:

        event_count[
            f"0xcode:02x"
        ] += 1

    if code == 0x06 and status == 0x05:

        failures.append(
            "frame": row.get("frame.number"),

            "timestamp": row.get(
                "frame.time_epoch"
            ),

            "classification":
                "authentication_failure"
        )

    if code == 0x05:

        disconnects.append(
            "frame": row.get("frame.number"),

            "timestamp": row.get(
                "frame.time_epoch"
            ),

            "reason": reason
        )

for row in att:

    opcode = parse_number(
        row.get("btatt.opcode")
    )

    if opcode is not None:

        att_count[
            f"0xopcode:02x"
        ] += 1

    if opcode in (0x12, 0x52):

        writes.append(
            "frame": row.get("frame.number"),

            "timestamp": row.get(
                "frame.time_epoch"
            ),

            "handle": row.get(
                "btatt.handle"
            ),

            "opcode": f"0xopcode:02x"
        )

report = 

    "total_frames": len(timeline),

    "protocol_counts": dict(
        protocol_count.most_common()
    ),

    "hci_commands": dict(command_count),

    "hci_events": dict(event_count),

    "att_operations": dict(att_count),

    "authentication_failures": failures,

    "disconnections": disconnects,

    "att_write_operations": writes,

    "interpretation":
        "Contextual analysis required"

output = BASE / "relatorio_automatizado.json"

output.write_text(
    json.dumps(
        report,
        indent=2,
        ensure_ascii=False
    ),
    encoding="utf-8"
)

print(
    json.dumps(
        report,
        indent=2,
        ensure_ascii=False
    )
)
```
O script organiza os resultados em formato
JSON, permitindo sua utilização em etapas
posteriores de correlação.

A classificação empregada indica eventos
de interesse, não uma determinação
automática de comprometimento.

#### Cenário experimental de anomalia

Para validação conceitual da metodologia,
foi definido um cenário experimental contendo
tentativas consecutivas de autenticação
não concluídas.

O cenário representa dois dispositivos
fictícios.

table[H]
\centering
\small
tabularx\textwidth|p3cm|X|X|
\hline

**Dispositivo** &
**Identificador ilustrativo** &
**Papel** 

\hline

BT-HOST-01 &
02:00:00:00:30:01 &
Controlador investigado 

\hline

BT-REMOTE-01 &
02:00:00:00:30:02 &
Dispositivo remoto experimental 

\hline

tabularx
Identificadores sintéticos do cenário experimental.
table

Foram definidos os seguintes eventos:

table[H]
\centering
\scriptsize
tabularx\textwidth|p2cm|p3cm|X|c|
\hline

**Tempo relativo** &
**Evento** &
**Descrição** &
**Código** 

\hline

0 s &
Connection Complete &
Conexão estabelecida &
0x00 

\hline

1 s &
Authentication Complete &
Autenticação não concluída &
0x05 

\hline

2 s &
Disconnection Complete &
Encerramento da conexão &
-- 

\hline

5 s &
Connection Complete &
Nova conexão estabelecida &
0x00 

\hline

6 s &
Authentication Complete &
Nova falha de autenticação &
0x05 

\hline

7 s &
Disconnection Complete &
Encerramento da conexão &
-- 

\hline

10 s &
Connection Complete &
Terceira conexão estabelecida &
0x00 

\hline

11 s &
Authentication Complete &
Terceira falha de autenticação &
0x05 

\hline

12 s &
Disconnection Complete &
Encerramento da conexão &
-- 

\hline

tabularx
Linha temporal sintética de falhas de autenticação.
table

A sequência apresenta três falhas de autenticação
em um intervalo de dez segundos.

O comportamento constitui um evento de interesse
forense, mas não demonstra isoladamente
a existência de uma tentativa maliciosa.

O cenário foi definido especificamente para
validação do mecanismo de classificação e
não deverá ser atribuído às capturas públicas
sem confirmação direta nos respectivos pacotes.

#### Representação temporal da anomalia

center

minipage0.88\textwidth
\centering

**Primeira conexão** 
[2mm]

Autenticação $\rightarrow$ Falha 
[2mm]

Desconexão 
[4mm]

$\downarrow$ 
[4mm]

**Segunda conexão** 
[2mm]

Autenticação $\rightarrow$ Falha 
[2mm]

Desconexão 
[4mm]

$\downarrow$ 
[4mm]

**Terceira conexão** 
[2mm]

Autenticação $\rightarrow$ Falha 
[2mm]

Desconexão 
[4mm]

\hrule

3mm

**Evento de interesse forense**

2mm

Falhas consecutivas de autenticação.

minipage

center

A avaliação deverá considerar se os eventos
pertencem efetivamente ao mesmo dispositivo,
utilizando endereços, identificadores de
conexão e timestamps.

#### Avaliação quantitativa das falhas

A proporção de falhas de autenticação
poderá ser calculada mediante:

equation
P_falhas =
N_falhas
N_operacoes
\times 100
equation

Considerando exclusivamente o cenário
sintético:

equation
P_falhas =
33\times 100 = 100\%
equation

A concentração temporal dos eventos
pode ser representada por:

equation
R_falhas =
N_falhas
\Delta t
equation

Considerando o intervalo experimental
de dez segundos:

equation
R_falhas =
310 = 0,3 \; eventos/s
equation

Esses indicadores representam exclusivamente
o cenário de referência estabelecido.

Os resultados das capturas públicas deverão
ser calculados separadamente.

#### Hipóteses relacionadas à anomalia

A ocorrência de falhas consecutivas
de autenticação pode apresentar diferentes
explicações.

table[H]
\centering
\small
tabularx\textwidth|p3.5cm|X|
\hline

**Hipótese** &
**Evidências complementares necessárias** 

\hline

Pareamento desatualizado &
Registros de dispositivos conhecidos
e alterações de configuração 

\hline

Chaves inconsistentes &
Eventos de autenticação e informações
administrativas do dispositivo 

\hline

Incompatibilidade &
Versões, capacidades e requisitos
de segurança negociados 

\hline

Reconexão automatizada &
Periodicidade e comportamento
normal da aplicação 

\hline

Tentativa de acesso indevido &
Contexto de autorização, identidade
e histórico de comunicações 

\hline

tabularx
Hipóteses para falhas consecutivas de autenticação.
table

A classificação definitiva dependerá
da disponibilidade de evidências
complementares.

#### Investigação dos endereços Bluetooth

Os endereços Bluetooth constituem
importantes elementos de correlação.

Entretanto, especialmente em ambientes
BLE, mecanismos de privacidade permitem
a utilização de endereços aleatórios
e identificadores temporários.

Entre as categorias relevantes encontram-se:

    
- Public Device Address;
    
- Random Static Address;
    
- Resolvable Private Address;
    
- Non-Resolvable Private Address.

A alteração de um endereço observado
não comprova necessariamente a substituição
do dispositivo físico.

Da mesma maneira, um endereço isolado não
constitui identificação conclusiva
do proprietário do equipamento.

A correlação deverá considerar:

    
- Tipo de endereço;
    
- Serviços anunciados;
    
- Timestamps;
    
- Características da comunicação;
    
- Identificadores de conexão;
    
- Informações administrativas disponíveis.

#### Distinção entre captura HCI e captura aérea

A perspectiva disponível em um arquivo
de evidência depende diretamente do
ponto de aquisição.

table[H]
\centering
\small
tabularx\textwidth|p3.2cm|X|X|
\hline

**Característica** &
**Captura HCI** &
**Captura aérea** 

\hline

Ponto de aquisição &
Interface host/controlador &
Comunicação por radiofrequência 

\hline

Comandos HCI &
Disponíveis quando registrados &
Normalmente indisponíveis 

\hline

Eventos administrativos &
Disponíveis quando registrados &
Visibilidade limitada 

\hline

Advertising BLE &
Conforme relatórios do controlador &
Disponível conforme canais monitorados 

\hline

RSSI &
Conforme evento e controlador &
Conforme equipamento de captura 

\hline

Dados de aplicação &
Podem estar disponíveis após
processamento do enlace &
Dependentes da criptografia e captura 

\hline

Retransmissões de enlace &
Não necessariamente observáveis &
Possivelmente observáveis 

\hline

Interferência física &
Visibilidade limitada &
Dependente do equipamento 

\hline

tabularx
Comparação entre captura HCI e captura aérea.
table

A existência de dados legíveis em uma captura
HCI não significa necessariamente que
a transmissão por radiofrequência tenha
ocorrido sem criptografia.

O controlador pode processar a criptografia
do enlace antes de disponibilizar os dados
ao host.

Essa distinção é fundamental para evitar
conclusões incorretas relacionadas à
confidencialidade das comunicações.

#### Análise consolidada dos perfis presentes

A presença dos perfis deverá ser verificada
individualmente em cada arquivo.

O seguinte procedimento permite contabilizar
os quadros correspondentes aos filtros
selecionados:

```bash
for FILTER in \
  bthci_cmd \
  bthci_evt \
  bthci_acl \
  btl2cap \
  btrfcomm \
  btsdp \
  btatt \
  btsmp \
  btavdtp \
  bta2dp \
  bthfp \
  obex
do

    COUNT=$(tshark \
      -r captura_bluetooth.pcap \
      -Y "$FILTER" \
      -T fields \
      -e frame.number \
      | wc -l)

    printf '%s,%s\n' "$FILTER" "$COUNT"

done
```
A contabilização deverá ser realizada
separadamente para cada captura,
permitindo identificar quais evidências
apresentam os protocolos necessários
a cada etapa.

table[H]
\centering
\scriptsize
tabularx\textwidth|p2.2cm|X|X|X|X|
\hline

**Protocolo** &
**Samsung 1** &
**Samsung 2** &
**Smartron** &
**BLE** 

\hline

HCI &
A extrair &
A extrair &
A extrair &
Conforme formato 

\hline

L2CAP &
A extrair &
A extrair &
A extrair &
A extrair 

\hline

RFCOMM &
A verificar &
A verificar &
A verificar &
Não esperado 

\hline

SDP &
A verificar &
A verificar &
A verificar &
Não esperado 

\hline

ATT &
A verificar &
A verificar &
A verificar &
A verificar 

\hline

A2DP &
A verificar &
A verificar &
A verificar &
Não esperado 

\hline

HFP &
A verificar &
A verificar &
A verificar &
Não esperado 

\hline

OBEX &
A verificar &
A verificar &
A verificar &
Não esperado 

\hline

SMP &
A verificar &
A verificar &
A verificar &
A verificar 

\hline

tabularx
Matriz de verificação dos protocolos nas evidências.
table

A identificação de uma captura como Bluetooth
não garante a presença de todos os perfis
estudados.

Caso os arquivos selecionados não apresentem
determinado perfil, deverá ser selecionada
uma captura complementar especificamente
destinada à sua investigação.

#### Reconstrução cronológica das comunicações

A reconstrução temporal deverá considerar
os eventos associados ao ciclo de vida
de uma conexão.

center

minipage0.9\textwidth
\centering

**Descoberta do dispositivo** 
[2mm]

$\downarrow$ 
[2mm]

Identificação de capacidades 
[2mm]

$\downarrow$ 
[2mm]

Estabelecimento de conexão 
[2mm]

$\downarrow$ 
[2mm]

Autenticação e segurança, quando aplicáveis 
[2mm]

$\downarrow$ 
[2mm]

Descoberta de serviços 
[2mm]

$\downarrow$ 
[2mm]

Estabelecimento de canais lógicos 
[2mm]

$\downarrow$ 
[2mm]

Transferência de informações 
[2mm]

$\downarrow$ 
[2mm]

Identificação de erros ou anomalias 
[2mm]

$\downarrow$ 
[2mm]

Encerramento da comunicação 
[2mm]

$\downarrow$ 
[2mm]

**Reconstrução forense**

minipage

center

A sequência apresenta uma representação
conceitual.

Nem todas as conexões apresentarão todas
as etapas na mesma ordem, especialmente
quando existirem informações de pareamento
previamente armazenadas.

#### Preservação da cadeia de custódia

A preservação das evidências deverá
considerar os seguintes elementos:

    
- Identificação do arquivo original;
    
- Identificação da fonte pública;
    
- Revisão do repositório;
    
- Data e horário de aquisição;
    
- Hash SHA-256;
    
- Identificação da ferramenta utilizada;
    
- Registro das operações de conversão;
    
- Identificação da cópia de trabalho;
    
- Registro dos resultados extraídos;
    
- Verificação posterior da integridade.

A função SHA-256 permite produzir um
resumo criptográfico de 256 bits.

equation
H = SHA256(E)
equation

Na qual $E$ representa o arquivo
de evidência investigado.

A verificação de integridade consiste
na comparação do resumo registrado
com aquele calculado posteriormente.

equation
H_aquisicao =
H_verificacao
equation

A igualdade permite verificar a
consistência binária do arquivo,
mas não comprova isoladamente a
autenticidade de sua origem.

A autenticidade depende também dos
registros de procedência e das
condições de aquisição.

#### Geração do manifesto final

Após o processamento dos artefatos,
deverá ser produzido um manifesto
consolidado.

```bash
cd Atividade_3/Evidencias

find Originais Trabalho Analise \
  -type f \
  -print0 \
  | sort -z \
  | xargs -0 sha256sum \
  > SHA256SUMS_FINAL
```
A verificação deverá ocorrer mediante:

```bash
sha256sum -c SHA256SUMS_FINAL
```
O manifesto dos arquivos originais deverá
permanecer preservado separadamente,
permitindo distinguir a integridade
das evidências adquiridas daquela
dos artefatos posteriormente produzidos.

#### Proteção das informações presentes nas capturas

Capturas Bluetooth podem apresentar
informações potencialmente sensíveis.

Entre elas encontram-se:

    
- Endereços dos dispositivos;
    
- Nomes de dispositivos;
    
- Identificadores de serviços;
    
- Informações de sensores;
    
- Dados de aplicações;
    
- Metadados de arquivos;
    
- Informações relacionadas à telefonia;
    
- Material de segurança.

A utilização de fontes públicas não
elimina a necessidade de tratamento
adequado dessas informações.

A apresentação dos resultados deverá
priorizar os elementos necessários
à contextualização técnica, evitando
a divulgação desnecessária de dados
pessoais.

Eventuais procedimentos de anonimização
deverão ser realizados exclusivamente
sobre cópias derivadas.

#### Medidas de mitigação e proteção

Os mecanismos estudados permitem
identificar medidas destinadas à redução
dos riscos associados a comunicações
Bluetooth.

table[H]
\centering
\small
tabularx\textwidth|p3.5cm|X|
\hline

**Risco** &
**Medida de mitigação** 

\hline

Descoberta desnecessária &
Restringir a visibilidade quando
não houver necessidade operacional 

\hline

Pareamento não autorizado &
Exigir autorização e configuração
apropriada de autenticação 

\hline

Serviços desnecessários &
Desabilitar perfis não utilizados 

\hline

Vulnerabilidades da pilha &
Atualizar sistema operacional,
firmware e componentes Bluetooth 

\hline

Exposição de atributos &
Aplicar permissões adequadas
a características GATT 

\hline

Transferências indevidas &
Restringir serviços OBEX
conforme a necessidade operacional 

\hline

Chaves inconsistentes &
Revisar o gerenciamento
de dispositivos previamente associados 

\hline

Ausência de monitoramento &
Preservar registros administrativos
e eventos de segurança relevantes 

\hline

tabularx
Medidas de proteção das comunicações Bluetooth.
table

A aplicação dessas medidas deverá
considerar as características dos
dispositivos, requisitos operacionais
e políticas de segurança existentes.

% ==================================================
% FLAG
% ==================================================

### flag\_atividade3.txt

A expressão solicitada pelo enunciado
representa a identificação textual
do objetivo estabelecido para a
Atividade 3.

center

minipage0.88\textwidth

\centering

**FLAG -- ATIVIDADE 3**

0.4cm

Comunicações Bluetooth investigadas

para fins forenses

minipage

center

O arquivo flag\_atividade3.txt
deverá conter exclusivamente a seguinte
expressão, em uma única linha:

```bash
Comunicações Bluetooth investigadas para fins forenses
```
A inclusão da expressão corresponde
ao atendimento documental da flag
estabelecida no enunciado, devendo
ser acompanhada pelos respectivos
artefatos de investigação.

 

## Diagnóstico de Comunicações Bluetooth

A investigação de comunicações Bluetooth não se limita
à identificação dos protocolos empregados e à análise
das informações transmitidas. A compreensão dos mecanismos
de estabelecimento, manutenção e encerramento das conexões
também permite identificar falhas operacionais,
incompatibilidades e condições potencialmente relacionadas
à segurança da informação.

A presente atividade dá continuidade aos procedimentos
desenvolvidos na Atividade 3, reutilizando as fontes de
evidências, ferramentas de análise e mecanismos de
preservação anteriormente estabelecidos.

O diagnóstico foi estruturado considerando diferentes
camadas da arquitetura Bluetooth, desde a identificação
do controlador físico até a investigação dos protocolos
responsáveis pelos serviços disponibilizados.

Os objetivos específicos compreendem:

    
- Identificação e descoberta de dispositivos Bluetooth;
    
- Investigação dos mecanismos de pareamento;
    
- Análise dos processos de autenticação e criptografia;
    
- Aplicação de filtros especializados;
    
- Diagnóstico de falhas de comunicação;
    
- Identificação das possíveis causas das anomalias;
    
- Definição de medidas corretivas;
    
- Validação dos procedimentos de resolução;
    
- Utilização de ferramentas especializadas;
    
- Preservação das evidências produzidas.

A metodologia diferencia os procedimentos executáveis
em equipamentos físicos, a análise offline das capturas
públicas e os cenários sintéticos destinados à avaliação
das medidas corretivas.

% ==================================================
% DESCOBERTA BLUETOOTH
% ==================================================

### bluetooth\_descoberta.txt

#### Fundamentos da descoberta Bluetooth

A descoberta de dispositivos constitui uma das etapas
iniciais do estabelecimento de comunicações Bluetooth.

Os mecanismos empregados dependem da modalidade de
comunicação utilizada, apresentando diferenças entre
Bluetooth Classic e Bluetooth Low Energy.

No Bluetooth Classic, a descoberta utiliza procedimentos
denominados Inquiry e Inquiry Scan.

No Bluetooth Low Energy, a identificação ocorre
principalmente mediante a transmissão de mensagens
Advertising e sua recepção por dispositivos que
executam operações de Scanning.

table[H]
\centering
\small
tabularx\textwidth|p3.1cm|X|X|
\hline
**Característica** &
**Bluetooth Classic** &
**Bluetooth Low Energy** 

\hline

Descoberta &
Inquiry &
Advertising e Scanning 

\hline

Estabelecimento de conexão &
Page &
Procedimentos de iniciação LE 

\hline

Identificação &
Endereço Bluetooth e classe de dispositivo &
Endereço, tipo de endereço e advertising 

\hline

Serviços &
Service Discovery Protocol &
Serviços anunciados e descoberta GATT 

\hline

Visibilidade &
Modo discoverable &
Transmissão de advertising 

\hline

Privacidade &
Dependente da implementação &
Suporte a endereços privados e aleatórios 

\hline

tabularx
Comparação dos mecanismos de descoberta Bluetooth.
table

A descoberta não implica necessariamente o
estabelecimento de uma conexão.

Um dispositivo pode ser identificado durante
o monitoramento sem que exista qualquer
procedimento de pareamento ou transferência
de informações.

#### Ambiente utilizado

O ambiente de referência mantém a estrutura
definida na atividade anterior.

table[H]
\centering
\small
tabularx\textwidth|p4cm|X|
\hline

**Componente** &
**Especificação** 

\hline

Sistema operacional &
Ubuntu 24.04 LTS 

\hline

Pilha Bluetooth &
BlueZ 

\hline

Gerenciamento &
bluetoothctl e btmgmt 

\hline

Monitoramento HCI &
btmon 

\hline

Análise de protocolos &
Wireshark e TShark 

\hline

Análise isolada &
Docker 

\hline

Ferramenta especializada &
Ubertooth One 

\hline

Automatização &
Python 3 e Bash 

\hline

Integridade &
SHA-256 

\hline

tabularx
Ambiente de referência para diagnóstico Bluetooth.
table

A análise offline será realizada utilizando a
imagem Docker desenvolvida na Atividade 3.

As operações que dependem de radiofrequência
deverão ser realizadas diretamente no sistema
operacional responsável pelo controlador físico.

#### Verificação inicial do ambiente

Antes do início da descoberta, deverão ser
verificados os componentes responsáveis
pela comunicação Bluetooth.

```bash
uname -a

lsusb

rfkill list bluetooth

systemctl status bluetooth

bluetoothctl list

sudo btmgmt info
```
Cada comando permite investigar uma camada
específica do ambiente.

table[H]
\centering
\small
tabularx\textwidth|p3.5cm|X|
\hline

**Comando** &
**Finalidade diagnóstica** 

\hline

uname -a &
Identificação do kernel e arquitetura 

\hline

lsusb &
Identificação de controladores USB 

\hline

rfkill &
Identificação de bloqueios de radiofrequência 

\hline

systemctl &
Verificação do serviço Bluetooth 

\hline

bluetoothctl list &
Identificação dos controladores disponíveis 

\hline

btmgmt info &
Consulta às capacidades e configurações 

\hline

tabularx
Comandos utilizados na verificação inicial.
table

A investigação deverá iniciar por operações
de consulta, evitando alterações desnecessárias
no estado do equipamento.

#### Investigação de bloqueios de radiofrequência

O subsistema rfkill permite controlar a
disponibilidade de interfaces de comunicação
sem fio.

Dois tipos de bloqueio podem ser identificados:

    
- **Soft Block:** bloqueio realizado
    por software;

    
- **Hard Block:** bloqueio associado
    a mecanismos físicos ou condições reportadas
    pelo hardware.

Uma representação sintética de um controlador
bloqueado por software é apresentada a seguir.

```bash
0: hci0: Bluetooth

    Soft blocked: yes
    Hard blocked: no
```
Em um equipamento experimental autorizado,
a remoção do bloqueio poderá ocorrer mediante:

```bash
sudo rfkill unblock bluetooth
```
Posteriormente, deverá ser realizada nova consulta:

```bash
rfkill list bluetooth
```
O estado esperado corresponde a:

```bash
0: hci0: Bluetooth

    Soft blocked: no
    Hard blocked: no
```
Caso exista um bloqueio físico, a execução
do comando de desbloqueio por software
poderá não solucionar o problema.

#### Inicialização do monitoramento HCI

Antes da execução das operações de descoberta,
deverá ser iniciado o monitoramento do controlador.

```bash
mkdir -p Evidencias/Descoberta

sudo btmon \
  -i hci0 \
  -w Evidencias/Descoberta/descoberta.btsnoop
```
A aquisição deverá permanecer ativa durante
as operações de descoberta, permitindo
correlacionar os comandos administrativos
com os eventos produzidos pelo controlador.

#### Descoberta mediante bluetoothctl

A ferramenta bluetoothctl constitui a interface
principal de gerenciamento Bluetooth utilizada
nesta atividade.

Sua execução ocorre mediante:

```bash
bluetoothctl
```
Inicialmente, deverão ser consultadas as
informações do controlador.

```bash
list

show

devices
```
Caso o controlador esteja administrativamente
desativado, poderá ser habilitado no ambiente
experimental.

```bash
power on
```
A descoberta poderá ser iniciada mediante:

```bash
scan on
```
Após o período autorizado de monitoramento:

```bash
scan off

devices
```
Em versões compatíveis do BlueZ, a descoberta
também poderá ser direcionada para um
transporte específico.

```bash
scan le
```
Para Bluetooth Classic:

```bash
scan bredr
```
A disponibilidade dessas opções deverá
ser confirmada mediante o comando help.

#### Comparação com a ferramenta hcitool

Historicamente, a ferramenta hcitool foi
amplamente utilizada para gerenciamento
e descoberta de dispositivos Bluetooth.

Entre seus comandos tradicionais encontram-se:

```bash
hcitool dev

hcitool scan

sudo hcitool lescan
```
Entretanto, determinadas ferramentas
tradicionais do BlueZ encontram-se
descontinuadas ou podem não estar disponíveis
nas distribuições atuais.

Por esse motivo, a metodologia prioriza
bluetoothctl e btmgmt.

table[H]
\centering
\small
tabularx\textwidth|p3.5cm|X|X|
\hline

**Operação** &
**Ferramenta tradicional** &
**Alternativa atual** 

\hline

Listagem de controladores &
hcitool dev &
bluetoothctl list 

\hline

Descoberta Classic &
hcitool scan &
bluetoothctl scan bredr 

\hline

Descoberta BLE &
hcitool lescan &
bluetoothctl scan le 

\hline

Configuração do controlador &
hciconfig &
btmgmt e bluetoothctl 

\hline

Monitoramento HCI &
hcidump &
btmon 

\hline

tabularx
Comparação entre ferramentas tradicionais e atuais.
table

#### Inventário experimental de dispositivos

Para contextualização dos procedimentos,
foi definido um conjunto sintético de
dispositivos autorizados.

table[H]
\centering
\scriptsize
tabularx\textwidth|p2.4cm|p3.4cm|X|c|
\hline

**Identificação** &
**Endereço ilustrativo** &
**Tecnologia** &
**RSSI** 

\hline

BT-AUDIO-01 &
02:00:00:00:40:01 &
BR/EDR &
-42 dBm 

\hline

BT-HEADSET-01 &
02:00:00:00:40:02 &
BR/EDR &
-57 dBm 

\hline

BT-SENSOR-01 &
02:00:00:00:40:03 &
BLE &
-68 dBm 

\hline

BT-TRANSFER-01 &
02:00:00:00:40:04 &
BR/EDR &
-49 dBm 

\hline

BT-IOT-01 &
02:00:00:00:40:05 &
BLE &
-82 dBm 

\hline

tabularx
Inventário sintético dos dispositivos experimentais.
table

Os endereços, identificadores e valores de
RSSI apresentados foram definidos para
representação do cenário de diagnóstico.

Não correspondem a dispositivos identificados
durante uma descoberta física efetivamente
executada.

#### Análise da intensidade do sinal

O Received Signal Strength Indicator (RSSI)
constitui um indicador relacionado à
intensidade do sinal recebido.

Em condições comparáveis, valores menos
negativos normalmente representam sinais
recebidos com maior intensidade.

table[H]
\centering
\small
tabularx\textwidth|p3cm|X|
\hline

**RSSI aproximado** &
**Interpretação indicativa** 

\hline

-30 a -50 dBm &
Sinal relativamente intenso 

\hline

-50 a -70 dBm &
Sinal intermediário 

\hline

-70 a -85 dBm &
Sinal relativamente fraco 

\hline

Inferior a -85 dBm &
Possibilidade de comunicação instável 

\hline

tabularx
Faixas ilustrativas de interpretação do RSSI.
table

Essas faixas não constituem limites normativos
universais.

A interpretação depende da potência de
transmissão, sensibilidade do receptor,
antenas, obstáculos, interferência e
características do ambiente.

O modelo logarítmico de propagação pode
ser representado por:

equation
RSSI(d) =
RSSI(d_0) -
10n\log_10
\left(dd_0\right)
+ X_\sigma
equation

Em que:

    
- $d$ representa a distância;
    
- $d_0$ representa a distância de referência;
    
- $n$ representa o expoente de perda de percurso;
    
- $X_\sigma$ representa variações do ambiente.

O modelo permite compreender a relação
entre propagação e intensidade do sinal,
mas não permite determinar com precisão
a localização de um dispositivo utilizando
isoladamente uma leitura RSSI.

#### Análise dos eventos de descoberta

As capturas públicas selecionadas na
Atividade 3 serão reutilizadas como
fontes complementares.

```bash
bthci_cmd.opcode == 0x0401
```
O filtro identifica comandos Inquiry
do Bluetooth Classic.

Para identificação dos resultados:

```bash
bthci_evt.code == 0x02 ||
bthci_evt.code == 0x22 ||
bthci_evt.code == 0x2f
```
Os eventos relacionados à tecnologia
Bluetooth Low Energy poderão ser
investigados inicialmente mediante:

```bash
bthci_evt.code == 0x3e
```
Para capturas realizadas diretamente
na interface de radiofrequência BLE:

```bash
btle
```
A análise deverá considerar o
encapsulamento original da captura.

Filtros associados a eventos HCI
não necessariamente apresentarão
resultados em capturas aéreas.

#### Fluxo de diagnóstico da descoberta

center

minipage0.87\textwidth
\centering

**Início da investigação** 
[3mm]

$\downarrow$ 
[3mm]

Controlador identificado pelo sistema? 
[3mm]

Não: investigar hardware, driver e firmware. 
[3mm]

Sim $\downarrow$ 
[3mm]

Controlador bloqueado pelo rfkill? 
[3mm]

Sim: investigar o mecanismo de bloqueio. 
[3mm]

Não $\downarrow$ 
[3mm]

Serviço Bluetooth operacional? 
[3mm]

Não: investigar registros do serviço. 
[3mm]

Sim $\downarrow$ 
[3mm]

Descoberta iniciada corretamente? 
[3mm]

Não: investigar comandos e eventos HCI. 
[3mm]

Sim $\downarrow$ 
[3mm]

Dispositivo remoto visível? 
[3mm]

Não: avaliar modo de descoberta, sinal e transporte. 
[3mm]

Sim $\downarrow$ 
[3mm]

**Registrar dispositivo e prosseguir**

minipage

center

% ==================================================
% PAREAMENTO
% ==================================================

### bluetooth\_pairing.txt

#### Fundamentos do pareamento

O pareamento constitui um procedimento
destinado ao estabelecimento de uma
associação de segurança entre dispositivos
Bluetooth.

Durante esse processo, podem ser negociados
mecanismos de autenticação, parâmetros
criptográficos e informações necessárias
ao estabelecimento de comunicações protegidas.

O pareamento deverá ser diferenciado dos
conceitos de conexão, bonding e confiança
administrativa.

table[H]
\centering
\small
tabularx\textwidth|p3.2cm|X|
\hline

**Conceito** &
**Descrição** 

\hline

Connection &
Estabelecimento de um enlace de comunicação 

\hline

Pairing &
Procedimento de associação de segurança 

\hline

Bonding &
Armazenamento de informações de segurança
para conexões posteriores 

\hline

Authentication &
Verificação relacionada à identidade
ou posse de material de segurança 

\hline

Encryption &
Proteção criptográfica das informações
transmitidas pelo enlace 

\hline

Trust &
Política administrativa de confiança
aplicada pelo sistema operacional 

\hline

tabularx
Distinção entre os mecanismos de associação Bluetooth.
table

Um dispositivo conectado não está
necessariamente pareado.

Da mesma maneira, a existência de
um registro de pareamento não implica
a existência de uma conexão ativa.

#### Métodos de associação

Os métodos de associação dependem
das capacidades de entrada e saída
dos dispositivos e dos requisitos
de segurança negociados.

table[H]
\centering
\small
tabularx\textwidth|p3cm|X|X|
\hline

**Método** &
**Funcionamento** &
**Consideração de segurança** 

\hline

Just Works &
Associação com interação reduzida &
Não oferece autenticação contra MITM 

\hline

Passkey Entry &
Inserção ou confirmação de código &
Pode oferecer proteção autenticada
conforme o procedimento 

\hline

Numeric Comparison &
Comparação de valores exibidos &
Depende da confirmação correta
pelos participantes 

\hline

Out-of-Band &
Utilização de canal complementar &
Depende das propriedades de
segurança do canal utilizado 

\hline

tabularx
Métodos de associação Bluetooth.
table

A escolha do método não deverá ser
realizada exclusivamente com base
na conveniência operacional.

Deverão ser considerados os requisitos
de autenticação e as características
das informações protegidas.

#### Pareamento no Bluetooth Classic

Em implementações compatíveis com
Secure Simple Pairing, o processo
pode envolver mecanismos de negociação
de capacidades, autenticação e
estabelecimento de chaves.

As operações criptográficas podem
utilizar mecanismos de troca de chaves
baseados em curvas elípticas.

A versão do procedimento e os algoritmos
empregados dependem das capacidades
negociadas pelos dispositivos.

O fluxo conceitual pode ser representado
conforme:

center

minipage0.85\textwidth
\centering

**Dispositivo A e Dispositivo B** 
[3mm]

$\downarrow$ 
[3mm]

Estabelecimento da conexão 
[3mm]

$\downarrow$ 
[3mm]

Troca de capacidades de entrada e saída 
[3mm]

$\downarrow$ 
[3mm]

Seleção do método de associação 
[3mm]

$\downarrow$ 
[3mm]

Procedimento de autenticação 
[3mm]

$\downarrow$ 
[3mm]

Estabelecimento de material criptográfico 
[3mm]

$\downarrow$ 
[3mm]

Configuração da proteção do enlace 
[3mm]

$\downarrow$ 
[3mm]

**Comunicação autorizada**

minipage

center

#### Pareamento Bluetooth Low Energy

No Bluetooth Low Energy, os procedimentos
de pareamento são coordenados pelo
Security Manager Protocol.

A negociação pode contemplar:

    
- Capacidades de entrada e saída;
    
- Requisitos de autenticação;
    
- Suporte a Secure Connections;
    
- Tamanho máximo da chave;
    
- Requisitos de bonding;
    
- Distribuição de chaves;
    
- Informações de identidade.

Entre as mensagens relevantes do SMP
encontram-se:

table[H]
\centering
\small
tabularx\textwidth|c|p4cm|X|
\hline

**Opcode** &
**Mensagem** &
**Finalidade** 

\hline

0x01 &
Pairing Request &
Solicitação de pareamento 

\hline

0x02 &
Pairing Response &
Resposta à solicitação 

\hline

0x03 &
Pairing Confirm &
Confirmação criptográfica 

\hline

0x04 &
Pairing Random &
Informação aleatória do procedimento 

\hline

0x05 &
Pairing Failed &
Indicação de falha 

\hline

0x06 &
Encryption Information &
Distribuição de informação criptográfica,
quando aplicável 

\hline

0x08 &
Identity Information &
Informação relacionada à identidade 

\hline

0x09 &
Identity Address Information &
Endereço associado à identidade 

\hline

0x0B &
Security Request &
Solicitação de segurança 

\hline

0x0C &
Pairing Public Key &
Troca de chave pública em Secure Connections 

\hline

0x0D &
Pairing DHKey Check &
Verificação relacionada ao segredo compartilhado 

\hline

tabularx
Mensagens SMP relevantes para diagnóstico.
table

A sequência efetivamente observada depende
da modalidade de pareamento utilizada.

Nem todas as mensagens apresentadas
estarão presentes em uma mesma sessão.

#### Representação da troca de chaves

Em procedimentos que utilizam Elliptic
Curve Diffie--Hellman, cada participante
possui uma chave privada e uma chave
pública correspondente.

Considerando as chaves privadas
$d_A$ e $d_B$, e um ponto gerador $G$:

equation
Q_A = d_A G
equation

equation
Q_B = d_B G
equation

O segredo compartilhado pode ser
representado por:

equation
S_A = d_A Q_B
equation

equation
S_B = d_B Q_A
equation

Consequentemente:

equation
S_A = S_B = d_A d_B G
equation

Essa representação descreve o princípio
matemático da troca de chaves.

Os procedimentos Bluetooth empregam
funções adicionais de derivação,
confirmação e autenticação definidas
em suas especificações.

A simples utilização de uma troca
de chaves não garante autenticação
contra intermediários.

#### Preparação do procedimento autorizado

Para o cenário experimental, foi definido
o dispositivo fictício BT-HEADSET-01.

```bash
Device: BT-HEADSET-01

Address: 02:00:00:00:40:02

Transport: BR/EDR

Initial state:

    Connected: no
    Paired: no
    Trusted: no
```
O endereço apresentado constitui
um identificador ilustrativo.

Durante a execução física, deverá
ser substituído pelo endereço de
um dispositivo pertencente ao
ambiente autorizado.

#### Aquisição dos eventos de pareamento

Antes do início do procedimento,
deverá ser inicializada a captura.

```bash
mkdir -p Evidencias/Pareamento

sudo btmon \
  -i hci0 \
  -w Evidencias/Pareamento/pairing.btsnoop
```
A captura deverá permanecer ativa
durante o estabelecimento da conexão,
pareamento e validação dos serviços.

#### Execução do pareamento

A interface administrativa poderá
ser iniciada mediante:

```bash
bluetoothctl
```
Em seguida:

```bash
power on

agent KeyboardDisplay

default-agent

scan on
```
Após a identificação do dispositivo
autorizado:

```bash
scan off

info 02:00:00:00:40:02

pair 02:00:00:00:40:02
```
Eventuais solicitações de confirmação
deverão ser avaliadas pelos responsáveis
pelos dispositivos.

Após o pareamento, a conexão poderá
ser solicitada mediante:

```bash
connect 02:00:00:00:40:02

info 02:00:00:00:40:02
```
A configuração de confiança persistente
somente deverá ocorrer quando necessária
e expressamente autorizada.

```bash
trust 02:00:00:00:40:02
```
Dependendo da versão do BlueZ, o próprio
comando pair pode realizar operações
adicionais de conexão e confiança.

O estado efetivo deverá ser confirmado
mediante o comando info.

#### Resultado esperado do pareamento

Uma representação sintética do estado
esperado é apresentada a seguir.

```bash
Device 02:00:00:00:40:02

    Name: BT-HEADSET-01

    Paired: yes

    Bonded: yes

    Connected: yes

    ServicesResolved: yes
```
O estado Trusted dependerá da política
administrativa aplicada.

A representação não corresponde à saída
de um controlador físico efetivamente
examinado.

#### Eventos HCI associados ao pareamento

Os eventos do controlador permitem
investigar diferentes etapas do
procedimento.

table[H]
\centering
\small
tabularx\textwidth|c|p4cm|X|
\hline

**Código** &
**Evento** &
**Finalidade** 

\hline

0x06 &
Authentication Complete &
Resultado da autenticação 

\hline

0x08 &
Encryption Change &
Alteração do estado de criptografia 

\hline

0x16 &
PIN Code Request &
Solicitação de código PIN 

\hline

0x17 &
Link Key Request &
Solicitação de chave de enlace 

\hline

0x18 &
Link Key Notification &
Notificação de chave de enlace 

\hline

0x31 &
IO Capability Request &
Solicitação de capacidades de entrada e saída 

\hline

0x32 &
IO Capability Response &
Resposta de capacidades 

\hline

0x33 &
User Confirmation Request &
Solicitação de confirmação 

\hline

0x34 &
User Passkey Request &
Solicitação de passkey 

\hline

0x36 &
Simple Pairing Complete &
Resultado do Secure Simple Pairing 

\hline

tabularx
Eventos HCI relacionados ao pareamento Classic.
table

A análise deverá considerar os códigos
de resultado e a sequência temporal
dos eventos.

#### Filtros de investigação do pareamento

A identificação de eventos de autenticação
poderá utilizar:

```bash
bthci_evt.code == 0x06
```
Para eventos de conclusão do
Secure Simple Pairing:

```bash
bthci_evt.code == 0x36
```
Para alterações do estado de criptografia:

```bash
bthci_evt.code == 0x08
```
A investigação de pareamento BLE
poderá utilizar:

```bash
btsmp
```
Para identificação das solicitações
e respostas:

```bash
btsmp.opcode == 0x01 ||
btsmp.opcode == 0x02
```
Para identificação de falhas:

```bash
btsmp.opcode == 0x05
```
Os campos deverão ser validados
conforme a versão instalada do TShark.

#### Distinção entre autenticação e criptografia

A existência de uma conexão criptografada
não demonstra necessariamente que
o dispositivo remoto foi autenticado
mediante um método resistente a MITM.

Consequentemente, a análise deverá
considerar separadamente:

    
- Estabelecimento da conexão;
    
- Método de associação;
    
- Resultado da autenticação;
    
- Estado da criptografia;
    
- Requisitos de segurança do serviço;
    
- Política de autorização.

A investigação dessas propriedades
permite avaliar se a proteção aplicada
corresponde aos requisitos da aplicação.

% ==================================================
% FILTROS BLUETOOTH
% ==================================================

### bluetooth\_filtros.txt

#### Reutilização das fontes de evidências

As capturas selecionadas na Atividade 3
serão mantidas como fontes principais
para análise offline.

table[H]
\centering
\scriptsize
tabularx\textwidth|p1.5cm|X|X|
\hline

**ID** &
**Arquivo** &
**Origem** 

\hline

BT-EV01 &
btsnoop\_hci\_samsung\_1.log &
Meshers/pyshark-analyser 

\hline

BT-EV02 &
btsnoop\_hci\_samsung\_2.log &
Meshers/pyshark-analyser 

\hline

BT-EV03 &
btsnoop\_hci\_smartron.log &
Meshers/pyshark-analyser 

\hline

BT-EV04 &
ble\_referencia.pcap &
homewsn/bsniffhub 

\hline

BT-EV05 &
captura\_bluetooth.pcap &
Cópia de trabalho de BT-EV01 

\hline

BT-EV08 &
Capturas complementares &
Wireshark Sample Captures 

\hline

tabularx
Fontes de evidências reutilizadas na Atividade 4.
table

Os repositórios de referência correspondem a:

    
- <https://github.com/Meshers/pyshark-analyser>

    
- <https://github.com/homewsn/bsniffhub>

    
- <https://wiki.wireshark.org/Bluetooth>

A documentação das especificações será
complementada mediante consulta ao
Bluetooth SIG:

center
<https://www.bluetooth.com/specifications/>
center

A presença efetiva de cada perfil
deverá ser confirmada mediante
processamento das capturas.

#### Diferença entre filtros de captura e exibição

Os filtros de captura são empregados
durante a aquisição, determinando quais
informações serão registradas.

Os filtros de exibição são utilizados
durante a análise, selecionando quadros
que correspondam a determinadas condições.

table[H]
\centering
\small
tabularx\textwidth|p3.3cm|X|X|
\hline

**Característica** &
**Filtro de captura** &
**Filtro de exibição** 

\hline

Momento &
Aquisição &
Análise 

\hline

Finalidade &
Restringir informações coletadas &
Selecionar informações apresentadas 

\hline

Preservação &
Pode excluir evidências &
Não modifica o arquivo original 

\hline

Sintaxe &
Dependente da interface de captura &
Campos e protocolos do Wireshark 

\hline

Aplicação forense &
Exige planejamento prévio &
Permite investigação iterativa 

\hline

tabularx
Comparação entre filtros de captura e exibição.
table

A metodologia prioriza a preservação
das capturas originais e a aplicação
posterior de filtros de exibição.

#### Validação dos protocolos disponíveis

Antes da execução dos filtros,
deverão ser identificados os
dissectors disponibilizados.

```bash
tshark -G protocols \
  | grep -Ei \
  'bluetooth|avdtp|a2dp|hands.free|obex'
```
A consulta dos campos poderá ocorrer
mediante:

```bash
tshark -G fields \
  > campos_tshark.txt
```
A identificação da versão deverá
ser registrada.

```bash
tshark --version
```
A disponibilidade de determinados
campos pode variar entre versões
do Wireshark.

#### Filtros gerais de comunicação Bluetooth

table[H]
\centering
\small
tabularx\textwidth|p3.7cm|X|
\hline

**Filtro** &
**Finalidade** 

\hline

bluetooth &
Informações gerais Bluetooth 

\hline

bthci\_cmd &
Comandos HCI 

\hline

bthci\_evt &
Eventos HCI 

\hline

bthci\_acl &
Dados ACL 

\hline

btl2cap &
Comunicações L2CAP 

\hline

btrfcomm &
Comunicações RFCOMM 

\hline

btsdp &
Descoberta de serviços 

\hline

btatt &
Operações ATT 

\hline

btsmp &
Procedimentos de segurança BLE 

\hline

btle &
Comunicações da camada de enlace BLE 

\hline

tabularx
Filtros gerais para investigação Bluetooth.
table

#### Filtros especializados para A2DP

A investigação do perfil A2DP
deverá considerar tanto os
mecanismos de sinalização quanto
os dados multimídia.

O filtro inicial corresponde a:

```bash
bta2dp || btavdtp
```
A identificação de informações
relacionadas ao codec SBC poderá
utilizar:

```bash
sbc
```
Para identificação de todos os
quadros correspondentes:

```bash
tshark \
  -r captura_bluetooth.pcap \
  -Y "bta2dp || btavdtp || sbc" \
  -T fields \
  -E header=y \
  -E separator=, \
  -E quote=d \
  -e frame.number \
  -e frame.time_epoch \
  -e frame.len \
  -e frame.protocols \
  -e _ws.col.Info \
  > diagnostico_a2dp.csv
```
A investigação deverá procurar
operações relacionadas a:

    
- Discover;
    
- Get Capabilities;
    
- Set Configuration;
    
- Open;
    
- Start;
    
- Suspend;
    
- Close;
    
- Abort.

A ocorrência de uma solicitação
Start deverá ser correlacionada
com sua resposta e com a eventual
presença de dados multimídia.

#### Diagnóstico de falhas A2DP

table[H]
\centering
\small
tabularx\textwidth|p3.2cm|X|X|
\hline

**Sintoma** &
**Evidência procurada** &
**Possível causa** 

\hline

Áudio não iniciado &
Ausência de Start aceito &
Falha de configuração 

\hline

Áudio interrompido &
Suspend ou Abort &
Alteração de estado ou falha de sessão 

\hline

Codec indisponível &
Rejeição de Set Configuration &
Incompatibilidade de capacidades 

\hline

Dispositivo conectado sem áudio &
Ausência de transporte multimídia &
Perfil incorreto ou roteamento de áudio 

\hline

Interrupções frequentes &
Desconexões e erros correlacionados &
Instabilidade do enlace 

\hline

tabularx
Indicadores de diagnóstico do perfil A2DP.
table

A investigação de problemas relacionados
à qualidade do áudio poderá exigir
informações complementares do sistema
de áudio e da camada física.

#### Filtros especializados para HFP

A investigação do perfil Hands-Free
deverá considerar a sinalização
transportada por RFCOMM e os canais
síncronos associados ao áudio.

```bash
bthfp || btrfcomm || bthci_sco
```
A presença de RFCOMM ou SCO não
constitui confirmação isolada
da utilização do perfil HFP.

A análise deverá identificar
comandos e estados compatíveis
com o perfil.

```bash
btrfcomm && frame contains "AT+BRSF"
```
```bash
btrfcomm && frame contains "AT+CIND"
```
```bash
btrfcomm && frame contains "AT+CMER"
```
A investigação de mensagens de
erro poderá utilizar:

```bash
btrfcomm && frame contains "ERROR"
```
A correspondência textual deverá
ser confirmada mediante inspeção
do conteúdo e da sessão.

A palavra ERROR pode estar presente
em outros protocolos de aplicação
transportados por RFCOMM.

#### Diagnóstico de falhas HFP

table[H]
\centering
\small
tabularx\textwidth|p3.2cm|X|X|
\hline

**Sintoma** &
**Evidência procurada** &
**Possível causa** 

\hline

Microfone indisponível &
Perfil e canal de áudio &
Roteamento incorreto 

\hline

Falha na negociação &
Respostas ERROR &
Comandos incompatíveis 

\hline

Áudio de chamada ausente &
Ausência de SCO ou eSCO &
Falha no transporte de voz 

\hline

Chamadas interrompidas &
Desconexões e eventos HCI &
Instabilidade da conexão 

\hline

Codec de voz indisponível &
Negociação de capacidades &
Incompatibilidade entre dispositivos 

\hline

tabularx
Indicadores de diagnóstico do perfil HFP.
table

#### Filtros especializados para OBEX

A identificação de comunicações OBEX
deverá iniciar mediante:

```bash
obex
```
A descoberta dos serviços relacionados
poderá ser investigada mediante:

```bash
btsdp || obex
```
A extração dos quadros correspondentes
poderá ocorrer mediante:

```bash
tshark \
  -r captura_bluetooth.pcap \
  -Y "obex" \
  -V \
  > diagnostico_obex.txt
```
A investigação deverá considerar
as seguintes operações:

    
- CONNECT;
    
- PUT;
    
- GET;
    
- SETPATH;
    
- ABORT;
    
- DISCONNECT;
    
- Continue;
    
- Success.

A resposta final deverá ser
correlacionada à solicitação
correspondente.

Uma resposta Success relacionada
ao estabelecimento da sessão não
comprova necessariamente a conclusão
de uma transferência posterior.

#### Códigos de resposta OBEX

table[H]
\centering
\small
tabularx\textwidth|c|p3.5cm|X|
\hline

**Código** &
**Resposta** &
**Interpretação** 

\hline

0x90 &
Continue &
Operação deve prosseguir 

\hline

0xA0 &
Success &
Operação correspondente concluída 

\hline

0xC0 &
Bad Request &
Solicitação inválida 

\hline

0xC1 &
Unauthorized &
Autorização insuficiente 

\hline

0xC3 &
Forbidden &
Operação proibida 

\hline

0xC4 &
Not Found &
Objeto ou recurso indisponível 

\hline

0xCD &
Requested Entity Too Large &
Objeto superior ao limite aceito 

\hline

0xD0 &
Internal Server Error &
Falha interna do serviço 

\hline

0xD3 &
Service Unavailable &
Serviço indisponível 

\hline

tabularx
Respostas OBEX relevantes para diagnóstico.
table

#### Diagnóstico de falhas OBEX

table[H]
\centering
\small
tabularx\textwidth|p3cm|X|X|
\hline

**Sintoma** &
**Evidência procurada** &
**Possível causa** 

\hline

Transferência recusada &
Forbidden ou Unauthorized &
Política de autorização 

\hline

Objeto indisponível &
Not Found &
Recurso inexistente 

\hline

Transferência incompleta &
Ausência de conclusão &
Interrupção da sessão 

\hline

Arquivo muito grande &
Requested Entity Too Large &
Limitação do serviço 

\hline

Serviço indisponível &
Service Unavailable &
Falha ou desativação do serviço 

\hline

tabularx
Indicadores de diagnóstico de transferências OBEX.
table

#### Automatização da aplicação dos filtros

Foi especificado um script destinado
à aplicação automatizada dos filtros
sobre as capturas selecionadas.

aplicar\_filtros.py

```bash
import csv
import subprocess

from pathlib import Path

INPUT = Path("/trabalho")
OUTPUT = Path("/analise/atividade4")

OUTPUT.mkdir(
    parents=True,
    exist_ok=True
)

FILTERS = 

    "hci_commands":
        "bthci_cmd",

    "hci_events":
        "bthci_evt",

    "l2cap":
        "btl2cap",

    "rfcomm":
        "btrfcomm",

    "sdp":
        "btsdp",

    "a2dp":
        "bta2dp || btavdtp",

    "hfp":
        "bthfp",

    "hfp_candidates":
        "btrfcomm || bthci_sco",

    "obex":
        "obex",

    "att":
        "btatt",

    "smp":
        "btsmp",

    "authentication_failure":
        "bthci_evt.code == 0x06 && "
        "bthci_evt.status == 0x05",

    "connection_timeout":
        "bthci_evt.code == 0x05 && "
        "bthci_evt.reason == 0x08",

    "smp_failure":
        "btsmp.opcode == 0x05"

def execute(command):

    return subprocess.run(
        command,
        capture_output=True,
        text=True,
        check=False
    )

captures = sorted(

    list(INPUT.glob("*.pcap")) +

    list(INPUT.glob("*.pcapng"))

)

summary = []

for capture in captures:

    directory = OUTPUT / capture.stem

    directory.mkdir(exist_ok=True)

    for name, display_filter in FILTERS.items():

        result = execute([

            "tshark",

            "-r", str(capture),

            "-Y", display_filter,

            "-T", "fields",

            "-e", "frame.number",

            "-e", "frame.time_epoch",

            "-e", "frame.protocols",

            "-e", "_ws.col.Info"

        ])

        if result.returncode != 0:

            status = "ERROR"

            count = ""

            error_file = directory / (
                name + ".error.txt"
            )

            error_file.write_text(
                result.stderr,
                encoding="utf-8"
            )

        else:

            status = "OK"

            count = len(
                result.stdout.splitlines()
            )

            output_file = directory / (
                name + ".tsv"
            )

            output_file.write_text(
                result.stdout,
                encoding="utf-8"
            )

        summary.append(

            "capture": capture.name,

            "filter": name,

            "expression": display_filter,

            "frames": count,

            "status": status

        )

with (OUTPUT / "resumo_filtros.csv").open(

    "w",

    encoding="utf-8",

    newline=""

) as stream:

    writer = csv.DictWriter(

        stream,

        fieldnames=[

            "capture",

            "filter",

            "expression",

            "frames",

            "status"

        ]

    )

    writer.writeheader()

    writer.writerows(summary)

print("Processamento finalizado.")
```
O script diferencia filtros executados
corretamente sem correspondências
daqueles que apresentaram erros.

Essa distinção evita interpretar
um filtro incompatível como
ausência de determinado protocolo.

% ==================================================
% DIAGNOSTICO E RESOLUCAO
% ==================================================

### bluetooth\_diagnostico.txt

#### Metodologia de diagnóstico

O diagnóstico foi organizado mediante
uma abordagem progressiva, iniciando
pelos componentes físicos e avançando
até os protocolos de aplicação.

center

minipage0.88\textwidth
\centering

**Camada 1 -- Hardware** 
[2mm]

Controlador, antena e interface física 
[3mm]

$\downarrow$ 
[3mm]

**Camada 2 -- Sistema operacional** 
[2mm]

Driver, firmware, kernel e rfkill 
[3mm]

$\downarrow$ 
[3mm]

**Camada 3 -- Serviço Bluetooth** 
[2mm]

BlueZ, bluetoothd e D-Bus 
[3mm]

$\downarrow$ 
[3mm]

**Camada 4 -- Controlador** 
[2mm]

Comandos e eventos HCI 
[3mm]

$\downarrow$ 
[3mm]

**Camada 5 -- Segurança** 
[2mm]

Pareamento, autenticação e criptografia 
[3mm]

$\downarrow$ 
[3mm]

**Camada 6 -- Protocolos** 
[2mm]

L2CAP, RFCOMM, SDP e ATT 
[3mm]

$\downarrow$ 
[3mm]

**Camada 7 -- Aplicação** 
[2mm]

A2DP, HFP, OBEX e serviços GATT 
[3mm]

$\downarrow$ 
[3mm]

**Validação da comunicação**

minipage

center

A classificação por camadas permite
reduzir o espaço de investigação
e identificar o componente
responsável pela falha.

#### Classificação dos incidentes experimentais

Foram definidos seis cenários sintéticos
de falha para avaliação da metodologia.

table[H]
\centering
\small
tabularx\textwidth|p1.7cm|X|p2.8cm|
\hline

**ID** &
**Anomalia** &
**Camada principal** 

\hline

BT-INC01 &
Controlador Bluetooth indisponível &
Sistema operacional 

\hline

BT-INC02 &
Falhas consecutivas de autenticação &
Segurança 

\hline

BT-INC03 &
Desconexões recorrentes &
Enlace 

\hline

BT-INC04 &
Dispositivo conectado sem reprodução de áudio &
A2DP 

\hline

BT-INC05 &
Microfone indisponível &
HFP 

\hline

BT-INC06 &
Transferência de objeto recusada &
OBEX 

\hline

tabularx
Incidentes sintéticos utilizados na metodologia.
table

Os incidentes representam condições
controladas de referência.

Sua presença nas capturas públicas
não deverá ser presumida.

% --------------------------------------------------
% INCIDENTE 01
% --------------------------------------------------

#### BT-INC01 -- Controlador indisponível

Descrição da anomalia

O sistema operacional reconhece
a presença do adaptador Bluetooth,
porém a interface administrativa
não consegue iniciar a descoberta.

Investigação

```bash
lsusb

rfkill list bluetooth

bluetoothctl list

sudo btmgmt info

journalctl -k -b | grep -i bluetooth
```
No cenário sintético, foi definida
a seguinte condição inicial:

```bash
Controller: hci0

Soft blocked: yes

Hard blocked: no

Powered: no
```
A condição indica que o controlador
está administrativamente bloqueado.

Causa provável

Bloqueio por software realizado
mediante o subsistema rfkill.

Medida corretiva

Após preservação do estado inicial:

```bash
sudo rfkill unblock bluetooth

bluetoothctl power on
```
Caso o serviço esteja indisponível,
seu estado deverá ser investigado
antes de eventual inicialização.

```bash
systemctl status bluetooth

sudo systemctl start bluetooth
```
Validação

```bash
rfkill list bluetooth

bluetoothctl show

bluetoothctl scan on
```
O resultado esperado corresponde
à disponibilidade do controlador
e à inicialização da descoberta.

% --------------------------------------------------
% INCIDENTE 02
% --------------------------------------------------

#### BT-INC02 -- Falhas de autenticação

Descrição da anomalia

O dispositivo remoto é identificado
durante a descoberta, porém apresenta
falhas consecutivas durante a
autenticação.

Esse cenário reutiliza a sequência
sintética definida na Atividade 3.

Evidências investigadas

```bash
bthci_evt.code == 0x06 &&
bthci_evt.status == 0x05
```
Complementarmente:

```bash
btsmp.opcode == 0x05
```
Linha temporal inicial

table[H]
\centering
\small
tabularx\textwidth|c|X|c|
\hline

**Tempo** &
**Evento** &
**Resultado** 

\hline

0 s &
Estabelecimento da conexão &
Sucesso 

\hline

1 s &
Autenticação &
0x05 

\hline

2 s &
Desconexão &
Encerrada 

\hline

5 s &
Nova conexão &
Sucesso 

\hline

6 s &
Autenticação &
0x05 

\hline

7 s &
Desconexão &
Encerrada 

\hline

10 s &
Terceira conexão &
Sucesso 

\hline

11 s &
Autenticação &
0x05 

\hline

12 s &
Desconexão &
Encerrada 

\hline

tabularx
Sequência sintética anterior à intervenção.
table

Hipóteses investigadas

    
- Informações de pareamento inconsistentes;
    
- Chaves de enlace desatualizadas;
    
- Alteração de configuração do dispositivo remoto;
    
- Incompatibilidade de requisitos de segurança;
    
- Falha na confirmação do usuário.

Preservação do estado anterior

Antes da aplicação de qualquer
medida corretiva, deverão ser
preservados os registros disponíveis.

```bash
bluetoothctl info 02:00:00:00:40:02 \
  > estado_antes.txt

journalctl -u bluetooth \
  --output=short-iso-precise \
  > bluetooth_antes.log
```
A remoção de um dispositivo
previamente associado altera
informações potencialmente
relevantes para investigação.

Por esse motivo, deverá ocorrer
somente após autorização e
preservação das evidências.

Medida corretiva proposta

No cenário experimental, considera-se
a hipótese de informações de
pareamento inconsistentes.

Após autorização, poderá ser realizado
novo pareamento.

```bash
bluetoothctl
```
```bash
disconnect 02:00:00:00:40:02

remove 02:00:00:00:40:02

scan on
```
O dispositivo remoto deverá ser
colocado em modo de pareamento
por seu responsável.

```bash
scan off

pair 02:00:00:00:40:02

connect 02:00:00:00:40:02

info 02:00:00:00:40:02
```
Validação esperada

table[H]
\centering
\small
tabularx\textwidth|c|X|c|
\hline

**Tempo** &
**Evento** &
**Resultado** 

\hline

0 s &
Estabelecimento da conexão &
0x00 

\hline

1 s &
Conclusão do pareamento &
0x00 

\hline

2 s &
Conclusão da autenticação &
0x00 

\hline

3 s &
Configuração de criptografia &
Sucesso 

\hline

4 s &
Resolução dos serviços &
Sucesso 

\hline

tabularx
Sequência esperada após correção do pareamento.
table

A sequência representa um resultado
esperado, cuja confirmação depende
da execução física do procedimento.

% --------------------------------------------------
% INCIDENTE 03
% --------------------------------------------------

#### BT-INC03 -- Desconexões recorrentes

Descrição da anomalia

O dispositivo BLE apresenta
conexões estabelecidas corretamente,
seguidas de encerramentos recorrentes.

Investigação

A identificação de eventos de
desconexão poderá utilizar:

```bash
bthci_evt.code == 0x05
```
Para eventos associados à expiração
do enlace:

```bash
bthci_evt.code == 0x05 &&
bthci_evt.reason == 0x08
```
O código 0x08 representa uma
condição de Connection Timeout.

Esse código não permite determinar
isoladamente a causa física da falha.

Parâmetros de conexão BLE

Entre os parâmetros relevantes
encontram-se:

    
- Connection Interval;
    
- Peripheral Latency;
    
- Supervision Timeout.

Para conexões LE convencionais,
o intervalo de conexão é
representado em unidades de
1,25 milissegundos.

equation
T_intervalo =
N_intervalo \times 1,25
\; ms
equation

O supervision timeout é representado
em unidades de 10 milissegundos.

equation
T_supervisao =
N_timeout \times 10
\; ms
equation

A relação entre os parâmetros
deverá respeitar as restrições
definidas pela especificação.

Para o modelo convencional:

equation
T_supervisao >
2(1+L)T_intervalo,max
equation

Em que $L$ representa a latência
configurada.

Cenário experimental

table[H]
\centering
\small
tabularx\textwidth|p4cm|X|X|
\hline

**Parâmetro** &
**Condição inicial** &
**Condição de referência** 

\hline

RSSI &
-82 dBm &
-58 dBm 

\hline

Intervalo de conexão &
50 ms &
50 ms 

\hline

Latência &
4 &
4 

\hline

Supervision timeout &
2000 ms &
2000 ms 

\hline

Desconexões em 5 minutos &
8 &
0 esperadas 

\hline

tabularx
Cenário sintético de instabilidade do enlace.
table

Os parâmetros apresentados foram
definidos para contextualização
do procedimento.

Hipóteses investigadas

    
- Atenuação excessiva do sinal;
    
- Obstáculos físicos;
    
- Interferência na faixa de 2,4 GHz;
    
- Problemas de alimentação;
    
- Incompatibilidade de firmware;
    
- Parâmetros inadequados de conexão.

Medidas corretivas

As medidas propostas compreendem:

    
- Redução da distância entre os dispositivos;
    
- Remoção de obstáculos, quando possível;
    
- Verificação da alimentação elétrica;
    
- Avaliação de interferências;
    
- Atualização autorizada de firmware;
    
- Reavaliação dos parâmetros de conexão.

A alteração de parâmetros deverá
respeitar as capacidades do
dispositivo e da aplicação.

Validação

O enlace deverá ser monitorado
durante um intervalo controlado,
mantendo condições comparáveis
às da avaliação inicial.

A ausência de desconexões durante
o intervalo de teste constitui
evidência de estabilidade naquele
período, não garantia permanente
de ausência de falhas.

% --------------------------------------------------
% INCIDENTE 04
% --------------------------------------------------

#### BT-INC04 -- Falha de reprodução A2DP

Descrição da anomalia

O dispositivo de áudio apresenta
estado Connected, porém não
reproduz o fluxo multimídia.

Investigação dos protocolos

```bash
bta2dp || btavdtp
```
A análise deverá procurar a
negociação de capacidades,
configuração de codec e
estabelecimento do transporte.

Investigação do sistema de áudio

Em sistemas que utilizam PipeWire
e WirePlumber, poderão ser
consultados os componentes
responsáveis pelo roteamento.

```bash
wpctl status

pactl list cards

pactl list sinks

systemctl --user status pipewire

systemctl --user status wireplumber
```
A presença de uma conexão Bluetooth
não garante que o dispositivo
tenha sido selecionado como
destino do áudio.

Sequência sintética da falha

```bash
AVDTP Discover

AVDTP Get Capabilities

AVDTP Set Configuration

AVDTP Reject

Media Transport: Not Established
```
A sequência representa uma condição
hipotética de incompatibilidade
durante a configuração do fluxo.

Causa provável

Incompatibilidade entre os parâmetros
de áudio solicitados e as capacidades
do dispositivo remoto.

Alternativamente, o problema pode
estar associado à seleção incorreta
do perfil no sistema operacional.

Medida corretiva

Inicialmente, deverão ser identificados
os perfis disponibilizados.

```bash
pactl list cards
```
A seleção de um perfil A2DP poderá
ser realizada utilizando o nome
exato apresentado pelo sistema.

```bash
pactl set-card-profile \
  NOME_DA_PLACA \
  PERFIL_A2DP_DISPONIVEL
```
O destino do áudio poderá ser
selecionado mediante:

```bash
wpctl status

wpctl set-default ID_DO_DESTINO
```
Os identificadores deverão ser
substituídos pelos valores
efetivamente disponibilizados.

Validação esperada

```bash
AVDTP Discover

AVDTP Get Capabilities

AVDTP Set Configuration: Accept

AVDTP Open: Accept

AVDTP Start: Accept

Media Transport: Active
```
A confirmação deverá incluir
a reprodução efetiva de um
arquivo de áudio de teste
autorizado.

% --------------------------------------------------
% INCIDENTE 05
% --------------------------------------------------

#### BT-INC05 -- Microfone indisponível

Descrição da anomalia

O dispositivo Bluetooth reproduz
áudio corretamente, porém o
microfone não está disponível
para aplicações de comunicação.

Investigação

```bash
wpctl status

pactl list cards

pactl list sources
```
A análise dos protocolos deverá
considerar:

```bash
bthfp || btrfcomm || bthci_sco
```
Causa provável

O dispositivo encontra-se
configurado em um perfil A2DP
destinado à reprodução de áudio.

Em configurações convencionais,
o perfil A2DP não disponibiliza
o canal bidirecional de voz
esperado por aplicações de
telefonia.

A utilização do microfone
pode exigir a seleção de
um perfil HFP compatível.

Medida corretiva

Os perfis disponíveis deverão
ser identificados mediante:

```bash
pactl list cards
```
A seleção deverá utilizar
o identificador correspondente
ao perfil de telefonia.

```bash
pactl set-card-profile \
  NOME_DA_PLACA \
  PERFIL_HFP_DISPONIVEL
```
Em seguida:

```bash
wpctl status

wpctl set-default ID_DO_MICROFONE
```
A disponibilidade de perfis
depende do dispositivo, do
sistema de áudio e dos
componentes instalados.

Validação esperada

    
- Perfil de telefonia selecionado;
    
- Microfone identificado pelo sistema;
    
- Canal de áudio bidirecional disponível;
    
- Aplicação autorizada capaz de utilizar
    o dispositivo;
    
- Ausência de falhas durante o teste.

A alteração para HFP pode reduzir
a qualidade da reprodução
em comparação com A2DP,
dependendo dos codecs utilizados.

Essa condição pode representar
uma característica operacional
esperada, não uma falha.

% --------------------------------------------------
% INCIDENTE 06
% --------------------------------------------------

#### BT-INC06 -- Transferência OBEX recusada

Descrição da anomalia

Dois dispositivos autorizados
estabelecem uma conexão Bluetooth,
porém a transferência de um
arquivo de teste é recusada.

Investigação

```bash
obex
```
A análise deverá identificar
a solicitação de transferência
e a resposta correspondente.

Sequência sintética inicial

```bash
OBEX CONNECT

OBEX Success

OBEX PUT

Name: evidencia_teste.txt

OBEX Forbidden
```
A resposta Forbidden indica
que a operação solicitada
foi proibida pelo serviço.

Não demonstra necessariamente
falha do protocolo.

Hipóteses investigadas

    
- Transferência não autorizada;
    
- Serviço de recepção desativado;
    
- Política de segurança do dispositivo;
    
- Permissões insuficientes;
    
- Diretório de destino indisponível;
    
- Limitação do perfil implementado.

Preparação do arquivo de teste

Para evitar a utilização de
informações pessoais, deverá
ser criado um arquivo sintético.

```bash
mkdir -p Evidencias/OBEX

printf '%s\n' \
  "Arquivo autorizado para teste Bluetooth." \
  > Evidencias/OBEX/evidencia_teste.txt

sha256sum \
  Evidencias/OBEX/evidencia_teste.txt
```
Verificação do serviço

Em ambientes Linux compatíveis,
poderá ser investigada a
disponibilidade do serviço OBEX.

```bash
systemctl --user status obex

journalctl --user -u obex
```
A existência e o nome da unidade
dependem da distribuição e
da implementação instalada.

Medida corretiva

O responsável pelo dispositivo
receptor deverá confirmar se
a transferência é permitida
pela política de segurança.

Quando autorizada, deverá ser
habilitado o serviço de recepção
apropriado, mantendo a confirmação
do destinatário.

Não deverão ser desativados
mecanismos de autorização
apenas para obter uma resposta
de sucesso.

Validação esperada

```bash
OBEX CONNECT

OBEX Success

OBEX PUT

Name: evidencia_teste.txt

OBEX Continue

OBEX PUT Final

End of Body

OBEX Success

OBEX DISCONNECT
```
Após o recebimento, deverá
ser calculado o hash do
arquivo no dispositivo
de destino.

equation
H_origem =
SHA256(E_origem)
equation

equation
H_destino =
SHA256(E_destino)
equation

A condição esperada para
integridade binária corresponde a:

equation
H_origem =
H_destino
equation

A igualdade entre os hashes
permite confirmar que os arquivos
comparados apresentam o mesmo
conteúdo binário, dentro das
propriedades da função utilizada.

% --------------------------------------------------
% AUTOMATIZACAO DO DIAGNOSTICO
% --------------------------------------------------

#### Automatização da identificação de anomalias

Foi especificado um mecanismo
de análise destinado à identificação
de eventos de interesse presentes
nas capturas Bluetooth.

A classificação considera:

    
- Falhas de autenticação;
    
- Falhas de pareamento BLE;
    
- Desconexões por timeout;
    
- Respostas de erro ATT;
    
- Repetição temporal de falhas.

diagnosticar\_bluetooth.py

```bash
import json
import subprocess

from pathlib import Path
from decimal import Decimal

CAPTURE = Path(
    "/trabalho/captura_bluetooth.pcap"
)

OUTPUT = Path(
    "/analise/atividade4"
)

OUTPUT.mkdir(
    parents=True,
    exist_ok=True
)

RULES = [

    
        "id": "BT-RULE-01",

        "name": "Authentication Failure",

        "filter":
            "bthci_evt.code == 0x06 && "
            "bthci_evt.status == 0x05",

        "priority": "medium"
    ,

    
        "id": "BT-RULE-02",

        "name": "Connection Timeout",

        "filter":
            "bthci_evt.code == 0x05 && "
            "bthci_evt.reason == 0x08",

        "priority": "medium"
    ,

    
        "id": "BT-RULE-03",

        "name": "SMP Pairing Failed",

        "filter":
            "btsmp.opcode == 0x05",

        "priority": "medium"
    ,

    
        "id": "BT-RULE-04",

        "name": "ATT Error Response",

        "filter":
            "btatt.opcode == 0x01",

        "priority": "low"
    

]

def extract(display_filter):

    command = [

        "tshark",

        "-r", str(CAPTURE),

        "-Y", display_filter,

        "-T", "fields",

        "-E", "occurrence=f",

        "-e", "frame.number",

        "-e", "frame.time_epoch",

        "-e", "_ws.col.Info"

    ]

    result = subprocess.run(

        command,

        capture_output=True,

        text=True,

        check=False

    )

    if result.returncode != 0:

        return 

            "status": "error",

            "message": result.stderr,

            "events": []

        

    events = []

    for line in result.stdout.splitlines():

        fields = line.split("\t", 2)

        if len(fields) < 2:

            continue

        events.append(

            "frame": fields[0],

            "timestamp": fields[1],

            "description":
                fields[2]
                if len(fields) > 2
                else ""

        )

    return 

        "status": "ok",

        "events": events

    

def temporal_clusters(

    events,

    threshold=3,

    window_seconds=30

):

    ordered = sorted(

        events,

        key=lambda item:
            Decimal(item["timestamp"])

    )

    clusters = []

    left = 0

    for right in range(len(ordered)):

        current = Decimal(
            ordered[right]["timestamp"]
        )

        while left < right:

            first = Decimal(
                ordered[left]["timestamp"]
            )

            if current - first <= window_seconds:

                break

            left += 1

        count = right - left + 1

        if count >= threshold:

            clusters.append(

                "first_frame":
                    ordered[left]["frame"],

                "last_frame":
                    ordered[right]["frame"],

                "event_count": count,

                "window_seconds":
                    window_seconds,

                "requires_correlation": True

            )

    return clusters

report = 

    "capture": CAPTURE.name,

    "rules": [],

    "findings": [],

    "temporal_candidates": []

for rule in RULES:

    result = extract(rule["filter"])

    events = result["events"]

    report["rules"].append(

        "id": rule["id"],

        "status": result["status"],

        "matches":
            len(events)
            if result["status"] == "ok"
            else None,

        "error": result.get("message")

    )

    for event in events:

        report["findings"].append(

            "rule": rule["id"],

            "name": rule["name"],

            "priority": rule["priority"],

            **event

        )

    if rule["id"] == "BT-RULE-01":

        report["temporal_candidates"] = (
            temporal_clusters(events)
        )

destination = OUTPUT / (
    "diagnostico_automatizado.json"
)

destination.write_text(

    json.dumps(

        report,

        indent=2,

        ensure_ascii=False

    ),

    encoding="utf-8"

)

print(
    json.dumps(
        report,
        indent=2
    )
)
```
O mecanismo utiliza um limite
experimental de três eventos
em uma janela de 30 segundos.

Esse limite não corresponde
a uma definição normativa
de ataque Bluetooth.

Sua finalidade consiste em
selecionar conjuntos de eventos
que mereçam investigação adicional.

A correlação temporal deverá
ser complementada pela associação
dos eventos aos dispositivos e
handles de conexão correspondentes.

#### Avaliação quantitativa das medidas corretivas

Para contextualização da avaliação,
foram definidos indicadores
sintéticos anteriores e posteriores
às intervenções propostas.

table[H]
\centering
\scriptsize
tabularx\textwidth|p1.7cm|X|c|c|
\hline

**Incidente** &
**Indicador** &
**Antes** &
**Meta após correção** 

\hline

BT-INC01 &
Descobertas concluídas em 5 testes &
0 &
5 

\hline

BT-INC02 &
Falhas em 10 autenticações &
10 &
0 

\hline

BT-INC03 &
Desconexões em 5 minutos &
8 &
0 

\hline

BT-INC04 &
Reproduções concluídas em 5 testes &
0 &
5 

\hline

BT-INC05 &
Testes de microfone concluídos &
0 &
5 

\hline

BT-INC06 &
Transferências concluídas em 5 testes &
0 &
5 

\hline

tabularx
Indicadores sintéticos e metas de validação.
table

A redução percentual de falhas
pode ser calculada mediante:

equation
R =

F_antes -
F_depois

F_antes

\times 100
equation

Considerando o cenário de
autenticação:

equation
R =
10-010
\times 100 = 100\%
equation

Para o cenário de desconexões:

equation
R =
8-08
\times 100 = 100\%
equation

Esses valores representam as
metas definidas para o cenário
experimental, não resultados
medidos em equipamentos físicos.

#### Indicadores de sucesso operacional

A taxa de sucesso poderá ser
calculada mediante:

equation
T_sucesso =

N_operacoes\ bem\ sucedidas

N_operacoes\ realizadas

\times 100
equation

A taxa de falha corresponde a:

equation
T_falha =

N_operacoes\ com\ falha

N_operacoes\ realizadas

\times 100
equation

Considerando operações classificadas
exclusivamente como sucesso ou falha:

equation
T_sucesso +
T_falha = 100\%
equation

Os indicadores deverão ser
calculados separadamente para
cada procedimento.

% ==================================================
% FERRAMENTA ESPECIALIZADA
% ==================================================

### bluetooth\_ferramenta\_especializada.txt

#### Seleção da ferramenta especializada

Para complementar a investigação
realizada mediante BlueZ, btmon
e Wireshark, foi selecionada a
plataforma Ubertooth One.

O Ubertooth One constitui uma
plataforma aberta destinada à
experimentação e monitoramento
de comunicações na faixa de
2,4 GHz.

Sua utilização permite complementar
a perspectiva disponibilizada
pelas capturas realizadas na
interface HCI.

A documentação de referência
encontra-se disponível em:

center
<https://github.com/greatscottgadgets/ubertooth>
center

Complementarmente:

center
<https://greatscottgadgets.com/ubertoothone/>
center

A utilização da ferramenta deverá
ser restrita a dispositivos e
ambientes autorizados.

#### Arquitetura da plataforma

A plataforma Ubertooth One
integra componentes responsáveis
pela recepção de sinais de
radiofrequência, processamento
e comunicação com o computador
responsável pela análise.

table[H]
\centering
\small
tabularx\textwidth|p3.5cm|X|
\hline

**Componente** &
**Responsabilidade** 

\hline

Antena &
Recepção e transmissão de sinais
na faixa de operação 

\hline

Transceptor &
Processamento de sinais de radiofrequência 

\hline

Microcontrolador &
Execução do firmware e controle
das operações 

\hline

Interface USB &
Comunicação com o computador 

\hline

Firmware &
Implementação das funcionalidades
disponibilizadas pelo equipamento 

\hline

Ferramentas de host &
Configuração, aquisição e
processamento das informações 

\hline

tabularx
Componentes funcionais do Ubertooth One.
table

#### Arquitetura de aquisição complementar

center

minipage0.88\textwidth
\centering

**Dispositivo Bluetooth A** 
[3mm]

$\updownarrow$ 
[3mm]

Comunicação por radiofrequência 
[3mm]

$\updownarrow$ 
[3mm]

**Dispositivo Bluetooth B** 
[5mm]

\hrule

4mm

**Monitoramento complementar** 
[3mm]

Antena do Ubertooth One 
[3mm]

$\downarrow$ 
[3mm]

Transceptor e firmware 
[3mm]

$\downarrow$ 
[3mm]

Interface USB 
[3mm]

$\downarrow$ 
[3mm]

Ferramentas Ubertooth 
[3mm]

$\downarrow$ 
[3mm]

Arquivo de captura 
[3mm]

$\downarrow$ 
[3mm]

Wireshark e TShark 
[3mm]

$\downarrow$ 
[3mm]

**Correlação com a captura HCI**

minipage

center

A utilização de dois pontos
de aquisição permite comparar
informações administrativas
do controlador com informações
observáveis na interface de
radiofrequência.

#### Comparação entre ferramentas

table[H]
\centering
\scriptsize
tabularx\textwidth|p2.5cm|X|X|X|
\hline

**Critério** &
**btmon** &
**Ubertooth One** &
**Wireshark** 

\hline

Categoria &
Monitor HCI &
Hardware especializado &
Analisador de protocolos 

\hline

Ponto de observação &
Host/controlador &
Radiofrequência &
Arquivo ou interface compatível 

\hline

Comandos HCI &
Disponíveis &
Não observados diretamente &
Conforme a captura 

\hline

Advertising BLE &
Conforme eventos HCI &
Conforme capacidades de captura &
Conforme a captura 

\hline

Hardware adicional &
Controlador Bluetooth &
Ubertooth One &
Não para análise offline 

\hline

Análise detalhada &
Eventos Bluetooth &
Informações de rádio &
Dissecação de protocolos 

\hline

tabularx
Comparação entre ferramentas de investigação.
table

#### Instalação das ferramentas

Em distribuições que disponibilizam
os pacotes correspondentes, a
instalação poderá ocorrer mediante:

```bash
sudo apt update

sudo apt install -y \
  ubertooth \
  libbtbb-dev \
  wireshark \
  tshark
```
A disponibilidade deverá ser
confirmada mediante:

```bash
apt-cache policy ubertooth

apt-cache policy libbtbb-dev
```
Caso os pacotes não estejam
disponíveis, deverá ser utilizada
a documentação oficial do projeto.

A versão do firmware deverá
ser compatível com as ferramentas
instaladas no computador.

#### Identificação do equipamento

Após conexão do equipamento
à interface USB:

```bash
lsusb

ubertooth-util -h
```
A consulta das informações
de versão poderá utilizar,
quando suportado:

```bash
ubertooth-util -v
```
A disponibilidade dos comandos
deverá ser confirmada na
documentação da versão instalada.

#### Monitoramento do ambiente de radiofrequência

A ferramenta ubertooth-specan
permite investigar informações
relacionadas à atividade na
faixa de operação.

```bash
ubertooth-specan -h
```
Em uma instalação compatível:

```bash
ubertooth-specan
```
O monitoramento deverá ocorrer
em ambiente experimental controlado.

A presença de atividade na
faixa de 2,4 GHz não permite
identificar automaticamente
sua origem como Bluetooth.

Outras tecnologias podem
utilizar a mesma faixa.

#### Captura Bluetooth Low Energy

A ferramenta ubertooth-btle
disponibiliza funcionalidades
relacionadas à observação
de comunicações BLE.

Inicialmente, deverão ser
consultadas as opções disponíveis.

```bash
ubertooth-btle -h
```
Para versões que disponibilizam
o modo de acompanhamento de
conexões e saída PCAPNG mediante
as opções correspondentes,
poderá ser utilizado:

```bash
mkdir -p Evidencias/Ubertooth

sudo ubertooth-btle \
  -f \
  -c Evidencias/Ubertooth/captura_ble.pcapng
```
A sintaxe deverá ser confirmada
na ajuda da versão instalada
antes da execução.

A captura deverá ser limitada
a um ambiente isolado contendo
dispositivos de teste autorizados.

A capacidade de acompanhar
uma conexão depende das
características do enlace,
do firmware e das limitações
do equipamento.

#### Captura simultânea mediante btmon

Para permitir a correlação
entre os pontos de observação,
deverá ser realizada uma
captura HCI complementar.

```bash
sudo btmon \
  -i hci0 \
  -w Evidencias/Ubertooth/captura_hci.btsnoop
```
Os horários dos computadores
envolvidos deverão ser
sincronizados e registrados.

```bash
timedatectl status

date -u +%FT%TZ
```
A precisão temporal deverá
ser considerada durante
a comparação dos eventos.

#### Análise das capturas produzidas

A identificação dos metadados
deverá ocorrer mediante:

```bash
capinfos \
  Evidencias/Ubertooth/captura_ble.pcapng

capinfos \
  Evidencias/Ubertooth/captura_hci.btsnoop
```
A análise da captura aérea
poderá utilizar:

```bash
tshark \
  -r Evidencias/Ubertooth/captura_ble.pcapng \
  -Y "btle" \
  -V
```
A análise dos eventos HCI:

```bash
tshark \
  -r Evidencias/Ubertooth/captura_hci.btsnoop \
  -Y "bthci_evt || bthci_cmd" \
  -V
```
A investigação deverá preservar
a distinção entre os tipos
de encapsulamento.

#### Correlação temporal entre capturas

Considerando dois pontos de
observação, a diferença temporal
entre eventos correspondentes
pode ser representada por:

equation
\Delta t =
t_radio -
t_HCI
equation

A diferença observada pode
ser influenciada por:

    
- Processamento do controlador;
    
- Latência da interface USB;
    
- Precisão dos relógios;
    
- Bufferização das ferramentas;
    
- Processamento do firmware;
    
- Resolução dos timestamps.

A diferença não deverá ser
interpretada automaticamente
como latência exclusiva da
comunicação Bluetooth.

#### Exemplo de correlação experimental

table[H]
\centering
\scriptsize
tabularx\textwidth|p3.3cm|X|X|
\hline

**Evento** &
**Perspectiva HCI** &
**Perspectiva aérea** 

\hline

Descoberta BLE &
LE Advertising Report &
Advertising PDU 

\hline

Conexão &
LE Connection Complete &
Procedimento de iniciação do enlace 

\hline

Segurança &
Eventos HCI e mensagens SMP &
Mensagens de segurança observáveis 

\hline

Transferência &
ACL e protocolos superiores &
PDUs da camada de enlace 

\hline

Desconexão &
Disconnection Complete &
Procedimento de encerramento,
quando capturado 

\hline

tabularx
Correspondências conceituais entre pontos de aquisição.
table

A correspondência não é
necessariamente individual
entre quadros.

Um evento HCI pode representar
o resultado de múltiplas
operações realizadas pelo
controlador.

#### Limitações da ferramenta especializada

A utilização do Ubertooth One
apresenta limitações que
deverão ser consideradas.

    
- A captura não garante observação
    integral de todos os canais;

    
- Determinadas conexões podem
    não ser acompanhadas integralmente;

    
- A criptografia pode impedir
    a interpretação do conteúdo;

    
- O equipamento não oferece
    cobertura universal de todas
    as funcionalidades Bluetooth modernas;

    
- A interferência pode comprometer
    a qualidade da aquisição;

    
- A compatibilidade depende
    das versões de firmware e software;

    
- A ausência de um quadro na
    captura não comprova sua inexistência
    na comunicação original.

A ferramenta deverá ser utilizada
como complemento aos registros
HCI, e não como substituição
integral das demais evidências.

#### Alternativa para análise sem hardware físico

Na indisponibilidade do
Ubertooth One, a metodologia
permite analisar capturas
BLE previamente disponibilizadas.

Nesse contexto, será mantida
a utilização do repositório:

center
<https://github.com/homewsn/bsniffhub>
center

As capturas poderão ser
investigadas mediante Wireshark
e TShark.

```bash
capinfos ble_referencia.pcap

tshark \
  -r ble_referencia.pcap \
  -q -z io,phs

tshark \
  -r ble_referencia.pcap \
  -Y "btle || btatt || btsmp" \
  -V
```
A análise offline constitui
uma alternativa para investigação
dos protocolos registrados.

Entretanto, não comprova a
execução física de uma captura
com o Ubertooth One.

O encapsulamento e a procedência
do arquivo deverão ser verificados
antes de atribuí-lo a determinada
ferramenta de aquisição.

% ==================================================
% PRESERVACAO E CONSOLIDACAO
% ==================================================

#### Preservação das evidências da Atividade 4

A preservação deverá manter
os princípios estabelecidos
nas atividades anteriores.

Cada arquivo deverá possuir
identificação, procedência,
data de aquisição e hash.

table[H]
\centering
\scriptsize
tabularx\textwidth|p1.6cm|X|X|
\hline

**ID** &
**Artefato** &
**Finalidade** 

\hline

BT4-EV01 &
descoberta.btsnoop &
Registro da descoberta física 

\hline

BT4-EV02 &
pairing.btsnoop &
Registro do pareamento autorizado 

\hline

BT4-EV03 &
resumo\_filtros.csv &
Consolidação dos filtros 

\hline

BT4-EV04 &
diagnostico\_automatizado.json &
Eventos de interesse identificados 

\hline

BT4-EV05 &
captura\_ble.pcapng &
Aquisição especializada, quando realizada 

\hline

BT4-EV06 &
captura\_hci.btsnoop &
Aquisição HCI complementar 

\hline

BT4-EV07 &
estado\_antes.txt &
Estado anterior à intervenção 

\hline

BT4-EV08 &
estado\_depois.txt &
Estado posterior à intervenção 

\hline

BT4-EV09 &
evidencia\_teste.txt &
Objeto de transferência autorizado 

\hline

BT4-EV10 &
SHA256SUMS &
Manifesto de integridade 

\hline

tabularx
Inventário previsto das evidências da Atividade 4.
table

#### Geração do manifesto de integridade

Após a produção dos arquivos,
deverá ser gerado o manifesto
de integridade.

```bash
cd Atividade_4

find Evidencias \
  -type f \
  ! -name SHA256SUMS \
  -print0 \
  | sort -z \
  | xargs -0 sha256sum \
  > SHA256SUMS
```
A verificação posterior deverá
ocorrer mediante:

```bash
sha256sum -c SHA256SUMS
```
Os hashes deverão ser calculados
sobre os arquivos efetivamente
produzidos.

Não deverão ser atribuídos
valores criptográficos fictícios
às evidências.

#### Estrutura final dos artefatos

A organização dos arquivos
da Atividade 4 foi definida
conforme a estrutura a seguir.

```bash
Atividade_4/
|
|-- Documentacao/
|   |
|   |-- bluetooth_descoberta.txt
|   |-- bluetooth_pairing.txt
|   |-- bluetooth_filtros.txt
|   |-- bluetooth_diagnostico.txt
|   |-- bluetooth_ferramenta_especializada.txt
|   |-- flag_atividade4.txt
|
|-- Laboratorio/
|   |
|   |-- Dockerfile
|   |-- aplicar_filtros.py
|   |-- diagnosticar_bluetooth.py
|   |-- executar_analise.sh
|
|-- Evidencias/
|   |
|   |-- Descoberta/
|   |   |-- descoberta.btsnoop
|   |
|   |-- Pareamento/
|   |   |-- pairing.btsnoop
|   |   |-- estado_antes.txt
|   |   |-- estado_depois.txt
|   |
|   |-- Analise/
|   |   |-- resumo_filtros.csv
|   |   |-- diagnostico_a2dp.csv
|   |   |-- diagnostico_hfp.txt
|   |   |-- diagnostico_obex.txt
|   |   |-- diagnostico_automatizado.json
|   |
|   |-- OBEX/
|   |   |-- evidencia_teste.txt
|   |
|   |-- Ubertooth/
|       |-- captura_ble.pcapng
|       |-- captura_hci.btsnoop
|
|-- SHA256SUMS
|
|-- README.md
```
Os arquivos dependentes de
hardware físico somente deverão
ser incluídos como evidências
experimentais após sua aquisição.

As capturas públicas reutilizadas
permanecerão armazenadas na
estrutura da Atividade 3,
evitando duplicação desnecessária
dos arquivos originais.

% ==================================================
% CONSOLIDACAO DO DIAGNOSTICO
% ==================================================

#### Consolidação das medidas corretivas

table[H]
\centering
\scriptsize
tabularx\textwidth|p1.6cm|X|X|X|
\hline

**ID** &
**Anomalia** &
**Medida corretiva** &
**Critério de validação** 

\hline

BT-INC01 &
Controlador indisponível &
Verificação de bloqueios e serviço &
Descoberta operacional 

\hline

BT-INC02 &
Falhas de autenticação &
Revisão autorizada do pareamento &
Autenticação concluída 

\hline

BT-INC03 &
Desconexões recorrentes &
Avaliação de sinal e enlace &
Conexão estável no teste 

\hline

BT-INC04 &
Ausência de áudio &
Revisão de perfil e codec &
Reprodução concluída 

\hline

BT-INC05 &
Microfone indisponível &
Seleção de perfil de telefonia &
Áudio bidirecional disponível 

\hline

BT-INC06 &
Transferência recusada &
Revisão da autorização OBEX &
Transferência íntegra 

\hline

tabularx
Consolidação dos diagnósticos e medidas propostas.
table

A metodologia permite relacionar
os sintomas apresentados pelos
dispositivos às diferentes
camadas da arquitetura Bluetooth.

A resolução deverá ser considerada
confirmada somente quando os
critérios de validação forem
atendidos durante a execução
dos procedimentos correspondentes.

% ==================================================
% FLAG
% ==================================================

### flag\_atividade4.txt

A expressão estabelecida pelo
enunciado representa o objetivo
documental da Atividade 4.

center

minipage0.88\textwidth

\centering

**FLAG -- ATIVIDADE 4**

0.4cm

Comunicações Bluetooth diagnosticadas

e falhas resolvidas

minipage

center

O arquivo flag\_atividade4.txt
deverá conter exclusivamente
a expressão solicitada, em
uma única linha.

```bash
Comunicações Bluetooth diagnosticadas e falhas resolvidas
```
A flag constitui o marcador
textual definido pelo enunciado.

A comprovação experimental
das medidas corretivas deverá
ser acompanhada pelos registros
de execução, capturas e
resultados de validação.

## new.tex
