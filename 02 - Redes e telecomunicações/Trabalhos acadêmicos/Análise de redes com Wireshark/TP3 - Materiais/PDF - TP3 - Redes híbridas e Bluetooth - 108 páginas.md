---
tipo: pdf-convertido
titulo_original: Análise Técnica Wireshark - TP3
arquivo_origem: 99 - Anexos/Análise_Técnica_de_Redes_e_Reconstrução_de_Ataques_com_Wireshark___TP3.pdf
sha256_pdf: 63736922ef771d296f04c2a3a29049d0955b2b3d5cb3ebe51c4d8586e5a0cf8f
paginas: 108
texto_extraido_caracteres: 188695
areas_relacionadas:
- area/blue-team-e-operacoes-de-seguranca
tags:
- area/redes-e-telecomunicacoes
- tipo/pdf-convertido
- origem/anexo
- tecnologia/wireshark
- estudo/pdf
- tema/analise-de-trafego
- tema/redes-sem-fio
ocr: não necessário para texto digital
cobertura_conteudo: completa
responsavel: gds_area_02
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Reconciliar a indicação de 108 páginas nos metadados com os rótulos de 107 páginas ao final da extração.
papel_estudo: pdf
disciplina: Análise de redes com Wireshark
etapa: TP3
pratica_relacionada: gds-02-8338115970
trabalho_relacionado: 02 - Redes e telecomunicações/Trabalhos acadêmicos/Análise de redes com Wireshark/TP3 - Redes híbridas e conexões Bluetooth.md
temas_anteriores:
- tema/seguranca-de-redes
- tema/forense
- tema/dfir
- tema/seguranca-web
areas_importadas:
- area/redes-e-telecomunicacoes
areas_de_origem:
- 15 - Blue Team e operações de segurança
area_principal: 02 - Redes e telecomunicações
ordem_etapa: 30
---
# PDF - TP3 - Redes híbridas e Bluetooth - 108 páginas

[[00 - Início e mapas/Faculdade/Disciplina - Análise de redes com Wireshark|Análise de redes com Wireshark]]  ·  [[02 - Redes e telecomunicações/Trabalhos acadêmicos/Análise de redes com Wireshark/TP3 - Redes híbridas e conexões Bluetooth|Trabalho]]  ·  [[02 - Redes e telecomunicações/Trabalhos acadêmicos/Análise de redes com Wireshark/TP3 - Materiais/Mapa mental - TP3 - PDF - Redes híbridas e Bluetooth - 108 páginas|Mapa do PDF]]

**PDF original:** [[99 - Anexos/Análise_Técnica_de_Redes_e_Reconstrução_de_Ataques_com_Wireshark___TP3.pdf]]  
**Páginas:** 108 · **SHA-256:** `63736922ef771d296f04c2a3a29049d0955b2b3d5cb3ebe51c4d8586e5a0cf8f`  
**Área principal:** [[02 - Redes e telecomunicações/Mapa - Redes e telecomunicações|Redes e telecomunicações]]


## Índice do PDF

- Ambientes Virtualizados e Cloud: AWS e Hypervisors (p. 2)
  - forense_tradicional_vs_cloud.txt (p. 2)
  - metodos_captura_aws.txt (p. 6)
  - hypervisors_captura.txt (p. 12)
  - artefatos_virtualizados.txt (p. 16)
  - aws_traffic_mirroring.txt (p. 21)
  - flag_atividade1.txt (p. 48)
- Captura em Cloud-Native: GCP, Docker e Kubernetes (p. 49)
  - docker_captura.txt (p. 49)
  - kubernetes_captura.txt (p. 69)
  - gcp_captura_metodologia.txt (p. 82)
  - container_logs_analise.txt (p. 90)
  - comparativo_cloud_captura.md (p. 102)
  - flag_atividade2.txt (p. 108)

## Conteúdo convertido

### Página 1

INSTITUTO INFNET

                             Segurança da Informação





TRABALHO PRÁTICO 03

Análise Técnica de Redes e Reconstru-
ção de Ataques com Wireshark



Ambientes Virtualizados, Cloud-Native e Comunicações Bluetooth

Aquisição, preservação e análise de evidências digitais em infraestruturas virtualizadas, computação
em nuvem, containers e comunicações sem fio.





                TECNOLOGIAS INVESTIGADAS

                     AWS • GCP • Hypervisors
                            Docker • Kubernetes • Bluetooth
                             Wireshark • TShark • tcpdump





Discente          Gabriel Domingues Silva

Turma           26E4-3

Docente           Prof. Fabriano Domingues

Avaliação         Trabalho Prático 3 – TP3





                                 2026

### Página 2

Instituto Infnet                                                            Análise Wireshark – TP3


Sumário

1  Ambientes Virtualizados e Cloud: AWS e Hypervisors                       1

    1.1  forense_tradicional_vs_cloud.txt .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .   1

    1.2  metodos_captura_aws.txt .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .   5

    1.3  hypervisors_captura.txt  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  11

    1.4  artefatos_virtualizados.txt .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  15

    1.5  aws_traffic_mirroring.txt  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  20

    1.6  flag_atividade1.txt  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  47


2  Captura em Cloud-Native: GCP, Docker e Kubernetes                      48

    2.1  docker_captura.txt .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  48

    2.2  kubernetes_captura.txt   .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  68

    2.3  gcp_captura_metodologia.txt .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  81

    2.4  container_logs_analise.txt .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  89

    2.5  comparativo_cloud_captura.md   .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  . 101

    2.6  flag_atividade2.txt  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  . 107


1  Ambientes Virtualizados e Cloud: AWS e Hypervisors

A presente atividade concentra-se na investigação de ambientes virtualizados e infraestruturas com-
putacionais em nuvem sob a perspectiva da forense computacional, considerando as particularidades
relacionadas à aquisição, preservação, identificação e análise de evidências digitais.

    O crescimento da utilização de infraestruturas virtualizadas, containers e serviços de compu-
tação em nuvem modificou significativamente os procedimentos tradicionais de investigação forense.
Diferentemente dos ambientes convencionais, nos quais o investigador frequentemente possui acesso
físico aos dispositivos, os ambientes em nuvem introduzem diferentes camadas de abstração, isola-
mento, gerenciamento e compartilhamento de recursos.

      Para o desenvolvimento da atividade, foi especificado um laboratório virtualizado baseado
em Docker, destinado à reprodução controlada de comunicações entre sistemas, à geração de tráfego,
à captura de pacotes e à representação dos mecanismos de observabilidade disponibilizados pela
Amazon Web Services (AWS).

      Os resultados numéricos e registros apresentados nesta atividade correspondem a um cenário
experimental simulado, elaborado para possibilitar a reprodução posterior dos procedimentos e a
geração dos respectivos artefatos digitais.


1.1  forense_tradicional_vs_cloud.txt

1.1.1  Forense computacional em ambientes tradicionais

A forense computacional tradicional caracteriza-se pela investigação de sistemas nos quais existe
acesso físico ou administrativo direto aos dispositivos envolvidos em determinado incidente de
segurança.



Gabriel Domingues Silva                   Turma 26E4-4                                     1 de 107

### Página 3

Instituto Infnet                                                            Análise Wireshark – TP3



       Nesse modelo, a aquisição de evidências pode envolver a análise de discos rígidos, unidades
SSD, memória RAM, interfaces de rede, sistemas operacionais e dispositivos de armazenamento
removíveis.

    A investigação normalmente compreende as seguintes etapas:


   1. Identificação dos dispositivos relevantes;

   2. Isolamento do ambiente investigado;

   3. Aquisição de dados voláteis;

   4. Aquisição de imagens forenses de armazenamento;

   5. Cálculo de hashes criptográficos;

   6. Preservação das evidências originais;

   7. Análise das cópias de trabalho;

   8. Reconstrução cronológica dos acontecimentos;

   9. Documentação dos resultados.


    A captura de tráfego pode ser realizada diretamente nas interfaces físicas ou mediante
recursos externos de monitoramento, tais como:


  • Portas SPAN configuradas em switches gerenciáveis;

  • Network TAPs;

  • Interfaces configuradas em modo promíscuo;

  • Sensores IDS e IPS;

  • Ferramentas como Wireshark, tcpdump e TShark.


     Uma das principais vantagens desse modelo consiste na possibilidade de controlar direta-
mente o processo de aquisição. Entretanto, intervenções inadequadas podem modificar o estado do
equipamento e comprometer a integridade das evidências.


1.1.2  Forense computacional em ambientes virtualizados

Em ambientes virtualizados, os sistemas operacionais são executados sobre uma camada de abstra-
ção denominada hypervisor.

       Essa camada permite que diferentes máquinas virtuais compartilhem recursos físicos, man-
tendo ambientes computacionais logicamente isolados.

    A investigação forense passa a considerar não somente os artefatos existentes no interior de
cada máquina virtual, mas também os artefatos produzidos pela própria infraestrutura de virtua-
lização.

       Entre os principais elementos de interesse encontram-se:



Gabriel Domingues Silva                   Turma 26E4-4                                     2 de 107

### Página 4

Instituto Infnet                                                            Análise Wireshark – TP3



  • Discos virtuais VMDK, VHDX e QCOW2;

  • Snapshots de máquinas virtuais;

  • Arquivos de configuração;

  • Logs do hypervisor;

  • Interfaces de rede virtuais;

  • Switches virtuais;

  • Estados de memória;

  • Registros de migração de máquinas virtuais;

  • Registros de criação, suspensão e exclusão de instâncias.


     Uma característica relevante desses ambientes corresponde à possibilidade de existência de
comunicações entre máquinas virtuais que não atravessam uma interface física de rede.

       Consequentemente, a captura realizada exclusivamente na interface física do servidor pode
não visualizar determinados fluxos internos.

       Esse comportamento exige que a instrumentação forense seja posicionada em pontos estra-
tégicos da infraestrutura virtual.


1.1.3  Forense computacional em ambientes cloud

A computação em nuvem acrescenta novas camadas de abstração, automação e gerenciamento à
infraestrutura virtualizada.

    Em ambientes como AWS, Google Cloud Platform e Microsoft Azure, o acesso direto ao
hardware físico normalmente não está disponível ao cliente.

    A investigação depende, portanto, dos mecanismos de observabilidade, interfaces de progra-
mação, serviços gerenciados e permissões disponibilizados pelo provedor.

     Na AWS, destacam-se os seguintes recursos:


  • Amazon EC2;

  • Amazon Elastic Block Store (EBS);

  • Amazon Virtual Private Cloud (VPC);

  • VPC Flow Logs;

  • VPC Traffic Mirroring;

  • Amazon CloudWatch;

  • AWS CloudTrail;

  • AWS Identity and Access Management (IAM);

  • Amazon Simple Storage Service (S3).


Gabriel Domingues Silva                   Turma 26E4-4                                     3 de 107

### Página 5

Instituto Infnet                                                            Análise Wireshark – TP3



    A utilização desses recursos permite investigar eventos relacionados à comunicação de rede,
alterações de infraestrutura, autenticação, modificações de permissões e atividades realizadas por
identidades humanas ou automatizadas.

       Entretanto, a aquisição depende das permissões concedidas, da configuração dos serviços de
auditoria, das políticas de retenção e das limitações técnicas impostas pelo provedor.


1.1.4  Comparação entre os ambientes


 Característica    Tradicional              Virtualizado           Cloud

 Acesso físico        Disponível em muitos ce-   Disponível ao administra-  Normalmente  restrito ao
                      nários                     dor do host                provedor

 Aquisição     de  Imagem física ou lógica     Cópia de disco virtual      Snapshots  e  exportações
 disco                                                                      autorizadas

 Aquisição de me-   Ferramentas locais         Guest ou hypervisor com-  Dependente  do  sistema
 mória                                             patível                    convidado e dos recursos
                                                                                 disponíveis

 Captura de rede    Interface  física, TAP ou   Interfaces e switches virtu-   Mirroring, agentes e regis-
              SPAN                          ais                           tros de fluxo

 Registro adminis-  Logs locais                Logs do hypervisor         CloudTrail e serviços equi-
  trativo                                                                         valentes

 Isolamento          Físico ou lógico           Máquinas virtuais          Contas, redes, identidades
                                                                              e instâncias

 Volatilidade        Variável                   Elevada                   Elevada em recursos efê-
                                                                    meros

 Cadeia de custó-   Controle direto            Dependência  da   plata-  Dependência  de  APIs,
 dia                                        forma                      permissões e auditoria

 Responsabilidade   Organização investigada    Organização e administra-   Responsabilidade compar-
                                              dor                          tilhada

                 Tabela 1: Comparação dos modelos de investigação forense.


1.1.5  Modelo de responsabilidade compartilhada

Nos ambientes em nuvem, a investigação também depende da divisão de responsabilidades entre o
provedor e o consumidor do serviço.

    O provedor mantém a responsabilidade pela infraestrutura física, enquanto o cliente possui
responsabilidades relacionadas aos recursos, dados e configurações sob seu controle.





Gabriel Domingues Silva                   Turma 26E4-4                                     4 de 107

### Página 6

Instituto Infnet                                                            Análise Wireshark – TP3



 Componente             Provedor                       Cliente EC2

 Segurança física               Responsável                  Sem controle direto

 Hardware físico               Responsável                  Sem controle direto

 Hypervisor gerenciado         Responsável                       Acesso restrito

 Sistema  operacional  convi-   Infraestrutura de suporte           Configuração e manutenção
 dado

 Aplicações                      Infraestrutura de suporte           Responsável

 Dados armazenados           Proteção da infraestrutura           Classificação e proteção dos dados

 Permissões IAM                Disponibilização do serviço         Gerenciamento das permissões

 Logs e evidências               Disponibilização de recursos         Configuração, coleta e preservação

             Tabela 2: Responsabilidade compartilhada em um cenário AWS EC2.


       Dessa forma, a investigação em nuvem exige conhecimentos adicionais relacionados à arqui-
tetura do provedor, gerenciamento de identidades, automação, APIs e governança de dados.


1.2  metodos_captura_aws.txt

A Amazon Web Services disponibiliza diferentes mecanismos de observabilidade que podem ser
empregados de forma complementar durante uma investigação forense.

       Esses mecanismos apresentam diferentes níveis de granularidade, permitindo desde a análise
de metadados de comunicação até a inspeção de pacotes individuais.


1.2.1 VPC Flow Logs

O VPC Flow Logs permite registrar informações relacionadas aos fluxos de comunicação associados
às interfaces de rede de uma VPC.

    A habilitação pode ocorrer em diferentes níveis:


  • Virtual Private Cloud;

  • Subnet;

  • Elastic Network Interface (ENI).


      Os registros representam informações agregadas sobre os fluxos observados, não constituindo
uma captura integral de pacotes.

       Entre os campos relevantes para a investigação encontram-se:





Gabriel Domingues Silva                   Turma 26E4-4                                     5 de 107

### Página 7

Instituto Infnet                                                            Análise Wireshark – TP3



 Campo                 Descrição

 version                   Versão do formato do registro

 account-id                 Identificador da conta AWS

 interface-id               Identificador da interface de rede

 srcaddr                  Endereço IP de origem

 dstaddr                  Endereço IP de destino

 srcport                  Porta de origem

 dstport                  Porta de destino

 protocol               Número do protocolo IP

 packets                  Quantidade de pacotes

 bytes                    Quantidade de bytes

 start                         Início do intervalo em Unix Timestamp

 end                        Final do intervalo em Unix Timestamp

 action                      Classificação ACCEPT ou REJECT

 log-status               Estado do registro produzido

                 Tabela 3: Principais campos dos registros VPC Flow Logs.


      Os identificadores numéricos dos protocolos permitem determinar a natureza do tráfego
registrado.


                               Identificador  Protocolo

                                    1        ICMP

                                    6        TCP

                                    17       UDP

                                    47       GRE

                                    50        ESP

                                    51       AH

                                    58       ICMPv6

                         Tabela 4: Identificadores de protocolos IP.


Configuração mediante AWS CLI A configuração de um Flow Log destinado ao CloudWatch
Logs pode ser realizada por meio do seguinte comando:


aws ec2 create-flow-logs \
  --resource-type VPC \
  --resource-ids "$VPC_ID" \
  --traffic-type ALL \
  --log-destination-type cloud-watch-logs \
  --log-group-name /forense/vpc-flow-logs \
  --deliver-logs-permission-arn "$ROLE_ARN" \
  --max-aggregation-interval 60


Gabriel Domingues Silva                   Turma 26E4-4                                     6 de 107

### Página 8

Instituto Infnet                                                            Análise Wireshark – TP3



    O comando pressupõe a existência de uma VPC autorizada, um grupo de logs e uma função
IAM com as permissões necessárias para publicação dos registros.

      Os parâmetros possuem as seguintes finalidades:

  • resource-type: define o tipo de recurso;

  • resource-ids: identifica a VPC monitorada;

  • traffic-type ALL: inclui tráfego aceito e rejeitado;

  • log-destination-type: define o destino dos logs;

  • log-group-name: identifica o grupo de armazenamento;

  • deliver-logs-permission-arn: especifica a função IAM;

  • max-aggregation-interval: define o intervalo máximo configurado de agregação dos regis-
      tros.


Resultados simulados  Para o cenário experimental, foram definidos três registros representati-
vos de comunicação.


 Origem                     Destino                     Porta   Proto.   Pacotes   Bytes    Ação

  10.10.0.10                          10.10.0.20                       8080   TCP           7      490  ACCEPT

  10.10.0.20                          10.10.0.10                       49152   TCP           6      864  ACCEPT

  10.10.0.10                          10.10.0.20                        22    TCP           3      180  REJECT

                      Tabela 5: Exemplo sintético de registros de fluxo.


      Os dois primeiros registros representam uma comunicação bidirecional com um servidor
HTTP disponibilizado na porta 8080.

    O terceiro registro representa uma tentativa de comunicação com a porta TCP 22 rejeitada
por um controle de rede hipotético.

    A rejeição isolada não constitui comprovação de comprometimento. Entretanto, a repetição
de eventos semelhantes pode justificar investigação adicional.

    A principal limitação do VPC Flow Logs consiste na ausência do conteúdo integral dos
pacotes.

       Consequentemente, não é possível reconstruir diretamente, somente a partir desses registros,
o conteúdo de uma requisição HTTP, um arquivo transferido ou o conteúdo transportado por uma
sessão de aplicação.

     Também existem categorias de tráfego que não são registradas, incluindo determinadas
comunicações com serviços de infraestrutura da própria AWS.


1.2.2 AWS Traffic Mirroring

O Traffic Mirroring corresponde a um mecanismo de replicação de tráfego associado às interfaces
de rede compatíveis da AWS.

      Seu funcionamento é semelhante, conceitualmente, ao espelhamento de portas realizado em
switches físicos.


Gabriel Domingues Silva                   Turma 26E4-4                                     7 de 107

### Página 9

Instituto Infnet                                                            Análise Wireshark – TP3



    A arquitetura é composta por quatro elementos fundamentais:


   1. Traffic Mirror Source: interface de origem cujo tráfego será monitorado;

   2. Traffic Mirror Target: recurso responsável pelo recebimento dos pacotes espelhados;

   3. Traffic Mirror Filter: conjunto de regras que determina quais comunicações serão copiadas;

   4. Traffic Mirror Session: associação entre origem, destino e filtro de monitoramento.


