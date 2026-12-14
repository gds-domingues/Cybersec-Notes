# Maintain awareness with network monitoring

### Entendendo a Comunicação de Rede

O tráfego de rede consiste nos dados transmitidos pela rede, gerados por atividades como envio de e-mails, streaming de vídeos ou navegação em sites. Os dados de rede incluem detalhes como endereços IP de origem e destino, portas e protocolos, que os analistas de segurança podem usar para entender o que constitui o comportamento típico ou "padrão" da rede.

### Importância de Padrões (Baselines)

Um **padrão** é um ponto de referência de comportamento esperado dentro de uma rede, que ajuda os analistas a reconhecerem padrões anormais. Por exemplo, se o volume de tráfego de uma empresa geralmente atinge o pico durante o horário comercial, um aumento de tráfego fora desse horário seria uma variação em relação ao padrão e poderia indicar atividade suspeita.

### Componentes do Monitoramento de Rede

O monitoramento de rede foca em componentes específicos para identificar sinais de atividade maliciosa:

- **Análise de Fluxo**: Acompanha o movimento de pacotes, protocolos e portas. O uso indevido de protocolos e portas (por exemplo, tráfego C2 usando uma porta não convencional para HTTPS) pode indicar atividade maliciosa.
- **Informações de Payload de Pacotes**: Inspeciona os dados reais dentro dos pacotes para detectar fluxos de dados incomuns, como informações sensíveis saindo da rede, o que pode sinalizar uma tentativa de exfiltração de dados.
- **Padrões Temporais**: Observa o tráfego de rede em horários específicos. Atividade fora do horário comercial regular pode sinalizar acesso não autorizado ou exfiltração de dados.

### SOC vs. NOC

- **SOC (Centro de Operações de Segurança)**: Monitora e protege redes contra ameaças e intrusões de segurança.
- **NOC (Centro de Operações de Rede)**: Garante a disponibilidade e o desempenho da rede, respondendo a interrupções ou problemas.

### Ferramentas de Monitoramento de Rede

- **Sistemas de Detecção de Intrusão (IDS)**: Monitora e alerta sobre desvios em relação a um padrão predefinido, sendo eficaz para detectar padrões de malware e phishing em payloads de pacotes.
- **Analisadores de Protocolos de Rede**: Também conhecidos como sniffers de pacotes, essas ferramentas capturam e analisam o tráfego de rede em um nível detalhado. **Exemplos**: `tcpdump` e **Wireshark**.

### Principais Conclusões

Os analistas de segurança dependem de padrões e ferramentas de monitoramento para identificar desvios nos padrões típicos de rede, que podem sinalizar intrusões ou ataques potenciais. O uso eficaz de IDS e analisadores de protocolos ajuda na detecção, investigação e resposta a esses eventos de segurança.

Para informações adicionais sobre componentes específicos de monitoramento e técnicas de invasão, você pode explorar os recursos do MITRE ATT&CK® sobre **tráfego de rede** e **técnicas de exfiltração de dados**.