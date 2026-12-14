---
tipo: referência
notion_id: 1c3b843c69aa81dab6f2ef090e623c38
fonte_url: https://app.notion.com/p/1c3b843c69aa81dab6f2ef090e623c38
titulo_original: 'Capítulo: The Drive'
caminho_original:
- GDS Defence
- Conteúdo
- 'Biblioteca '
- Biblioteca
- The Hacker Playbook 3
- Capítulos
tags_originais:
- Comprometendo a Rede
ultima_edicao_origem: '2025-03-27T17:46:52.316Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/referencia
- origem/gds-defence
- estudo/capitulo
- tema/avaliacoes-e-escopo
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Biblioteca/Biblioteca/The Hacker Playbook 3/Capítulos/Capítulo The Drive 1c3b843c69aa81dab6f2ef090e623c38.md
cobertura_conteudo: completa
responsavel: gds_area_14
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
papel_estudo: capitulo
obra: The Hacker Playbook 3
capitulo: 4
ordem_leitura: 8
---
# 04 - The Drive

[[14 - Red Team e avaliação de segurança/Livros/The Hacker Playbook 3/00 - Índice - The Hacker Playbook 3|The Hacker Playbook 3]]  ·  [[14 - Red Team e avaliação de segurança/Livros/The Hacker Playbook 3/04 - Exercícios do capítulo 4|Prática]]  ·  [[14 - Red Team e avaliação de segurança/Livros/The Hacker Playbook 3/03 - The Throw|← Anterior]]  ·  [[14 - Red Team e avaliação de segurança/Livros/The Hacker Playbook 3/05 - The Screen|Próximo →]]

Tags: Comprometendo a Rede
Capítulo: 4

# Capítulo 4: O Ataque - Comprometendo a Rede

### **Introdução**

Comprometer a rede é uma etapa crucial em uma campanha de Red Team, onde o foco está em invadir e explorar a infraestrutura interna da organização-alvo. Isso pode incluir comprometer hosts, realizar movimento lateral, e escalar privilégios para acessar dados ou sistemas sensíveis. Este capítulo cobre as técnicas mais avançadas para comprometer redes e movimentar-se dentro delas.

Espaço para **imagem de diagrama de rede vulnerável**.

---

### **Encontrando Credenciais Fora da Rede**

Antes de conseguir acesso à rede interna, muitas vezes é possível encontrar credenciais expostas em locais públicos. Isso pode ser feito através da análise de dumps de senhas, uso de serviços como **Have I Been Pwned** ou até mesmo buscas em repositórios como GitHub para encontrar chaves ou senhas que foram acidentalmente publicadas.

### **Ferramentas úteis para busca de credenciais:**

- **Have I Been Pwned**: Para verificar se um e-mail foi comprometido em uma violação de dados.
- **Gitrob**: Ferramenta que encontra informações sensíveis em repositórios públicos no GitHub.
- **theHarvester**: Coleta informações de e-mails, subdomínios e credenciais expostas.

Exemplo de uso do **theHarvester**:

```bash
theHarvester -d target.com -b google
```

Espaço para **captura de tela do theHarvester**.

---

### **Movimentação na Rede**

Após ganhar uma posição inicial dentro da rede, o próximo passo é expandir o acesso comprometendo mais máquinas e escalando privilégios. Para isso, utilizamos uma combinação de ferramentas e técnicas que facilitam a movimentação lateral e a coleta de informações críticas.

---

### **Configurando o Ambiente - Rede de Laboratório**

Para testar e praticar essas técnicas, você pode configurar um ambiente de laboratório que simule uma rede corporativa. Isso pode incluir máquinas Windows, Linux e dispositivos de rede com serviços configurados de forma semelhante aos ambientes reais.

Ferramentas como o **VirtualBox**, **VMware**, ou **Proxmox** são ideais para simular redes. Configurar um controlador de domínio (AD) e máquinas clientes conectadas a ele oferece um ambiente perfeito para testar técnicas de movimento lateral e elevação de privilégios.

Espaço para **diagrama de configuração de laboratório de rede**.

---

### **Movimentação Lateral Sem Credenciais**

