---
tipo: curso
notion_id: 1c3b843c69aa81ddab47f3ce95837e2d
fonte_url: https://app.notion.com/p/1c3b843c69aa81ddab47f3ce95837e2d
titulo_original: Proxy Setup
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
- Web Proxy
ultima_edicao_origem: '2025-03-27T17:41:41.852Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/seguranca-web
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/Using Web Proxies/Web Proxies Notes/Proxy Setup 1c3b843c69aa81ddab47f3ce95837e2d.md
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
# Proxy Setup

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#Using Web Proxies|Bug Bounty Course]]  ·  [[02 - Redes e telecomunicações/Mapa - Redes e telecomunicações|Redes e telecomunicações]]

Tags: Web Proxy
Página: 3

**Agora que instalamos e iniciamos ambas as ferramentas**, vamos aprender como usar o recurso mais comumente utilizado; o Proxy Web.

Podemos configurar essas ferramentas como um proxy para qualquer aplicativo, de modo que todas as solicitações da web sejam roteadas por elas para que possamos examinar manualmente quais solicitações da web um aplicativo está enviando e recebendo. Isso nos permitirá entender melhor o que o aplicativo está fazendo nos bastidores e nos permite interceptar e alterar essas solicitações ou reutilizá-las com várias alterações para ver como o aplicativo responde.

**Navegador Pré-Configurado**
Para usar as ferramentas como proxies da web, devemos configurar as configurações de proxy do nosso navegador para usá-las como o proxy ou usar o navegador pré-configurado. Ambas as ferramentas têm um navegador pré-configurado que vem com configurações de proxy pré-configuradas e os certificados CA pré-instalados, tornando o início de um teste de penetração na web muito rápido e fácil.

No Burp, em (Proxy>Intercept), podemos clicar em Abrir Navegador, o que abrirá o navegador pré-configurado do Burp e roteará automaticamente todo o tráfego da web pelo Burp:

No ZAP, podemos clicar no ícone do navegador Firefox no final da barra superior, e ele abrirá o navegador pré-configurado:

Para nossos usos neste módulo, usar o navegador pré-configurado deve ser o suficiente.

**Configuração do Proxy**
Em muitos casos, podemos querer usar um navegador real para testes de penetração, como o Firefox. Para usar o Firefox com nossas ferramentas de proxy da web, primeiro devemos configurá-lo para usá-las como o proxy. Podemos ir manualmente para as preferências do Firefox e configurar o proxy para usar a porta de escuta do proxy da web. Tanto o Burp quanto o ZAP usam a porta 8080 por padrão, mas podemos usar qualquer porta disponível. Se escolhermos uma porta que já está em uso, o proxy falhará ao iniciar e receberemos uma mensagem de erro.

Nota: No caso de querermos servir o proxy da web em uma porta diferente, podemos fazer isso no Burp em (Proxy>Opções), ou no ZAP em (Ferramentas>Opções>Proxy Local). Em ambos os casos, devemos garantir que o proxy configurado no Firefox use a mesma porta.

Em vez de alternar manualmente o proxy, podemos utilizar a extensão Foxy Proxy do Firefox para alterar o proxy facilmente e rapidamente. Esta extensão está pré-instalada em sua instância do PwnBox e pode ser instalada em seu próprio navegador Firefox visitando a página de Extensões do Firefox e clicando em Adicionar ao Firefox para instalá-la.

Depois de adicionar a extensão, podemos configurar o proxy da web nela clicando em seu ícone na barra superior do Firefox e escolhendo opções:

Depois de chegar na página de opções, podemos clicar em adicionar no painel esquerdo e, em seguida, usar 127.0.0.1 como o IP e 8080 como a porta, e nomeá-lo como Burp ou ZAP:

Nota: Esta configuração já está adicionada ao Foxy Proxy no PwnBox, então você não precisa fazer este passo se estiver usando o PwnBox.

Por fim, podemos clicar no ícone do Foxy Proxy e selecionar Burp/ZAP.

**Instalação do Certificado CA**
Outra etapa importante ao usar o Burp Proxy/ZAP com nosso navegador é instalar os Certificados CA do proxy da web. Se não fizermos esta etapa, parte do tráfego HTTPS pode não ser roteado corretamente, ou podemos precisar clicar em aceitar sempre que o Firefox precisar enviar uma solicitação HTTPS.

Podemos instalar o certificado do Burp assim que selecionarmos o Burp como nosso proxy no Foxy Proxy, navegando até [http://burp](http://burp/) e baixando o certificado de lá clicando em Certificado CA:

Para obter o certificado do ZAP, podemos ir para (Ferramentas>Opções>Certificado SSL Dinâmico), e então clicar em Salvar:

Também podemos alterar nosso certificado gerando um novo com o botão Gerar.

Depois de obtermos nossos certificados, podemos instalá-los dentro do Firefox navegando para about:preferences#privacy, rolando até o final e clicando em Visualizar Certificados:

Depois disso, podemos selecionar a aba Autoridades e, em seguida, clicar em Importar e selecionar o certificado CA baixado:

Por fim, devemos selecionar Confiar nesta CA para identificar sites e Confiar nesta CA para identificar usuários de e-mail, e então clicar em OK:

Depois de instalar o certificado e configurar o proxy do Firefox, todo o tráfego da web do Firefox começará a passar pelo nosso proxy da web.
