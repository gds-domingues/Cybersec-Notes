---
tipo: curso
notion_id: 1c3b843c69aa81daa97ecf02e2975a3b
fonte_url: https://app.notion.com/p/1c3b843c69aa81daa97ecf02e2975a3b
titulo_original: Certificate Transparency Logs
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
ultima_edicao_origem: '2025-03-27T17:41:51.993Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- tema/telemetria
- tema/protocolos-de-rede
- tecnologia/dns
- estudo/aula
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/Information Gathering - Web Edition/Info Gathering Notes/Certificate Transparency Logs 1c3b843c69aa81daa97ecf02e2975a3b.md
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
# Certificate Transparency Logs

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#Information Gathering - Web Edition|Bug Bounty Course]]

Tags: DNS
Página: 10

### Certificados de Transparência: Protegendo a Integridade dos Certificados SSL/TLS

Na vastidão da internet, a confiança é uma mercadoria frágil. Um dos pilares dessa confiança é o protocolo Secure Sockets Layer/Transport Layer Security (SSL/TLS), que criptografa a comunicação entre seu navegador e um site. No cerne do SSL/TLS está o certificado digital, um pequeno arquivo que verifica a identidade de um site e permite a comunicação segura e criptografada.

No entanto, o processo de emissão e gerenciamento desses certificados não é infalível. Atacantes podem explorar certificados fraudulentos ou mal emitidos para se passar por sites legítimos, interceptar dados sensíveis ou espalhar malware. É aqui que entram os logs de Transparência de Certificados (CT).

### O que são Logs de Transparência de Certificados?

Os logs de Transparência de Certificados (CT) são registros públicos e de apenas anexação que registram a emissão de certificados SSL/TLS. Sempre que uma Autoridade de Certificação (CA) emite um novo certificado, ela deve enviá-lo para múltiplos logs de CT. Organizações independentes mantêm esses logs, que estão abertos para qualquer pessoa inspecionar.

Pense nos logs de CT como um registro global de certificados. Eles fornecem um registro transparente e verificável de cada certificado SSL/TLS emitido para um site. Essa transparência serve diversos propósitos cruciais:

- **Detecção Antecipada de Certificados Fraudulentos**: Monitorando os logs de CT, pesquisadores de segurança e proprietários de sites podem identificar rapidamente certificados suspeitos ou mal emitidos. Um certificado fraudulento é um certificado digital não autorizado ou fraudulento emitido por uma autoridade de certificação confiável. Detectar esses certificados precocemente permite agir rapidamente para revogá-los antes que possam ser usados para fins maliciosos.
- **Responsabilidade das Autoridades de Certificação**: Os logs de CT responsabilizam as CAs por suas práticas de emissão. Se uma CA emitir um certificado que viole as regras ou padrões, isso será visível publicamente nos logs, levando a potenciais sanções ou perda de confiança.
- **Fortalecimento da PKI Web (Infraestrutura de Chave Pública)**: A PKI Web é o sistema de confiança que sustenta a comunicação online segura. Os logs de CT ajudam a aumentar a segurança e a integridade da PKI Web, fornecendo um mecanismo para supervisão pública e verificação de certificados.

### Funcionamento dos Logs de CT e Reconhecimento Web

Os logs de Transparência de Certificados oferecem uma vantagem única na enumeração de subdomínios em comparação com outros métodos. Ao contrário de abordagens baseadas em brute-force ou wordlists, que dependem do adivinhamento ou previsão de nomes de subdomínios, os logs de CT fornecem um registro definitivo de certificados emitidos para um domínio e seus subdomínios. Isso significa que você não está limitado pelo escopo da sua wordlist ou pela eficácia do seu algoritmo de brute-force. Em vez disso, você ganha acesso a uma visão histórica e abrangente dos subdomínios de um domínio, incluindo aqueles que podem não estar em uso ativo ou ser facilmente adivinhados.

Além disso, os logs de CT podem revelar subdomínios associados a certificados antigos ou expirados. Esses subdomínios podem hospedar software ou configurações desatualizadas, tornando-os potencialmente vulneráveis a explorações.

Em essência, os logs de CT fornecem uma maneira confiável e eficiente de descobrir subdomínios sem a necessidade de brute-force exaustivo ou depender da completude de wordlists. Eles oferecem uma janela única para a história de um domínio e podem revelar subdomínios que de outra forma permaneceriam ocultos, melhorando significativamente suas capacidades de reconhecimento.

### Buscando em Logs de CT

Existem duas opções populares para buscar em logs de CT:

| Ferramenta | Características Principais | Casos de Uso | Prós | Contras |
| --- | --- | --- | --- | --- |
| crt.sh | Interface web amigável, busca simples por domínio, exibe detalhes do certificado, entradas SAN. | Pesquisas rápidas e fáceis, identificação de subdomínios, verificação do histórico de emissão de certificados. | Gratuita, fácil de usar, não requer registro. | Opções limitadas de filtragem e análise. |
| Censys | Motor de busca poderoso para dispositivos conectados à internet, filtragem avançada por domínio, IP, atributos de certificado. | Análise detalhada de certificados, identificação de configurações incorretas, localização de certificados e hosts relacionados. | Extensas opções de dados e filtragem, acesso à API. | Requer registro (disponível em tier gratuito). |

### Exemplo de Busca em crt.sh

Embora crt.sh ofereça uma interface web conveniente, você também pode aproveitar sua API para buscas automatizadas diretamente do seu terminal. Veja como encontrar todos os subdomínios 'dev' em facebook.com usando curl e jq:

```bash
curl -s "https://crt.sh/?q=facebook.com&output=json" | jq -r '.[] | select(.name_value | contains("dev")) | .name_value' | sort -u
```

- `curl -s "https://crt.sh/?q=facebook.com&output=json"`: Este comando busca a saída JSON de crt.sh para certificados correspondentes ao domínio facebook.com.
- `jq -r '.[] | select(.name_value | contains("dev")) | .name_value'`: Esta parte filtra os resultados JSON, selecionando apenas as entradas onde o campo name_value (que contém o domínio ou subdomínio) inclui a string "dev". A flag `r` diz ao jq para produzir strings brutas.
- `sort -u`: Isso ordena os resultados em ordem alfabética e remove duplicatas.

Espero que este guia sobre logs de Transparência de Certificados seja útil para entender como eles ajudam a proteger a integridade dos certificados SSL/TLS e como podem ser usados efetivamente para descoberta de subdomínios e análise de segurança.