Encapsulamento VXLAN O tráfego selecionado é transportado mediante encapsulamento VX-
LAN, permitindo o encaminhamento da cópia dos pacotes ao coletor forense.

    O transporte utiliza a porta UDP 4789.

    A estrutura lógica de encapsulamento pode ser representada da seguinte maneira:


                               Ethernet externa

                                          ↓

                            Cabeçalho IP externo

                                          ↓

                    UDP – Porta 4789

                                          ↓

                          Cabeçalho VXLAN – VNI

                                          ↓

                        Quadro Ethernet interno

                                          ↓

                    IP e protocolo de transporte originais

                                          ↓

                           Dados da aplicação


    O cabeçalho externo permite o transporte da cópia até o destino configurado, enquanto a
estrutura interna preserva as informações da comunicação original selecionada.

    O identificador VNI permite distinguir redes ou sessões lógicas, entretanto não deve ser
utilizado isoladamente como mecanismo de autenticação ou atribuição de origem.


Aplicações forenses O Traffic Mirroring possibilita:


  • Reconstrução de sessões TCP;

  • Inspeção de protocolos de aplicação;

  • Identificação de comunicações anômalas;

  • Alimentação de sistemas IDS;


Gabriel Domingues Silva                   Turma 26E4-4                                     8 de 107

### Página 10

Instituto Infnet                                                            Análise Wireshark – TP3



  • Análise de transferências não criptografadas;

  • Investigação de movimentação lateral;

  • Correlação de eventos com registros administrativos;

  • Preservação de comunicações em arquivos PCAP.


       Entretanto, o espelhamento não elimina mecanismos criptográficos presentes nas comunica-
ções originais.

      Quando uma sessão utiliza TLS, o conteúdo da aplicação permanece criptografado, salvo
quando existem mecanismos adicionais e autorizados de obtenção das chaves ou registros de sessão.


1.2.3  Amazon CloudWatch

O Amazon CloudWatch corresponde a uma plataforma de monitoramento e observabilidade desti-
nada à centralização de logs, métricas, alarmes e indicadores operacionais.

       Diferentemente do Traffic Mirroring, o CloudWatch não constitui, por si só, um mecanismo
de captura integral de pacotes.

      Sua contribuição forense consiste principalmente na associação entre eventos de aplicação,
comportamento operacional e registros de segurança.

    A investigação pode utilizar:


  • CloudWatch Logs;

  • CloudWatch Logs Insights;

  • CloudWatch Metrics;

  • CloudWatch Alarms;

  • CloudWatch Agent.


    O agente unificado pode coletar registros produzidos pelo sistema operacional e pelas apli-
cações, desde que adequadamente configurado.


Exemplo de configuração do agente

{
  "agent": {
    "metrics_collection_interval": 60
  },
  "logs": {
    "logs_collected": {
      "files": {
        "collect_list": [
          {
            "file_path": "/var/log/auth.log",
            "log_group_name": "/forense/auth",


Gabriel Domingues Silva                   Turma 26E4-4                                     9 de 107

### Página 11

Instituto Infnet                                                            Análise Wireshark – TP3



            "log_stream_name": "{instance_id}"
          },
          {
            "file_path": "/var/log/nginx/access.log",
            "log_group_name": "/forense/nginx",
            "log_stream_name": "{instance_id}"
          }
        ]
      }
    }
  }
}

    O exemplo considera uma distribuição Linux que utiliza o arquivo /var/log/auth.log e
possui o servidor Nginx instalado.

       Diferentes distribuições podem utilizar arquivos alternativos ou armazenamento de eventos
mediante o systemd-journald.

    A configuração associa os arquivos locais a grupos de logs distintos, facilitando a correlação
temporal e a identificação da instância responsável por cada evento.


Consulta mediante CloudWatch Logs Insights A seguinte consulta pode ser aplicada a
registros de Flow Logs no formato padrão:


fields @timestamp, @message
| parse @message "* * * * * * * * * * * * * *"
  as version, accountId, interfaceId,
     srcAddr, dstAddr, srcPort, dstPort,
     protocol, packets, bytes,
     startTime, endTime, action, logStatus
| filter action = "REJECT"
| stats count(*) as registros by srcAddr, dstAddr, dstPort
| sort registros desc


    A consulta realiza as seguintes operações:


   1. Seleciona os registros existentes;

   2. Separa os campos conforme o formato padrão;

   3. Filtra os eventos classificados como REJECT;

   4. Agrupa os registros por origem, destino e porta;

   5. Ordena os resultados pela quantidade de registros.


    A quantidade de registros agregados não deve ser confundida com a quantidade de pacotes
individuais.




Gabriel Domingues Silva                   Turma 26E4-4                                    10 de 107

### Página 12

Instituto Infnet                                                            Análise Wireshark – TP3



1.2.4  Comparação dos mecanismos AWS


 Característica     Flow Logs                Traffic Mirroring      CloudWatch

 Dados coletados      Metadados de fluxo        Pacotes selecionados       Logs e métricas

 Payload           Não                  Quando  capturado,  su-  Dependente do log
                                                            jeito à criptografia

 Reconstrução TCP   Não diretamente            Possível               Não diretamente

  Identificação de re-   Sim, nos fluxos registra-   Limitada pelos pontos de  Mediante registros asso-
  jeições               dos                       captura                    ciados

 Geração de PCAP   Não                     Mediante coletor        Não nativamente

 Análise histórica     Sim                     Dependente da retenção   Sim

 Volume de armaze-   Relativamente menor      Potencialmente elevado     Variável
 namento

 Aplicação principal   Mapeamento de fluxos     Inspeção  de  comunica-   Correlação de eventos
                                                   ções

             Tabela 6: Comparação dos mecanismos de observabilidade da AWS.


A utilização conjunta desses mecanismos proporciona maior visibilidade investigativa do que sua
utilização isolada.


1.3  hypervisors_captura.txt

1.3.1  Conceito de hypervisor

O hypervisor corresponde à camada responsável pela criação, execução, gerenciamento e isolamento
de máquinas virtuais.

      Sua função consiste em intermediar a utilização dos recursos físicos entre diferentes sistemas
operacionais convidados.

       Entre os recursos virtualizados encontram-se:


  • Processadores;

  • Memória RAM;

  • Dispositivos de armazenamento;

  • Interfaces de rede;

  • Controladores de entrada e saída;

  • Dispositivos periféricos.


      Os hypervisors são tradicionalmente classificados em dois grupos principais.





Gabriel Domingues Silva                   Turma 26E4-4                                    11 de 107

### Página 13

Instituto Infnet                                                            Análise Wireshark – TP3



1.3.2  Hypervisor Tipo 1

Os hypervisors Tipo 1, também denominados bare-metal, são arquiteturas nas quais a camada
de virtualização opera diretamente sobre os recursos de hardware, sem depender de um sistema
operacional hospedeiro convencional para executar as máquinas virtuais.

       Entre os exemplos encontram-se:


  • VMware ESXi;

  • Microsoft Hyper-V;

  • Xen;

  • KVM, integrado ao kernel Linux.


      Embora o KVM utilize o kernel Linux, sua classificação como Tipo 1 decorre da integração
das funções de virtualização ao próprio kernel, com suporte de componentes em espaço de usuário.

    A arquitetura pode ser representada da seguinte forma:


                            Máquinas Virtuais

                 VM 1    VM 2    VM 3

                                          ↓

                              Hypervisor Tipo 1

                                          ↓

                            Hardware físico

       Essa arquitetura permite a implementação de mecanismos de monitoramento em switches
virtuais, interfaces virtuais e sistemas administrativos da infraestrutura.


1.3.3  Hypervisor Tipo 2

Os hypervisors Tipo 2 são executados como aplicações sobre um sistema operacional hospedeiro.

       Entre os exemplos encontram-se:


  • Oracle VirtualBox;

  • VMware Workstation;

  • VMware Fusion.


      Sua arquitetura pode ser representada por:





Gabriel Domingues Silva                   Turma 26E4-4                                    12 de 107

### Página 14

Instituto Infnet                                                            Análise Wireshark – TP3



                            Máquinas Virtuais

                                          ↓

                              Hypervisor Tipo 2

                                          ↓

                        Sistema Operacional Hospedeiro

                                          ↓

                            Hardware físico

       Nesse modelo, o processo de investigação também deve considerar os artefatos produzi-
dos pelo sistema operacional hospedeiro, incluindo processos, arquivos temporários, registros de
execução e interfaces de rede virtualizadas.


1.3.4  Impacto dos modos de rede na captura

Os modos de configuração da rede virtual influenciam diretamente a visibilidade disponível ao
investigador.


 Modo            Funcionamento                   Impacto forense

 NAT               Compartilhamento  de  conectividade  Pode exigir correlação entre endereços
                     mediante tradução de endereços           internos e traduzidos

 Bridge               Integração lógica da VM à rede externa   Facilita identificação do endereço da má-
                                                            quina virtual

 Host-only           Comunicação restrita ao host e às VMs   Exige monitoramento da interface vir-
                       associadas                                 tual correspondente

 Internal Network    Comunicação restrita ao segmento vir-  Pode não produzir tráfego na interface
                        tual configurado                               física

 Virtual Switch      Comutação de quadros entre interfaces   Permite instrumentação e espelhamento
                         virtuais                             quando suportados

               Tabela 7: Impacto dos modos de rede sobre a aquisição forense.


1.3.5  Análise de interfaces virtuais em Linux

Em sistemas Linux utilizados como hosts de virtualização, a identificação das interfaces pode ser
iniciada mediante os seguintes comandos:


ip -br address

ip -d link show

bridge link

bridge fdb show



Gabriel Domingues Silva                   Turma 26E4-4                                    13 de 107

### Página 15

Instituto Infnet                                                            Análise Wireshark – TP3



      Os comandos permitem identificar:


  • Interfaces físicas e virtuais;

  • Endereços IP associados;

  • Bridges existentes;

  • Interfaces vinculadas aos bridges;

  • Endereços MAC conhecidos pela tabela de encaminhamento.


    Em um ambiente KVM administrado pelo libvirt, também podem ser utilizados os seguintes
comandos:


virsh list --all

virsh net-list --all

virsh domiflist vm-forense

virsh domblklist vm-forense

virsh dumpxml vm-forense


    O comando domiflist identifica as interfaces associadas à máquina virtual, enquanto
domblklist permite identificar os dispositivos de armazenamento.
    O comando dumpxml disponibiliza a configuração da máquina virtual para análise adminis-
trativa e forense.


Exemplo de saída simulada

 Interface   Type      Source    Model    MAC
 -------------------------------------------------------
 vnet0       network   default   virtio   52:54:00:10:00:10
 vnet1       network   default   virtio   52:54:00:10:00:20

    A identificação da interface virtual permite selecionar um ponto de captura mais próximo
do sistema investigado.


sudo tcpdump -i vnet0 -nn -s 0 \
  -w captura_vm_forense.pcap


    O parâmetro -s 0 solicita a captura com o comprimento máximo disponibilizado pela fer-
ramenta, evitando a truncagem intencional dos pacotes pelo parâmetro de snapshot.





Gabriel Domingues Silva                   Turma 26E4-4                                    14 de 107

### Página 16

Instituto Infnet                                                            Análise Wireshark – TP3



1.3.6  Diferenças entre virtualização e containers

Embora os containers também empreguem mecanismos de isolamento, sua arquitetura apresenta
diferenças fundamentais em relação às máquinas virtuais.

    O Docker utiliza funcionalidades do kernel do sistema operacional, especialmente:

  • Namespaces;

  • Control Groups (cgroups);

  • Sistemas de arquivos em camadas;

  • Interfaces Ethernet virtuais (veth);

  • Bridges de rede;

  • Mecanismos de controle de capacidades.

      Os containers Linux normalmente compartilham o kernel do host Linux responsável por sua
execução.

    Em instalações Docker Desktop sobre outros sistemas operacionais, esse kernel pode estar
localizado em uma máquina virtual intermediária.

 Característica       Máquina virtual                  Container

 Kernel                  Próprio                             Compartilhado com o host Linux

 Isolamento              Virtualização de hardware             Isolamento de processos e recursos

 Armazenamento         Disco virtual                     Camadas de imagem e volumes

  Inicialização            Geralmente mais demorada            Geralmente mais rápida

 Artefatos                Discos, snapshots e memória           Imagens, volumes, logs e metadados

 Captura                  Interface virtual ou hypervisor         Namespace, veth ou bridge

                  Tabela 8: Diferenças entre máquinas virtuais e containers.


    O Docker foi selecionado como plataforma experimental para a reprodução do tráfego de
rede e da encapsulação VXLAN, mas não substitui integralmente a infraestrutura de virtualização
gerenciada da AWS.


1.4  artefatos_virtualizados.txt

Artefatos digitais correspondem a estruturas de dados capazes de preservar informações relevantes
para a identificação, reconstrução e contextualização de acontecimentos.

    Em ambientes virtualizados, esses artefatos estão distribuídos entre o sistema convidado, o
host, a infraestrutura de gerenciamento e os serviços de observabilidade.


1.4.1  Snapshots de máquinas virtuais

Snapshots representam estados preservados de determinados componentes de uma máquina virtual
ou volume de armazenamento.

      Dependendo da tecnologia e configuração, podem incluir:


Gabriel Domingues Silva                   Turma 26E4-4                                    15 de 107

### Página 17

Instituto Infnet                                                            Análise Wireshark – TP3



  • Estado dos discos virtuais;

  • Estado da memória RAM;

  • Configuração dos dispositivos virtuais;

  • Estado de execução da máquina virtual;

  • Metadados temporais.

     Nem todos os mecanismos de snapshot incluem memória RAM.

      Por exemplo, um snapshot de volume Amazon EBS preserva informações relacionadas ao
armazenamento em bloco, não correspondendo a uma imagem integral da memória da instância
EC2.


Criação de snapshot de volume EBS

aws ec2 create-snapshot \
  --volume-id "$VOLUME_ID" \
  --description "Aquisicao forense TP3" \
  --tag-specifications \
  ’ResourceType=snapshot,Tags=[
    {Key=Purpose,Value=Forensics},
    {Key=Case,Value=TP3-ATV1}
  ]’

    O procedimento registra uma descrição e identificadores associados à investigação.

    A criação de snapshots deve considerar a consistência do sistema de arquivos, a existência
de operações de escrita e a necessidade de preservar o estado operacional do sistema.

    Em sistemas que permanecem ativos, a aquisição pode corresponder a um estado consistente
em relação a falhas, sem necessariamente preservar a consistência lógica de todas as aplicações.


Metadados do snapshot

aws ec2 describe-snapshots \
  --snapshot-ids "$SNAPSHOT_ID" \
  --output json > snapshot_metadata.json

    O arquivo resultante pode conter informações como:

  • Identificador do snapshot;

  • Identificador do volume original;

  • Data e horário de criação;

  • Estado da operação;

  • Tamanho do volume;

  • Informações relacionadas à criptografia;

  • Identificação da conta proprietária.


Gabriel Domingues Silva                   Turma 26E4-4                                    16 de 107

### Página 18

Instituto Infnet                                                            Análise Wireshark – TP3



1.4.2  Logs do hypervisor

Os registros produzidos pelo hypervisor podem auxiliar na reconstrução da cronologia dos eventos
administrativos relacionados às máquinas virtuais.


 Plataforma        Artefato                           Finalidade

 VMware ESXi       vmkernel.log, hostd.log              Eventos de infraestrutura e gerencia-
                                                      mento

 KVM/libvirt         Journal do libvirt e logs QEMU         Execução e configuração de máquinas
                                                                      virtuais

 VirtualBox         VBox.log                             Eventos de execução e configuração

 Hyper-V          Windows Event Logs                   Eventos administrativos e operacionais

 AWS EC2           CloudTrail e eventos disponibilizados     Auditoria das ações acessíveis ao cliente

                  Tabela 9: Principais registros de ambientes virtualizados.


    Em um ambiente KVM/libvirt, os registros podem ser consultados por meio do seguinte
procedimento:


sudo journalctl -u libvirtd \
  --since "2026-12-01 14:00:00 UTC" \
  --until "2026-12-01 15:00:00 UTC" \
  --utc --no-pager


    Em instalações que utilizam serviços modularizados do libvirt, a consulta também pode
exigir a seleção de unidades como virtqemud.


1.4.3  Metadados de instâncias EC2

As instâncias EC2 possuem informações administrativas fundamentais para a atribuição de evidên-
cias.

       Entre os principais metadados encontram-se:


  • Instance ID;

  • Instance Type;

  • Amazon Machine Image (AMI);

  • Availability Zone;

  • Região geográfica;

  • Endereços IP;

  • Interfaces ENI;

  • Grupos de segurança;

  • Identificadores de volumes;


Gabriel Domingues Silva                   Turma 26E4-4                                    17 de 107

### Página 19

Instituto Infnet                                                            Análise Wireshark – TP3



  • Tags administrativas.


    A consulta pode ser realizada mediante uma identidade IAM autorizada:


aws ec2 describe-instances \
  --instance-ids "$INSTANCE_ID" \
  --output json > ec2_metadata.json


     Também é possível consultar informações selecionadas a partir do próprio sistema convidado
utilizando IMDSv2.


TOKEN=$(curl -fsS -X PUT \
  "http://169.254.169.254/latest/api/token" \
  -H "X-aws-ec2-metadata-token-ttl-seconds: 60")

curl -fsS \
  -H "X-aws-ec2-metadata-token: $TOKEN" \
  http://169.254.169.254/latest/dynamic/instance-identity/document

unset TOKEN


    O procedimento utiliza um token temporário para consultar o documento de identidade da
instância.

    A aquisição deve evitar a coleta desnecessária de credenciais temporárias, tokens de sessão
e outros segredos existentes nos serviços de metadados.


Representação sintética dos metadados

{
  "accountId": "000000000000",
  "instanceId": "i-00000000000000001",
  "instanceType": "m6i.large",
  "privateIp": "10.10.0.10",
  "region": "us-east-1",
  "availabilityZone": "us-east-1a",
  "architecture": "x86_64",
  "pendingTime": "2026-12-01T14:00:00Z"
}

      Os identificadores apresentados são fictícios e representam a estrutura de um documento de
identidade de instância.


1.4.4  Registros administrativos do CloudTrail

O AWS CloudTrail possibilita a investigação de determinadas ações executadas na infraestrutura
AWS.

       Entre os eventos relevantes para o cenário investigado encontram-se:


Gabriel Domingues Silva                   Turma 26E4-4                                    18 de 107

### Página 20

Instituto Infnet                                                            Análise Wireshark – TP3



  • RunInstances;

  • StopInstances;

  • TerminateInstances;

  • CreateSnapshot;

  • DeleteSnapshot;

  • CreateTrafficMirrorSession;

  • DeleteTrafficMirrorSession;

  • AuthorizeSecurityGroupIngress;

  • RevokeSecurityGroupIngress.


    A análise desses registros permite correlacionar alterações administrativas com os eventos
observados nas evidências de rede.


aws cloudtrail lookup-events \
  --lookup-attributes \
  AttributeKey=EventName,AttributeValue=CreateSnapshot \
  --start-time 2026-12-01T14:00:00Z \
  --end-time 2026-12-01T15:00:00Z \
  --output json > cloudtrail_snapshots.json


    A consulta considera eventos de gerenciamento disponíveis na região selecionada e está
