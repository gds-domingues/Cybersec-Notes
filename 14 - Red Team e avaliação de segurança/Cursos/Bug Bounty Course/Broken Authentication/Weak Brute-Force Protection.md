---
tipo: curso
notion_id: 1c3b843c69aa810e9027edda02bcb4ac
fonte_url: https://app.notion.com/p/1c3b843c69aa810e9027edda02bcb4ac
titulo_original: Weak Brute-Force Protection
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
- Bug Bounty Course
- Bug Bounty Hunter Courses Notes
- Broken Authentication
- Broken Authentication Notes
tags_originais:
- Brute-Force Attacks
ultima_edicao_origem: '2025-03-27T17:41:29.708Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/seguranca-web
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/Broken Authentication/Broken Authentication Notes/Weak Brute-Force Protection 1c3b843c69aa810e9027edda02bcb4ac.md
cobertura_conteudo: completa
responsavel: gds_area_14
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
areas_de_origem:
- 08 - Segurança de aplicações e produtos
papel_estudo: aula
curso: Bug Bounty Course
modulo: Broken Authentication
areas_relacionadas:
- area/seguranca-de-aplicacoes-e-produtos
---
# Weak Brute-Force Protection

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#Broken Authentication|Bug Bounty Course]]  ·  [[08 - Segurança de aplicações e produtos/Mapa - Segurança de aplicações e produtos|Segurança de aplicações e produtos]]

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

![[99 - Anexos/GDS Defence/attachments/bc2c060a-6c35-45be-bd7a-25e5ddd39259/Untitled.png]]

[](http://captcha.htb/)

Além disso, ferramentas e extensões de navegador para resolver CAPTCHAs automaticamente estão se tornando cada vez mais comuns. Muitas soluções de CAPTCHA de código aberto estão disponíveis. Em particular, o aumento das ferramentas impulsionadas por IA oferece capacidades de resolução de CAPTCHA utilizando modelos poderosos de reconhecimento de imagem ou reconhecimento de voz por meio de aprendizado de máquina.
