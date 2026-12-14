# Comparativo cloud captura

### Comparação das arquiteturas investigadas

As tecnologias analisadas nas Atividades 1 e 2 apresentam diferentes mecanismos de isolamento, gerenciamento e observabilidade.

Enquanto Docker e Kubernetes concentram-se na execução e orquestração de aplicações, AWS e GCP disponibilizam infraestruturas mais abrangentes de computação em nuvem.

A investigação deverá considerar essas diferenças arquiteturais para selecionar adequadamente as fontes de evidência.

| **Critério**       | **Docker**             | **Kubernetes**              | **AWS**           | **GCP**                   |
|:-------------------|:-----------------------|:----------------------------|:------------------|:--------------------------|
| Unidade principal  | Container              | Pod                         | Instância EC2     | Instância Compute Engine  |
| Isolamento         | Namespaces             | Namespaces e Pods           | Virtualização     | Virtualização             |
| Gerenciamento      | Docker Engine          | Control Plane               | APIs AWS          | APIs GCP                  |
| Rede               | Bridge e veth          | CNI e Services              | VPC e ENI         | VPC e interfaces virtuais |
| Captura            | tcpdump                | tcpdump no Pod ou nó        | Traffic Mirroring | Packet Mirroring          |
| Registros de fluxo | Ferramentas adicionais | Dependente da implementação | VPC Flow Logs     | VPC Flow Logs             |
| Logs de aplicação  | Docker Logs            | kubectl logs                | CloudWatch Logs   | Cloud Logging             |
| Auditoria          | Docker Events          | Audit Logs                  | CloudTrail        | Cloud Audit Logs          |
| Volatilidade       | Elevada                | Muito elevada               | Variável          | Variável                  |

Comparação arquitetural das plataformas investigadas.

### Comparação dos mecanismos de captura

| **Característica** | **Docker**                  | **Kubernetes**                   | **AWS**                         | **GCP**                         |
|:-------------------|:----------------------------|:---------------------------------|:--------------------------------|:--------------------------------|
| Ponto de aquisição | Namespace ou bridge         | Pod, CNI ou nó                   | ENI selecionada                 | Recurso monitorado              |
| Captura integral   | Possível                    | Possível                         | Conforme filtro e coletor       | Conforme política e coletor     |
| Payload            | Disponível quando capturado | Disponível quando capturado      | Disponível no tráfego espelhado | Disponível no tráfego espelhado |
| Formato PCAP       | tcpdump                     | tcpdump                          | Coletor externo                 | Coletor externo                 |
| Tráfego interno    | Visível no ponto adequado   | Dependente do ponto de aquisição | Conforme origem selecionada     | Conforme recurso selecionado    |
| Criptografia       | Não removida                | Não removida                     | Não removida                    | Não removida                    |
| Amostragem         | Não obrigatória             | Dependente da ferramenta         | Flow Logs agregados             | Flow Logs amostrados            |

Comparação dos mecanismos de aquisição de rede.

### Comparação dos artefatos disponíveis

| **Artefato**            | **Docker**           | **Kubernetes**   | **AWS**       | **GCP**            |
|:------------------------|:---------------------|:-----------------|:--------------|:-------------------|
| PCAP                    | Sim                  | Sim              | Via coletor   | Via coletor        |
| Logs de aplicação       | stdout/stderr        | Logs CRI         | CloudWatch    | Cloud Logging      |
| Metadados               | docker inspect       | API Kubernetes   | EC2 API       | Compute API        |
| Eventos administrativos | Docker Events        | Audit Logs       | CloudTrail    | Cloud Audit Logs   |
| Estado de armazenamento | Volumes e camadas    | Volumes e PVCs   | Snapshots EBS | Snapshots de disco |
| Configuração de rede    | Network Inspect      | CNI e Services   | VPC e ENI     | VPC e sub-redes    |
| Identidade              | Usuários e processos | Service Accounts | IAM           | Cloud IAM          |

Comparação dos artefatos forenses disponíveis.

### Comparação entre registros de fluxo AWS e GCP

| **Característica**    | **AWS VPC Flow Logs**        | **GCP VPC Flow Logs**                             |
|:----------------------|:-----------------------------|:--------------------------------------------------|
| Natureza              | Metadados agregados de fluxo | Metadados amostrados e agregados                  |
| Endereços IP          | Disponíveis                  | Disponíveis                                       |
| Portas                | Disponíveis                  | Disponíveis                                       |
| Protocolos            | Disponíveis                  | Disponíveis                                       |
| Contagem de bytes     | Disponível                   | Disponível                                        |
| Contagem de pacotes   | Disponível                   | Disponível                                        |
| Decisão de acesso     | Campo ACCEPT ou REJECT       | Não possui equivalência direta no registro padrão |
| Payload               | Não disponível               | Não disponível                                    |
| Destino dos registros | CloudWatch, S3 ou Firehose   | Cloud Logging e destinos de exportação            |

Comparação dos mecanismos VPC Flow Logs.

Os registros de fluxo dos dois provedores permitem identificar relações de comunicação, mas não devem ser considerados substitutos de arquivos PCAP.

### Comparação entre Traffic Mirroring e Packet Mirroring

| **Característica** | **AWS Traffic Mirroring**        | **GCP Packet Mirroring**                                |
|:-------------------|:---------------------------------|:--------------------------------------------------------|
| Origem             | ENIs compatíveis                 | Recursos selecionados pela política                     |
| Configuração       | Source, target, filter e session | Política de espelhamento                                |
| Destino            | ENI ou destino compatível        | Infraestrutura coletora associada a balanceador interno |
| Transporte         | Encapsulamento VXLAN             | Entrega conforme arquitetura do Packet Mirroring        |
| Filtragem          | Regras de espelhamento           | Protocolos, CIDRs e direção                             |
| Análise            | Coletor e ferramentas externas   | Coletor e ferramentas externas                          |
| Geração de PCAP    | Mediante ferramenta de aquisição | Mediante ferramenta de aquisição                        |