sujeita às limitações de retenção e disponibilidade do serviço.


1.4.5  Artefatos específicos de containers

Complementarmente aos artefatos das máquinas virtuais, foram considerados os registros produzi-
dos pelo Docker.


docker ps -a --no-trunc

docker inspect ec2-source

docker network inspect cloud-forense

docker image ls --digests

docker logs --timestamps ec2-source

docker diff ec2-source


      Os comandos permitem identificar:




Gabriel Domingues Silva                   Turma 26E4-4                                    19 de 107

### Página 21

Instituto Infnet                                                            Análise Wireshark – TP3



  • Containers ativos e finalizados;

  • Configuração de execução;

  • Endereços IP e interfaces;

  • Imagens utilizadas;

  • Identificadores de conteúdo;

  • Logs de aplicação;

  • Alterações na camada gravável do container.


    O comando docker diff não substitui uma aquisição integral do sistema de arquivos, mas
pode auxiliar na identificação preliminar de arquivos adicionados, modificados ou removidos.


1.4.6  Classificação das evidências


 Artefato             Informações recuperáveis                            Volatilidade

 Memória RAM          Processos, conexões e estados de execução                Muito elevada

  Interfaces virtuais       Comunicações ativas                                    Elevada

 PCAP                  Pacotes adquiridos durante o monitoramento                Persistente  após
                                                                                       aquisição

 Logs de containers      Eventos de aplicação                                  Dependente   da
                                                                                    retenção

 Snapshots de disco      Conteúdo de armazenamento                                 Persistente    até
                                                                                     exclusão

 Flow Logs             Metadados de comunicação                             Dependente   da
                                                                                    retenção

 CloudTrail             Eventos administrativos                                Dependente   da
                                                                                     configuração

 Metadados EC2         Identidade e contexto da instância                           Variável

               Tabela 10: Classificação dos artefatos segundo sua volatilidade.


A priorização da aquisição deve considerar a volatilidade, a relevância investigativa e o impacto
operacional do procedimento aplicado.


1.5  aws_traffic_mirroring.txt

1.5.1  Planejamento do ambiente experimental

Para a reprodução dos mecanismos de espelhamento de tráfego, foi projetado um ambiente experi-
mental baseado em containers Docker conectados a uma rede virtual isolada.

    O ambiente utiliza três componentes:


   1. EC2 Source: representa a instância monitorada e realiza requisições HTTP;


Gabriel Domingues Silva                   Turma 26E4-4                                    20 de 107

### Página 22

Instituto Infnet                                                            Análise Wireshark – TP3



   2. Application Server:  representa um servidor de aplicação responsável por responder às
      requisições;

   3. Forensic Collector: representa o destino responsável pelo recebimento de pacotes encapsu-
      lados em VXLAN.



 Componente        Endereço IP      Responsabilidade

 ec2-source               10.10.0.10          Origem da comunicação monitorada

 application-server       10.10.0.20            Serviço HTTP TCP/8080

  forensic-collector        10.10.0.30           Recepção VXLAN UDP/4789

 Gateway Docker         10.10.0.1           Gateway lógico da rede

                    Tabela 11: Endereçamento do ambiente experimental.


1.5.2  Ferramentas utilizadas


 Ferramenta          Versão adotada    Finalidade

 Docker Engine           Estável disponível    Execução dos containers

 Docker Compose      V2 atualizada        Orquestração do laboratório

 Ubuntu                 24.04 LTS           Sistema base do laboratório

 Python                   3.12.x                Serviço HTTP e automação

 Scapy                  Versão estável       Encapsulamento de pacotes

 tcpdump               Versão do repositó-   Aquisição de tráfego
                              rio

 TShark                Versão do repositó-   Análise de protocolos
                              rio

 AWS CLI                2.x                  Configuração da infraestrutura AWS

 SHA-256             FIPS 180-4           Verificação de integridade

                    Tabela 12: Ferramentas previstas para o laboratório.


A utilização de versões efetivamente instaladas deverá ser confirmada durante a execução mediante
a extensão dos registros de inventário.

      Para garantir reprodutibilidade, as versões e os digests das imagens deverão ser fixados após
a construção do ambiente.





Gabriel Domingues Silva                   Turma 26E4-4                                    21 de 107

### Página 23

Instituto Infnet                                                            Análise Wireshark – TP3



1.5.3  Arquitetura lógica

                 Rede virtual cloud-forense – 10.10.0.0/24

                                    ec2-source
                                    10.10.0.10

                        ↕HTTP/TCP 8080 ↕

                                application-server
                                    10.10.0.20


                 Espelhamento da comunicação em ec2-source

                                          ↓

                     Encapsulamento VXLAN – VNI 100

                         ↓UDP 4789

                                forensic-collector
                                    10.10.0.30

                                          ↓

                            captura_aws_mirroring.pcap

                                          ↓

                          Análise e verificação SHA-256


1.5.4  Construção da imagem Docker

O ambiente utiliza uma imagem personalizada contendo as ferramentas necessárias para geração,
aquisição e análise de tráfego.


Dockerfile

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



Gabriel Domingues Silva                   Turma 26E4-4                                    22 de 107

### Página 24

