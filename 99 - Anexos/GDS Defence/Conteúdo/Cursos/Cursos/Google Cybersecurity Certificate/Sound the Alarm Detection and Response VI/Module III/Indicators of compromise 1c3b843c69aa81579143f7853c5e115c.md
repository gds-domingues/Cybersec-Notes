# Indicators of compromise

### Introdução ao Conceito da Pirâmide da Dor e Indicadores de Comprometimento

Os **indicadores de comprometimento** (IoCs) são evidências observáveis que sugerem sinais de um possível incidente de segurança. Eles representam informações específicas relacionadas a um ataque, como um nome de arquivo associado a um tipo de malware. Pensa-se em um IoC como uma evidência de algo que já ocorreu, semelhante a notar que um objeto de valor foi roubado de um carro.

Já os **indicadores de ataque** (IoAs) são eventos observados em tempo real que indicam um incidente em andamento, focando em identificar o comportamento, métodos e intenções do invasor.

Em resumo:

- **IoCs**: Identificam o "quem" e "o que" de um ataque depois que ele ocorreu.
- **IoAs**: Focam no "porquê" e "como" de um ataque em andamento ou desconhecido.

> Nota: IoCs nem sempre confirmam um incidente de segurança, podendo resultar de erros humanos, falhas de sistema ou outros motivos não relacionados à segurança.
> 

### Pirâmide da Dor

Nem todos os indicadores de comprometimento têm o mesmo valor para as equipes de segurança. David J. Bianco criou o conceito da **Pirâmide da Dor** para melhorar como os IoCs são usados na detecção de incidentes. A pirâmide relaciona os tipos de IoCs com o nível de dificuldade que os atacantes enfrentam ao serem bloqueados. Cada tipo de IoC é separado em níveis de dificuldade, representando o "sofrimento" que o invasor enfrenta.

### Tipos de Indicadores na Pirâmide da Dor

- **Hash Values**: Hashes de arquivos maliciosos conhecidos, que fornecem uma referência única a amostras de malware.
- **IP Addresses**: Endereços IP, como *192.168.1.1*.
- **Domain Names**: Endereços de sites, como [*www.google.com*](http://www.google.com/).
- **Network Artifacts**: Evidências observáveis em redes, como as strings User-Agent em protocolos de rede.
- **Host Artifacts**: Evidências em dispositivos específicos, como o nome de um arquivo criado por malware.
- **Tools**: Ferramentas usadas por invasores, como John the Ripper para ataques de quebra de senha.
- **TTPs (Táticas, Técnicas e Procedimentos)**: Comportamentos detalhados dos invasores. Táticas são uma visão geral de alto nível, técnicas descrevem o comportamento em detalhes, e procedimentos detalham as técnicas. **TTPs são os mais difíceis de detectar**.

### Conclusões Principais

Os IoCs e IoAs são fontes valiosas de informação para profissionais de segurança, ajudando na detecção de incidentes. A **Pirâmide da Dor** ajuda a entender os tipos de IoCs e o valor que cada um tem na detecção e bloqueio de atividades maliciosas.