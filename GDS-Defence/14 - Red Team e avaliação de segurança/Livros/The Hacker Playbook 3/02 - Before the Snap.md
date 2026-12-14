---
tipo: referência
notion_id: 1c3b843c69aa81d1ae15efa115e40964
fonte_url: https://app.notion.com/p/1c3b843c69aa81d1ae15efa115e40964
titulo_original: 'Capítulo: Before the Snap'
caminho_original:
- GDS Defence
- Conteúdo
- 'Biblioteca '
- Biblioteca
- The Hacker Playbook 3
- Capítulos
tags_originais:
- Red Team Recon
ultima_edicao_origem: '2025-03-27T17:46:52.318Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/referencia
- origem/gds-defence
- tema/avaliacoes-e-escopo
- estudo/capitulo
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Biblioteca/Biblioteca/The Hacker Playbook 3/Capítulos/Capítulo Before the Snap 1c3b843c69aa81d1ae15efa115e40964.md
cobertura_conteudo: completa
responsavel: gds_area_14
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
papel_estudo: capitulo
obra: The Hacker Playbook 3
capitulo: 2
ordem_leitura: 4
---
# 02 - Before the Snap

[[14 - Red Team e avaliação de segurança/Livros/The Hacker Playbook 3/00 - Índice - The Hacker Playbook 3|The Hacker Playbook 3]]  ·  [[14 - Red Team e avaliação de segurança/Livros/The Hacker Playbook 3/02 - Exercícios do capítulo 2|Prática]]  ·  [[14 - Red Team e avaliação de segurança/Livros/The Hacker Playbook 3/01 - Pregame|← Anterior]]  ·  [[14 - Red Team e avaliação de segurança/Livros/The Hacker Playbook 3/03 - The Throw|Próximo →]]

Tags: Red Team Recon
Capítulo: 2

# Capítulo 2: Antes do Snap - Reconhecimento do Red Team

![[99 - Anexos/GDS Defence/attachments/9ca86423-9208-429a-8196-ebe6a3f01d27/image.png]]

### **Introdução ao Reconhecimento**

O reconhecimento é uma das partes mais críticas de uma campanha de Red Team. Antes de qualquer ataque, você deve saber o máximo possível sobre o ambiente-alvo. Isso inclui mapeamento de rede, coleta de informações de serviços, e até mesmo detalhes sobre os funcionários, o que pode ser valioso para ataques de engenharia social.

Enquanto a fase de reconhecimento é frequentemente menos glamorosa do que a exploração propriamente dita, é aqui que você obtém as informações necessárias para realizar ataques eficazes. Sem um bom reconhecimento, os ataques se tornam menos certeiros e podem ser facilmente frustrados por defesas mais sofisticadas.

Espaço para **imagem ilustrativa do ciclo de reconhecimento**.

---

### **Monitoramento de um Ambiente**

Uma das primeiras tarefas no reconhecimento é monitorar ativamente o ambiente alvo para ver como ele se comporta ao longo do tempo. Isso pode incluir monitorar endereços IP, portas abertas, e serviços expostos. Usando varreduras periódicas de portas e capturas de pacotes, você pode detectar mudanças que indicam defesas dinâmicas, como firewalls adaptáveis ou mudanças de IPs.

Ferramentas úteis incluem:

- **Nmap**: Para escanear portas e serviços.
- **Masscan**: Uma alternativa mais rápida ao Nmap.
- **Wireshark**: Para capturar e analisar pacotes de rede.

Espaço para **captura de tela de um escaneamento Nmap**.

### **Nmap Regular com Diferenças (Diffing)**

Um dos truques mais eficazes para identificar mudanças na rede-alvo é realizar varreduras regulares com o Nmap e comparar os resultados ao longo do tempo. Isso pode revelar a abertura de novos serviços, mudanças de IPs, ou mesmo detectar dispositivos de segurança que não estavam ativos antes.

![[99 - Anexos/GDS Defence/attachments/2dcc2f08-7687-4f12-82c1-8ceb2ee08d3e/image.png]]

Comando básico de Nmap para escaneamento:

```bash
nmap -sV -p- 192.168.1.0/24 -oN initial_scan.txt
```

Após um tempo, você pode realizar um novo escaneamento e comparar os dois:

```bash
nmap -sV -p- 192.168.1.0/24 -oN new_scan.txt
diff initial_scan.txt new_scan.txt
```

Isso destaca as diferenças entre as duas varreduras, ajudando a identificar mudanças importantes.

Espaço para **imagem de comparação de resultados do Nmap**.

---

### **Captura de Imagens Web (Web Screenshots)**

Em ambientes maiores, capturar screenshots das páginas da web acessíveis pode ser uma maneira rápida de obter uma visão geral dos serviços expostos. Ferramentas como **EyeWitness** e **Aquatone** permitem capturar automaticamente imagens das interfaces web de múltiplos hosts.

Exemplo de comando usando EyeWitness:

```bash
eyewitness -f open_ports.txt --web
```

Isso resultará em capturas de tela de todas as interfaces web encontradas, facilitando a análise visual e manual posterior.

