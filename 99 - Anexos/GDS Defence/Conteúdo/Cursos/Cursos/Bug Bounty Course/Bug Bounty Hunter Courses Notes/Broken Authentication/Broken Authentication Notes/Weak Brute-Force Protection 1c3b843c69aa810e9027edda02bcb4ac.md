# Weak Brute-Force Protection

Tags: Brute-Force Attacks
Página: 7

### Mecanismos de Proteção Contra Ataques de Força Bruta

Após compreender os diferentes ataques de força bruta em mecanismos de autenticação, esta seção discutirá os mecanismos de segurança que impedem ataques de força bruta e como potencialmente contorná-los. Entre os tipos comuns de mecanismos de proteção contra força bruta estão limites de taxa e CAPTCHAs.

### Limites de Taxa

O limite de taxa é uma técnica crucial empregada no desenvolvimento de software e na gestão de redes para controlar a taxa de solicitações que um sistema ou API recebe. Seu principal propósito é evitar que os servidores sejam sobrecarregados por muitas solicitações simultaneamente, prevenir a indisponibilidade do sistema e proteger contra ataques de força bruta. Ao limitar o número de solicitações permitidas dentro de um intervalo de tempo específico, o limite de taxa ajuda a manter a estabilidade e garante o uso justo dos recursos para todos os usuários. Ele protege contra abusos, como ataques de negação de serviço (DoS) ou uso excessivo por clientes individuais, impondo um limite máximo na frequência das solicitações.

Quando um atacante realiza um ataque de força bruta e atinge o limite de taxa, o ataque será frustrado. Um limite de taxa normalmente incrementa o tempo de resposta iterativamente até que um ataque de força bruta se torne inviável ou bloqueia o atacante de acessar o serviço por um determinado período.

Um limite de taxa deve ser aplicado apenas aos atacantes, e não aos usuários regulares, para evitar cenários de DoS. Muitos limites de taxa são baseados no endereço IP para identificar o atacante. No entanto, no mundo real, obter o endereço IP do atacante pode não ser tão simples quanto parece. Por exemplo, se houver middleboxes como proxies reversos, balanceadores de carga ou caches web, o endereço IP de origem da solicitação pertencerá ao middlebox, não ao atacante. Assim, alguns limites de taxa dependem de cabeçalhos HTTP, como `X-Forwarded-For`, para obter o endereço IP real de origem.

Isso causa um problema, pois um atacante pode definir cabeçalhos HTTP arbitrários na solicitação, contornando o limite de taxa completamente. Isso permite que um atacante realize um ataque de força bruta randomizando o cabeçalho `X-Forwarded-For` em cada solicitação HTTP para evitar o limite de taxa. Vulnerabilidades como essa ocorrem frequentemente no mundo real, como relatado na CVE-2020-35590.

### CAPTCHAs

Um Teste de Turing Público e Automatizado para Diferenciar Humanos de Máquinas (CAPTCHA) é uma medida de segurança para prevenir que bots enviem solicitações. Ao forçar os humanos a realizar solicitações em vez de bots ou scripts, ataques de força bruta tornam-se uma tarefa manual, tornando-os inviáveis na maioria dos casos. CAPTCHAs normalmente apresentam desafios que são fáceis para os humanos resolverem, mas difíceis para os bots, como identificar texto distorcido, selecionar objetos específicos de imagens ou resolver quebra-cabeças simples. Ao exigir que os usuários completem esses desafios antes de acessar determinados recursos ou enviar formulários, os CAPTCHAs ajudam a prevenir que scripts automatizados realizem ações que possam ser prejudiciais, como spam em fóruns, criação de contas falsas ou lançamento de ataques de força bruta em páginas de login. Embora os CAPTCHAs desempenhem um papel essencial em impedir abusos automatizados, eles também podem apresentar desafios de usabilidade para alguns usuários, particularmente aqueles com deficiências visuais ou cognitivas específicas.

Do ponto de vista da segurança, é essencial não revelar a solução de um CAPTCHA na resposta, como podemos ver na seguinte implementação de CAPTCHA com falhas:

![Untitled](../../../../../../../../attachments/bc2c060a-6c35-45be-bd7a-25e5ddd39259/Untitled.png)

[](http://captcha.htb/)

Além disso, ferramentas e extensões de navegador para resolver CAPTCHAs automaticamente estão se tornando cada vez mais comuns. Muitas soluções de CAPTCHA de código aberto estão disponíveis. Em particular, o aumento das ferramentas impulsionadas por IA oferece capacidades de resolução de CAPTCHA utilizando modelos poderosos de reconhecimento de imagem ou reconhecimento de voz por meio de aprendizado de máquina.