---
tipo: curso
notion_id: 1c3b843c69aa8176837ccd377ba1d613
fonte_url: https://app.notion.com/p/1c3b843c69aa8176837ccd377ba1d613
titulo_original: Intro to Web Proxies
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
- Bug Bounty Course
- Bug Bounty Hunter Courses Notes
- Using Web Proxies
- Web Proxies Notes
tags_originais:
- Introduction
ultima_edicao_origem: '2025-03-27T17:41:41.852Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/seguranca-web
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/Using Web Proxies/Web Proxies Notes/Intro to Web Proxies 1c3b843c69aa8176837ccd377ba1d613.md
cobertura_conteudo: completa
responsavel: gds_area_14
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
areas_de_origem:
- 02 - Redes e telecomunicações
papel_estudo: aula
curso: Bug Bounty Course
modulo: Using Web Proxies
areas_relacionadas:
- area/redes-e-telecomunicacoes
---
# Intro to Web Proxies

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#Using Web Proxies|Bug Bounty Course]]  ·  [[02 - Redes e telecomunicações/Mapa - Redes e telecomunicações|Redes e telecomunicações]]

Tags: Introduction
Página: 1

**Hoje**, a maioria das aplicações web e móveis modernas funcionam conectando-se continuamente a servidores back-end para enviar e receber dados e, em seguida, processar esses dados no dispositivo do usuário, como seus navegadores da web ou telefones móveis. Com a maioria das aplicações dependendo fortemente de servidores back-end para processar dados, testar e garantir a segurança dos servidores back-end está se tornando rapidamente mais importante.

**Testar solicitações web para servidores back-end** compõe a maior parte dos Testes de Penetração de Aplicações Web, que incluem conceitos que se aplicam tanto a aplicações web quanto móveis. Para capturar as solicitações e o tráfego passando entre as aplicações e os servidores back-end e manipular esses tipos de solicitações para fins de teste, precisamos usar **Proxies Web**.

**O que são Proxies Web?**
Proxies web são ferramentas especializadas que podem ser configuradas entre um navegador/aplicativo móvel e um servidor back-end para capturar e visualizar todas as solicitações web enviadas entre ambos os lados, atuando essencialmente como ferramentas de interceptação (MITM). Enquanto outras aplicações de sniffing de rede, como o Wireshark, operam analisando todo o tráfego local para ver o que está passando por uma rede, **os Proxies Web** trabalham principalmente com portas web, como, mas não se limitando a, HTTP/80 e HTTPS/443.

**Os proxies web são considerados entre as ferramentas mais essenciais para qualquer testador de segurança web**. Eles simplificam significativamente o processo de captura e reprodução de solicitações web em comparação com ferramentas anteriores baseadas em CLI (Interface de Linha de Comando). Uma vez que um proxy web é configurado, podemos ver todas as solicitações HTTP feitas por uma aplicação e todas as respostas enviadas pelo servidor back-end. Além disso, podemos interceptar uma solicitação específica para modificar seus dados e ver como o servidor back-end as trata, o que é uma parte essencial de qualquer teste de penetração web.

**Usos de Proxies Web**
Embora o uso principal dos proxies web seja capturar e reproduzir solicitações HTTP, eles têm muitos outros recursos que possibilitam diferentes usos para proxies web. A lista a seguir mostra algumas das outras tarefas que podemos usar proxies web:

1. Escaneamento de vulnerabilidades de aplicações web
2. Fuzzing web
3. Rastreamento web
4. Mapeamento de aplicações web
5. Análise de solicitações web
6. Teste de configuração web
7. Revisões de código

**Neste módulo, não discutiremos ataques web específicos**, já que outros módulos web da HTB Academy cobrem vários ataques web. No entanto, abordaremos detalhadamente como usar proxies web e seus diversos recursos e mencionaremos que tipo de ataques web requerem quais recursos. Abordaremos as duas ferramentas de proxy web mais comuns: **Burp Suite** e **ZAP**.

**Burp Suite**
Burp Suite (Burp) -pronuncia-se Burp Suíte- é o proxy web mais comum para testes de penetração web. Ele tem uma excelente interface de usuário para seus diversos recursos e até fornece um navegador Chromium integrado para testar aplicações web. Certos recursos do Burp estão disponíveis apenas na versão comercial Burp Pro/Enterprise, mas mesmo a versão gratuita é uma ferramenta de teste extremamente poderosa para manter em nosso arsenal.

Alguns dos recursos disponíveis apenas para pagamento são:

- Scanner de aplicativos web ativo
- Intruso Burp rápido
- A capacidade de carregar certas Extensões do Burp

**A versão gratuita da comunidade do Burp Suite deve ser suficiente para a maioria dos testadores de penetração**. Quando começarmos a realizar testes de penetração de aplicações web mais avançados, os recursos profissionais podem ser úteis. A maioria dos recursos que abordaremos neste módulo está disponível na versão gratuita da comunidade do Burp Suite, mas também abordaremos alguns dos recursos profissionais, como o Scanner de Aplicativos Web Ativo.

**Dica**: Se você tiver um endereço de e-mail educacional ou empresarial, pode solicitar um teste gratuito do Burp Pro para poder acompanhar alguns dos recursos exclusivos do Burp Pro apresentados mais adiante neste módulo.

**OWASP Zed Attack Proxy (ZAP)**
O OWASP Zed Attack Proxy (ZAP) é outra ferramenta de proxy web comum para testes de penetração web. O ZAP é um projeto gratuito e de código aberto iniciado pelo Open Web Application Security Project (OWASP) e mantido pela comunidade, portanto, não possui recursos disponíveis apenas para pagamento como o Burp. Ele cresceu significativamente nos últimos anos e está ganhando rapidamente reconhecimento no mercado como a principal ferramenta de proxy web de código aberto.

Assim como o Burp, o ZAP oferece diversos recursos básicos e avançados que podem ser utilizados para testes de penetração web. O ZAP também possui certas vantagens sobre o Burp, que abordaremos ao longo deste módulo. A principal vantagem do ZAP sobre o Burp é ser um projeto gratuito e de código aberto, o que significa que não enfrentaremos nenhum tipo de limitação em nossos escaneamentos que só são levantadas com uma assinatura paga. Além disso, com uma comunidade crescente de contribuidores, o ZAP está recebendo muitos dos recursos exclusivos do Burp gratuitamente.

**No final, aprender ambas as ferramentas pode ser bastante semelhante e nos fornecerá opções para cada situação durante um teste de penetração web**, e podemos optar por usar aquela que considerarmos mais adequada para nossas necessidades. Em algumas instâncias, podemos não ver valor suficiente para justificar uma assinatura paga do Burp, e podemos optar pelo ZAP para ter uma experiência completamente aberta e gratuita. Em outras situações, onde queremos uma solução mais madura para testes de penetração avançados ou testes de penetração corporativos, podemos considerar que o valor fornecido pelo Burp Pro é justificado e podemos optar pelo Burp por esses recursos.