Uma das primeiras técnicas a ser utilizada em uma rede sem credenciais válidas é capturar e usar credenciais de passagem. Isso pode ser feito utilizando ataques de escuta de rede (sniffing) ou ataques Man-in-the-Middle (MitM).

Ferramentas úteis para realizar movimento lateral sem credenciais incluem:

- **Responder**: Ferramenta para realizar ataques de escuta e interceptação em redes Windows.
- **MultiRelay.py**: Um script Python que melhora o Responder, permitindo o uso avançado de relay de credenciais.
- **PowerShell Responder**: Versão do Responder baseada em PowerShell, permitindo capturar e relays de hashes NTLMv2.

Exemplo de uso do Responder:

```bash
responder -I eth0
```

Espaço para **captura de tela do Responder interceptando credenciais**.

---

### **Enumeração de Usuários Sem Credenciais**

Mesmo sem credenciais válidas, é possível coletar informações valiosas sobre usuários e computadores na rede, como nomes de usuários e grupos do Active Directory. Essas informações podem ser utilizadas posteriormente para ataques de força bruta ou phishing interno.

Ferramentas úteis para esse tipo de enumeração incluem:

- **CrackMapExec (CME)**: Uma poderosa ferramenta para realizar enumeração de rede, mesmo sem credenciais.
- **RPCclient**: Ferramenta padrão do Samba para enumerar informações em redes Windows.
- **LDAPsearch**: Ferramenta para consultar diretórios LDAP, como o Active Directory.

Exemplo de uso do **CrackMapExec** para enumerar usuários:

```bash
crackmapexec smb 192.168.1.0/24 --users
```

Espaço para **captura de tela de enumeração de usuários com CrackMapExec**.

---

### **Escalada de Privilégios**

Uma vez comprometido um host na rede, o próximo objetivo é obter privilégios elevados, como o acesso de administrador local ou até mesmo de domínio. Isso pode ser feito explorando vulnerabilidades no sistema operacional, extraindo credenciais em texto claro da memória, ou usando ferramentas especializadas.

---

### **Extraindo Credenciais em Texto Claro da Memória**

Várias ferramentas permitem extrair credenciais diretamente da memória de um sistema comprometido. Uma das mais conhecidas é o **Mimikatz**, que é capaz de obter senhas em texto claro, hashes de senhas, e tickets Kerberos.

Exemplo de comando do Mimikatz para extrair credenciais:

```bash
mimikatz # sekurlsa::logonpasswords
```

Espaço para **captura de tela do Mimikatz extraindo senhas em texto claro**.

### **Obtendo Senhas do Windows Credential Store e Navegadores**

O **Windows Credential Store** e navegadores como Chrome e Firefox armazenam credenciais que podem ser extraídas se o atacante tiver acesso à máquina. Existem várias ferramentas e scripts que podem ser utilizados para automatizar a extração dessas credenciais.

Espaço para **imagem ilustrativa da extração de senhas de navegadores**.

---

### **Obtenção de Credenciais Locais e Informações do OSX**

Embora a maior parte das campanhas de Red Team foquem em ambientes Windows, ambientes Mac também são suscetíveis a ataques de extração de credenciais. Utilizando ferramentas como **osx-keychain-extract**, é possível obter senhas armazenadas no macOS.

Exemplo de uso do **osx-keychain-extract**:

```bash
osx-keychain-extract -a
```

Espaço para **captura de tela da extração de credenciais em macOS**.

---

### **Living Off The Land em Ambientes Windows Domain**

O conceito de **Living Off The Land (LOTL)** refere-se a usar ferramentas nativas do sistema operacional para realizar ataques, ao invés de importar ferramentas externas que podem ser detectadas por soluções de segurança. Em ambientes Windows Domain, isso pode incluir o uso de PowerShell, WMI, e ferramentas nativas para coletar informações e mover-se lateralmente.

---

### **Service Principal Names (SPNs)**

Em ambientes de Active Directory, **SPNs** são usados para associar serviços a contas de usuário ou computador. O abuso de SPNs pode permitir ataques como **Kerberoasting**, onde o atacante solicita tickets Kerberos para serviços que podem ser crackeados offline para revelar senhas de serviços.

Comando PowerShell para buscar SPNs:

```powershell
setspn -T targetdomain.com -Q */*
```

