# Infraestrutura de Rede

Capítulo: 9
Parte: 3
Tópico: Hackeando a Rede

### **Vulnerabilidades de Infraestrutura de Rede**

A infraestrutura de rede inclui componentes críticos como roteadores, firewalls e hosts (servidores e estações de trabalho), que devem ser avaliados em um teste de hacking ético. As vulnerabilidades de rede são diversas e impactam todos os sistemas conectados. As falhas mais comuns envolvem:

- **Configuração incorreta de dispositivos** como firewalls e roteadores.
- **Portas abertas** e expostas que permitem acessos não autorizados.
- **Projeto de rede mal estruturado**, como deficiências no acesso remoto e nas camadas de defesa.

### **Escolha de Ferramentas para Análise de Rede**

Ferramentas variadas são essenciais para um hacking ético completo, cada uma adequada para tarefas específicas:

1. **Scanners de Porta e Analisadores de Rede**:
    - **Nmap**: Para mapeamento de rede e verificação de portas abertas.
    - **NetScanTools Pro** e **SuperScan**: Avaliam portas e coletam informações gerais da rede.
2. **Ferramentas para Enumeração de SNMP**: Ferramentas como **Getif** são eficazes para verificar vulnerabilidades em dispositivos com SNMP, frequentemente configurados com strings de comunidade padrão (público/privado), que permitem ao invasor acessar informações críticas da rede.

---

### **Escaneamento e Análise de Portas**

O escaneamento de portas fornece uma visão geral da rede, revelando dispositivos e serviços ativos. Os principais pontos do processo incluem:

- **Escanear todas as portas TCP e UDP** para detectar serviços ativos que podem ser explorados.
- **Identificar portas vulneráveis**: Entre as mais comumente atacadas estão a 80 (HTTP), 443 (HTTPS), e 21 (FTP).

### **Contramedidas Contra Escaneamento e Ataques de DoS**

Para proteger a infraestrutura contra DoS e escaneamentos, as seguintes práticas são recomendadas:

1. **Inspeção de Estado para Firewalls**: Monitora sessões de tráfego para identificar e bloquear conexões suspeitas.
2. **Segmentação da Rede e Filtragem de Pacotes**: Permite criar barreiras adicionais para proteger os setores mais críticos da organização, como financeiro e RH.

## Perguntas

- **Por que é importante proteger a infraestrutura de rede?**
    
    A infraestrutura de rede é a espinha dorsal da comunicação e deve ser protegida para evitar que invasores obtenham acesso a dados e sistemas críticos.
    
- **Quais são os tipos comuns de ataques de infraestrutura?**
    
    Ataques de DoS, spoofing de IP, exploração de vulnerabilidades de protocolos e captura de pacotes.
    
- **O que é um ataque de negação de serviço (DoS)?**
    
    É um ataque que sobrecarrega a rede ou o sistema, tornando-o indisponível para usuários legítimos.
    
- **Como as ferramentas de firewall protegem a infraestrutura?**
    
    Elas bloqueiam tráfego não autorizado e ajudam a gerenciar o acesso a serviços essenciais.
    
- **O que é spoofing e como ocorre?**
    
    Spoofing é quando um invasor finge ser um usuário legítimo manipulando endereços IP para obter acesso não autorizado.