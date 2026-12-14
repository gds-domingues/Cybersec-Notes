---
tipo: referência
notion_id: 1c3b843c69aa810fa0d9ebf4b0da1d8a
fonte_url: https://app.notion.com/p/1c3b843c69aa810fa0d9ebf4b0da1d8a
titulo_original: Capítulo 1 - Configurando o Seu Ambiente Python
caminho_original:
- GDS Defence
- Conteúdo
- 'Biblioteca '
- Biblioteca
- Black Hat Python
- Capítulos
tags_originais: []
ultima_edicao_origem: '2025-03-27T17:46:52.324Z'
tags:
- area/programacao-e-automacao
- tipo/referencia
- origem/gds-defence
- tecnologia/python
- estudo/capitulo
- tema/linguagens-e-algoritmos
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Biblioteca/Biblioteca/Black Hat Python/Capítulos/Capítulo 1 - Configurando o Seu Ambiente Python 1c3b843c69aa810fa0d9ebf4b0da1d8a.md
cobertura_conteudo: completa
responsavel: gds_area_04
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
papel_estudo: capitulo
obra: Black Hat Python
capitulo: 1
ordem_leitura: 2
---
# 01 - Configurando o Seu Ambiente Python

[[04 - Programação e automação/Livros/Black Hat Python/00 - Índice - Black Hat Python|Black Hat Python]]  ·  [[04 - Programação e automação/Livros/Black Hat Python/02 - Comunicando-se com a Rede|Próximo →]]

Capítulo: 1
Tópico: Introdução

# Capítulo 1. Configurando o Seu Ambiente Python

Essa é a parte menos divertida – mas ainda assim fundamental – do livro, onde iremos configurar um ambiente para escrever e testar código Python. Vamos fazer uma introdução rápida sobre como configurar uma máquina virtual (VM) com o Kali Linux e instalar uma IDE adequada para que você tenha tudo o que precisa para desenvolver código. Ao final deste capítulo, você deverá estar pronto para enfrentar os exercícios e exemplos de código apresentados no restante do livro.

Antes de começar, faça o download e instale o VMWare Player. [1] Também recomendo que você tenha algumas VMs com Windows disponíveis, incluindo o Windows XP e o Windows 7, preferencialmente em versões de 32 bits para ambos os casos.

**Instalando o Kali Linux**

O Kali é o sucessor da distribuição Linux BackTrack, desenvolvida pela Offensive Security desde o início como um sistema operacional para testes de penetração. Ele vem com uma série de ferramentas pré-instaladas e é baseado no Debian Linux, então você também poderá instalar uma variedade de ferramentas e bibliotecas adicionais além das que já vêm com o sistema operacional.