Espaço para **captura de tela de coleta de SPNs**.

---

### **Consultando o Active Directory**

Ferramentas como **BloodHound** e **Sharphound** permitem que você visualize graficamente a estrutura de um domínio Active Directory, identificando caminhos para escalada de privilégios e vulnerabilidades na rede.

Exemplo de coleta de dados com Sharphound:

```powershell
Invoke-BloodHound -CollectionMethod All
```

Espaço para **imagem do gráfico de Active Directory gerado pelo BloodHound**.

---

### **Movimentação Lateral**

Uma vez que você tenha comprometido um host na rede, a próxima etapa é mover-se lateralmente para comprometer mais máquinas e aumentar seus privilégios. Isso pode ser feito usando técnicas como **Pass-the-Hash**, **Pass-the-Ticket**, e migração de processos.

### **Movimentação Lateral com DCOM**

O **DCOM** (Distributed Component Object Model) é uma tecnologia que permite a comunicação entre componentes de software distribuídos. Explorando o DCOM, é possível mover-se lateralmente e executar comandos em outros hosts na rede.

Exemplo de uso do DCOM para executar um comando em uma máquina remota:

```powershell
Invoke-WmiMethod -Path Win32_Process -Name Create -ArgumentList "cmd.exe /c whoami"
```

Espaço para **diagrama de fluxo de movimentação lateral com DCOM**.

---

### **Pass-the-Hash e Pass-the-Ticket**

Essas técnicas exploram a reutilização de hashes e tickets Kerberos para autenticar-se em outros sistemas sem precisar de senhas em texto claro.

- **Pass-the-Hash**: Usa o hash NTLM de uma senha para autenticação.
- **Pass-the-Ticket**: Usa um ticket Kerberos roubado para autenticação em sistemas da rede.

Exemplo de uso do Pass-the-Hash com **Mimikatz**:

```bash
mimikatz # sekurlsa::pth /user:Administrator /domain:domain.local /ntlm:<hash>
```

Espaço para **captura de tela de ataque Pass-the-Hash**.

---

### **Dumping de Hashes do Controlador de Domínio**

Uma vez que o controlador de domínio foi comprometido, o objetivo principal é extrair os hashes de todas as contas no Active Directory. Isso pode ser feito usando ferramentas como **DCSync** ou **NTDSUtil**.

### **Dumping de Hashes do Controlador de Domínio**

Uma vez que o controlador de domínio tenha sido comprometido, o próximo objetivo é extrair os **hashes** de todas as contas no Active Directory. Isso pode ser feito utilizando técnicas avançadas como **DCSync** ou usando ferramentas como **NTDSUtil**.

### **Usando DCSync**

O **DCSync** é um método para extrair credenciais de controladores de domínio sem executar código diretamente no controlador. Ele permite que você imite o comportamento de um controlador de domínio e solicite hashes de senhas do Active Directory.

Comando usando **Mimikatz** para realizar um DCSync:

```
mimikatz # lsadump::dcsync /user:domain\krbtgt
```

Este comando sincroniza e extrai o hash NTLM da conta do **krbtgt**, que é crucial para realizar ataques **Golden Ticket** (tickets Kerberos forjados).

Espaço para **captura de tela do Mimikatz executando o DCSync**.

### **Usando NTDSUtil**

O **NTDSUtil** pode ser usado diretamente no controlador de domínio para extrair a base de dados NTDS.dit, que contém todos os hashes de senhas armazenados no Active Directory.

Comando básico para realizar o dump da base de dados do AD:

```bash
ntdsutil "ac i ntds" "ifm" "create full c:\ad-backup" quit quit
```

Isso exporta a base de dados NTDS.dit, que pode ser processada posteriormente usando ferramentas como **Impacket** para extrair os hashes.

Espaço para **captura de tela de uso do NTDSUtil**.

---

### **Movimentação Lateral via RDP sobre VPS**

Uma técnica comum para movimentar-se lateralmente após comprometer hosts é usar o **RDP** (Remote Desktop Protocol). No entanto, o uso de RDP diretamente entre máquinas pode ser monitorado ou bloqueado por políticas de segurança. Uma solução é usar um servidor VPS como ponto de pivô e estabelecer conexões RDP através dele, disfarçando o tráfego.

