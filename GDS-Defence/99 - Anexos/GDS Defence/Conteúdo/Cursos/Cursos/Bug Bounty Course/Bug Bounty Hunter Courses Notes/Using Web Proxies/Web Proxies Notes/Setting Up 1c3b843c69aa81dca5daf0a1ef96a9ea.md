# Setting Up

Tags: Introduction
Página: 2

Tanto o Burp quanto o ZAP estão disponíveis para Windows, macOS e qualquer distribuição Linux. Ambos já estão instalados na sua instância do PwnBox e podem ser acessados a partir da barra de dock inferior ou do menu da barra superior. Ambas as ferramentas são pré-instaladas em distribuições comuns de testes de penetração Linux, como Parrot ou Kali. Abordaremos o processo de instalação e configuração do Burp e do ZAP nesta seção, o que será útil se quisermos instalar as ferramentas em nossa própria VM.

**Burp Suite**
Se o Burp não estiver pré-instalado em nossa VM, podemos começar baixando-o na Página de Downloads do Burp. Depois de baixado, podemos executar o instalador e seguir as instruções, que variam de um sistema operacional para outro, mas devem ser bastante simples. Existem instaladores para Windows, Linux e macOS.

Depois de instalado, o Burp pode ser lançado a partir do terminal digitando burpsuite, ou a partir do menu de aplicativos como mencionado anteriormente. Outra opção é baixar o arquivo JAR (que pode ser usado em todos os sistemas operacionais com um Ambiente de Execução Java (JRE) instalado) da página de downloads acima. Podemos executá-lo com o seguinte comando ou clicando duas vezes nele:

```bash
Gabriel D@htb[/htb]$ java -jar </path/to/burpsuite.jar>
```

Nota: Tanto o Burp quanto o ZAP dependem do Ambiente de Execução Java para funcionar, mas este pacote deve estar incluído no instalador por padrão. Caso contrário, podemos seguir as instruções encontradas nesta página.

Ao iniciarmos o Burp, seremos solicitados a criar um novo projeto. Se estivermos usando a versão da comunidade, só poderemos usar projetos temporários sem a capacidade de salvar nosso progresso e continuar mais tarde:

![Untitled](../../../../../../../../attachments/728d6cc7-ea85-4499-9d93-1642025a15ee/Untitled.png)

Se estivermos usando a versão pro/enterprise, teremos a opção de iniciar um novo projeto ou abrir um projeto existente.

![Untitled](../../../../../../../../attachments/016d6c3c-c006-4ecd-9a71-750bc7b1204d/Untitled.png)

Podemos precisar salvar nosso progresso se estivermos testando grandes aplicações web ou executando uma Varredura Web Ativa. No entanto, pode ser que não precisemos salvar nosso progresso e, em muitos casos, podemos começar um projeto temporário sempre que necessário.

Então, vamos selecionar projeto temporário e clicar em continuar. Depois disso, seremos solicitados a usar as Configurações Padrão do Burp ou Carregar um Arquivo de Configuração, e escolheremos a primeira opção:

![Untitled](../../../../../../../../attachments/75d4c085-6cc8-4668-9c35-d9828c5a9505/Untitled.png)

Depois de começarmos a utilizar intensamente os recursos do Burp, podemos querer personalizar nossas configurações e carregá-las ao iniciar o Burp. Por enquanto, podemos manter as Configurações Padrão do Burp e Iniciar o Burp. Depois que tudo isso for feito, deveríamos estar prontos para começar a usar o Burp.

**ZAP**
Podemos baixar o ZAP em sua página de download, escolher o instalador que corresponde ao nosso sistema operacional e seguir as instruções básicas de instalação para instalá-lo. O ZAP também pode ser baixado como um arquivo JAR multiplataforma e lançado com o comando java -jar ou clicando duas vezes nele, de forma semelhante ao Burp.

Para começar com o ZAP, podemos iniciá-lo a partir do terminal com o comando zaproxy ou acessá-lo a partir do menu de aplicativos como o Burp. Uma vez que o ZAP é iniciado, ao contrário da versão gratuita do Burp, seremos solicitados a criar um novo projeto ou um projeto temporário. Vamos usar um projeto temporário escolhendo não, já que não estaremos trabalhando em um projeto grande que precisaremos manter por vários dias:

![Untitled](../../../../../../../../attachments/e9661a84-1e6c-4ce9-ad59-747c7f1ab329/Untitled.png)

Depois disso, teremos o ZAP em execução e podemos continuar o processo de configuração do proxy, como discutiremos na próxima seção.

Dica: Se preferir usar um tema escuro, você pode fazê-lo no Burp indo para (Opções do Usuário>Exibição) e selecionando "escuro" em (tema), e no ZAP indo para (Ferramentas>Opções>Exibição) e selecionando "Flat Dark" em (Aparência).