Comparação dos mecanismos de espelhamento AWS e GCP.

### Matriz qualitativa de capacidades forenses

Foi estabelecida uma matriz qualitativa para representar as capacidades de investigação das plataformas.

A classificação utiliza três níveis:

- **Alta:** capacidade diretamente disponível mediante configuração apropriada;

- **Média:** capacidade dependente de instrumentação complementar;

- **Baixa:** capacidade limitada pela arquitetura ou pelo acesso disponível.

| **Capacidade**            | **Docker** | **K8s** | **AWS** | **GCP** |
|:--------------------------|:----------:|:-------:|:-------:|:-------:|
| Captura localizada        |    Alta    |  Alta   |  Alta   |  Alta   |
| Captura distribuída       |   Média    |  Alta   |  Alta   |  Alta   |
| Acesso ao host físico     |    Alta    |  Média  |  Baixa  |  Baixa  |
| Auditoria administrativa  |   Média    |  Alta   |  Alta   |  Alta   |
| Centralização de logs     |   Média    |  Alta   |  Alta   |  Alta   |
| Preservação de disco      |   Média    |  Média  |  Alta   |  Alta   |
| Identificação de recursos |    Alta    |  Alta   |  Alta   |  Alta   |
| Automação de aquisição    |    Alta    |  Alta   |  Alta   |  Alta   |

Matriz qualitativa de capacidades forenses.

A classificação representa uma avaliação arquitetural qualitativa, não um benchmark de desempenho ou uma medição quantitativa das plataformas.

O acesso ao host Docker pressupõe uma instalação autogerenciada, enquanto o acesso aos nós Kubernetes depende do modelo de implantação utilizado.

### Metodologia consolidada de investigação

Com base nos mecanismos estudados, foi definida uma metodologia aplicável à investigação de ambientes cloud-native.

<div class="center">

**1. Identificação do incidente**  
$\downarrow$  
**2. Delimitação do escopo autorizado**  
$\downarrow$  
**3. Identificação da arquitetura**  
Containers, Pods, instâncias e redes  
$\downarrow$  
**4. Preservação de dados voláteis**  
Processos, conexões e metadados  
$\downarrow$  
**5. Seleção dos pontos de aquisição**  
Interfaces, namespaces e espelhamento  
$\downarrow$  
**6. Aquisição de evidências**  
PCAP, logs e registros administrativos  
$\downarrow$  
**7. Verificação de integridade**  
SHA-256 e cadeia de custódia  
$\downarrow$  
**8. Correlação de eventos**  
Rede, aplicação e infraestrutura  
$\downarrow$  
**9. Reconstrução cronológica**  
$\downarrow$  
**10. Documentação dos resultados**

</div>

A metodologia considera a volatilidade dos recursos e a necessidade de preservar informações antes que ocorram alterações administrativas, reinicializações ou exclusões.

### Cadeia de custódia dos artefatos

Os artefatos produzidos deverão ser identificados individualmente.

| **ID**   | **Artefato**                  | **Origem**      | **Finalidade**             |
|:---------|:------------------------------|:----------------|:---------------------------|
| AT2-EV01 | captura_docker_container.pcap | Docker          | Comunicações do container  |
| AT2-EV02 | captura_kubernetes.pcap       | Kubernetes      | Comunicações entre Pods    |
| AT2-EV03 | container_stdout.log          | Aplicação       | Eventos operacionais       |
| AT2-EV04 | container_stderr.log          | Aplicação       | Eventos de acesso negado   |
| AT2-EV05 | docker_events.jsonl           | Docker Engine   | Eventos administrativos    |
| AT2-EV06 | docker_inspect.json           | Docker Engine   | Metadados do container     |
| AT2-EV07 | kubernetes_logs.txt           | Kubernetes      | Registros da aplicação     |
| AT2-EV08 | kubernetes_pods.json          | API Kubernetes  | Metadados dos Pods         |
| AT2-EV09 | SHA256SUMS                    | Sistema coletor | Verificação de integridade |

Inventário previsto das evidências da Atividade 2.

### Geração do manifesto de integridade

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

Os hashes deverão ser calculados sobre os arquivos efetivamente gerados, não sendo apropriada a atribuição antecipada de valores criptográficos.

### Avaliação consolidada dos resultados

Os cenários experimentais Docker e Kubernetes foram projetados para reproduzir a mesma sequência de comunicações.

| **Indicador planejado**  | **Docker** | **Kubernetes** | **Total** |
|:-------------------------|:----------:|:--------------:|:---------:|
| Requisições HTTP         |     10     |       10       |    20     |
| Respostas HTTP 200       |     6      |       6        |    12     |
| Respostas HTTP 403       |     3      |       3        |     6     |
| Respostas HTTP 404       |     1      |       1        |     2     |
| Alertas experimentais    |     1      |       1        |     2     |
| Arquivos PCAP principais |     1      |       1        |     2     |

Consolidação dos resultados experimentais previstos.

A utilização da mesma aplicação e sequência de requisições permite comparar os procedimentos de aquisição independentemente das diferenças arquiteturais existentes entre Docker e Kubernetes.

A quantidade de pacotes, o tamanho das evidências e as características temporais deverão ser avaliados após a execução dos respectivos laboratórios.