Primeiro, baixe uma imagem de VM do Kali no seguinte link: [http://images.offensive-security.com/](http://images.offensive-security.com/) Faça o download e descompacte a imagem e, em seguida, dê um duplo clique para inicializá-la no VMWare Player. O usuário padrão é "root" e a senha é "toor". Isso deve permitir que você acesse o ambiente gráfico completo do Kali

## Verificando a Versão do Python

A primeira coisa que vamos fazer é garantir que a versão correta do Python esteja instalada. Este livro utiliza o Python 2.7. No terminal (Aplicativos ▸ Acessórios ▸ Terminal), execute o seguinte comando:

```bash
root@kali:~# python --version
Python 2.7.3
root@kali:~#
```

Se você baixou exatamente a imagem que recomendei anteriormente, o Python 2.7 estará instalado automaticamente. Note que utilizar uma versão diferente do Python pode quebrar alguns exemplos de código deste livro. Você foi avisado!

Agora vamos adicionar alguns componentes úteis para gerenciamento de pacotes Python, como o `easy_install` e o `pip`. Eles são semelhantes ao gerenciador de pacotes `apt`, pois permitem instalar bibliotecas Python diretamente, sem precisar baixar, descompactar e instalar manualmente. Vamos instalar ambos os gerenciadores de pacotes com os seguintes comandos:

```bash
root@kali:~# apt-get install python-setuptools python-pip
```

Quando os pacotes estiverem instalados, podemos fazer um teste rápido e instalar o módulo que usaremos no Capítulo 7 para construir um trojan baseado no GitHub. Digite o seguinte no seu terminal:

```bash
root@kali:~# pip install github3.py
```

Você verá a saída no terminal indicando que a biblioteca está sendo baixada e instalada. Em seguida, entre no shell Python e valide se a instalação foi bem-sucedida:

```bash
root@kali:~# python
Python 2.7.3 (default, Mar 14 2014, 11:57:14)
[GCC 4.7.2] on linux2
Type "help", "copyright", "credits" or "license" for more information.
>>> import github3
>>> exit()
```

Se os seus resultados não forem idênticos a esses, então há uma "má configuração" em seu ambiente Python e você trouxe grande vergonha ao nosso dojo de Python! Nesse caso, verifique se você seguiu todos os passos acima e se possui a versão correta do Kali.

**Instalando uma IDE para Desenvolvimento**

Embora eu geralmente não recomende produtos de software comerciais, o WingIDE é a melhor IDE que usei nos últimos sete anos na Immunity. O WingIDE fornece todas as funcionalidades básicas de uma IDE, como auto-completar e explicações de parâmetros de funções, mas são suas capacidades de depuração que o destacam dos outros. Vou dar uma breve visão geral da versão comercial do WingIDE, mas, claro, você deve escolher a versão que melhor se adequa a você.[3]

Você pode baixar o WingIDE em [http://www.wingware.com/](http://www.wingware.com/), e recomendo que instale a versão de teste para experimentar em primeira mão algumas das funcionalidades da versão comercial. Você pode desenvolver em qualquer plataforma que desejar, mas pode ser melhor instalar o WingIDE na sua VM com Kali pelo menos para começar. Se você seguiu minhas instruções até aqui, baixe o pacote `.deb` de 32 bits do WingIDE e salve-o em seu diretório de usuário. Depois, entre no terminal e execute o seguinte:

```bash
root@kali:~# dpkg -i wingide5_5.0.9-1_i386.deb
```

Isso deve instalar o WingIDE conforme o esperado. Se você encontrar algum erro durante a instalação, pode haver dependências não atendidas. Nesse caso, simplesmente execute:

```bash
root@kali:~# apt-get -f install
```

Isso deve corrigir quaisquer dependências ausentes e instalar o WingIDE. Para verificar se a instalação foi bem-sucedida, certifique-se de que você pode acessá-lo conforme mostrado na Figura 1-2.

**Explorando as Funcionalidades do WingIDE**

Abra o WingIDE e crie um novo arquivo Python em branco. Então, siga adiante enquanto eu faço uma breve explicação de algumas funcionalidades úteis. Para começar, sua tela deve parecer com a Figura 1-3, com a área principal de edição de código no canto superior esquerdo e um conjunto de abas na parte inferior.

Vamos escrever um código simples para ilustrar algumas das funcionalidades úteis do WingIDE, incluindo o Debug Probe e as abas de Stack Data. Digite o seguinte código no editor:

```python
def soma(numero_um, numero_dois):
    return numero_um + numero_dois

print(soma(5, 7))
```

Agora, vamos explorar a funcionalidade de depuração do WingIDE para analisar o comportamento desse código. Coloque um ponto de interrupção (breakpoint) clicando no número da linha onde está `return numero_um + numero_dois`. Em seguida, inicie a depuração (debugging). A execução do código irá parar nesse ponto, permitindo que você inspecione o valor das variáveis `numero_um` e `numero_dois`.

## **Testando o Debugger do WingIDE**

Com o ponto de interrupção (breakpoint) configurado, você pode inspecionar o estado do seu programa enquanto ele é executado. Isso é especialmente útil ao desenvolver ferramentas de segurança e exploits, onde entender exatamente o que está acontecendo em cada linha do código pode fazer a diferença entre um exploit bem-sucedido e um que falha silenciosamente.

Na aba de "Debug Probe", você pode digitar diretamente comandos Python enquanto o seu programa está pausado no ponto de interrupção. Por exemplo, você pode verificar o valor de `numero_um` digitando `numero_um` e pressionando "Enter". Isso permite que você veja o que está acontecendo em tempo real e faça ajustes rápidos no seu código.

Você também pode explorar a aba de "Stack Data" para verificar a pilha de execução e ver quais funções foram chamadas para chegar até o ponto atual. Isso é incrivelmente útil para entender como seu código navega por diferentes funções e classes, especialmente em projetos maiores e mais complexos.

**Configurando o PyCharm**

Se você preferir uma alternativa gratuita ao WingIDE, o PyCharm é uma excelente escolha. A versão Community é gratuita e oferece a maioria das funcionalidades que um desenvolvedor Python precisa, incluindo suporte completo a depuração, autocompletar, e uma interface intuitiva.

Para instalar o PyCharm na sua VM com Kali, siga os seguintes passos:

1. Baixe a versão Community do PyCharm em [https://www.jetbrains.com/pycharm/download/](https://www.jetbrains.com/pycharm/download/).
2. Descompacte o arquivo `.tar.gz` baixado em um diretório da sua escolha.
3. Navegue até o diretório descompactado e execute o script de inicialização:
    
    ```bash
    bash
    Copy code
    root@kali:~# cd pycharm-community-2021.x.x/bin
    root@kali:~# ./pycharm.sh
    
    ```
    
4. Siga as instruções na tela para configurar o PyCharm. Recomendo configurar um novo projeto Python que aponte para a instalação do Python 2.7 no seu Kali.

## **Finalizando a Configuração do Ambiente**

Agora que você tem sua VM Kali Linux e uma IDE configurada, você está pronto para começar a explorar os capítulos seguintes, que irão cobrir desde a criação de pacotes de rede até a construção de ferramentas mais avançadas para testes de penetração.

Lembre-se, a prática é essencial. Quanto mais você experimentar escrever e testar código, mais familiarizado ficará com as peculiaridades de cada ferramenta. Se você encontrar problemas ao longo do caminho, não desanime—resolver esses problemas é uma parte importante do processo de aprendizado.

## **Explorando as Outras Ferramentas Essenciais**

Agora que você tem seu ambiente de desenvolvimento Python configurado, é importante estar familiarizado com algumas ferramentas adicionais que facilitarão o seu trabalho no Kali Linux. Aqui estão algumas ferramentas que você pode encontrar úteis para o desenvolvimento de scripts e exploits em Python:

- **Netcat**: Conhecido como o "canivete suíço" da rede, o `netcat` permite que você se conecte a portas TCP/UDP, faça redirecionamento de portas e até crie simples servidores de rede. Por exemplo, para abrir um listener na porta 9999, use o comando:
    
    ```bash
    root@kali:~# nc -lvp 9999
    ```
    
- **Wireshark**: Uma ferramenta de captura e análise de pacotes que permite inspecionar os dados trafegando em sua rede. Para instalar o Wireshark, você pode usar o `apt-get`:
    
    ```bash
    root@kali:~# apt-get install wireshark
    ```
    
    Isso pode ser útil para visualizar o tráfego gerado pelos scripts Python que você desenvolverá ao longo dos próximos capítulos.
    
- **Scapy**: Um poderoso módulo Python que permite criar, modificar e analisar pacotes de rede. Usaremos o `scapy` em capítulos futuros para criar scripts que interagem diretamente com a rede. Para instalar o `scapy`, execute:
    
    ```bash
    root@kali:~# pip install scapy
    ```
    
    Após a instalação, você pode abrir um shell Python e importar o módulo para garantir que tudo está funcionando:
    
    ```python
    >>> from scapy.all import *
    >>> ping('www.google.com')
    ```
    
    O `scapy` é uma ferramenta que vamos explorar em detalhes nos próximos capítulos, e é essencial para desenvolver scripts avançados de rede.
    

**Dicas Finais para Configurar seu Ambiente**

1. **Snapshots são seus amigos**: Antes de fazer mudanças significativas em sua VM, como instalar novos pacotes ou modificar configurações de rede, faça um *snapshot* (instantâneo) da sua máquina virtual. Isso permitirá que você volte a um estado anterior caso algo dê errado.
2. **Manter sua VM atualizada**: O Kali Linux é atualizado regularmente com novas versões de ferramentas e correções de segurança. Mantenha sua VM atualizada com o comando:
    
    ```bash
    root@kali:~# apt-get update && apt-get upgrade
    ```
    
3. **Configure uma rede NAT ou Bridged para a VM**: Certifique-se de que sua VM está configurada com acesso à internet para poder baixar bibliotecas e ferramentas conforme necessário. A configuração de rede pode ser feita diretamente nas opções da sua máquina virtual no VMWare Player ou VirtualBox.

Agora que você configurou seu ambiente Python e está preparado para programar, estamos prontos para começar com a criação de ferramentas e a análise de scripts para hacking. Nos próximos capítulos, vamos nos aprofundar em como trabalhar com pacotes de rede, construir ferramentas de ataque e explorar o poder do Python em cenários de segurança da informação.
