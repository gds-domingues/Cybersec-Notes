# Active Reconnaissance

Tags: Reconnaissance

É fácil combinar algumas delas através de um **script shell** para construir um scanner simples de rede e sistema. Você pode usar **traceroute** para mapear o caminho até o alvo, **ping** para verificar se o sistema alvo responde a pacotes ICMP Echo, e **telnet** para checar quais portas estão abertas e acessíveis, tentando se conectar a elas. Scanners disponíveis fazem isso de forma muito mais avançada e sofisticada, como veremos nas próximas quatro salas com o **nmap**.

### Comandos e Exemplos:

- **ping**:
    - Exemplo no Linux ou macOS: `ping -c 10 MACHINE_IP`
    - Exemplo no MS Windows: `ping -n 10 MACHINE_IP`
- **traceroute**:
    - Exemplo no Linux ou macOS: `traceroute MACHINE_IP`
    - Exemplo no MS Windows: `tracert MACHINE_IP`
- **telnet**:
    - Exemplo: `telnet MACHINE_IP PORT_NUMBER`
- **netcat como cliente**:
    - Exemplo: `nc MACHINE_IP PORT_NUMBER`
- **netcat como servidor**:
    - Exemplo: `nc -lvnp PORT_NUMBER`

Apesar dessas ferramentas serem fundamentais, elas estão disponíveis na maioria dos sistemas. Em particular, um **navegador web** está instalado em praticamente todos os computadores e smartphones, podendo ser uma ferramenta essencial no seu arsenal para conduzir reconhecimento sem levantar suspeitas. Se você quiser se aprofundar no uso das **Ferramentas de Desenvolvedor** (Developer Tools), recomendamos participar do curso **Explorando Uma Aplicação**.

### Atalhos para Ferramentas de Desenvolvedor por Sistema Operacional:

- **Linux ou MS Windows**: Ctrl+Shift+I
- **macOS**: Option + Command + I