Instituto Infnet                                                            Análise Wireshark – TP3



    coreutils \
    && rm -rf /var/lib/apt/lists/*

RUN python3 -m venv /opt/venv

RUN /opt/venv/bin/pip install \
    --no-cache-dir --upgrade pip scapy

ENV PATH="/opt/venv/bin:${PATH}"

WORKDIR /lab

CMD ["sleep", "infinity"]

    A imagem disponibiliza um ambiente Linux comum aos três componentes experimentais.

    A utilização de um ambiente virtual Python evita conflitos com o gerenciamento de pacotes
da distribuição Linux.

    O pacote Scapy permite manipular estruturas de protocolos, incluindo cabeçalhos Ethernet,
IP, UDP e VXLAN.


1.5.5  Orquestração mediante Docker Compose

compose.yaml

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


Gabriel Domingues Silva                   Turma 26E4-4                                    23 de 107

### Página 25

Instituto Infnet                                                            Análise Wireshark – TP3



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

    A rede foi definida como interna para restringir as comunicações experimentais ao segmento
virtual configurado.

      Os containers utilizados para captura recebem a capacidade NET_RAW, necessária para ope-
rações com sockets de baixo nível.

      Não foi utilizada a opção privileged, evitando a concessão desnecessária de privilégios
abrangentes.


1.5.6  Implementação do servidor HTTP

O servidor de aplicação será responsável pela produção de respostas determinísticas, permitindo a
análise posterior do conteúdo transportado.


http_server.py

from http.server import BaseHTTPRequestHandler
from http.server import HTTPServer

import json
from datetime import datetime, timezone





Gabriel Domingues Silva                   Turma 26E4-4                                    24 de 107

### Página 26

Instituto Infnet                                                            Análise Wireshark – TP3



class ForensicHandler(BaseHTTPRequestHandler):

    protocol_version = "HTTP/1.1"

    def do_GET(self):

        if self.path == "/health":
            status = 200
            payload = {"status": "healthy"}

        elif self.path == "/api/status":
            status = 200
            payload = {
                "service": "forensic-lab",
                "status": "online"
            }

        elif self.path == "/api/restricted":
            status = 403
            payload = {
                "error": "access_denied"
            }

        else:
            status = 404
            payload = {
                "error": "not_found"
            }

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

        event = {
            "timestamp": datetime.now(


Gabriel Domingues Silva                   Turma 26E4-4                                    25 de 107

### Página 27

Instituto Infnet                                                            Análise Wireshark – TP3



                timezone.utc
            ).isoformat(),
            "src_ip": self.client_address[0],
            "method": "GET",
            "path": self.path,
            "status": status
        }

        print(json.dumps(event), flush=True)



server = HTTPServer(
    ("0.0.0.0", 8080),
    ForensicHandler
)

server.serve_forever()

    O servidor disponibiliza três endpoints principais:


 Endpoint          HTTP Status  Finalidade

 /health                       200         Verificação de disponibilidade

 /api/status                   200        Consulta de estado do serviço

 /api/restricted               403        Representação de acesso não autorizado

 /unknown                      404        Requisição a recurso inexistente

                   Tabela 13: Endpoints experimentais do servidor HTTP.


    O registro HTTP 403 representa uma rejeição na camada de aplicação, não devendo ser
confundido com um registro REJECT de um controle de segurança da camada de rede.


1.5.7  Implementação do espelhamento VXLAN

Para reproduzir o funcionamento conceitual do Traffic Mirroring,  foi elaborado um programa
Python destinado à captura das comunicações HTTP e ao envio de cópias encapsuladas para o
coletor forense.


mirror.py

from scapy.all import (
    sniff,
    send,
    Ether,
    IP,
    UDP,
    VXLAN
)


Gabriel Domingues Silva                   Turma 26E4-4                                    26 de 107

### Página 28

Instituto Infnet                                                            Análise Wireshark – TP3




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
        f"mirrored={counter} "
        f"vni={VNI} "


Gabriel Domingues Silva                   Turma 26E4-4                                    27 de 107

### Página 29

Instituto Infnet                                                            Análise Wireshark – TP3



        f"collector={COLLECTOR}",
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

    O funcionamento do programa pode ser dividido em seis etapas principais.


   1. Monitoramento da interface eth0 do container de origem;

   2. Seleção de pacotes TCP associados à porta 8080;

   3. Preservação do quadro Ethernet observado;

   4. Construção de cabeçalhos externos IP e UDP;

   5. Adição do cabeçalho VXLAN com VNI 100;

   6. Encaminhamento da cópia ao coletor forense.


    O filtro restringe a captura às comunicações entre os componentes autorizados do labora-
tório.

     Como o tráfego de espelhamento utiliza UDP 4789, ele não corresponde ao filtro TCP 8080,
evitando a recaptura recursiva dos próprios pacotes encapsulados.

    A implementação constitui uma reprodução experimental do transporte VXLAN e não uma
implementação completa do serviço gerenciado da AWS.

       Entre as diferenças encontram-se o ponto de aquisição, o cálculo da porta UDP de origem,
o tratamento de carga, a aplicação de filtros e os mecanismos de atribuição disponibilizados pela
infraestrutura real.


1.5.8  Inicialização do ambiente

A estrutura de diretórios prevista para o laboratório é representada a seguir.





Gabriel Domingues Silva                   Turma 26E4-4                                    28 de 107

### Página 30

Instituto Infnet                                                            Análise Wireshark – TP3



atividade1/
|-- Dockerfile
|-- compose.yaml
|-- scripts/
|   |-- http_server.py
|   |-- mirror.py
|   |-- gerar_trafego.sh
|   |-- extrair_vxlan.py
|   ‘-- gerar_flowlogs.py
‘-- evidencias/

    A inicialização poderá ser realizada mediante:

mkdir -p scripts evidencias

docker compose build --pull

docker compose up -d

docker compose ps

docker network inspect cloud-forense

      Para registrar o inventário das ferramentas utilizadas, propõe-se a execução dos seguintes
comandos:

docker version

docker compose version

docker exec ec2-source python3 --version

docker exec ec2-source tcpdump --version

docker exec forensic-collector tshark --version

docker exec ec2-source pip show scapy

    O inventário permite associar cada aquisição à versão efetivamente utilizada da ferramenta
correspondente.


1.5.9  Aquisição dos pacotes espelhados

O coletor forense deverá iniciar a captura antes do início da geração do tráfego experimental.

docker exec -it forensic-collector \
  tcpdump -i eth0 -nn -s 0 -U \
  ’udp dst port 4789’ \
  -w /evidencias/captura_aws_mirroring.pcap


Gabriel Domingues Silva                   Turma 26E4-4                                    29 de 107

### Página 31

Instituto Infnet                                                            Análise Wireshark – TP3



      Os parâmetros apresentam as seguintes finalidades:


 Parâmetro        Finalidade

 -i eth0              Seleciona a interface monitorada

 -nn                   Desabilita resolução de nomes e portas

 -s 0                   Solicita comprimento máximo de captura

 -U                   Realiza gravação dos pacotes sem esperar o preenchimento completo do buffer de
                       saída

 udp dst port        Seleciona o tráfego VXLAN
 4789

 -w                   Define o arquivo de saída

                  Tabela 14: Parâmetros empregados na captura de tráfego.


    Em um segundo terminal, deverá ser iniciada a reprodução do mecanismo de espelhamento:


docker exec -it ec2-source \
  python3 /lab/scripts/mirror.py

    Em um terceiro terminal, poderá ser realizada a geração controlada das comunicações.


1.5.10  Geração de tráfego experimental

Para possibilitar a análise de diferentes condições de resposta HTTP, foi planejado um conjunto de
requisições controladas.


gerar_trafego.sh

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


Gabriel Domingues Silva                   Turma 26E4-4                                    30 de 107

### Página 32

Instituto Infnet                                                            Análise Wireshark – TP3



      --show-error \
      --max-time 5 \
      --http1.1 \
      --header "Connection: close" \
      --write-out "\nHTTP status: %{http_code}\n" \
      "${BASE_URL}${endpoint}"

    sleep 1

done

    A execução será realizada no container de origem:


docker exec ec2-source \
  sh /lab/scripts/gerar_trafego.sh

    O programa realiza seis requisições HTTP independentes.

      Foram incluídos acessos bem-sucedidos, uma tentativa de acesso a um endpoint restrito e
uma consulta a um recurso inexistente.


Saída esperada da execução

Request: /health
{"status": "healthy"}
HTTP status: 200

Request: /api/status
{"service": "forensic-lab", "status": "online"}
HTTP status: 200

Request: /api/status
{"service": "forensic-lab", "status": "online"}
HTTP status: 200

Request: /api/restricted
{"error": "access_denied"}
HTTP status: 403

Request: /unknown
{"error": "not_found"}
HTTP status: 404

Request: /health
{"status": "healthy"}
HTTP status: 200

      Os resultados sintéticos representam o comportamento determinístico estabelecido pelo ser-
vidor experimental.


Gabriel Domingues Silva                   Turma 26E4-4                                    31 de 107

### Página 33

Instituto Infnet                                                            Análise Wireshark – TP3



      Após a geração das comunicações, o programa de espelhamento e o tcpdump deverão ser
interrompidos de maneira controlada para permitir a conclusão da gravação das evidências.


1.5.11  Captura de referência

Para validar o processo de espelhamento, também deverá ser realizada uma captura de referência
diretamente na interface do container monitorado.


docker exec -it ec2-source \
  tcpdump -i eth0 -nn -s 0 -U \
  ’tcp port 8080 and host 10.10.0.20’ \
  -w /evidencias/captura_referencia.pcap

       Esse processo deverá ocorrer simultaneamente à captura realizada no coletor.

    A comparação entre a captura de referência e os pacotes desencapsulados permite identificar
possíveis perdas, duplicações ou divergências.

    A ordem dos pacotes pode variar em decorrência do processamento paralelo e dos mecanis-
mos de buffering.


1.5.12  Desencapsulamento dos pacotes

Após a aquisição, o conteúdo VXLAN deverá ser interpretado para recuperação dos quadros Ether-
net internos.


extrair_vxlan.py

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




Gabriel Domingues Silva                   Turma 26E4-4                                    32 de 107

### Página 34

Instituto Infnet                                                            Análise Wireshark – TP3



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

print(f"Extracted packets: {valid_packets}")
print(f"Discarded packets: {discarded_packets}")

    O procedimento realiza a leitura sequencial da captura original, identifica os pacotes VXLAN
e preserva seus quadros internos em um novo arquivo PCAP.

    O timestamp atribuído ao quadro extraído corresponde ao momento de aquisição do pacote
encapsulado pelo coletor, não necessariamente ao instante exato de transmissão do quadro original.

    O arquivo original deverá permanecer preservado, enquanto o arquivo desencapsulado será
classificado como evidência derivada.





Gabriel Domingues Silva                   Turma 26E4-4                                    33 de 107

### Página 35

Instituto Infnet                                                            Análise Wireshark – TP3



1.5.13  Geração de registros de fluxo representativos

Como o ambiente Docker não disponibiliza nativamente o serviço gerenciado VPC Flow Logs, foi
planejado um programa para gerar registros representativos a partir dos pacotes desencapsulados.


gerar_flowlogs.py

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
    lambda: {
        "packets": 0,
        "bytes": 0,
        "start": None,
        "end": None
    }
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


Gabriel Domingues Silva                   Turma 26E4-4                                    34 de 107

### Página 36

Instituto Infnet                                                            Análise Wireshark – TP3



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


Gabriel Domingues Silva                   Turma 26E4-4                                    35 de 107

### Página 37

Instituto Infnet                                                            Análise Wireshark – TP3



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

print(f"Generated flow records: {len(flows)}")

    O programa agrupa os pacotes de acordo com:


  • Intervalo temporal de 60 segundos;

  • Endereço IP de origem;

  • Endereço IP de destino;

  • Porta de origem;

  • Porta de destino;

  • Protocolo de transporte.


     Também são calculados os totais de pacotes, bytes e os limites temporais dos registros.

    A classificação ACCEPT representa uma convenção do laboratório para as comunicações
observadas.

    O programa não consegue determinar, exclusivamente por meio da captura, a decisão ad-
ministrativa de um Security Group ou Network ACL real.

       Consequentemente, registros REJECT não deverão ser inferidos automaticamente a partir
da ausência de respostas ou da existência de códigos HTTP de erro.


1.5.14  Metodologia de configuração em uma AWS EC2 real

A implementação equivalente em uma infraestrutura AWS autorizada necessita da configuração de
recursos específicos do provedor.

      Os comandos subsequentes representam a metodologia de configuração, utilizando identifi-
cadores previamente definidos por meio de variáveis de ambiente.





Gabriel Domingues Silva                   Turma 26E4-4                                    36 de 107

### Página 38

Instituto Infnet                                                            Análise Wireshark – TP3



Etapa 1 – Identificação das interfaces

aws ec2 describe-network-interfaces \
  --filters "Name=vpc-id,Values=$VPC_ID" \
  --query ’NetworkInterfaces[].{
    ENI:NetworkInterfaceId,
    IP:PrivateIpAddress,
    Instance:Attachment.InstanceId
  }’ \
  --output table

    A identificação das interfaces é necessária para determinar a origem e o destino do espelha-
mento.

    A instância utilizada como origem deverá possuir suporte ao recurso Traffic Mirroring.


Etapa 2 – Criação do destino

TARGET_ID=$(aws ec2 create-traffic-mirror-target \
  --network-interface-id "$ENI_COLLECTOR" \
  --description "Coletor forense TP3" \
  --query \
  ’TrafficMirrorTarget.TrafficMirrorTargetId’ \
  --output text)

    A interface do coletor deverá possuir regras de segurança que permitam o recebimento
autorizado de comunicações UDP destinadas à porta 4789.

     Também deverá existir conectividade válida por meio das tabelas de roteamento associadas.


Etapa 3 – Criação do filtro

FILTER_ID=$(aws ec2 create-traffic-mirror-filter \
  --description "Filtro HTTP forense TP3" \
  --query \
  ’TrafficMirrorFilter.TrafficMirrorFilterId’ \
  --output text)

    O filtro será utilizado para limitar o escopo da aquisição às comunicações relevantes.


Etapa 4 – Configuração do tráfego de saída

aws ec2 create-traffic-mirror-filter-rule \
  --traffic-mirror-filter-id "$FILTER_ID" \
  --traffic-direction egress \
  --rule-number 100 \
  --rule-action accept \
  --protocol 6 \
  --source-cidr-block 10.10.0.10/32 \


Gabriel Domingues Silva                   Turma 26E4-4                                    37 de 107

### Página 39

Instituto Infnet                                                            Análise Wireshark – TP3



  --destination-cidr-block 10.10.0.20/32 \
  --destination-port-range \
    FromPort=8080,ToPort=8080

    A regra seleciona as requisições TCP enviadas pela instância monitorada ao servidor de
aplicação.


Etapa 5 – Configuração do tráfego de entrada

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

    A regra complementar seleciona as respostas encaminhadas pelo servidor de aplicação ao
cliente monitorado.


Etapa 6 – Criação da sessão

SESSION_ID=$(aws ec2 create-traffic-mirror-session \
  --network-interface-id "$ENI_SOURCE" \
  --traffic-mirror-target-id "$TARGET_ID" \
  --traffic-mirror-filter-id "$FILTER_ID" \
  --session-number 1 \
  --virtual-network-id 100 \
  --description "Sessao forense TP3" \
  --query \
  ’TrafficMirrorSession.TrafficMirrorSessionId’ \
  --output text)

    A sessão estabelece a associação entre a interface monitorada, o destino e as regras de
seleção.

    A ausência do parâmetro de comprimento dos pacotes solicita o espelhamento integral dos
pacotes selecionados, sujeito às limitações técnicas do serviço e da MTU.


Etapa 7 – Verificação administrativa

aws ec2 describe-traffic-mirror-sessions \
  --traffic-mirror-session-ids "$SESSION_ID" \
  --output json




Gabriel Domingues Silva                   Turma 26E4-4                                    38 de 107

### Página 40

Instituto Infnet                                                            Análise Wireshark – TP3



Representação sintética da configuração

{
  "NetworkInterfaceId": "eni-00000000000000001",
  "TrafficMirrorTargetId": "tmt-00000000000000001",
  "TrafficMirrorFilterId": "tmf-00000000000000001",
  "TrafficMirrorSessionId": "tms-00000000000000001",
  "SessionNumber": 1,
  "VirtualNetworkId": 100,
  "Description": "Sessao forense TP3"
}

      Os identificadores apresentados são representativos e não correspondem a recursos efetiva-
mente provisionados.


Etapa 8 – Captura na instância coletora

ip -br address

sudo tcpdump -i ens5 -nn -s 0 -U \
  ’udp dst port 4789’ \
  -w captura_aws_mirroring.pcap

    O nome ens5 representa uma interface hipotética da instância coletora e deverá ser substi-
tuído pelo nome efetivamente identificado no sistema operacional.


Etapa 9 – Encerramento da sessão  Após a conclusão da aquisição, a sessão experimental
poderá ser removida mediante:


aws ec2 delete-traffic-mirror-session \
  --traffic-mirror-session-id "$SESSION_ID"


      Os recursos auxiliares deverão ser removidos somente quando não forem utilizados por outras
sessões e após a preservação de seus metadados administrativos.

    A remoção evita a manutenção desnecessária de recursos de monitoramento e a geração de
custos adicionais.


1.5.15  Análise dos pacotes mediante TShark

A inspeção inicial deverá identificar os protocolos presentes na captura.


tshark -r captura_aws_mirroring.pcap \
  -d udp.port==4789,vxlan \
  -q -z io,phs

    O parâmetro -d estabelece a interpretação explícita da porta UDP 4789 como VXLAN.
    A inspeção dos identificadores de rede virtual pode ser realizada mediante:


Gabriel Domingues Silva                   Turma 26E4-4                                    39 de 107

### Página 41

Instituto Infnet                                                            Análise Wireshark – TP3



tshark -r captura_aws_mirroring.pcap \
  -d udp.port==4789,vxlan \
  -Y "vxlan" \
  -T fields \
  -e frame.number \
  -e ip.src \
  -e ip.dst \
  -e vxlan.vni


      Para simplificar a identificação das comunicações originais, a análise também deverá utilizar
o arquivo PCAP desencapsulado.


tshark -r captura_aws_interna.pcap \
  -q -z conv,tcp


    O comando permite identificar os endpoints envolvidos nas conversações TCP, assim como
os volumes de pacotes e bytes registrados.


Extração das requisições HTTP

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


Extração dos códigos de resposta

tshark -r captura_aws_interna.pcap \
  -d tcp.port==8080,http \
  -Y "http.response" \
  -T fields \
  -e frame.number \
  -e tcp.stream \
  -e http.response.code

    A utilização do campo tcp.stream permite correlacionar as requisições com suas respectivas
respostas dentro da captura analisada.





Gabriel Domingues Silva                   Turma 26E4-4                                    40 de 107

### Página 42

Instituto Infnet                                                            Análise Wireshark – TP3



1.5.16  Resultados experimentais representativos

Para a elaboração da análise, foi estabelecida uma captura sintética de referência contendo seis
sessões HTTP.

      Os valores a seguir representam um conjunto ilustrativo coerente com o cenário planejado,
devendo ser substituídos pelos valores efetivamente calculados a partir dos arquivos PCAP quando
estes forem produzidos.


 Indicador                                                        Resultado sintético

 Pacotes da captura de referência                                                             78

 Pacotes VXLAN recebidos                                                                  78

 Pacotes internos extraídos                                                                  78

 Pacotes descartados no desencapsulamento                                                     0

 Sessões TCP                                                                               6

 Requisições HTTP                                                                          6

 Respostas HTTP                                                                           6

 Respostas HTTP 200                                                                        4

 Respostas HTTP 403                                                                        1

 Respostas HTTP 404                                                                        1

  Identificador VXLAN                                                                     100

                 Tabela 15: Resultados sintéticos da aquisição experimental.


    A taxa ilustrativa de aquisição pode ser calculada mediante:

                                                  Nespelhados
                                       Taquisicao =       × 100                                (1)
                                                 Nreferencia

       Substituindo os valores do cenário sintético:

                                            78
                                            Taquisicao =  × 100                                     (2)
                                            78


                                              Taquisicao = 100%                                      (3)

    A taxa de perda aparente pode ser representada por:

                                         Nreferencia −Nespelhados
                               Tperda =              × 100                           (4)
                                                Nreferencia

                                         78 −78
                                       Tperda =     × 100                                    (5)
                                           78


                                             Tperda = 0%                                         (6)

    A igualdade entre as quantidades de pacotes não comprova, isoladamente, a integridade do
espelhamento.


Gabriel Domingues Silva                   Turma 26E4-4                                    41 de 107

### Página 43

Instituto Infnet                                                            Análise Wireshark – TP3



     Uma validação mais rigorosa deverá comparar o conteúdo dos quadros internos, identificando
possíveis duplicações, perdas compensadas ou alterações.


1.5.17  Análise da distribuição das respostas HTTP

A distribuição sintética das respostas HTTP foi estabelecida conforme o comportamento esperado
do servidor experimental.


 Código   Classificação                                      Quantidade  Percentual

   200     Requisição bem-sucedida                                              4       66,67%

   403     Acesso proibido                                                      1       16,67%

   404     Recurso inexistente                                                   1       16,67%

  Total                                                              6      100%

            Tabela 16: Distribuição das respostas HTTP no cenário experimental.


    A proporção de requisições malsucedidas corresponde a:

                                       N403 + N404
                                      Terro =        × 100                                  (7)
                                                  Nrequisicoes

                                         1 + 1
                                          Terro =    × 100                                     (8)
                                           6


                                            Terro ≈33, 33%                                       (9)

      Embora esse percentual represente uma quantidade relevante de requisições malsucedidas,
o pequeno tamanho da amostra e a geração deliberada dos eventos impedem sua utilização como
indicador estatístico de comprometimento.


1.5.18  Estimativa do overhead do encapsulamento

Considerando uma comunicação encapsulada com Ethernet externo, IPv4 sem opções, UDP e
VXLAN, o overhead nominal pode ser estimado mediante a soma dos respectivos cabeçalhos.


                          Cabeçalho     Tamanho

                               Ethernet externo    14 bytes

                             IPv4 externo        20 bytes

                    UDP                8 bytes

                    VXLAN             8 bytes

                             Total nominal    50 bytes

             Tabela 17: Overhead nominal na representação Ethernet capturada.


    O valor desconsidera tags VLAN, FCS, opções IP e outras estruturas adicionais.



Gabriel Domingues Silva                   Turma 26E4-4                                    42 de 107

### Página 44

Instituto Infnet                                                            Análise Wireshark – TP3



      Para os 78 quadros do cenário ilustrativo:


                                              Ototal = 78 × 50                                    (10)


                                            Ototal = 3900 bytes                                   (11)

    A representação capturada em PCAP não corresponde necessariamente ao volume integral
transmitido no meio físico.

    A AWS documenta parâmetros próprios de sobrecarga e MTU, incluindo uma diferença de
54 bytes para determinados cenários IPv4, que deverá ser considerada em uma implantação real.


1.5.19  Identificação de eventos de interesse forense

Entre as comunicações previstas no cenário experimental, destaca-se a requisição destinada ao
endpoint:


GET /api/restricted HTTP/1.1
Host: 10.10.0.20:8080
Connection: close

    A resposta esperada corresponde a:


HTTP/1.1 403 Forbidden
Content-Type: application/json
Content-Length: 26
Connection: close

{"error": "access_denied"}

    O evento representa uma tentativa de acesso a uma funcionalidade restrita da aplicação.

    A identificação do código HTTP 403 permite verificar que o servidor respondeu à requisição,
mas recusou a disponibilização do recurso solicitado.

    O registro pode ser correlacionado com:


  • Endereço IP de origem;

  • Endereço IP de destino;

  • Porta da aplicação;

  • Identificador do fluxo TCP;

  • Horário da requisição;

  • Código de resposta HTTP;

  • Logs internos do servidor;

  • Metadados da instância monitorada.


Gabriel Domingues Silva                   Turma 26E4-4                                    43 de 107

### Página 45

Instituto Infnet                                                            Análise Wireshark – TP3



    Em uma investigação real, essas informações poderiam auxiliar na identificação de tentativas
de acesso indevido, exploração de aplicações ou reconhecimento de funcionalidades protegidas.

       Entretanto, a existência de uma única resposta HTTP 403 não comprova a ocorrência de
atividade maliciosa.


1.5.20  Reconstrução cronológica dos eventos

A partir do roteiro de geração de tráfego, foi estabelecida a seguinte linha temporal representativa.


 Horário UTC    Evento                                                Resultado

 14:00:00              Inicialização do coletor                                           Ativo

 14:00:05              Inicialização do espelhamento                                     Ativo

 14:00:10        GET /health                                  HTTP 200

 14:00:11        GET /api/status                                HTTP 200

 14:00:12        GET /api/status                                HTTP 200

 14:00:13        GET /api/restricted                              HTTP 403

 14:00:14        GET /unknown                                 HTTP 404

 14:00:15        GET /health                                  HTTP 200

 14:00:20           Encerramento da captura                                           Finalizado

 14:00:25           Desencapsulamento VXLAN                                        Previsto

 14:00:30             Verificação de integridade                                           Prevista

               Tabela 18: Linha temporal sintética dos eventos experimentais.


    A utilização do horário UTC facilita a correlação entre artefatos produzidos em diferentes
sistemas e regiões.

      Os timestamps individuais deverão ser obtidos diretamente dos arquivos e registros gerados
na execução posterior.


1.5.21  Preservação dos logs dos containers

Os logs da aplicação deverão ser exportados antes da remoção do ambiente experimental.


docker logs --timestamps application-server \
  > evidencias/application_server.log 2>&1

docker logs --timestamps ec2-source \
  > evidencias/ec2_source.log 2>&1

docker inspect ec2-source \
  > evidencias/ec2_source_metadata.json

docker network inspect cloud-forense \
  > evidencias/network_metadata.json




Gabriel Domingues Silva                   Turma 26E4-4                                    44 de 107

### Página 46

Instituto Infnet                                                            Análise Wireshark – TP3



      Os logs do programa de espelhamento iniciado mediante docker exec deverão ser registra-
dos separadamente, pois não são necessariamente incorporados aos logs do processo principal do
container.


1.5.22  Validação da integridade das evidências

A preservação das evidências deverá utilizar funções criptográficas de hash, permitindo detectar
alterações posteriores nos arquivos adquiridos.

       Foi selecionado o algoritmo SHA-256.

    O procedimento pode ser executado mediante:


cd evidencias

find . -maxdepth 1 -type f \
  ! -name SHA256SUMS \
  -print0 \
  | sort -z \
  | xargs -0 -r sha256sum \
  > SHA256SUMS


    A verificação posterior será realizada por:


sha256sum -c SHA256SUMS


Resultado esperado da verificação

./captura_aws_mirroring.pcap: OK
./captura_aws_interna.pcap: OK
./captura_referencia.pcap: OK
./vpc_flow_logs_simulados.log: OK
./application_server.log: OK
./ec2_source_metadata.json: OK
./network_metadata.json: OK

      Os valores concretos dos hashes deverão ser calculados somente após a produção dos res-
pectivos arquivos.

      Não foram atribuídos valores SHA-256 fictícios a arquivos ainda não gerados.

    A correspondência dos hashes verifica a integridade dos arquivos em relação ao manifesto
de referência, cuja própria integridade também deverá ser protegida.


1.5.23  Cadeia de custódia

A cadeia de custódia deverá documentar as operações realizadas sobre cada evidência digital.





Gabriel Domingues Silva                   Turma 26E4-4                                    45 de 107

### Página 47

Instituto Infnet                                                            Análise Wireshark – TP3



 ID       Artefato                                                            Classificação

 EV01     captura_aws_mirroring.pcap                                          Aquisição   origi-
                                                                                       nal

 EV02     captura_aws_interna.pcap                                           Evidência    deri-
                                                                            vada

 EV03     captura_referencia.pcap                                             Aquisição de refe-
                                                                                         rência

 EV04     vpc_flow_logs_simulados.log                                          Registro derivado

 EV05     application_server.log                                               Registro de apli-
                                                                                 cação

 EV06     ec2_source_metadata.json                                       Metadados

 EV07     network_metadata.json                                              Configuração  de
                                                                                    rede

 EV08     SHA256SUMS                                                          Manifesto de  in-
                                                                                      tegridade

                    Tabela 19: Inventário previsto das evidências digitais.


    A documentação individual deverá conter:


  • Identificador da evidência;

  • Descrição do artefato;

  • Origem dos dados;

  • Responsável pela aquisição;

  • Data e horário em UTC;

  • Ferramenta utilizada;

  • Versão da ferramenta;

  • Hash SHA-256;

  • Local de armazenamento;

  • Registro de transferências e manipulações.


    A aquisição original deverá permanecer preservada, preferencialmente em armazenamento
com controles de acesso, proteção contra alterações e políticas de retenção adequadas.

      As operações de inspeção, filtragem e desencapsulamento deverão ocorrer sobre cópias de
trabalho.


1.5.24  Limitações técnicas identificadas

A reprodução experimental apresenta limitações que devem ser consideradas na interpretação dos
resultados.



Gabriel Domingues Silva                   Turma 26E4-4                                    46 de 107

### Página 48

Instituto Infnet                                                            Análise Wireshark – TP3



   1. O ambiente Docker não reproduz integralmente o hypervisor gerenciado pela AWS;

   2. O espelhamento implementado mediante Scapy ocorre na interface observada pelo container;

   3. Os registros de fluxo gerados localmente não constituem registros oficiais do VPC Flow Logs;

   4. A captura não permite recuperar automaticamente o conteúdo de sessões criptografadas;

   5. A disponibilidade da captura depende da carga computacional, do buffering e da capacidade
     do coletor;

   6. O encapsulamento pode introduzir limitações relacionadas à MTU e à fragmentação;

   7. O serviço AWS Traffic Mirroring possui categorias de tráfego não suportadas, incluindo de-
     terminadas comunicações ARP, DHCP e serviços de infraestrutura;

   8. Pacotes rejeitados por determinados controles de entrada podem não alcançar o ponto de
     espelhamento;

   9. A aquisição de tráfego não substitui a análise de memória, disco, identidades e registros
      administrativos;

  10. Os indicadores quantitativos apresentados são sintéticos e necessitam de validação experi-
     mental.


1.6  flag_atividade1.txt

O indicador textual solicitado para a primeira atividade corresponde à seguinte expressão:


           Ambientes virtualizados e AWS avaliados para captura forense


      Durante a geração posterior dos artefatos, o conteúdo deverá ser preservado exatamente
conforme especificado, sem modificações na capitalização ou inclusão de informações adicionais.


printf ’%s\n’ \
’Ambientes virtualizados e AWS avaliados para captura forense’ \
> flag_atividade1.txt





Gabriel Domingues Silva                   Turma 26E4-4                                    47 de 107

### Página 49

Instituto Infnet                                                            Análise Wireshark – TP3



1.6.1  Verificação dos requisitos da atividade


 Requisito                                                        Estado documen-
                                                                                    tal

 Comparação entre forense tradicional, virtualizada e cloud                    Documentado

  Identificação dos mecanismos AWS de captura e observabilidade               Documentado

 Descrição dos hypervisors Tipo 1 e Tipo 2                                 Documentado

  Identificação dos artefatos virtualizados                                   Documentado

 Metodologia AWS Traffic Mirroring                                      Documentado

 Implementação do laboratório Docker                                       Código elaborado

 Geração e análise dos arquivos PCAP                                       Execução posterior

 Validação criptográfica das evidências                                       Execução posterior

 Conteúdo da flag da atividade                                           Documentado

                    Tabela 20: Verificação dos requisitos da Atividade 1.


2  Captura em Cloud-Native: GCP, Docker e Kubernetes

A evolução das arquiteturas computacionais em direção aos modelos cloud-native introduziu novos
desafios relacionados à aquisição, preservação e análise de evidências digitais.

       Diferentemente das infraestruturas tradicionais, os ambientes baseados em containers e sis-
temas de orquestração apresentam características como escalabilidade dinâmica, distribuição de
serviços, compartilhamento de recursos computacionais e elevada volatilidade dos componentes.

       Nesse contexto, a investigação forense exige a compreensão das diferentes camadas respon-
sáveis pelo processamento, transporte, armazenamento e registro das informações.

    A presente atividade contempla três tecnologias fundamentais:


  • Docker, como plataforma de execução de containers;

  • Kubernetes, como plataforma de orquestração;

  • Google Cloud Platform (GCP), como infraestrutura de computação em nuvem.


    O ambiente experimental foi projetado para dar continuidade aos procedimentos estabeleci-
dos na Atividade 1, reutilizando conceitos de segmentação de rede, captura de pacotes, correlação
temporal, preservação de evidências e análise de registros.

      Os resultados apresentados correspondem a um cenário experimental simulado, cuja repro-
dução permitirá a geração dos respectivos artefatos digitais.


2.1  docker_captura.txt

2.1.1  Fundamentos da arquitetura Docker

O Docker utiliza mecanismos de isolamento disponibilizados pelo kernel Linux para executar apli-
cações em ambientes denominados containers.



Gabriel Domingues Silva                   Turma 26E4-4                                    48 de 107

### Página 50

Instituto Infnet                                                            Análise Wireshark – TP3



     Ao contrário das máquinas virtuais convencionais, os containers não necessitam de um
kernel independente para cada aplicação, compartilhando os recursos disponibilizados pelo sistema
operacional responsável por sua execução.

       Entre os principais mecanismos empregados encontram-se:


  • Linux Namespaces;

  • Control Groups (cgroups);

  • Overlay File Systems;

  • Linux Capabilities;

  • Interfaces Ethernet virtuais;

  • Bridges de rede;

  • Mecanismos de filtragem de pacotes;

  • Sistemas de armazenamento em camadas.


      Sob a perspectiva forense, os namespaces apresentam particular relevância, pois determinam
quais recursos podem ser visualizados pelos processos executados em determinado container.


 Namespace     Recurso isolado                     Relevância forense

 PID               Identificadores de processos                 Identificação de processos executados no
                                                               container

 NET               Interfaces, rotas e conexões                Aquisição e análise das comunicações de
                                                              rede

 MNT            Pontos de montagem                        Identificação de arquivos e volumes aces-
                                                                          síveis

 UTS            Hostname e domínio                        Identificação lógica do ambiente

 IPC            Comunicação entre processos               Investigação de mecanismos de comunica-
                                                           ção local

 USER             Identificadores de usuários                 Análise de privilégios e permissões

 CGROUP         Visibilidade dos grupos de controle        Contextualização dos recursos associados
                                                             aos processos

                   Tabela 21: Namespaces Linux e sua relevância forense.


2.1.2  Arquitetura de comunicação entre containers

Em uma instalação convencional do Docker sobre Linux, os containers conectados a uma rede do
tipo bridge utilizam interfaces Ethernet virtuais denominadas veth pairs.

      Cada par possui duas extremidades:


   1. Uma extremidade localizada no namespace de rede do container;

   2. Uma extremidade localizada no namespace de rede do sistema hospedeiro.



Gabriel Domingues Silva                   Turma 26E4-4                                    49 de 107

### Página 51

Instituto Infnet                                                            Análise Wireshark – TP3



    A comunicação entre containers pode ocorrer por meio de uma bridge virtual responsável
pelo encaminhamento dos quadros Ethernet.


                               Container Cliente

                                   Processo de aplicação

                                          ↓

                               Interface eth0 – Namespace do cliente

                                          ↓

                                    Interface veth – Host Linux

                                          ↓

                              Docker Bridge

                                          ↓

                                    Interface veth – Host Linux

                                          ↓

                              Interface eth0 – Namespace do servidor

                                          ↓

                              Container Servidor

    A arquitetura demonstra que determinadas comunicações podem ocorrer integralmente den-
tro do sistema hospedeiro, sem atravessar sua interface física de rede.

       Consequentemente, uma captura realizada exclusivamente na interface física pode não apre-
sentar visibilidade suficiente sobre os fluxos internos.


2.1.3  Pontos de aquisição de evidências

A captura de tráfego em ambientes Docker pode ser realizada em diferentes pontos da infraestrutura.


 Ponto de captura   Visibilidade                       Limitação

  Interface  eth0  do  Comunicações do namespace monito-  Não observa outros namespaces direta-
 container            rado                               mente

  Interface  veth  no   Tráfego associado ao container           Exige identificação correta da interface
 host

 Bridge Docker        Tráfego observado na rede virtual     A visibilidade depende do encaminha-
                                                      mento e do ponto de aquisição

  Interface física       Comunicações externas ao host         Pode não observar tráfego interno

 Namespace   com-  Comunicações do container investigado   Exige permissões administrativas ade-
 partilhado                                               quadas

               Tabela 22: Pontos de aquisição de tráfego em ambientes Docker.


      Para a presente atividade, foi selecionada a captura diretamente na interface eth0 do con-
tainer cliente.


Gabriel Domingues Silva                   Turma 26E4-4                                    50 de 107

### Página 52

Instituto Infnet                                                            Análise Wireshark – TP3



       Essa abordagem permite associar os pacotes adquiridos ao namespace de rede responsável
pela comunicação investigada.


2.1.4  Planejamento do ambiente experimental

O laboratório foi projetado utilizando três componentes:


   1. forensic-client: responsável pela geração das requisições HTTP;

   2. forensic-server: responsável pelo processamento das requisições e geração de logs;

   3. forensic-collector: responsável pela aquisição complementar de evidências mediante com-
     partilhamento autorizado do namespace do cliente.


       Foi definida uma rede independente daquela utilizada na Atividade 1, evitando conflitos de
endereçamento.


 Componente          Endereço IP       Finalidade

  forensic-client              10.20.0.10           Geração de tráfego HTTP

  forensic-server             10.20.0.20            Servidor de aplicação TCP/8080

  forensic-collector         Compartilhado       Aquisição no namespace do cliente

 Gateway                   10.20.0.1           Gateway lógico da rede Docker

 Rede cloud-native         10.20.0.0/24        Segmento experimental isolado

                     Tabela 23: Endereçamento do laboratório Docker.


2.1.5  Estrutura de diretórios

A organização dos arquivos foi definida conforme a seguinte estrutura:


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



Gabriel Domingues Silva                   Turma 26E4-4                                    51 de 107

### Página 53

Instituto Infnet                                                            Análise Wireshark – TP3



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


2.1.6  Construção da imagem Docker

Para manter a compatibilidade com o laboratório anterior, foi selecionado o Ubuntu 24.04 LTS
como sistema operacional base.

    A imagem deverá disponibilizar ferramentas de diagnóstico, captura, análise de protocolos
e execução de aplicações Python.


Dockerfile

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




Gabriel Domingues Silva                   Turma 26E4-4                                    52 de 107

### Página 54

Instituto Infnet                                                            Análise Wireshark – TP3



COPY server.py /lab/server.py
COPY gerar_trafego.sh /lab/gerar_trafego.sh

RUN chmod +x /lab/gerar_trafego.sh

CMD ["sleep", "infinity"]

    A instalação das ferramentas possui as seguintes finalidades:


 Ferramenta          Finalidade

 Python 3              Implementação do servidor HTTP

 tcpdump                Aquisição de pacotes de rede

 TShark                 Análise automatizada de protocolos

 iproute2                  Identificação de interfaces e rotas

  curl                   Geração controlada de requisições HTTP

  jq                     Processamento de registros JSON

 procps                    Identificação de processos

  coreutils               Operações sobre arquivos e cálculo de hashes

                 Tabela 24: Ferramentas empregadas no laboratório Docker.


      As versões efetivamente instaladas deverão ser registradas durante a construção da imagem.


docker version
docker compose version
docker image ls --digests

python3 --version
tcpdump --version
tshark --version
curl --version


2.1.7  Orquestração mediante Docker Compose

O Docker Compose permite definir declarativamente os serviços, redes, volumes e configurações
necessárias para a execução do laboratório.


compose.yaml

services:

  forensic-server:
    build: .
    image: forensic-cloud-native:tp3
    container_name: forensic-server
    command:



Gabriel Domingues Silva                   Turma 26E4-4                                    53 de 107

### Página 55

Instituto Infnet                                                            Análise Wireshark – TP3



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




Gabriel Domingues Silva                   Turma 26E4-4                                    54 de 107

### Página 56

Instituto Infnet                                                            Análise Wireshark – TP3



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

    A configuração internal:  true foi empregada para restringir a conectividade externa da
rede experimental.

    O compartilhamento do namespace mediante a configuração network_mode permite que o
coletor visualize as interfaces e comunicações disponíveis ao cliente.

    A capacidade NET_RAW permite a abertura de sockets necessários à aquisição de pacotes.
      Não foi empregado o modo privilegiado, evitando a concessão indiscriminada de capacidades
administrativas.


2.1.8  Implementação do servidor HTTP

O servidor foi projetado para produzir respostas HTTP determinísticas e registros estruturados em
formato JSON.

      Foram definidos endpoints destinados à representação de operações legítimas, tentativas de
acesso não autorizado e consultas a recursos inexistentes.





Gabriel Domingues Silva                   Turma 26E4-4                                    55 de 107

### Página 57

Instituto Infnet                                                            Análise Wireshark – TP3



 Endpoint          HTTP  Comportamento

 /health                    200     Verificação de disponibilidade

 /api/status               200    Consulta legítima ao serviço

 /api/data                  200    Consulta a dados fictícios

 /admin                     403    Acesso administrativo negado

 /api/restricted           403    Recurso protegido

 /unknown                   404    Recurso inexistente

              Tabela 25: Endpoints disponibilizados pelo servidor experimental.


server.py

import json
import sys

from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler
from http.server import ThreadingHTTPServer



ROUTES = {
    "/health": (
        200,
        {"status": "healthy"}
    ),

    "/api/status": (
        200,
        {"service": "cloud-native",
         "status": "online"}
    ),

    "/api/data": (
        200,
        {"classification": "synthetic",
         "records": [1, 2, 3, 4, 5]}
    ),

    "/admin": (
        403,
        {"error": "access_denied"}
    ),

    "/api/restricted": (
        403,
        {"error": "access_denied"}
    )


Gabriel Domingues Silva                   Turma 26E4-4                                    56 de 107

### Página 58

Instituto Infnet                                                            Análise Wireshark – TP3



}



class Handler(BaseHTTPRequestHandler):

    protocol_version = "HTTP/1.1"

    def do_GET(self):

        status, payload = ROUTES.get(
            self.path,
            (404, {"error": "not_found"})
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

        event = {
            "timestamp": datetime.now(
                timezone.utc
            ).isoformat(),

            "source_ip": self.client_address[0],
            "source_port": self.client_address[1],
            "method": "GET",
            "path": self.path,


Gabriel Domingues Silva                   Turma 26E4-4                                    57 de 107

### Página 59

Instituto Infnet                                                            Análise Wireshark – TP3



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
        }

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

    A aplicação permite estabelecer uma relação entre as evidências de rede e os registros
produzidos pelo serviço.

      Cada requisição recebe um identificador definido pelo cliente mediante o cabeçalho X-Request-ID.
       Esse identificador facilita a correlação entre o conteúdo observado no arquivo PCAP e o
registro correspondente produzido pela aplicação.

      Os eventos classificados com código HTTP 403 são encaminhados ao fluxo de erro padrão,



Gabriel Domingues Silva                   Turma 26E4-4                                    58 de 107

### Página 60

Instituto Infnet                                                            Análise Wireshark – TP3



enquanto os demais eventos são encaminhados à saída padrão.

       Essa decisão foi adotada especificamente para o laboratório, não representando uma regra
obrigatória de implementação de servidores HTTP.


2.1.9  Inicialização do ambiente

A construção e inicialização dos containers deverá ocorrer mediante os seguintes comandos:


mkdir -p ../Evidencias

docker compose build forensic-server

docker compose up -d

docker compose ps

docker network inspect cloud-native

docker exec forensic-client ip -br address

docker exec forensic-client ip route


     Uma representação esperada da configuração de rede do container cliente encontra-se a
seguir:


lo       UNKNOWN   127.0.0.1/8
eth0     UP        10.20.0.10/24


    A conectividade com o servidor poderá ser verificada por meio de uma requisição HTTP.


docker exec forensic-client \
  curl -fsS http://10.20.0.20:8080/health


       Resposta esperada:


{"status": "healthy"}


    A verificação deverá ser realizada antes do início da aquisição principal, evitando a inclusão
de requisições preliminares no conjunto experimental.


2.1.10  Identificação do namespace de rede

A identificação do processo principal associado ao container pode ser realizada mediante o comando
docker inspect.


PID=$(docker inspect \
  --format ’{{.State.Pid}}’ \


Gabriel Domingues Silva                   Turma 26E4-4                                    59 de 107

### Página 61

Instituto Infnet                                                            Análise Wireshark – TP3



  forensic-client)

echo "$PID"


    Em um host Linux com acesso direto ao Docker Engine, o namespace correspondente poderá
ser inspecionado utilizando a ferramenta nsenter.


sudo nsenter -t "$PID" -n ip -br address

sudo nsenter -t "$PID" -n ip route

sudo nsenter -t "$PID" -n ss -tunap


       Esse procedimento permite investigar o namespace de rede sem a necessidade de instalar
ferramentas adicionais diretamente no sistema investigado.

    Em ambientes Docker Desktop, a execução deverá considerar que o Docker Engine pode
estar localizado em uma máquina virtual intermediária.


2.1.11  Geração controlada de tráfego

Foi definido um conjunto de dez requisições HTTP destinado à representação de operações normais
e eventos de interesse forense.


gerar_trafego.sh

#!/bin/bash

set -euo pipefail

SERVER="${1:-http://10.20.0.20:8080}"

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

for ENDPOINT in "${PATHS[@]}"; do


Gabriel Domingues Silva                   Turma 26E4-4                                    60 de 107

### Página 62

Instituto Infnet                                                            Análise Wireshark – TP3




    INDEX=$((INDEX + 1))

    REQUEST_ID=$(printf "REQ-%03d" "$INDEX")

    printf ’%s %s %s\n’ \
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
      -w ’\nHTTP_STATUS=%{http_code}\n’ \
      "$SERVER$ENDPOINT"

    sleep 1

done

    A distribuição das requisições foi estabelecida conforme a tabela a seguir.


 Ordem   Identificador      Recurso                             HTTP

    1     REQ-001            /health                                                   200

    2     REQ-002             /api/status                                                200

    3     REQ-003            /api/data                                                 200

    4     REQ-004            /api/data                                                 200

    5     REQ-005           /admin                                                   403

    6     REQ-006           /admin                                                   403

    7     REQ-007             /api/restricted                                             403

    8     REQ-008          /unknown                                                 404

    9     REQ-009             /api/status                                                200

    10    REQ-010            /health                                                   200

                  Tabela 26: Sequência experimental de requisições HTTP.


      As requisições administrativas foram incluídas para representar eventos potencialmente sus-
peitos em um ambiente controlado.

    A presença de respostas HTTP 403, entretanto, não constitui isoladamente evidência de
comprometimento.




Gabriel Domingues Silva                   Turma 26E4-4                                    61 de 107

### Página 63

Instituto Infnet                                                            Análise Wireshark – TP3



2.1.12  Captura diretamente na interface do container

A aquisição principal deverá ser realizada mediante a ferramenta tcpdump, executada diretamente
no container cliente.


docker exec forensic-client \
  tcpdump \
  -i eth0 \
  -p \
  -nn \
  -s 0 \
  -U \
  -Z root \
  -w /evidencias/captura_docker_container.pcap \
  ’tcp port 8080’


      Os parâmetros empregados possuem as seguintes finalidades:


 Parâmetro        Finalidade

 -i eth0              Seleciona a interface de rede monitorada

 -p                  Evita a ativação do modo promíscuo

 -nn                   Desabilita a resolução de nomes e portas

 -s 0                   Solicita o comprimento máximo de captura

 -U                Reduz o atraso na gravação dos pacotes

 -Z root          Mantém o usuário de execução para gravação no volume experimental

 -w                   Define o arquivo de saída

 tcp port 8080      Restringe a aquisição ao serviço investigado

                Tabela 27: Parâmetros utilizados na aquisição com tcpdump.


    A opção -Z root foi adotada para evitar conflitos de escrita no volume compartilhado do
laboratório.

    Em ambientes de produção, recomenda-se a utilização de um usuário dedicado à aquisição,
com permissões estritamente necessárias.

      Após o início da captura, a geração de tráfego deverá ser realizada em um segundo terminal.


docker exec forensic-client \
  bash /lab/gerar_trafego.sh


      Após a conclusão das dez requisições, a aquisição deverá ser interrompida mediante o sinal
SIGINT, permitindo que a ferramenta finalize corretamente o arquivo PCAP.


2.1.13  Automatização do procedimento de captura

Para facilitar a reprodução do experimento, foi definido um script responsável pela inicialização da
captura, geração de tráfego e encerramento da aquisição.


Gabriel Domingues Silva                   Turma 26E4-4                                    62 de 107

### Página 64

Instituto Infnet                                                            Análise Wireshark – TP3



capturar_docker.sh

#!/bin/bash

set -euo pipefail

CONTAINER="forensic-client"

PCAP="/evidencias/captura_docker_container.pcap"

docker exec "$CONTAINER" sh -c ’
    tcpdump -i eth0 -p -nn -s 0 -U -Z root \
      -w /evidencias/captura_docker_container.pcap \
      "tcp port 8080" \
      > /tmp/tcpdump.stdout \
      2> /tmp/tcpdump.stderr &

    echo $! > /tmp/tp3-tcpdump.pid
’

stop_capture() {

    docker exec "$CONTAINER" sh -c ’
        if test -f /tmp/tp3-tcpdump.pid; then
            kill -INT "$(cat /tmp/tp3-tcpdump.pid)" \
              2>/dev/null || true
        fi
    ’ || true

}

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


Gabriel Domingues Silva                   Turma 26E4-4                                    63 de 107

### Página 65

Instituto Infnet                                                            Análise Wireshark – TP3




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

    O script incorpora uma etapa de verificação da inicialização do tcpdump, reduzindo a pos-
sibilidade de geração de tráfego antes do estabelecimento do ponto de captura.


2.1.14  Aquisição complementar por namespace compartilhado

Uma abordagem alternativa consiste na execução da ferramenta de captura no container coletor.




Gabriel Domingues Silva                   Turma 26E4-4                                    64 de 107

### Página 66

Instituto Infnet                                                            Análise Wireshark – TP3



docker exec forensic-collector \
  tcpdump -i eth0 -p -nn -s 0 -U -Z root \
  -w /evidencias/captura_namespace.pcap \
  ’tcp port 8080’

     Como o coletor compartilha o namespace de rede do cliente, as interfaces observadas cor-
respondem ao mesmo contexto de comunicação.

       Essa abordagem apresenta vantagens relacionadas à separação entre a aplicação investigada
e as ferramentas responsáveis pela aquisição.

       Entretanto, o compartilhamento do namespace deve ser devidamente autorizado e docu-
mentado, uma vez que representa uma alteração no contexto operacional do ambiente.


2.1.15  Análise preliminar do arquivo PCAP

Após a aquisição, o arquivo deverá ser analisado mediante TShark e ferramentas complementares.


capinfos captura_docker_container.pcap

tshark \
  -r captura_docker_container.pcap \
  -q -z io,phs

tshark \
  -r captura_docker_container.pcap \
  -q -z conv,tcp

    A hierarquia de protocolos permite identificar os protocolos observados, enquanto a análise
de conversações TCP possibilita a identificação dos pares de comunicação.

      Para interpretar explicitamente a porta 8080 como HTTP, foi definida a seguinte configu-
ração de decodificação:


tshark \
  -r captura_docker_container.pcap \
  -d tcp.port==8080,http \
  -Y "http.request"

    A extração das requisições pode ser automatizada:


tshark \
  -r captura_docker_container.pcap \
  -d tcp.port==8080,http \
  -Y "http.request" \
  -T fields \
  -E header=y \
  -E separator=, \
  -e frame.number \
  -e frame.time_epoch \


Gabriel Domingues Silva                   Turma 26E4-4                                    65 de 107

### Página 67

Instituto Infnet                                                            Análise Wireshark – TP3



  -e ip.src \
  -e ip.dst \
  -e tcp.stream \
  -e http.request.method \
  -e http.request.uri \
  -e http.user_agent


    A extração dos códigos de resposta HTTP deverá ocorrer mediante o seguinte procedimento:


tshark \
  -r captura_docker_container.pcap \
  -d tcp.port==8080,http \
  -Y "http.response" \
  -T fields \
  -e http.response.code \
  | sort | uniq -c


Resultado sintético esperado

6 200
3 403
1 404

    A distribuição corresponde à sequência experimental de requisições previamente definida.


2.1.16  Filtros de investigação

Foram selecionados filtros destinados à identificação de eventos específicos.


 Filtro Wireshark                             Finalidade

 ip.addr == 10.20.0.10                        Comunicações associadas ao cliente

 tcp.port == 8080                                Tráfego do serviço HTTP

 http.request                                      Requisições HTTP

 http.response.code == 403                     Respostas de acesso negado

 http.response.code == 404                      Consultas a recursos inexistentes

 http.request.uri contains "/admin"            Consultas ao recurso administrativo

 tcp.analysis.retransmission                      Possíveis retransmissões TCP

 tcp.flags.reset == 1                         Segmentos de reinicialização TCP

                Tabela 28: Filtros aplicáveis à investigação do tráfego Docker.


2.1.17  Resultados experimentais de referência

Para a avaliação do procedimento, foi definido o seguinte conjunto sintético de resultados.





Gabriel Domingues Silva                   Turma 26E4-4                                    66 de 107

### Página 68

Instituto Infnet                                                            Análise Wireshark – TP3



 Indicador                                                          Valor de referência

 Requisições HTTP                                                                10

 Respostas HTTP                                                                  10

 Sessões TCP esperadas                                                             10

 Respostas HTTP 200                                                               6

 Respostas HTTP 403                                                               3

 Respostas HTTP 404                                                               1

 Pacotes descartados pelo coletor                                 A verificar

 Quantidade total de pacotes                                   A verificar

 Tamanho do arquivo PCAP                                   A verificar

                  Tabela 29: Indicadores de referência da aquisição Docker.


    A quantidade total de pacotes não foi fixada previamente, pois pode variar em função da
implementação TCP, do comportamento do kernel, da segmentação e das características da interface
virtual.

    A proporção de respostas de acesso negado corresponde a:

                                          N403
                                      P403 =    × 100                                   (12)
                                                   Ntotal

       Substituindo os valores:

                                        3
                                    P403 =  × 100 = 30%                                 (13)
                                       10

      Analogamente, a proporção de requisições bem-sucedidas corresponde a:

                                        6
                                    P200 =  × 100 = 60%                                 (14)
                                       10

    A proporção de consultas a recursos inexistentes corresponde a 10% do conjunto experi-
mental.

       Esses indicadores representam a distribuição planejada das requisições, não uma medição
de incidentes reais.


2.1.18  Preservação da evidência

A preservação do arquivo deverá ser realizada mediante o cálculo de um hash criptográfico SHA-256.


cd ../Evidencias

sha256sum captura_docker_container.pcap \
  > docker_SHA256SUMS

sha256sum -c docker_SHA256SUMS

    A análise deverá ser realizada sobre uma cópia de trabalho.


Gabriel Domingues Silva                   Turma 26E4-4                                    67 de 107

### Página 69

Instituto Infnet                                                            Análise Wireshark – TP3



mkdir -p trabalho

cp captura_docker_container.pcap \
   trabalho/captura_docker_container.pcap

    O arquivo original deverá permanecer preservado, evitando alterações não documentadas.


2.2  kubernetes_captura.txt

2.2.1  Fundamentos da arquitetura Kubernetes

O Kubernetes corresponde a uma plataforma de orquestração destinada ao gerenciamento automa-
tizado de aplicações executadas em containers.

      Sua arquitetura permite distribuir aplicações entre diferentes nós computacionais, gerenci-
ando aspectos como escalabilidade, disponibilidade, descoberta de serviços e recuperação de falhas.

       Entre seus principais componentes encontram-se:


  • Kubernetes API Server;

  • etcd;

  • Scheduler;

  • Controller Manager;

  • Kubelet;

  • Container Runtime;

  • Container Network Interface (CNI);

  • Pods;

  • Services;

  • Deployments.



 Componente         Responsabilidade                 Relevância forense

 API Server               Interface administrativa do cluster      Auditoria de operações administrati-
                                                                 vas

 etcd                 Armazenamento do estado do cluster   Configurações e estados persistidos

 Scheduler                Distribuição dos Pods                    Identificação do nó de execução

 Kubelet               Gerenciamento local dos Pods          Eventos operacionais e estados

 Container Runtime     Execução dos containers                Logs, imagens e metadados

 CNI                    Conectividade entre Pods                Interfaces, rotas e fluxos de rede

 Pod                  Unidade de execução                    Processos, comunicações e registros

 Service                Abstração de acesso aos Pods         Mapeamento de serviços e destinos

                Tabela 30: Componentes Kubernetes e sua relevância forense.



Gabriel Domingues Silva                   Turma 26E4-4                                    68 de 107

### Página 70

Instituto Infnet                                                            Análise Wireshark – TP3



2.2.2  Modelo de comunicação entre Pods

Os Pods constituem unidades fundamentais de execução no Kubernetes.

       Containers pertencentes ao mesmo Pod normalmente compartilham o namespace de rede,
incluindo endereços IP e interfaces.

    A comunicação entre Pods distintos depende da implementação de rede utilizada pelo clus-
ter.

                            Pod Cliente

                                  Container de aplicação

                                          ↓

                             Namespace de rede do Pod

                                          ↓

                                Interface virtual / CNI

                                          ↓

                              Rede do nó Kubernetes

                                          ↓

                              Rede interna do cluster

                                          ↓

                           Pod Servidor

                               Aplicação HTTP – TCP/8080


      Dependendo da implementação CNI, o tráfego pode ser transportado mediante roteamento
direto, bridges, encapsulamento VXLAN ou outros mecanismos.

       Consequentemente, o investigador deverá identificar a arquitetura efetivamente utilizada
antes de selecionar o ponto de aquisição.


2.2.3  Seleção da plataforma experimental

Para a implementação do cluster local, foi selecionada a ferramenta Kubernetes in Docker (kind).

       Essa ferramenta permite executar nós Kubernetes utilizando containers Docker, facilitando
a reprodução do laboratório sem a necessidade de provisionamento de máquinas virtuais indepen-
dentes.





Gabriel Domingues Silva                   Turma 26E4-4                                    69 de 107

### Página 71

Instituto Infnet                                                            Análise Wireshark – TP3



 Tecnologia         Finalidade

 Docker Engine       Execução dos nós do cluster

 kind                Criação do cluster Kubernetes local

 kubectl             Administração do cluster

 containerd          Runtime utilizado nos nós kind

 CNI               Comunicação entre os Pods

 tcpdump             Aquisição de tráfego

 TShark              Análise dos arquivos PCAP

                Tabela 31: Tecnologias empregadas no laboratório Kubernetes.


      As versões deverão ser registradas mediante:

docker version

kind version

kubectl version --client

kubectl version


2.2.4  Configuração do cluster

Foi definida uma arquitetura composta por um nó de controle e dois nós de execução.


kind-config.yaml

kind: Cluster
apiVersion: kind.x-k8s.io/v1alpha4

networking:

  podSubnet: "10.244.0.0/16"

  serviceSubnet: "10.96.0.0/12"

nodes:

  - role: control-plane

  - role: worker

  - role: worker

    A utilização de dois nós de execução permite investigar comunicações entre Pods localizados
em diferentes nós do cluster.

    A criação deverá ocorrer mediante:


Gabriel Domingues Silva                   Turma 26E4-4                                    70 de 107

### Página 72

Instituto Infnet                                                            Análise Wireshark – TP3



kind create cluster \
  --name forensic-lab \
  --config kind-config.yaml

    A validação inicial deverá ser realizada mediante:

kubectl cluster-info

kubectl get nodes -o wide

kubectl get pods -A -o wide

kubectl get services -A


Representação esperada dos nós

NAME                         STATUS   ROLES
forensic-lab-control-plane   Ready    control-plane
forensic-lab-worker          Ready    <none>
forensic-lab-worker2         Ready    <none>


2.2.5  Importação da imagem experimental

A imagem construída no laboratório Docker deverá ser reutilizada no cluster Kubernetes.

kind load docker-image \
  forensic-cloud-native:tp3 \
  --name forensic-lab

    A reutilização da imagem permite manter a consistência entre as aplicações executadas nos
dois ambientes.


2.2.6  Criação do namespace experimental

Para separar logicamente os recursos utilizados na investigação, foi definido um namespace exclu-
sivo.


namespace.yaml

apiVersion: v1
kind: Namespace

metadata:

  name: forensic-lab

  labels:
    purpose: forensic-analysis


Gabriel Domingues Silva                   Turma 26E4-4                                    71 de 107

### Página 73

Instituto Infnet                                                            Análise Wireshark – TP3



    A criação deverá ocorrer mediante:


kubectl apply -f namespace.yaml


2.2.7  Implementação do Pod servidor

O servidor deverá ser executado no primeiro nó de trabalho do cluster.


server.yaml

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



Gabriel Domingues Silva                   Turma 26E4-4                                    72 de 107

### Página 74

Instituto Infnet                                                            Análise Wireshark – TP3



          path: /health
          port: 8080

        initialDelaySeconds: 2
        periodSeconds: 5

      securityContext:

        allowPrivilegeEscalation: false

        capabilities:
          drop:
            - ALL

    A utilização do parâmetro nodeSelector permite determinar o nó responsável pela execução
do Pod.

    A configuração imagePullPolicy:  Never determina que a imagem previamente impor-
tada seja utilizada, evitando consultas desnecessárias a registries externos.


2.2.8  Implementação do Pod cliente

O Pod cliente deverá ser executado no segundo nó de trabalho.


client.yaml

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



Gabriel Domingues Silva                   Turma 26E4-4                                    73 de 107

### Página 75

Instituto Infnet                                                            Análise Wireshark – TP3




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
      emptyDir: {}

    O volume emptyDir permite armazenar temporariamente as evidências produzidas no Pod.
       Entretanto, esse volume não constitui armazenamento forense permanente, uma vez que seu
conteúdo poderá ser perdido com a remoção do Pod.

      Por esse motivo, os arquivos deverão ser exportados imediatamente após a aquisição.


2.2.9  Criação do Service

Foi definido um Service do tipo ClusterIP para disponibilizar o servidor HTTP dentro da rede
interna do cluster.


service.yaml

apiVersion: v1
kind: Service

metadata:

  name: forensic-service



Gabriel Domingues Silva                   Turma 26E4-4                                    74 de 107

### Página 76

Instituto Infnet                                                            Análise Wireshark – TP3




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

    A utilização do Service permite que o cliente acesse a aplicação por meio de um nome DNS
interno, independentemente do endereço IP atribuído ao Pod servidor.


2.2.10  Inicialização dos recursos

Os recursos deverão ser inicializados mediante:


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

    A configuração poderá ser inspecionada utilizando:


Gabriel Domingues Silva                   Turma 26E4-4                                    75 de 107

### Página 77

Instituto Infnet                                                            Análise Wireshark – TP3



kubectl get pods \
  -n forensic-lab \
  -o wide

kubectl get services \
  -n forensic-lab

kubectl get endpointslices \
  -n forensic-lab



 Recurso            IP ilustrativo      Localização

  forensic-server           10.244.1.2             forensic-lab-worker

  forensic-client            10.244.2.2            forensic-lab-worker2

  forensic-service          10.96.100.10         ClusterIP

                  Tabela 32: Representação do endereçamento Kubernetes.


Representação sintética do endereçamento  Os endereços apresentados são ilustrativos e
deverão ser substituídos pelos valores efetivamente atribuídos durante a criação do cluster.


2.2.11  Identificação das interfaces de rede

A inspeção das interfaces deverá ser realizada diretamente nos Pods.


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


    A investigação complementar dos nós poderá ocorrer mediante:


docker exec forensic-lab-worker \
  ip -br address

docker exec forensic-lab-worker2 \
  ip -br address


Gabriel Domingues Silva                   Turma 26E4-4                                    76 de 107

### Página 78

Instituto Infnet                                                            Análise Wireshark – TP3




docker exec forensic-lab-worker \
  ip route

docker exec forensic-lab-worker2 \
  ip route

       Esse procedimento permite identificar os segmentos responsáveis pela comunicação entre os
Pods e os nós do cluster.


2.2.12  Aquisição de tráfego entre Pods

A aquisição deverá ser realizada diretamente na interface eth0 do Pod cliente.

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
     ’tcp port 8080’

    Em um segundo terminal, deverá ser iniciada a geração das requisições experimentais.

kubectl exec \
  -n forensic-lab \
  forensic-client \
  -- bash /lab/gerar_trafego.sh \
     http://forensic-service:8080

    A comunicação ocorrerá entre Pods executados em diferentes nós do cluster.

    A utilização do Service introduz uma camada adicional de abstração, responsável por dire-
cionar a comunicação ao endpoint correspondente.


2.2.13  Exportação da evidência

Após o encerramento da captura, o arquivo deverá ser exportado para o sistema responsável pela
preservação.

kubectl cp \
  forensic-lab/forensic-client:\
/evidencias/captura_kubernetes.pcap \
  ../Evidencias/captura_kubernetes.pcap


Gabriel Domingues Silva                   Turma 26E4-4                                    77 de 107

### Página 79

Instituto Infnet                                                            Análise Wireshark – TP3



     Uma alternativa que não depende do mecanismo de arquivamento utilizado pelo comando
kubectl cp consiste na leitura direta do arquivo.


kubectl exec \
  -n forensic-lab \
  forensic-client \
  -- cat /evidencias/captura_kubernetes.pcap \
  > ../Evidencias/captura_kubernetes.pcap


    O procedimento não deverá utilizar a opção de terminal interativo, evitando possíveis alte-
rações na representação binária do arquivo.


2.2.14  Verificação da integridade da transferência

A integridade deverá ser verificada mediante a comparação dos hashes calculados antes e depois da
exportação.


kubectl exec \
  -n forensic-lab \
  forensic-client \
  -- sha256sum \
     /evidencias/captura_kubernetes.pcap


     No sistema responsável pela preservação:


sha256sum ../Evidencias/captura_kubernetes.pcap


    A condição esperada é:


                                  HPod = HHost                                      (15)

     Na qual:

  • HPod representa o hash calculado no interior do Pod;

  • HHost representa o hash calculado após a exportação da evidência.


    A igualdade dos hashes indica que não foram identificadas alterações no conteúdo binário
durante a transferência.


2.2.15  Captura complementar de consultas DNS

O Kubernetes utiliza mecanismos de descoberta de serviços baseados em DNS.

    A comunicação com o Service poderá produzir consultas relacionadas ao nome interno:


forensic-service.forensic-lab.svc.cluster.local



Gabriel Domingues Silva                   Turma 26E4-4                                    78 de 107

### Página 80

Instituto Infnet                                                            Análise Wireshark – TP3



    A captura complementar poderá incluir tráfego DNS.


kubectl exec \
  -n forensic-lab \
  forensic-client \
  -- tcpdump -i eth0 -p -nn -s 0 -U -Z root \
     -w /evidencias/kubernetes_dns.pcap \
     ’port 53 or tcp port 8080’

    A análise deverá considerar que mecanismos de cache DNS podem reduzir a quantidade de
consultas efetivamente observadas.


tshark \
  -r kubernetes_dns.pcap \
  -Y "dns" \
  -T fields \
  -e frame.time_epoch \
  -e ip.src \
  -e ip.dst \
  -e dns.qry.name \
  -e dns.a

    A correlação entre consultas DNS e conexões TCP pode auxiliar na reconstrução das relações
entre serviços distribuídos.


2.2.16  Análise dos resultados

A análise das requisições deverá utilizar os mesmos critérios estabelecidos no laboratório Docker.


tshark \
  -r captura_kubernetes.pcap \
  -d tcp.port==8080,http \
  -Y "http.request" \
  -T fields \
  -e ip.src \
  -e ip.dst \
  -e tcp.stream \
  -e http.request.uri

      Os códigos de resposta poderão ser contabilizados mediante:


tshark \
  -r captura_kubernetes.pcap \
  -d tcp.port==8080,http \
  -Y "http.response" \
  -T fields \
  -e http.response.code \
  | sort | uniq -c


Gabriel Domingues Silva                   Turma 26E4-4                                    79 de 107

### Página 81

Instituto Infnet                                                            Análise Wireshark – TP3



 Indicador                                                              Valor esperado

 Pods experimentais                                                                  2

 Nós de execução envolvidos                                                           2

 Services investigados                                                                 1

 Requisições HTTP experimentais                                                      10

 Respostas HTTP 200                                                                 6

 Respostas HTTP 403                                                                 3

 Respostas HTTP 404                                                                 1

               Tabela 33: Resultados de referência do laboratório Kubernetes.


Resultado de referência  As requisições de verificação de disponibilidade produzidas pela rea-
diness probe não integram as dez requisições experimentais.

    A identificação dessas verificações deverá considerar o endereço de origem, o User-Agent e
a ausência dos identificadores experimentais REQ-001 a REQ-010.


2.2.17  Aquisição de metadados Kubernetes

Complementarmente ao arquivo PCAP, deverão ser preservadas informações administrativas do
cluster.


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


       Esses artefatos permitem contextualizar os endereços IP, identificadores de Pods, nós de
execução e configurações de serviço existentes durante o período investigado.

    A preservação dos metadados apresenta particular relevância em razão da possibilidade de
recriação dos Pods e consequente alteração de seus endereços IP.





Gabriel Domingues Silva                   Turma 26E4-4                                    80 de 107

### Página 82

Instituto Infnet                                                            Análise Wireshark – TP3


2.3  gcp_captura_metodologia.txt

2.3.1  Fundamentos da investigação forense no GCP

O Google Cloud Platform disponibiliza serviços de infraestrutura, armazenamento, virtualização,
gerenciamento de identidades e execução de aplicações distribuídas.

      Assim como observado na AWS, a investigação forense depende dos mecanismos de obser-
vabilidade e das permissões disponibilizadas pelo provedor.

       Entre os serviços relevantes encontram-se:


  • Compute Engine;

  • Virtual Private Cloud;

  • Google Kubernetes Engine;

  • Cloud Logging;

  • Cloud Monitoring;

  • Cloud Audit Logs;

  • VPC Flow Logs;

  • Packet Mirroring;

  • Cloud Storage;

  • Identity and Access Management.


    A metodologia desenvolvida concentra-se nos mecanismos VPC Flow Logs e Packet Mirro-
ring.

       Esses recursos apresentam características complementares para a identificação de fluxos de
comunicação e aquisição de pacotes.


2.3.2 GCP VPC Flow Logs

O VPC Flow Logs permite registrar informações relacionadas a fluxos de comunicação observados
na infraestrutura de rede do Google Cloud.

      Os registros são produzidos mediante mecanismos de amostragem e agregação.

       Consequentemente, não devem ser interpretados como representações integrais de todos os
pacotes transmitidos.

       Entre os campos de interesse forense encontram-se:





Gabriel Domingues Silva                   Turma 26E4-4                                    81 de 107

### Página 83

Instituto Infnet                                                            Análise Wireshark – TP3



 Campo                    Finalidade

 connection.src_ip          Endereço IP de origem

 connection.dest_ip         Endereço IP de destino

 connection.src_port        Porta de origem

 connection.dest_port       Porta de destino

 connection.protocol          Identificador do protocolo IP

 bytes_sent                 Quantidade de bytes representada pelo registro

 packets_sent               Quantidade de pacotes representada pelo registro

 start_time                      Início do intervalo registrado

 end_time                      Final do intervalo registrado

 reporter                      Perspectiva de observação do fluxo

 src_instance               Metadados da instância de origem, quando disponíveis

 dest_instance              Metadados da instância de destino, quando disponíveis

              Tabela 34: Campos relevantes dos registros GCP VPC Flow Logs.


2.3.3  Arquitetura experimental proposta para o GCP

Foi definida uma infraestrutura conceitual composta por uma rede VPC, uma sub-rede e três
instâncias.

 Componente        Endereço          Finalidade

 forensic-vpc            –                 Rede virtual experimental

 forensic-subnet          10.30.0.0/24         Segmentação dos recursos

  gcp-client                10.30.0.10          Origem das comunicações

 gcp-server                10.30.0.20            Servidor HTTP

  gcp-collector             10.30.0.30            Coletor de tráfego espelhado

                   Tabela 35: Arquitetura conceitual do laboratório GCP.


    A infraestrutura foi definida metodologicamente, não tendo sido provisionada em uma conta
real do Google Cloud.


2.3.4  Configuração de variáveis administrativas

A configuração deverá considerar um projeto autorizado e previamente preparado para a utilização
dos serviços.


export PROJECT_ID="PROJETO_AUTORIZADO"

export REGION="us-central1"

export ZONE="us-central1-a"

export NETWORK="forensic-vpc"


Gabriel Domingues Silva                   Turma 26E4-4                                    82 de 107

### Página 84

Instituto Infnet                                                            Análise Wireshark – TP3




export SUBNET="forensic-subnet"

gcloud config set project "$PROJECT_ID"


    A identificação da conta e do projeto deverá ser preservada como parte dos registros admi-
nistrativos.


gcloud config list

gcloud auth list

gcloud version


2.3.5  Criação da rede experimental

A rede poderá ser criada mediante:


gcloud compute networks create "$NETWORK" \
  --subnet-mode=custom


    A criação da sub-rede deverá considerar a habilitação dos registros de fluxo.


gcloud compute networks subnets create "$SUBNET" \
  --network="$NETWORK" \
  --region="$REGION" \
  --range=10.30.0.0/24 \
  --enable-flow-logs \
  --logging-aggregation-interval=interval-5-sec \
  --logging-flow-sampling=1.0 \
  --logging-metadata=include-all


    A configuração de amostragem secundária igual a 1.0 não elimina os mecanismos de amos-
tragem primária existentes na infraestrutura.

       Portanto, não representa garantia de observação de todos os pacotes transmitidos.


2.3.6  Habilitação em uma sub-rede existente

Caso a sub-rede já exista, a configuração poderá ser alterada mediante:


gcloud compute networks subnets update "$SUBNET" \
  --region="$REGION" \
  --enable-flow-logs \
  --logging-aggregation-interval=interval-5-sec \
  --logging-flow-sampling=1.0 \
  --logging-metadata=include-all



Gabriel Domingues Silva                   Turma 26E4-4                                    83 de 107

### Página 85

Instituto Infnet                                                            Análise Wireshark – TP3



    A configuração deverá ser posteriormente inspecionada.


gcloud compute networks subnets describe "$SUBNET" \
  --region="$REGION" \
  --format=json > gcp_subnet_metadata.json


2.3.7  Consulta dos registros mediante Cloud Logging

Os registros de fluxo podem ser consultados mediante a interface Cloud Logging.

    Um filtro destinado à identificação das comunicações associadas ao servidor experimental
pode ser representado da seguinte forma:


resource.type="gce_subnetwork"

log_id("compute.googleapis.com/vpc_flows")

jsonPayload.connection.dest_ip="10.30.0.20"

jsonPayload.connection.dest_port=8080


    A consulta mediante Google Cloud CLI poderá ser realizada utilizando:


gcloud logging read \
  ’log_id("compute.googleapis.com/vpc_flows")
   AND jsonPayload.connection.dest_ip="10.30.0.20"
   AND jsonPayload.connection.dest_port=8080’ \
  --freshness=1h \
  --limit=1000 \
  --format=json \
  > gcp_flow_logs.json


      Para uma investigação formal, recomenda-se a utilização de intervalos temporais absolutos,
devidamente registrados em UTC.


2.3.8  Representação sintética de um registro de fluxo

{
  "connection": {
    "src_ip": "10.30.0.10",
    "dest_ip": "10.30.0.20",
    "src_port": 49152,
    "dest_port": 8080,
    "protocol": 6
  },

  "bytes_sent": "840",




Gabriel Domingues Silva                   Turma 26E4-4                                    84 de 107

### Página 86

Instituto Infnet                                                            Análise Wireshark – TP3



  "packets_sent": "8",

  "start_time": "2026-12-01T15:00:10Z",

  "end_time": "2026-12-01T15:00:11Z",

  "reporter": "SRC"
}


    O registro representa uma comunicação TCP originada na instância cliente e destinada ao
servidor HTTP.

      Os valores são sintéticos e possuem finalidade exclusivamente demonstrativa.

    A identificação de códigos de resposta HTTP, como 200, 403 ou 404, não pode ser realizada
diretamente a partir desse conjunto de metadados de fluxo.

      Para essa finalidade, torna-se necessária a correlação com registros de aplicação ou evidên-
cias de pacotes.


2.3.9 GCP Packet Mirroring

O Packet Mirroring permite copiar tráfego de rede associado a recursos selecionados e encaminhá-lo
a uma infraestrutura responsável pela inspeção.

      Sua utilização apresenta relevância para:


  • Monitoramento de comunicações;

  • Investigação de incidentes;

  • Análise de protocolos;

  • Identificação de comportamentos anômalos;

  • Alimentação de sensores IDS;

  • Preservação de pacotes;

  • Correlação com registros administrativos.


    A arquitetura utiliza uma política de espelhamento associada a recursos monitorados e a
um destino coletor.

    O destino é normalmente implementado mediante um balanceador de carga interno compa-
tível, configurado para atuar como coletor de Packet Mirroring.





Gabriel Domingues Silva                   Turma 26E4-4                                    85 de 107

### Página 87

Instituto Infnet                                                            Análise Wireshark – TP3



                            Google Cloud VPC

                                       Instância gcp-client

                             ↕Comunicação original ↕

                                       Instância gcp-server


                              Política de Packet Mirroring

                           Seleção de instâncias, protocolos e direção

                                          ↓

                    Internal Passthrough Network Load Balancer

                                          ↓

                                        Instância coletora

                                          ↓

                         tcpdump / IDS / Análise forense

                                          ↓

                              Arquivo PCAP


       Diferentemente da implementação experimental de encapsulamento VXLAN desenvolvida
na Atividade 1, a metodologia GCP deverá considerar os mecanismos específicos de entrega de
tráfego do Packet Mirroring.

      Não se deve presumir que ambos os provedores apresentem o mesmo formato de encapsula-
mento no coletor.


2.3.10  Componentes da infraestrutura coletora

A infraestrutura deverá possuir:


   1. Instâncias responsáveis pela coleta;

   2. Grupo de instâncias associado aos coletores;

   3. Health check compatível;

   4. Backend service regional;

   5. Forwarding rule configurada como coletor de espelhamento;

   6. Política de Packet Mirroring;

   7. Regras de firewall compatíveis com o funcionamento da infraestrutura.


    A criação da política pressupõe que esses componentes tenham sido previamente configura-
dos.




Gabriel Domingues Silva                   Turma 26E4-4                                    86 de 107

### Página 88

Instituto Infnet                                                            Análise Wireshark – TP3



2.3.11  Criação da política de espelhamento

Considerando uma forwarding rule denominada forensic-mirror-ilb, a política poderá ser re-
presentada mediante:


gcloud compute packet-mirrorings create \
  forensic-mirror-policy \
  --region="$REGION" \
  --network="$NETWORK" \
  --collector-ilb=forensic-mirror-ilb \
  --mirrored-tags=forensic-source \
  --filter-protocols=tcp \
  --filter-direction=BOTH

      As instâncias monitoradas deverão possuir a tag forensic-source.
    A política seleciona comunicações TCP nas direções de entrada e saída dos recursos moni-
torados.

    A configuração não restringe isoladamente a aquisição à porta TCP 8080, sendo necessário
aplicar um filtro complementar no coletor quando essa restrição for desejada.


2.3.12  Inspeção da política

A identificação e preservação da configuração poderão ser realizadas mediante:


gcloud compute packet-mirrorings list

gcloud compute packet-mirrorings describe \
  forensic-mirror-policy \
  --region="$REGION" \
  --format=json \
  > gcp_packet_mirroring_metadata.json


    A preservação desses registros permite identificar quais recursos e protocolos estavam asso-
ciados à política durante o período investigado.


2.3.13  Captura na instância coletora

A identificação das interfaces deverá ocorrer antes do início da aquisição.


ip -br address

ip route

sudo tcpdump -D

       Considerando que a interface identificada seja ens4, a aquisição poderá ser realizada medi-
ante:


Gabriel Domingues Silva                   Turma 26E4-4                                    87 de 107

### Página 89

Instituto Infnet                                                            Análise Wireshark – TP3



sudo tcpdump \
  -i ens4 \
  -nn \
  -s 0 \
  -U \
  -w captura_gcp_mirroring.pcap \
  ’tcp port 8080’

    O nome da interface deverá ser substituído pelo valor efetivamente identificado na instância
coletora.


2.3.14  Preservação dos registros administrativos

A investigação deverá considerar também os eventos administrativos registrados pelo Cloud Audit
Logs.


gcloud logging read \
  ’log_id("cloudaudit.googleapis.com/activity")
   AND protoPayload.serviceName="compute.googleapis.com"’ \
  --freshness=24h \
  --limit=1000 \
  --format=json \
  > gcp_audit_logs.json

       Esses registros podem auxiliar na identificação de:


  • Criação de instâncias;

  • Alteração de regras de firewall;

  • Modificação de configurações de rede;

  • Criação de políticas de espelhamento;

  • Alteração de recursos administrativos;

  • Exclusão de componentes da infraestrutura.


    A correlação entre registros administrativos e evidências de rede permite contextualizar
mudanças ocorridas durante o período investigado.


2.3.15  Limitações metodológicas

A investigação baseada em recursos GCP deverá considerar:


  • Amostragem dos registros de fluxo;

  • Intervalos de agregação;

  • Permissões administrativas;


Gabriel Domingues Silva                   Turma 26E4-4                                    88 de 107

### Página 90

Instituto Infnet                                                            Análise Wireshark – TP3



  • Configuração de retenção;

  • Possibilidade de descarte de pacotes;

  • Capacidade da infraestrutura coletora;

  • Criptografia dos protocolos de aplicação;

  • Custos associados ao armazenamento e processamento;

  • Restrições regionais e arquiteturais;

  • Volatilidade dos recursos monitorados.


    A utilização conjunta de Packet Mirroring, VPC Flow Logs, Cloud Logging e Cloud Audit
Logs proporciona diferentes perspectivas sobre os eventos investigados.


2.4  container_logs_analise.txt

2.4.1  Fundamentos da análise de logs

Os registros produzidos por containers constituem artefatos fundamentais para a investigação de
aplicações distribuídas.

       Esses registros podem representar eventos relacionados ao funcionamento das aplicações,
erros operacionais, requisições recebidas, alterações administrativas e comportamentos potencial-
mente suspeitos.

    Em ambientes Docker, destacam-se três fontes principais:


   1. Saída padrão da aplicação, denominada stdout;

   2. Saída de erro padrão, denominada stderr;

   3. Registros administrativos produzidos pelo Docker Engine e pelo runtime.



 Fonte            Conteúdo                          Relevância forense

 stdout              Eventos operacionais da aplicação        Reconstrução de atividades legítimas

 stderr               Erros e alertas produzidos pela aplica-   Identificação de falhas e eventos relevan-
                      ção                                          tes

 Docker Events       Eventos administrativos                  Criação, execução e alterações de con-
                                                                     tainers

 Docker Inspect       Configuração e estado do container        Identificação de recursos e privilégios

 Runtime Logs        Eventos internos da plataforma          Diagnóstico de falhas operacionais

                   Tabela 36: Principais fontes de registros em containers.





Gabriel Domingues Silva                   Turma 26E4-4                                    89 de 107

### Página 91

Instituto Infnet                                                            Análise Wireshark – TP3



2.4.2  Identificação do mecanismo de logging

A identificação do driver de logging deverá ser realizada mediante:


docker info --format ’{{.LoggingDriver}}’

docker inspect forensic-server \
  --format ’{{json .HostConfig.LogConfig}}’

docker inspect forensic-server \
  --format ’{{.LogPath}}’


    O ambiente experimental utiliza explicitamente o driver json-file.
       Esse driver armazena registros associados à saída padrão e à saída de erro em uma estrutura
JSON.


2.4.3  Aquisição de stdout e stderr

Os registros deverão ser exportados separadamente.


docker logs \
  --timestamps \
  forensic-server \
  > ../Evidencias/container_stdout.log \
  2> ../Evidencias/container_stderr.log


    A separação pressupõe que o container não tenha sido configurado com um terminal TTY
que combine os fluxos.

    A preservação complementar dos registros originais do driver de logging permite manter
informações relacionadas à origem de cada evento.


LOG_PATH=$(docker inspect \
  --format ’{{.LogPath}}’ \
  forensic-server)

sudo cp "$LOG_PATH" \
  ../Evidencias/container_runtime_raw.jsonl


    O acesso direto ao caminho de armazenamento pressupõe um host Linux com acesso ao
sistema de arquivos do Docker Engine.

    Em ambientes Docker Desktop, esse caminho pode estar localizado na máquina virtual
responsável pela execução do runtime.

    A aquisição de um arquivo de log ativo deverá considerar a possibilidade de alterações
concorrentes e rotação durante o procedimento.





Gabriel Domingues Silva                   Turma 26E4-4                                    90 de 107

### Página 92

Instituto Infnet                                                            Análise Wireshark – TP3



2.4.4  Representação de um registro legítimo

{
  "timestamp": "2026-12-01T15:00:10Z",
  "source_ip": "10.20.0.10",
  "method": "GET",
  "path": "/health",
  "status": 200,
  "request_id": "REQ-001",
  "severity": "INFO"
}


    O registro representa uma consulta legítima destinada à verificação de disponibilidade do
serviço.


2.4.5  Representação de um evento suspeito

{
  "timestamp": "2026-12-01T15:00:14Z",
  "source_ip": "10.20.0.10",
  "method": "GET",
  "path": "/admin",
  "status": 403,
  "request_id": "REQ-005",
  "severity": "WARNING"
}


    O evento representa uma tentativa de acesso a um recurso administrativo protegido.

    A resposta HTTP 403 indica que o servidor recusou a operação solicitada.

       Entretanto, a identificação de uma tentativa de acesso negado não permite concluir isola-
damente que houve exploração de vulnerabilidades ou comprometimento da aplicação.


2.4.6  Identificação de padrões temporais

A repetição de consultas a recursos protegidos pode representar um comportamento de interesse
para a investigação.

       Foi definido o seguinte conjunto de eventos sintéticos.





Gabriel Domingues Silva                   Turma 26E4-4                                    91 de 107

### Página 93

Instituto Infnet                                                            Análise Wireshark – TP3



 Hora UTC    Identificador  Recurso                            HTTP

 15:00:10      REQ-001        /health                                                  200

 15:00:11      REQ-002        /api/status                                               200

 15:00:12      REQ-003        /api/data                                                200

 15:00:13      REQ-004        /api/data                                                200

 15:00:14      REQ-005       /admin                                                  403

 15:00:15      REQ-006       /admin                                                  403

 15:00:16      REQ-007         /api/restricted                                            403

 15:00:17      REQ-008       /unknown                                                404

 15:00:18      REQ-009        /api/status                                               200

 15:00:19      REQ-010        /health                                                  200

                Tabela 37: Linha temporal sintética dos eventos de aplicação.


    A sequência permite identificar três tentativas consecutivas de acesso a recursos protegidos,
seguidas de uma consulta a um recurso inexistente.

       Esse comportamento é compatível com uma hipótese de reconhecimento de recursos de
aplicação.

     No contexto experimental, entretanto, os eventos foram intencionalmente definidos para
validar os mecanismos de investigação.


2.4.7  Processamento automatizado dos registros

Para facilitar a análise, foi especificado um script Python destinado ao processamento dos registros
estruturados.


analisar_logs.py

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




Gabriel Domingues Silva                   Turma 26E4-4                                    92 de 107

### Página 94

Instituto Infnet                                                            Análise Wireshark – TP3




for file in FILES:

    with file.open(
        encoding="utf-8"
    ) as stream:

        for line in stream:

            start = line.find("{")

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


Gabriel Domingues Silva                   Turma 26E4-4                                    93 de 107

### Página 95

Instituto Infnet                                                            Análise Wireshark – TP3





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

            alerts.append({
                "source_ip": source,

                "classification":


Gabriel Domingues Silva                   Turma 26E4-4                                    94 de 107

### Página 96

Instituto Infnet                                                            Análise Wireshark – TP3



                    "repeated_denied_access",

                "window_seconds": 10,

                "attempts": len(window),

                "request_ids": [
                    item["request_id"]
                    for item in window
                ]
            })



report = {
    "total_events": len(events),

    "invalid_lines": invalid,

    "http_status": dict(status_count),

    "source_addresses": dict(source_count),

    "alerts": alerts
}



print(
    json.dumps(
        report,
        indent=2,
        ensure_ascii=False
    )
)

    O script realiza as seguintes operações:

   1. Leitura dos registros stdout e stderr;

   2. Identificação das estruturas JSON;

   3. Preservação da identificação da fonte;

   4. Ordenação cronológica dos eventos;

   5. Contabilização dos códigos HTTP;

   6. Agrupamento por endereço IP;

   7. Identificação de respostas HTTP 403;

   8. Avaliação de janelas temporais;


Gabriel Domingues Silva                   Turma 26E4-4                                    95 de 107

### Página 97

Instituto Infnet                                                            Análise Wireshark – TP3



   9. Geração de alertas estruturados.


    O critério experimental considera três ou mais respostas HTTP 403 provenientes do mesmo
endereço IP dentro de uma janela de dez segundos.

       Esse limiar foi definido exclusivamente para a validação do laboratório, devendo ser ajustado
conforme o comportamento normal de ambientes reais.


2.4.8  Resultado sintético da análise automatizada

{
  "total_events": 10,

  "invalid_lines": 0,

  "http_status": {
    "200": 6,
    "403": 3,
    "404": 1
  },

  "source_addresses": {
    "10.20.0.10": 10
  },

  "alerts": [
    {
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
    }
  ]
}


    O resultado representa a saída esperada do processamento dos dez eventos experimentais,
considerando que os arquivos de entrada contenham exclusivamente os registros correspondentes à
janela de aquisição.



Gabriel Domingues Silva                   Turma 26E4-4                                    96 de 107

### Página 98

Instituto Infnet                                                            Análise Wireshark – TP3



2.4.9  Correlação entre logs e evidências PCAP

A correlação entre registros de aplicação e evidências de rede permite verificar a consistência das
informações observadas em diferentes fontes.

      Os principais elementos de correlação são:


  • Endereço IP de origem;

  • Endereço IP de destino;

  • Porta de origem;

  • Porta de destino;

  • Timestamp;

  • Método HTTP;

  • Recurso solicitado;

  • Código de resposta;

  • Identificador da requisição.


                              Arquivo PCAP

                               IP, porta, timestamp e conteúdo HTTP

                                          ↓

                                     Identificação do fluxo TCP

                                          ↓

                              Extração da requisição HTTP

                                          ↓

                                   Identificação do X-Request-ID

                                          ↓

                         Correlação com stdout e stderr

                                          ↓

                          Validação do recurso e código de resposta

                                          ↓

                           Reconstrução cronológica


    A presença do cabeçalho X-Request-ID permite reduzir ambiguidades relacionadas à asso-
ciação de eventos temporalmente próximos.

      Para visualizar os cabeçalhos HTTP:


Gabriel Domingues Silva                   Turma 26E4-4                                    97 de 107

### Página 99

Instituto Infnet                                                            Análise Wireshark – TP3



tshark \
  -r captura_docker_container.pcap \
  -d tcp.port==8080,http \
  -Y "http.request" \
  -V

    A inspeção do conteúdo deverá permitir a identificação dos cabeçalhos experimentais asso-
ciados às requisições.


2.4.10  Matriz de correlação


 Evento       Recurso                HTTP  Fonte complementar

 REQ-001        /health                              200     stdout

 REQ-002        /api/status                           200     stdout

 REQ-003       /api/data                            200     stdout

 REQ-004       /api/data                            200     stdout

 REQ-005      /admin                              403     stderr

 REQ-006      /admin                              403     stderr

 REQ-007        /api/restricted                        403     stderr

 REQ-008      /unknown                            404     stdout

 REQ-009        /api/status                           200     stdout

 REQ-010        /health                              200     stdout

              Tabela 38: Matriz experimental de correlação entre PCAP e logs.


A taxa de correlação poderá ser calculada mediante:

                                                     Ncorrelacionados
                                       Tcorrelacao =         × 100                            (16)
                                                   Nesperados

       Considerando o cenário de referência:

                                         10
                                         Tcorrelacao =  × 100 = 100%                              (17)
                                         10

    O valor representa a meta de correlação estabelecida para o laboratório, devendo ser con-
firmado após a aquisição efetiva das evidências.


2.4.11  Aquisição de eventos administrativos Docker

Os eventos administrativos podem ser coletados mediante o comando docker events.

docker events \
  --since "2026-12-01T14:55:00Z" \
  --until "2026-12-01T15:10:00Z" \
  --format ’{{json .}}’ \
  > ../Evidencias/docker_events.jsonl


Gabriel Domingues Silva                   Turma 26E4-4                                    98 de 107

### Página 100

Instituto Infnet                                                            Análise Wireshark – TP3



    O intervalo deverá ser substituído pela janela temporal efetivamente utilizada na execução.

       Entre os eventos relevantes encontram-se:

 Evento             Significado

 create               Criação de container

  start                   Inicialização do container

 stop                 Interrupção do container

  die                 Encerramento do processo principal

 exec_create          Criação de uma execução adicional

 exec_start            Inicialização de execução adicional

 exec_die            Encerramento de execução adicional

 connect              Associação a uma rede

 disconnect         Remoção de associação de rede

 destroy              Exclusão do container

                  Tabela 39: Eventos administrativos relevantes do Docker.


    A coleta deverá ocorrer preferencialmente durante o experimento, uma vez que o histórico
de eventos disponibilizado pelo Docker Engine possui limitações.


2.4.12  Aquisição de metadados e alterações

Os metadados deverão ser preservados mediante:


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


    A análise deverá considerar a possibilidade de existência de informações sensíveis nos me-
tadados, incluindo variáveis de ambiente e configurações de aplicações.


2.4.13  Análise de logs Kubernetes

No Kubernetes, os registros de containers podem ser consultados mediante o comando kubectl
logs.


Gabriel Domingues Silva                   Turma 26E4-4                                    99 de 107

### Página 101

Instituto Infnet                                                            Análise Wireshark – TP3



kubectl logs \
  -n forensic-lab \
  forensic-server \
  --timestamps \
  > ../Evidencias/kubernetes_logs.txt

      Caso o container tenha sido reiniciado, os registros da execução anterior poderão estar
disponíveis mediante:

kubectl logs \
  -n forensic-lab \
  forensic-server \
  --previous \
  --timestamps

    A disponibilidade desses registros depende da existência de uma execução anterior e das
políticas de retenção do runtime.

    O comando convencional kubectl logs não deve ser interpretado como garantia de sepa-
ração entre stdout e stderr.

      Quando necessária, essa distinção deverá considerar os registros originais do runtime e suas
permissões de acesso.


2.4.14  Formato de logs do Container Runtime Interface

Os registros de containers em ambientes Kubernetes podem ser armazenados conforme o formato
CRI.

     Uma representação conceitual encontra-se a seguir:

2026-12-01T15:00:10Z stdout F {"status":200}
2026-12-01T15:00:14Z stderr F {"status":403}

      Os componentes representam:

  • Timestamp do evento;

  • Identificação do fluxo stdout ou stderr;

  • Indicador de registro completo ou parcial;

  • Conteúdo produzido pela aplicação.

    Em ambientes Linux, os registros podem estar associados a diretórios como:

/var/log/pods/

/var/log/containers/

    A identificação dos caminhos efetivos deverá considerar a configuração do Kubelet e do
runtime.


Gabriel Domingues Silva                   Turma 26E4-4                                   100 de 107

### Página 102

Instituto Infnet                                                            Análise Wireshark – TP3



2.4.15  Classificação dos eventos investigados


 Evento             Classificação                        Interpretação

 Consulta /health     Informativo                               Verificação de disponibilidade

 Consulta             Informativo                            Consulta operacional
 /api/status

 Consulta /api/data   Informativo                            Acesso a dados experimentais

 Consulta /admin     Atenção                                 Tentativa de acesso administrativo ne-
                                                        gada

 Consulta            Atenção                                 Tentativa de acesso a recurso protegido
 /api/restricted

 Consulta    /unk-   Informativo ou atenção                    Possível erro ou reconhecimento de re-
 nown                                                          cursos

 Três respostas 403    Alerta experimental                   Padrão de acessos negados consecutivos

                 Tabela 40: Classificação dos eventos observados no cenário.


2.4.16  Hipóteses investigativas

A sequência de eventos permite estabelecer diferentes hipóteses:

   1. Tentativas legítimas realizadas por um usuário sem privilégios administrativos;

   2. Erro de configuração de uma aplicação cliente;

   3. Execução de testes automatizados;

   4. Reconhecimento de recursos de aplicação;

   5. Tentativas de acesso a funcionalidades restritas.

    A diferenciação entre essas hipóteses exige evidências complementares, incluindo contexto
administrativo, identidade do usuário, histórico de atividades e características da aplicação.

     No cenário experimental, os eventos correspondem à execução controlada do gerador de
tráfego.

      Não foram estabelecidas evidências de exploração bem-sucedida, alteração indevida de ar-
quivos ou exfiltração de informações.


2.5  comparativo_cloud_captura.md

2.5.1  Comparação das arquiteturas investigadas

As tecnologias analisadas nas Atividades 1 e 2 apresentam diferentes mecanismos de isolamento,
gerenciamento e observabilidade.

      Enquanto Docker e Kubernetes concentram-se na execução e orquestração de aplicações,
AWS e GCP disponibilizam infraestruturas mais abrangentes de computação em nuvem.

    A investigação deverá considerar essas diferenças arquiteturais para selecionar adequada-
mente as fontes de evidência.


Gabriel Domingues Silva                   Turma 26E4-4                                   101 de 107

### Página 103

Instituto Infnet                                                            Análise Wireshark – TP3




  Critério          Docker             Kubernetes      AWS          GCP

 Unidade principal    Container            Pod                      Instância EC2            Instância   Compute
                                                                                         Engine

  Isolamento          Namespaces            Namespaces e Pods      Virtualização            Virtualização

 Gerenciamento      Docker Engine           Control Plane          APIs AWS            APIs GCP

 Rede                Bridge e veth         CNI e Services       VPC e ENI         VPC e interfaces virtu-
                                                                                                                  ais

 Captura           tcpdump             tcpdump no Pod ou nó    Traffic Mirroring        Packet Mirroring

  Registros de fluxo    Ferramentas adicionais   Dependente da imple-  VPC Flow Logs      VPC Flow Logs
                                          mentação

 Logs de aplicação    Docker Logs             kubectl logs           CloudWatch Logs       Cloud Logging

  Auditoria           Docker Events          Audit Logs              CloudTrail             Cloud Audit Logs

  Volatilidade         Elevada               Muito elevada            Variável                  Variável

              Tabela 41: Comparação arquitetural das plataformas investigadas.


2.5.2  Comparação dos mecanismos de captura



  Característica     Docker             Kubernetes      AWS          GCP

 Ponto de aquisição    Namespace ou bridge    Pod, CNI ou nó       ENI selecionada         Recurso monitorado

 Captura integral       Possível                  Possível               Conforme filtro e cole-   Conforme  política  e
                                                                              tor                        coletor

  Payload               Disponível    quando   Disponível    quando   Disponível no tráfego   Disponível no tráfego
                      capturado              capturado               espelhado               espelhado

 Formato PCAP      tcpdump             tcpdump                Coletor externo          Coletor externo

  Tráfego interno        Visível no ponto ade-   Dependente do ponto   Conforme origem sele-   Conforme recurso sele-
                     quado                 de aquisição             cionada                 cionado

  Criptografia        Não removida         Não removida         Não removida         Não removida

 Amostragem        Não obrigatória         Dependente da  ferra-   Flow Logs agregados    Flow Logs amostrados
                                         menta

                Tabela 42: Comparação dos mecanismos de aquisição de rede.


2.5.3  Comparação dos artefatos disponíveis



 Artefato           Docker             Kubernetes      AWS          GCP

 PCAP              Sim                 Sim                   Via coletor            Via coletor

 Logs de aplicação       stdout/stderr          Logs CRI             CloudWatch           Cloud Logging

 Metadados             docker inspect        API Kubernetes      EC2 API            Compute API

  Eventos administrati-   Docker Events          Audit Logs             CloudTrail            Cloud Audit Logs
  vos

 Estado de armazena-   Volumes e camadas     Volumes e PVCs        Snapshots EBS         Snapshots de disco
 mento

  Configuração de rede   Network Inspect      CNI e Services       VPC e ENI        VPC e sub-redes

  Identidade             Usuários e processos     Service Accounts     IAM                 Cloud IAM

                  Tabela 43: Comparação dos artefatos forenses disponíveis.





Gabriel Domingues Silva                   Turma 26E4-4                                   102 de 107

### Página 104

Instituto Infnet                                                            Análise Wireshark – TP3



2.5.4  Comparação entre registros de fluxo AWS e GCP


 Característica    AWS VPC Flow Logs         GCP VPC Flow Logs

 Natureza             Metadados agregados de fluxo         Metadados amostrados e agregados

 Endereços IP           Disponíveis                             Disponíveis

 Portas                 Disponíveis                             Disponíveis

 Protocolos             Disponíveis                             Disponíveis

 Contagem de bytes     Disponível                              Disponível

 Contagem de pacotes   Disponível                              Disponível

 Decisão de acesso     Campo ACCEPT ou REJECT        Não possui equivalência direta no regis-
                                                                     tro padrão

 Payload            Não disponível                    Não disponível

 Destino dos registros   CloudWatch, S3 ou Firehose           Cloud Logging e destinos de exporta-
                                                             ção

                  Tabela 44: Comparação dos mecanismos VPC Flow Logs.


Os registros de fluxo dos dois provedores permitem identificar relações de comunicação, mas não
devem ser considerados substitutos de arquivos PCAP.


2.5.5  Comparação entre Traffic Mirroring e Packet Mirroring


 Característica    AWS Traffic Mirroring        GCP Packet Mirroring

 Origem             ENIs compatíveis                      Recursos selecionados pela política

 Configuração          Source, target, filter e session             Política de espelhamento

 Destino            ENI ou destino compatível               Infraestrutura coletora associada a ba-
                                                               lanceador interno

 Transporte           Encapsulamento VXLAN               Entrega conforme arquitetura do Pac-
                                                                  ket Mirroring

 Filtragem            Regras de espelhamento                 Protocolos, CIDRs e direção

 Análise                Coletor e ferramentas externas           Coletor e ferramentas externas

 Geração de PCAP    Mediante ferramenta de aquisição       Mediante ferramenta de aquisição

            Tabela 45: Comparação dos mecanismos de espelhamento AWS e GCP.


2.5.6  Matriz qualitativa de capacidades forenses

Foi estabelecida uma matriz qualitativa para representar as capacidades de investigação das plata-
formas.

    A classificação utiliza três níveis:


  • Alta: capacidade diretamente disponível mediante configuração apropriada;

  • Média: capacidade dependente de instrumentação complementar;



Gabriel Domingues Silva                   Turma 26E4-4                                   103 de 107

### Página 105

Instituto Infnet                                                            Análise Wireshark – TP3



  • Baixa: capacidade limitada pela arquitetura ou pelo acesso disponível.



 Capacidade                                          Docker   K8s  AWS GCP

 Captura localizada                                                Alta     Alta    Alta    Alta

 Captura distribuída                                          Média    Alta    Alta    Alta

 Acesso ao host físico                                               Alta    Média   Baixa   Baixa

 Auditoria administrativa                                      Média    Alta    Alta    Alta

 Centralização de logs                                        Média    Alta    Alta    Alta

 Preservação de disco                                         Média   Média   Alta    Alta

  Identificação de recursos                                           Alta     Alta    Alta    Alta

 Automação de aquisição                                            Alta     Alta    Alta    Alta

                   Tabela 46: Matriz qualitativa de capacidades forenses.


    A classificação representa uma avaliação arquitetural qualitativa, não um benchmark de
desempenho ou uma medição quantitativa das plataformas.

    O acesso ao host Docker pressupõe uma instalação autogerenciada, enquanto o acesso aos
nós Kubernetes depende do modelo de implantação utilizado.


2.5.7  Metodologia consolidada de investigação

Com base nos mecanismos estudados, foi definida uma metodologia aplicável à investigação de
ambientes cloud-native.





Gabriel Domingues Silva                   Turma 26E4-4                                   104 de 107

### Página 106

Instituto Infnet                                                            Análise Wireshark – TP3



                                1. Identificação do incidente

                                          ↓

                           2. Delimitação do escopo autorizado

                                          ↓

                               3. Identificação da arquitetura

                              Containers, Pods, instâncias e redes

                                          ↓

                              4. Preservação de dados voláteis

                                Processos, conexões e metadados

                                          ↓

                             5. Seleção dos pontos de aquisição

                                Interfaces, namespaces e espelhamento

                                          ↓

                                 6. Aquisição de evidências

                     PCAP, logs e registros administrativos

                                          ↓

                                7. Verificação de integridade

                           SHA-256 e cadeia de custódia

                                          ↓

                                  8. Correlação de eventos

                             Rede, aplicação e infraestrutura

                                          ↓

                                9. Reconstrução cronológica

                                          ↓

                           10. Documentação dos resultados


    A metodologia considera a volatilidade dos recursos e a necessidade de preservar informações
antes que ocorram alterações administrativas, reinicializações ou exclusões.


2.5.8  Cadeia de custódia dos artefatos

Os artefatos produzidos deverão ser identificados individualmente.





Gabriel Domingues Silva                   Turma 26E4-4                                   105 de 107

### Página 107

Instituto Infnet                                                            Análise Wireshark – TP3




 ID         Artefato                        Origem             Finalidade

 AT2-EV01   captura_docker_container.pcap          Docker               Comunicações do container

 AT2-EV02   captura_kubernetes.pcap                Kubernetes           Comunicações entre Pods

 AT2-EV03   container_stdout.log                      Aplicação             Eventos operacionais

 AT2-EV04   container_stderr.log                      Aplicação             Eventos de acesso negado

 AT2-EV05   docker_events.jsonl                     Docker Engine        Eventos administrativos

 AT2-EV06   docker_inspect.json                     Docker Engine        Metadados do container

 AT2-EV07   kubernetes_logs.txt                     Kubernetes            Registros da aplicação

 AT2-EV08   kubernetes_pods.json                API Kubernetes      Metadados dos Pods

 AT2-EV09  SHA256SUMS                           Sistema coletor         Verificação de integridade

                Tabela 47: Inventário previsto das evidências da Atividade 2.


2.5.9  Geração do manifesto de integridade

O manifesto deverá ser produzido após a finalização dos arquivos de evidência.

cd Atividade_2/Evidencias

find . -maxdepth 1 \
  -type f \
  ! -name SHA256SUMS \
  -print0 \
  | sort -z \
  | xargs -0 sha256sum \
  > SHA256SUMS

    A validação poderá ser realizada mediante:

sha256sum -c SHA256SUMS

      Os hashes deverão ser calculados sobre os arquivos efetivamente gerados, não sendo apro-
priada a atribuição antecipada de valores criptográficos.


2.5.10  Avaliação consolidada dos resultados

Os cenários experimentais Docker e Kubernetes foram projetados para reproduzir a mesma sequên-
cia de comunicações.


 Indicador planejado                                    Docker  Kubernetes  Total

 Requisições HTTP                                                 10          10         20

 Respostas HTTP 200                                               6           6         12

 Respostas HTTP 403                                               3           3          6

 Respostas HTTP 404                                               1           1          2

 Alertas experimentais                                               1           1          2

 Arquivos PCAP principais                                          1           1          2

               Tabela 48: Consolidação dos resultados experimentais previstos.



Gabriel Domingues Silva                   Turma 26E4-4                                   106 de 107

### Página 108

Instituto Infnet                                                            Análise Wireshark – TP3



    A utilização da mesma aplicação e sequência de requisições permite comparar os proce-
dimentos de aquisição independentemente das diferenças arquiteturais existentes entre Docker e
Kubernetes.

    A quantidade de pacotes, o tamanho das evidências e as características temporais deverão
ser avaliados após a execução dos respectivos laboratórios.


2.6  flag_atividade2.txt

A flag solicitada para a Atividade 2 corresponde à identificação textual do objetivo estabelecido
para a investigação dos ambientes cloud-native.


                   FLAG – ATIVIDADE 2

                 Captura em GCP Docker e Kubernetes implementada


    O arquivo flag_atividade2.txt deverá conter exclusivamente a seguinte expressão:


Captura em GCP Docker e Kubernetes implementada


    A expressão corresponde à flag definida pelo enunciado da atividade.  Sua inclusão no
relatório não substitui a execução e validação dos procedimentos experimentais.





Gabriel Domingues Silva                   Turma 26E4-4                                   107 de 107