Configuração básica de um túnel SSH para RDP:

```bash
ssh -L 3389:target_host:3389 user@vps_server
```

Depois de configurar o túnel, você pode se conectar ao **RDP** através do servidor local:

```bash
mstsc /v:localhost:3389
```

Espaço para **imagem de diagrama de ataque de pivô com RDP**.

---

### **Pivoting em Linux**

O **Pivoting** refere-se à técnica de usar uma máquina comprometida como ponto de entrada para atacar outras máquinas da rede. Em redes Linux, isso pode ser feito através do uso de túneis SSH, proxies ou até mesmo redirecionamento de tráfego através de ferramentas como **Socat**.

Comando para configurar um túnel SSH para pivotar em uma rede Linux:

```bash
ssh -D 1080 user@compromised_host
```

Isso cria um proxy SOCKS que pode ser usado para encaminhar tráfego por meio do host comprometido.

Espaço para **captura de tela do pivoting usando SSH**.

---

### **Escalada de Privilégios no Linux**

Após comprometer uma máquina Linux, o próximo passo é escalar privilégios para obter controle total sobre o sistema. Isso pode ser feito explorando vulnerabilidades do kernel, permissões incorretas, ou usando exploits locais.

### **Técnicas de Escalada de Privilégios Comuns:**

- **Exploits locais**: Explorar vulnerabilidades no kernel ou em serviços privilegiados.
- **Sudo mal configurado**: Encontrar comandos que podem ser executados com privilégios elevados sem senha.
- **Setuid binaries**: Encontrar binários configurados incorretamente que permitem a elevação de privilégios.

Exemplo de exploração de vulnerabilidade de escalada de privilégios com **dirtycow** (CVE-2016-5195):

```bash
gcc -pthread dirtycow.c -o dirtycow
./dirtycow
```

Espaço para **imagem de uma exploração de escalada de privilégios em Linux**.

---

### **Movimentação Lateral no Linux**

Em redes Linux, a movimentação lateral pode ser realizada através de protocolos como **SSH** e **Rsync**, ou através da execução remota de comandos usando ferramentas como **Psexec** ou **Metasploit**.

### **Exemplo de Movimentação com SSH:**

Após comprometer um sistema, você pode usar suas chaves SSH ou credenciais extraídas para conectar-se a outros sistemas:

```bash
ssh user@target_host
```

Se o alvo tiver um **Agent SSH** em execução, você pode também utilizar o **Agent Forwarding** para reutilizar as chaves carregadas.

Espaço para **captura de tela de movimentação lateral com SSH**.

---

### **Atacando a Rede Segura da CyberSpace Kittens (CSK)**

Para ilustrar uma campanha de Red Team contra uma rede interna segura, podemos usar o exemplo da rede **CyberSpace Kittens**. Esta rede é uma simulação de ambiente corporativo com várias camadas de segurança, incluindo segmentação de rede, controle de acesso e firewalls.

### **Etapas de Comprometimento da Rede CSK:**

1. **Comprometer o perímetro**: Usar exploração de vulnerabilidades conhecidas ou phishing para obter acesso inicial.
2. **Movimentação lateral**: Usar técnicas como Pass-the-Hash ou Kerberoasting para comprometer outras máquinas.
3. **Escalar privilégios**: Obter privilégios de administrador local ou de domínio.
4. **Exfiltração de dados**: Coletar dados sensíveis e transmiti-los de forma furtiva.

Espaço para **diagrama de ataque da rede CyberSpace Kittens**.

---

### **Conclusão**

Comprometer redes envolve uma série de etapas que vão desde a coleta de credenciais até a escalada de privilégios e movimentação lateral. Utilizando ferramentas como **Responder**, **Mimikatz**, **CrackMapExec**, e outras, o Red Team pode efetivamente mapear e comprometer redes complexas. A movimentação lateral é uma etapa crítica, onde o atacante expande seu controle na rede, abrindo portas para ataques mais profundos e persistentes.

Manter-se atualizado com as últimas ferramentas e técnicas de exploração é essencial para garantir o sucesso em campanhas de Red Team.

Espaço para **imagem final resumindo as etapas de comprometimento de rede**.