Espaço para **capturas de tela de interfaces web**.

---

### **Varredura em Nuvem (Cloud Scanning)**

Com a crescente popularidade dos serviços em nuvem, realizar varreduras em fornecedores como AWS, Azure, e Google Cloud se tornou essencial. Muitas vezes, as empresas podem ter recursos na nuvem que não estão adequadamente protegidos, fornecendo um ponto de entrada para um ataque.

Ferramentas úteis para varredura de ambientes em nuvem incluem:

- **CloudMapper**: Para mapear redes em AWS.
- **ScoutSuite**: Para avaliar a segurança de ambientes de nuvem.

Comando básico para mapear uma rede AWS com o CloudMapper:

```bash
cloudmapper.py collect --account my-target-account
```

Espaço para **imagem ou diagrama de varredura de nuvem**.

---

### **Motores de Busca para Redes e Serviços**

Motores de busca como **Shodan** e **Censys** permitem que você pesquise por dispositivos e serviços expostos à internet. Isso pode ser usado para identificar câmeras, roteadores, servidores e outros dispositivos mal configurados ou vulneráveis.

Pesquisas úteis no Shodan podem incluir:

```bash
org:"Target Corporation"
```

Isso retornará todos os dispositivos indexados pelo Shodan que estão associados à organização alvo.

Espaço para **captura de tela de pesquisa no Shodan**.

---

### **Analisando Certificados SSL Manualmente**

Outra técnica poderosa de reconhecimento é a análise manual de certificados SSL de um alvo. Isso pode revelar subdomínios, nomes de hosts internos, e até informações sobre a estrutura de TI da organização.

Comando OpenSSL para visualizar informações de um certificado SSL:

```bash
openssl s_client -connect target.com:443 -showcerts
```

Espaço para **captura de tela de análise de certificado SSL**.

---

### **Descoberta de Subdomínios**

A descoberta de subdomínios é uma técnica fundamental para encontrar pontos de entrada ocultos. Subdomínios podem revelar sistemas de desenvolvimento, ambientes de teste, ou até mesmo serviços de produção menos protegidos.

Ferramentas úteis incluem:

- **Sublist3r**
- **Amass**
- **Assetfinder**

Exemplo de comando para descoberta de subdomínios com Amass:

```bash
amass enum -d target.com
```

![[99 - Anexos/GDS Defence/attachments/94a88629-00f1-4ae7-a26f-595bdcbae0c2/image.png]]

---

### **GitHub e Exposição de Códigos Sensíveis**

GitHub é uma mina de ouro para informações sensíveis expostas inadvertidamente. Muitas vezes, desenvolvedores cometem o erro de incluir credenciais, chaves de API ou detalhes de configuração em repositórios públicos.

Você pode usar ferramentas como **Gitrob** ou **TruffleHog** para automatizar a busca por informações sensíveis em repositórios Git.

Comando básico com Gitrob:

```bash
gitrob -o target_organization
```

Espaço para **captura de tela de pesquisa de dados sensíveis no GitHub**.

---

### **Exploração de E-mails e Serviços em Nuvem**

E-mails vazados e serviços de nuvem também podem ser uma rica fonte de informação. Ferramentas como **theHarvester** permitem automatizar a busca por endereços de e-mail associados a um domínio, que podem ser utilizados em ataques de phishing ou em tentativas de login em serviços de nuvem.

Comando básico com theHarvester:

```bash
theHarvester -d target.com -l 500 -b google
```

Espaço para **imagem com resultados do theHarvester**.

---

![[99 - Anexos/GDS Defence/attachments/ccfa9033-01de-4cf3-916e-fe5234aeddc2/image.png]]

### **Recursos Open Source Adicionais**

![[99 - Anexos/GDS Defence/attachments/4e5a814a-34a2-41c9-b518-91a359cc7d70/image.png]]

Aqui estão alguns recursos adicionais para reforçar seu reconhecimento:

- **SecurityTrails**: Para obter informações detalhadas sobre domínios e IPs.
- **VirusTotal**: Para pesquisar domínios e arquivos conhecidos, verificando se eles já foram identificados como maliciosos.
- **crt.sh**: Um mecanismo para pesquisar certificados SSL públicos.

Espaço para **captura de tela de ferramentas de reconhecimento open-source**.

![[99 - Anexos/GDS Defence/attachments/5c85d3b3-9f39-45ac-b9e3-f8f5bd4e74b7/image.png]]

---

### **Conclusão**

O reconhecimento detalhado de um ambiente é essencial para o sucesso de qualquer operação de Red Team. Usando uma combinação de varreduras manuais, automação e busca de informações em fontes abertas, você pode descobrir pontos fracos críticos antes mesmo de tentar explorar o ambiente.

O objetivo é ser meticuloso e minucioso em cada etapa do reconhecimento, pois essas informações formam a base para os ataques subsequentes. Com uma boa base de conhecimento, o Red Team pode atacar com precisão e eficiência.

Espaço para **imagem final sobre o processo de reconhecimento**.
