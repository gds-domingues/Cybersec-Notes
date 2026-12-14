# Components of network layer communication

Na leitura sobre o modelo OSI, você aprendeu sobre as sete camadas do modelo OSI usadas para conceituar a maneira como os dados são transmitidos pela internet. Nesta leitura, você aprenderá mais sobre as operações que ocorrem na camada 3 do modelo OSI: a camada de rede.

### **Operações na Camada de Rede**

As funções na camada de rede organizam o endereçamento e a entrega de pacotes de dados pela rede e internet, do dispositivo de origem para o dispositivo de destino. Isso inclui direcionar os pacotes de um roteador para outro roteador pela internet, com base no endereço de Protocolo da Internet (IP) da rede de destino. O endereço IP de destino está contido no cabeçalho de cada pacote de dados. Este endereço será armazenado para futuros fins de roteamento em tabelas de roteamento ao longo do caminho do pacote até seu destino.

Todos os pacotes de dados incluem um endereço IP; isso é chamado de pacote ou datagrama IP. Um roteador usa o endereço IP para rotear pacotes de uma rede para outra com base nas informações contidas no cabeçalho IP de um pacote de dados. As informações do cabeçalho comunicam mais do que apenas o endereço de destino. Elas também incluem informações como o endereço IP de origem, o tamanho do pacote e qual protocolo será usado para a parte de dados do pacote.

### **Formato de um Pacote IPv4**

![Untitled](../../../../../../../attachments/0bdc1dc0-9038-4526-ac03-9cb518296d1f/Untitled.png)

Um pacote IPv4 é composto por duas partes, o cabeçalho e os dados:

- **Cabeçalho IPv4**: O formato do cabeçalho IPv4 é determinado pelo protocolo IPv4 e inclui as informações de roteamento IP que os dispositivos usam para direcionar o pacote. O tamanho do cabeçalho IPv4 varia de 20 a 60 bytes. Os primeiros 20 bytes são um conjunto fixo de informações contendo dados como o endereço IP de origem e destino, comprimento do cabeçalho e comprimento total do pacote. O último conjunto de bytes pode variar de 0 a 40 e consiste no campo de opções.
- **Dados**: O comprimento da seção de dados de um pacote IPv4 pode variar muito. No entanto, o tamanho máximo possível de um pacote IPv4 é de 65.535 bytes. Ele contém a mensagem sendo transferida pela internet, como informações de site ou texto de e-mail.

### **Diagrama do Cabeçalho de um Pacote IPv4, 13 Campos e Tamanho em Bits**

![Untitled](../../../../../../../attachments/6b762abc-f79f-45aa-8450-1ada49b5be1a/Untitled.png)

Existem 13 campos dentro do cabeçalho de um pacote IPv4:

- **Versão (VER)**: Este componente de 4 bits informa aos dispositivos receptores qual protocolo o pacote está usando. O pacote usado na ilustração acima é um pacote IPv4.
- **Comprimento do Cabeçalho IP (HLEN ou IHL)**: HLEN é o comprimento do cabeçalho do pacote. Este valor indica onde o cabeçalho do pacote termina e o segmento de dados começa.
- **Tipo de Serviço (ToS)**: Os roteadores priorizam pacotes para entrega, a fim de manter a qualidade de serviço na rede. O campo ToS fornece ao roteador essas informações.
- **Comprimento Total**: Este campo comunica o comprimento total de todo o pacote IP, incluindo o cabeçalho e os dados. O tamanho máximo de um pacote IPv4 é de 65.535 bytes.
- **Identificação**: Para pacotes IPv4 que são maiores que 65.535 bytes, os pacotes são divididos ou fragmentados em pacotes IP menores. O campo de identificação fornece um identificador exclusivo para todos os fragmentos do pacote original, para que possam ser reagrupados quando atingirem seu destino.
- **Flags**: Este campo fornece ao dispositivo de roteamento mais informações sobre se o pacote original foi fragmentado e se há mais fragmentos em trânsito.
- **Deslocamento de Fragmentação**: O campo de deslocamento de fragmentação informa aos dispositivos de roteamento onde no pacote original o fragmento pertence.
- **Tempo de Vida (TTL)**: O TTL impede que os pacotes de dados sejam encaminhados por roteadores indefinidamente. Ele contém um contador definido pela fonte. O contador é decrementado em um à medida que passa por cada roteador ao longo de seu caminho. Quando o contador TTL atinge zero, o roteador que está segurando o pacote descartará o pacote e retornará uma mensagem de erro ICMP Time Exceeded ao remetente.
- **Protocolo**: O campo de protocolo informa ao dispositivo receptor qual protocolo será usado para a parte de dados do pacote.
- **Checksum do Cabeçalho**: O campo de checksum do cabeçalho contém um checksum que pode ser usado para detectar corrupção no cabeçalho IP em trânsito. Pacotes corrompidos são descartados.
- **Endereço IP de Origem**: O endereço IP de origem é o endereço IPv4 do dispositivo de envio.
- **Endereço IP de Destino**: O endereço IP de destino é o endereço IPv4 do dispositivo de destino.
- **Opções**: O campo de opções permite a aplicação de opções de segurança ao pacote se o valor de HLEN for maior que cinco. O campo comunica essas opções aos dispositivos de roteamento.

### **Diferença entre IPv4 e IPv6**

Uma das principais diferenças entre IPv4 e IPv6 é o comprimento dos endereços. Os endereços IPv4 são compostos por quatro números decimais, cada um variando de 0 a 255. Juntos, eles abrangem um valor numérico, composto por 4 bytes, permitindo até 4,3 bilhões de endereços possíveis. Os endereços IPv4 são compostos por quatro strings e os números variam de 0 a 255. Um exemplo de um endereço IPv4 seria: 198.51.100.0. Os endereços IPv6 são compostos por oito números hexadecimais, cada um consistindo de quatro dígitos hexadecimais. Juntos, eles abrangem um valor composto por 16 bytes e permitem até 340 undecilhões de endereços (340 seguido por 36 zeros). Um exemplo de um endereço IPv6 seria: 2002:0db8:0000:0000:0000:ff21:0023:1234.

Existem também algumas diferenças no layout do cabeçalho do pacote IPv6. O formato do cabeçalho IPv6 é muito mais simples que o IPv4. Por exemplo, o Cabeçalho IPv4 inclui os campos IHL, Identificação e Flags, enquanto o IPv6 não inclui. O IPv6 introduz apenas o Campo de Rótulo de Fluxo, onde o Rótulo de Fluxo identifica um pacote como exigindo tratamento especial por outros roteadores IPv6.

![Untitled](../../../../../../../attachments/b5e96bf9-062a-4ddf-b54d-23b4a2f06937/Untitled.png)

### **Conclusões**

Analisar os diferentes campos em um pacote de dados IP pode ser usado para obter informações de segurança importantes sobre o pacote. Alguns exemplos de informações relacionadas à segurança encontradas nos pacotes de endereços IP são: de onde o pacote está vindo, para onde está indo e qual protocolo está usando. Compreender os dados em um pacote de dados IP permitirá tomar decisões críticas sobre as implicações de segurança dos pacotes que você inspeciona.