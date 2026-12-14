---
tipo: curso
notion_id: 1c3b843c69aa8140bd77d64019093f44
fonte_url: https://app.notion.com/p/1c3b843c69aa8140bd77d64019093f44
titulo_original: DNS Zone Transfers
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
- DNS
ultima_edicao_origem: '2025-03-27T17:41:51.994Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- tema/protocolos-de-rede
- tecnologia/dns
- estudo/aula
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/Information Gathering - Web Edition/Info Gathering Notes/DNS Zone Transfers 1c3b843c69aa8140bd77d64019093f44.md
cobertura_conteudo: completa
responsavel: gds_area_14
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
areas_de_origem:
- 02 - Redes e telecomunicações
papel_estudo: aula
curso: Bug Bounty Course
modulo: Information Gathering - Web Edition
areas_relacionadas:
- area/redes-e-telecomunicacoes
---
# DNS Zone Transfers

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#Information Gathering - Web Edition|Bug Bounty Course]]  ·  [[02 - Redes e telecomunicações/Mapa - Redes e telecomunicações|Redes e telecomunicações]]

Tags: DNS
Página: 8

### Transferência de Zona DNS

Embora a enumeração brute-force possa ser uma abordagem frutífera, existe um método menos invasivo e potencialmente mais eficiente para descobrir subdomínios: as transferências de zona DNS. Esse mecanismo, projetado para replicar registros DNS entre servidores de nomes, pode inadvertidamente se tornar uma mina de ouro de informações para olhos curiosos se estiver mal configurado.

### O que é uma Transferência de Zona

Uma transferência de zona DNS é essencialmente uma cópia completa de todos os registros DNS dentro de uma zona (um domínio e seus subdomínios) de um servidor de nomes para outro. Esse processo é fundamental para manter consistência e redundância entre servidores DNS. No entanto, se não for adequadamente seguro, partes não autorizadas podem baixar o arquivo completo da zona, revelando uma lista completa de subdomínios, seus endereços IP associados e outros dados sensíveis do DNS.

### Solicitação de Transferência de Zona (AXFR)

1. **Solicitação de Transferência de Zona (AXFR)**: O servidor DNS secundário inicia o processo enviando uma solicitação de transferência de zona para o servidor primário. Esta solicitação normalmente usa o tipo AXFR (Transferência Completa de Zona).
2. **Transferência do Registro SOA**: Ao receber a solicitação (e potencialmente autenticar o servidor secundário), o servidor primário responde enviando seu registro Start of Authority (SOA). O registro SOA contém informações vitais sobre a zona, incluindo seu número de série, que ajuda o servidor secundário a determinar se seus dados de zona estão atualizados.
3. **Transmissão de Registros DNS**: O servidor primário então transfere todos os registros DNS da zona para o servidor secundário, um por um. Isso inclui registros como A, AAAA, MX, CNAME, NS e outros que definem os subdomínios do domínio, servidores de correio, servidores de nomes e outras configurações.
4. **Conclusão da Transferência de Zona**: Uma vez que todos os registros foram transmitidos, o servidor primário sinaliza o final da transferência de zona. Esta notificação informa ao servidor secundário que ele recebeu uma cópia completa dos dados da zona.
5. **Confirmação (ACK)**: O servidor secundário envia uma mensagem de confirmação ao servidor primário, confirmando o recebimento e processamento bem-sucedido dos dados da zona. Isso completa o processo de transferência de zona.

### Vulnerabilidade da Transferência de Zona

Embora as transferências de zona sejam essenciais para o gerenciamento legítimo de DNS, um servidor DNS mal configurado pode transformar esse processo em uma vulnerabilidade significativa de segurança. O problema central está nos controles de acesso que governam quem pode iniciar uma transferência de zona.

Nas primeiras décadas da internet, permitir que qualquer cliente solicitasse uma transferência de zona de um servidor DNS era uma prática comum. Esse enfoque aberto simplificava a administração, mas abria uma grande vulnerabilidade de segurança. Significava que qualquer pessoa, incluindo atores maliciosos, poderia solicitar ao servidor DNS uma cópia completa de seu arquivo de zona, que contém uma riqueza de informações sensíveis.

As informações obtidas de uma transferência de zona não autorizada podem ser inestimáveis para um atacante. Elas revelam um mapa abrangente da infraestrutura DNS do alvo, incluindo:

- **Subdomínios**: Uma lista completa de subdomínios, muitos dos quais podem não estar vinculados ao site principal ou facilmente descobertos por outros meios. Esses subdomínios ocultos podem hospedar servidores de desenvolvimento, ambientes de staging, painéis administrativos ou outros recursos sensíveis.
- **Endereços IP**: Os endereços IP associados a cada subdomínio, fornecendo alvos potenciais para futura reconhecimento ou ataques.
- **Registros de Servidor de Nomes**: Detalhes sobre os servidores de nomes autoritativos para o domínio, revelando o provedor de hospedagem e possíveis configurações incorretas.

### Remediação

Felizmente, a conscientização sobre essa vulnerabilidade aumentou, e a maioria dos administradores de servidores DNS mitigou o risco. Servidores DNS modernos geralmente são configurados para permitir transferências de zona apenas para servidores secundários confiáveis, garantindo que os dados sensíveis da zona permaneçam confidenciais.

No entanto, ainda podem ocorrer configurações incorretas devido a erros humanos ou práticas desatualizadas. Por isso, tentar uma transferência de zona (com autorização adequada) continua sendo uma técnica valiosa de reconhecimento. Mesmo que não seja bem-sucedido, o teste pode revelar informações sobre a configuração do servidor DNS e sua postura de segurança.

### Explorando Transferências de Zona

Você pode usar o comando `dig` para solicitar uma transferência de zona:

```bash
dig axfr @nsztm1.digi.ninja zonetransfer.me
```

Este comando instrui o `dig` a solicitar uma transferência completa de zona (`axfr`) do servidor DNS responsável por zonetransfer.me. Se o servidor estiver mal configurado e permitir a transferência, você receberá uma lista completa de registros DNS para o domínio, incluindo todos os subdomínios.

Espero que isso ajude a compreender melhor as transferências de zona DNS, sua importância e os riscos associados quando mal configuradas.
