# Overview of detection tools

### Necessidade de Ferramentas de Detecção

As ferramentas de detecção atuam como sistemas de segurança cibernética, monitorando e protegendo redes e sistemas contra acessos indesejados. Elas alertam os profissionais de segurança sobre atividades suspeitas para que possam investigar e interromper potenciais intrusões.

### Ferramentas de Detecção

Como analista de segurança, você provavelmente trabalhará com IDS, IPS e EDR, então é essencial entender as diferenças entre elas. Aqui está uma comparação rápida:

| Capacidade | IDS | IPS | EDR |
| --- | --- | --- | --- |
| Detecta atividade maliciosa | ✓ | ✓ | ✓ |
| Previne intrusões | N/A | ✓ | ✓ |
| Registra atividade | ✓ | ✓ | ✓ |
| Gera alertas | ✓ | ✓ | ✓ |
| Realiza análise comportamental | N/A | N/A | ✓ |

### Visão Geral das Ferramentas IDS

Um **Sistema de Detecção de Intrusão (IDS)** monitora a atividade do sistema e alerta sobre possíveis intrusões. Ele fornece monitoramento contínuo, mas não bloqueia as ameaças, deixando a intervenção para o profissional de segurança. Exemplos de ferramentas IDS incluem Zeek, Suricata, Snort® e Sagan.

### Categorias de Detecção IDS

- **Verdadeiro Positivo**: Alerta correto para um ataque.
- **Verdadeiro Negativo**: Nenhuma atividade maliciosa detectada porque não há ameaças.
- **Falso Positivo**: Alerta incorreto para uma ameaça inexistente, gerando investigação desnecessária.
- **Falso Negativo**: Falha em detectar uma ameaça real, o que pode ser perigoso.

### Visão Geral das Ferramentas IPS

Um **Sistema de Prevenção de Intrusão (IPS)** monitora a atividade e toma ações para impedir ameaças. Assim como o IDS, o IPS detecta e alerta sobre intrusões, mas também impede ativamente as ações maliciosas. Muitas ferramentas IDS, como Suricata e Snort, podem operar como IPS.

### Visão Geral das Ferramentas EDR

**Endpoint Detection and Response (EDR)** monitora dispositivos conectados à rede (endpoints) em busca de atividades suspeitas. As ferramentas EDR instalam-se diretamente nos endpoints e analisam os dados coletados para detectar padrões de ameaças. Utilizando aprendizado de máquina e inteligência artificial, as EDRs analisam o comportamento dos sistemas e podem responder automaticamente a ameaças, sem intervenção humana. Exemplos de ferramentas EDR incluem Open EDR®, Bitdefender™ Endpoint Detection and Response e FortiEDR™.

**Nota**: Ferramentas de Gerenciamento de Informações e Eventos de Segurança (SIEM) também têm capacidades de detecção, que serão exploradas posteriormente.

### Principais Conclusões

Ferramentas de detecção, como IDS, IPS e EDR, são essenciais para que as organizações tenham visibilidade sobre o que acontece em seus ambientes. Elas oferecem valor ao detectar, registrar, alertar e, em alguns casos, bloquear atividades maliciosas.