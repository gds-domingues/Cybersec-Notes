# Learn more about the TCP/IP model

Nesta leitura, você vai expandir o que aprendeu sobre o Modelo de Controle de Transmissão/Protocolo de Internet (TCP/IP), considerar as diferenças entre o Modelo de Interconexão de Sistemas Abertos (OSI) e o modelo TCP/IP, e aprender como eles estão relacionados. Em seguida, você revisará cada camada do modelo TCP/IP e examinará os protocolos comuns usados em cada camada.

Como profissional de segurança, é importante entender o modelo TCP/IP, pois toda a comunicação em uma rede é organizada usando protocolos de rede. Protocolos de rede são uma linguagem que os sistemas usam para se comunicar entre si. Para que dois sistemas de rede se comuniquem com sucesso, eles precisam usar o mesmo protocolo. Os dois modelos mais comuns disponíveis são o TCP/IP e o modelo OSI. Estes modelos são um guia representativo de como as comunicações de rede funcionam juntas e se movem pela rede e pelo host. Os exemplos fornecidos neste curso seguirão o modelo TCP/IP.

### **O Modelo TCP/IP**

O modelo TCP/IP é uma estrutura usada para visualizar como os dados são organizados e transmitidos por uma rede. Esse modelo ajuda engenheiros de rede e analistas de segurança de rede a conceituar processos na rede e a comunicar onde ocorrem interrupções ou ameaças de segurança.

O modelo TCP/IP tem quatro camadas: camada de acesso à rede, camada da Internet, camada de transporte e camada de aplicação. Ao solucionar problemas na rede, profissionais de segurança podem analisar e deduzir em qual camada ou camadas ocorreu um ataque com base nos processos envolvidos em um incidente.

![Untitled](../../../../../../../attachments/065acf01-d188-4e75-87c1-062278602d6d/Untitled.png)

### Camada de Acesso à Rede

A camada de acesso à rede, às vezes chamada de camada de link de dados, lida com a criação de pacotes de dados e sua transmissão por uma rede. Essa camada corresponde ao hardware físico envolvido na transmissão de rede. Hubs, modems, cabos e fiação são todos considerados parte dessa camada. O Protocolo de Resolução de Endereço (ARP) faz parte da camada de acesso à rede. O ARP auxilia o IP ao direcionar pacotes de dados na mesma rede física, fazendo o mapeamento de endereços IP para endereços MAC na mesma rede física.

### Camada da Internet

A camada da Internet, às vezes chamada de camada de rede, é responsável por garantir a entrega ao host de destino, que pode residir em uma rede diferente. Garante que os endereços IP estejam anexados aos pacotes de dados para indicar a localização do remetente e do destinatário. A camada da Internet também determina qual protocolo é responsável pela entrega dos pacotes de dados e assegura a entrega ao host de destino. Aqui estão alguns dos protocolos comuns que operam na camada da Internet:

- Protocolo de Internet (IP): Envía os pacotes de dados para o destino correto e depende do Protocolo de Controle de Transmissão/Protocolo de Datagrama do Usuário (TCP/UDP) para entregá-los ao serviço correspondente.
- Protocolo de Controle de Mensagem da Internet (ICMP): Compartilha informações de erro e atualizações de status dos pacotes de dados. Isso é útil para detectar e solucionar problemas de rede.

### Camada de Transporte

A camada de transporte é responsável por fornecer dados entre dois sistemas ou redes e inclui protocolos para controlar o fluxo de tráfego em uma rede. TCP e UDP são os dois protocolos de transporte que ocorrem nesta camada.

- **Protocolo de Controle de Transmissão (TCP):** Permite que dois dispositivos estabeleçam uma conexão e transmitam dados. Garante que os dados sejam transmitidos com confiabilidade ao serviço de destino.
- **Protocolo de Datagrama do Usuário (UDP):** É um protocolo sem conexão que não estabelece uma conexão entre dispositivos antes das transmissões. É usado por aplicativos que não se preocupam com a confiabilidade da transmissão.

### Camada de Aplicação

A camada de aplicação no modelo TCP/IP é semelhante às camadas de aplicação, apresentação e sessão no modelo OSI. É responsável por fazer solicitações de rede ou responder a solicitações. Esta camada define quais serviços e aplicativos da Internet qualquer usuário pode acessar. Alguns protocolos comuns usados nesta camada são:

- **Protocolo de Transferência de Hipertexto (HTTP):** Usado para transferir dados na web.
- **Protocolo de Transferência Simples de Correio (SMTP):** Usado para enviar e-mails.
- **Secure Shell (SSH):** Fornece uma maneira segura de acessar a linha de comando em sistemas remotos.
- **Protocolo de Transferência de Arquivos (FTP):** Usado para transferir arquivos entre sistemas.
- **Sistema de Nome de Domínio (DNS):** Converte nomes de domínio em endereços IP.

Os protocolos da camada de aplicação dependem das camadas subjacentes para transferir dados pela rede.

### **Modelo TCP/IP versus Modelo OSI**

![Untitled](../../../../../../../attachments/2cec52af-ee9d-46a9-a4f7-b83b5a6dd4c4/Untitled.png)

O Modelo OSI organiza visualmente os protocolos de rede em diferentes camadas. Profissionais de redes frequentemente usam esse modelo para se comunicar sobre possíveis fontes de problemas ou ameaças de segurança quando ocorrem.

O modelo TCP/IP combina múltiplas camadas do modelo OSI. Existem muitas semelhanças entre os dois modelos. Ambos definem padrões para redes e dividem o processo de comunicação de rede em diferentes camadas. O modelo TCP/IP é uma versão simplificada do modelo OSI.

### **Principais Conclusões**

Tanto o modelo TCP/IP quanto o modelo OSI são modelos conceituais que ajudam profissionais de redes a visualizar processos e protocolos de rede em relação à transmissão de dados entre dois ou mais sistemas. O modelo TCP/IP contém quatro camadas, enquanto o modelo OSI contém sete camadas.