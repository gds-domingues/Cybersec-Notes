---
tipo: trabalho-academico
titulo_original: Automação e Exploração em Segurança Ofensiva com Kali Linux —  TP3
arquivo_origem: 99 - Anexos/Automação_e_Exploração_em_Segurança_Ofensiva_com_Kali_Linux___TP3.zip
sha256_origem: 6da052d6e6e810656ebdfa755170d531f9dabd82110f04c586c0975ea50aa306
estado_documento: material-importado
quantidade_arquivos: 1
areas_relacionadas:
- area/programacao-e-automacao
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/trabalho-academico
- origem/anexo
- tecnologia/kali-linux
- tecnologia/linux
- estudo/trabalho
- tema/linguagens-e-algoritmos
- tema/validacao-de-controles
classificacao_revisada: true
cobertura_conteudo: completa
responsavel: gds_area_14
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
id_pratica: gds-14-f388c640ba
titulo_pratica: Confiabilidade de automações locais
origem_pratica: Proposta de estudo adaptada do material acadêmico. Consulte o enunciado original para os requisitos e critérios oficiais.
competencias_importadas:
- area/red-team-e-avaliacao-de-seguranca
- area/purple-team-e-validacao-de-controles
- area/blue-team-e-operacoes-de-seguranca
- area/resposta-a-incidentes
- area/seguranca-de-aplicacoes-e-produtos
- tema/seguranca-web
- tema/linux
competencias:
- Revisar automação
- Interpretar falhas
pre_requisitos:
- Estruturas de controle
- Processos Linux
entrega_esperada: Caderno de revisão de uma rotina administrativa para entradas válidas e inválidas.
criterios_avaliacao:
- Compara resultado esperado e observado em cada situação.
- Indica como registrar falhas e interromper a rotina com segurança.
papel_estudo: trabalho
disciplina: Automação com Kali Linux
etapa: TP3
temas_anteriores:
- tema/seguranca-web
areas_importadas:
- area/red-team-e-avaliacao-de-seguranca
- area/purple-team-e-validacao-de-controles
- area/blue-team-e-operacoes-de-seguranca
- area/resposta-a-incidentes
- area/seguranca-de-aplicacoes-e-produtos
- area/red-team
areas_de_origem:
- 04 - Programação e automação
area_principal: 14 - Red Team e avaliação de segurança
ordem_etapa: 30
---
# Automação com Kali Linux · TP3 - Confiabilidade de automações locais

[[00 - Início e mapas/Faculdade/Disciplina - Automação com Kali Linux|Automação com Kali Linux]]  ·  [[14 - Red Team e avaliação de segurança/Trabalhos acadêmicos/Automação com Kali Linux/Mapas/Mapa mental - TP3 - Confiabilidade de automações locais|Mapa mental]]

Pacote original: [[99 - Anexos/Automação_e_Exploração_em_Segurança_Ofensiva_com_Kali_Linux___TP3.zip]]. Arquivos internos: 1. SHA-256: 6da052d6e6e810656ebdfa755170d531f9dabd82110f04c586c0975ea50aa306.

## Mapas relacionados

- Área principal · [[14 - Red Team e avaliação de segurança/Mapa - Red Team e avaliação de segurança|Red Team e avaliação de segurança]]
- Conexões · [[04 - Programação e automação/Mapa - Programação e automação|Programação e automação]]

Os originais extraídos estão sob 99 - Anexos/Extraídos/Automação_e_Exploração_em_Segurança_Ofensiva_com_Kali_Linux___TP3. Binários não foram executados.

## Arquivos

- main.tex → 99 - Anexos/Extraídos/Automação_e_Exploração_em_Segurança_Ofensiva_com_Kali_Linux___TP3/main.tex (27999 bytes, SHA-256 22529ff2fa514a0f0fdc4bc7412431f4b332277ee9c33367c10399d7dc723ca3)

## main.tex

\titleGM % Título gerado pelo comando personalizado
 % Geração automática do índice

## Introdução

A automação de tarefas e o domínio de ferramentas de linha de comando são competências fundamentais para profissionais que atuam na área de Segurança da Informação, especialmente em contextos de *Red Team* e segurança ofensiva. Em ambientes de teste de intrusão e análise de vulnerabilidades, é comum a necessidade de executar diversas tarefas repetitivas, como verificação de conectividade, coleta de informações sobre sistemas e controle de múltiplos processos em execução.

Nesse contexto, o uso de **scripts em ambiente Linux**, particularmente utilizando a linguagem *Bash*, torna-se uma estratégia eficiente para aumentar a produtividade, reduzir erros operacionais e padronizar procedimentos técnicos. A automação permite que atividades que normalmente exigiriam grande esforço manual sejam executadas de forma rápida, organizada e reproduzível.

Este trabalho teve como objetivo explorar conceitos fundamentais relacionados à criação e ao gerenciamento de scripts no ambiente Linux, aplicados ao contexto de segurança ofensiva. Inicialmente, foi desenvolvido um script simples utilizando variáveis e operadores para automatizar uma tarefa repetitiva. Em seguida, foram incorporadas estruturas de controle, permitindo que o script tomasse decisões baseadas em diferentes condições de execução.

Posteriormente, o script foi aprimorado para aceitar argumentos de entrada por meio da estrutura getopts, possibilitando maior flexibilidade e reutilização em diferentes cenários. Por fim, foram explorados conceitos de gerenciamento de processos no sistema operacional Linux, incluindo execução em segundo plano, controle de *jobs* e envio de sinais para pausar ou encerrar processos.

Ao longo das atividades, buscou-se demonstrar como técnicas simples de automação podem ser aplicadas para otimizar tarefas comuns em ambientes de testes de segurança, contribuindo para a eficiência operacional e para o desenvolvimento de boas práticas no uso de ferramentas de linha de comando.

## Scripts básicos

A automação é um componente fundamental em atividades de segurança ofensiva, especialmente em fases de reconhecimento, enumeração e validação de hipóteses. Durante um teste de segurança ou exercício de Red Team, diversas tarefas precisam ser repetidas várias vezes, como consultas a serviços de rede, testes de conectividade ou coleta de informações de múltiplos alvos.

Nesse contexto, a utilização de **scripts simples** permite automatizar tarefas repetitivas, reduzindo erros humanos, aumentando a eficiência operacional e padronizando procedimentos. Nesta atividade, foi desenvolvido um script utilizando **variáveis e operadores** com o objetivo de automatizar uma tarefa comum em cenários de segurança ofensiva.

### Script desenvolvido

O script abaixo foi implementado utilizando **Bash**, linguagem amplamente utilizada em sistemas Linux e frequentemente empregada em ambientes de testes de segurança. O objetivo do script é realizar uma verificação de conectividade (*ping*) em uma lista de hosts definida em uma variável.

```bash
#!/bin/bash

# Lista de alvos
targets=("192.168.0.1" "192.168.0.10" "192.168.0.20")

# Contador de hosts ativos
ativos=0

for host in "$targets[@]"
do
    echo "Testando conectividade com $host"

    ping -c 1 $host > /dev/null 2>&1

    if [ $? -eq 0 ]
    then
        echo "Host $host está ativo"
        ((ativos=ativos+1))
    else
        echo "Host $host está inativo"
    fi

    echo "-----------------------------"
done

echo "Total de hosts ativos: $ativos"
```
### Descrição dos comandos utilizados

O script utiliza diversos elementos fundamentais da linguagem Bash. A Tabela tab:comandos_script apresenta os principais comandos e estruturas utilizados.

table[H]
\centering
tabular|l|p10cm|
\hline
**Elemento** & **Descrição** 

\hline
**\#\!/bin/bash** & Define que o script será executado utilizando o interpretador Bash. 

\hline
**targets=(...)** & Cria uma variável do tipo vetor contendo os endereços IP que serão analisados. 

\hline
**for host in ...** & Estrutura de repetição que percorre todos os elementos da lista de alvos. 

\hline
**ping -c 1** & Envia um único pacote ICMP para verificar se o host está acessível. 

\hline
**\$?** & Armazena o código de retorno do último comando executado. Valor 0 indica sucesso. 

\hline
**if [ condição ]** & Estrutura condicional utilizada para avaliar o resultado do comando ping. 

\hline
**((ativos=ativos+1))** & Operador aritmético utilizado para incrementar o contador de hosts ativos. 

\hline
**echo** & Exibe mensagens no terminal para informar o progresso da execução. 

\hline
tabular
Comandos e estruturas utilizados no script
tab:comandos_script
table

### Uso de variáveis e operadores

O script utiliza variáveis e operadores para controlar a execução e armazenar resultados intermediários.

- **Variável de lista:** utilizada para armazenar os endereços IP dos alvos que serão analisados.

- **Variável contadora:** a variável ativos registra quantos hosts responderam ao teste de conectividade.

- **Operador aritmético:** o operador ((ativos=ativos+1)) incrementa o contador sempre que um host responde ao ping.

- **Operador de comparação:** o operador -eq é utilizado para verificar se o código de retorno do comando é igual a zero.

Esses elementos permitem que o script tome decisões automaticamente com base nos resultados obtidos durante a execução.

### Automatização da tarefa repetitiva

A tarefa automatizada pelo script consiste na **verificação de conectividade de múltiplos hosts**. Em um cenário manual, o analista precisaria executar o comando ping individualmente para cada endereço IP, o que se torna ineficiente quando o número de alvos é elevado.

A automação permite:

- Executar o teste em diversos hosts de forma sequencial;

- Padronizar a coleta de resultados;

- Reduzir o tempo necessário para a atividade de reconhecimento;

- Minimizar erros operacionais.

### Aplicação em segurança ofensiva

Scripts como o apresentado podem ser utilizados em diversas fases de um teste de segurança ofensiva, especialmente durante atividades de **Reconhecimento (Recon)** e **Enumeração**. Entre as aplicações possíveis, destacam-se:

- Identificação rápida de hosts ativos em uma rede;

- Preparação de listas de alvos para ferramentas como Nmap;

- Integração com pipelines automatizados de coleta de informações;

- Validação de acessibilidade antes da execução de testes mais avançados.

Dessa forma, mesmo scripts simples podem representar um ganho significativo de produtividade em ambientes de segurança ofensiva, permitindo que o analista concentre esforços em atividades analíticas mais complexas.

### Itens de verificação

A avaliação do script desenvolvido pode ser resumida na Tabela tab:verificacao_script.

table[H]
\centering
tabular|l|c|p8cm|
\hline
**Critério** & **Status** & **Observação** 

\hline
Script executa sem erros & **Atendido** & O script foi executado em ambiente Linux sem apresentar falhas. 

\hline
Uso correto de variáveis & **Atendido** & Variáveis foram utilizadas para armazenar alvos e contabilizar hosts ativos. 

\hline
Uso de operadores & **Atendido** & Operadores aritméticos e de comparação foram aplicados corretamente. 

\hline
Automação de tarefa repetitiva & **Atendido** & A verificação de múltiplos hosts foi automatizada por meio de estrutura de repetição. 

\hline
tabular
Itens de verificação do script
tab:verificacao_script
table

## Estruturas de controle

Em atividades de segurança ofensiva, scripts automatizados frequentemente precisam tomar decisões com base nas respostas obtidas de sistemas e serviços. Para isso, utilizam-se **estruturas de controle**, que permitem que o programa altere seu fluxo de execução de acordo com determinadas condições.

Entre as estruturas mais utilizadas em scripts de automação estão as condicionais (if), estruturas de múltipla escolha (case) e estruturas de repetição (for e while). Nesta etapa, o script desenvolvido anteriormente foi expandido para incorporar essas estruturas, permitindo respostas diferentes dependendo do estado dos hosts analisados.

### Script com estruturas de controle

O script abaixo realiza testes de conectividade em uma lista de hosts e classifica o resultado obtido, utilizando **loop**, **condicionais** e **estrutura case**.

```bash
#!/bin/bash

# Lista de alvos
targets=("192.168.0.1" "192.168.0.10" "192.168.0.20")

# Contadores
ativos=0
inativos=0

for host in "$targets[@]"
do
    echo "Verificando host: $host"

    ping -c 1 $host > /dev/null 2>&1
    resultado=$?

    case $resultado in
        0)
            echo "Host $host está ativo"
            ((ativos=ativos+1))
            ;;
        1)
            echo "Host $host não respondeu"
            ((inativos=inativos+1))
            ;;
        *)
            echo "Erro inesperado ao verificar $host"
            ;;
    esac

    echo "-----------------------------"
done

echo "Resumo da verificação:"
echo "Hosts ativos: $ativos"
echo "Hosts inativos: $inativos"
```
### Estruturas de controle utilizadas

O script utiliza diferentes estruturas para controlar o fluxo de execução. A Tabela tab:estruturas_controle apresenta as estruturas aplicadas.

table[H]
\centering
tabular|l|p10cm|
\hline
**Estrutura** & **Descrição** 

\hline
**for** & Estrutura de repetição utilizada para percorrer todos os hosts definidos na lista de alvos. 

\hline
**case** & Estrutura condicional utilizada para tratar diferentes códigos de retorno do comando ping. 

\hline
**variáveis de controle** & Variáveis como resultado, ativos e inativos armazenam estados intermediários do script. 

\hline
**operadores aritméticos** & Utilizados para incrementar os contadores de hosts ativos e inativos. 

\hline
tabular
Estruturas de controle utilizadas no script
tab:estruturas_controle
table

### Testes realizados

Foram realizados testes para verificar como o script reage a diferentes condições de rede. Os cenários simulados incluem hosts ativos, hosts inativos e respostas inesperadas.

table[H]
\centering
tabular|l|l|p7cm|
\hline
**Host** & **Resultado do teste** & **Resposta do script** 

\hline
192.168.0.1 & Host ativo & O script identifica o host como ativo e incrementa o contador correspondente. 

\hline
192.168.0.10 & Host inativo & O script registra que o host não respondeu e incrementa o contador de hosts inativos. 

\hline
192.168.0.20 & Sem resposta ICMP & O script registra o host como inativo após falha no teste de conectividade. 

\hline
tabular
Resultados dos testes realizados
table

### Registro dos resultados

Ao final da execução, o script apresenta um resumo consolidado com os resultados obtidos durante a verificação dos hosts.

```bash
Resumo da verificação:
Hosts ativos: 1
Hosts inativos: 2
```
Esse tipo de registro facilita a análise rápida da situação da rede, permitindo que o analista identifique quais sistemas estão acessíveis e potencialmente disponíveis para etapas posteriores do teste de segurança.

### Aplicação em segurança ofensiva

A utilização de estruturas de controle torna os scripts significativamente mais flexíveis e inteligentes. Em cenários reais de testes de segurança, essas estruturas podem ser utilizadas para:

- Executar ações diferentes dependendo da resposta de um serviço;

- Automatizar verificações de múltiplas portas ou hosts;

- Filtrar resultados relevantes durante atividades de reconhecimento;

- Integrar resultados de diversas ferramentas em um único fluxo automatizado.

Dessa forma, a implementação de estruturas de controle permite transformar scripts simples em ferramentas mais robustas para automação de tarefas em ambientes de **Red Team**.

### Itens de verificação

table[H]
\centering
tabular|l|c|p8cm|
\hline
**Critério** & **Status** & **Observação** 

\hline
Estruturas de controle implementadas & **Atendido** & O script utiliza estruturas for e case para controlar o fluxo de execução. 

\hline
Resposta a diferentes condições & **Atendido** & O script identifica hosts ativos, inativos e possíveis erros. 

\hline
Resultados documentados & **Atendido** & Os resultados são exibidos ao final da execução e registrados no resumo da análise. 

\hline
tabular
Itens de verificação da Parte 2
table

## Entrada de argumentos

Em atividades de automação utilizadas em segurança ofensiva, é comum que scripts precisem ser executados com diferentes parâmetros dependendo do cenário analisado. Para isso, utiliza-se a entrada de argumentos via linha de comando, permitindo maior flexibilidade e reutilização do código.

No ambiente Linux, a estrutura getopts é amplamente utilizada em scripts Bash para processar opções e argumentos fornecidos pelo usuário. Com ela, é possível alterar o comportamento do script dinamicamente, definindo parâmetros como alvo, quantidade de pacotes enviados ou modo de execução.

Nesta etapa, o script desenvolvido anteriormente foi adaptado para aceitar argumentos fornecidos pelo usuário, possibilitando que o analista escolha o host alvo e a quantidade de pacotes de teste enviados durante a verificação de conectividade.

### Script com entrada de argumentos utilizando getopts

O script abaixo demonstra a utilização da estrutura getopts para interpretar argumentos da linha de comando.

```bash
#!/bin/bash

while getopts "h:c:" opcao
do
    case $opcao in
        h)
            host=$OPTARG
            ;;
        c)
            count=$OPTARG
            ;;
        *)
            echo "Uso: $0 -h <host> -c <quantidade>"
            exit 1
            ;;
    esac
done

if [ -z "$host" ]
then
    echo "Erro: é necessário informar um host."
    echo "Uso: $0 -h <host> -c <quantidade>"
    exit 1
fi

if [ -z "$count" ]
then
    count=1
fi

echo "Executando teste de conectividade"
echo "Host: $host"
echo "Pacotes enviados: $count"

ping -c $count $host
```
### Descrição dos parâmetros

O script foi projetado para aceitar diferentes parâmetros que alteram sua execução. A Tabela tab:parametros_script apresenta as opções implementadas.

table[H]
\centering
tabular|l|p9cm|
\hline
**Opção** & **Descrição** 

\hline
**-h** & Define o host ou endereço IP que será analisado pelo script. 

\hline
**-c** & Define a quantidade de pacotes ICMP enviados durante o teste de conectividade. 

\hline
tabular
Parâmetros aceitos pelo script
tab:parametros_script
table

A utilização de getopts permite que o script interprete corretamente os argumentos fornecidos, armazenando seus valores em variáveis que serão utilizadas posteriormente durante a execução.

### Exemplos de execução

A seguir são apresentados alguns exemplos de execução do script com diferentes argumentos.

```bash
./scan.sh -h 192.168.0.1 -c 3
```
Nesse caso, o script realiza três testes de conectividade contra o host informado.

```bash
./scan.sh -h 192.168.0.10
```
Quando a opção -c não é informada, o script utiliza o valor padrão de um pacote ICMP.

### Resultados dos testes

Foram realizados testes utilizando diferentes combinações de argumentos para verificar o comportamento do script.

table[H]
\centering
tabular|l|l|p6cm|
\hline
**Comando executado** & **Resultado** & **Observação** 

\hline
./scan.sh -h 192.168.0.1 -c 3 & Host respondeu aos pacotes & Script executou três tentativas de ping conforme especificado. 

\hline
./scan.sh -h 192.168.0.10 & Host não respondeu & Script utilizou o valor padrão de um pacote ICMP. 

\hline
./scan.sh -c 3 & Erro exibido & Script solicitou que o usuário informasse o host obrigatório. 

\hline
tabular
Testes realizados com diferentes argumentos
table

### Aplicação em segurança ofensiva

A utilização de argumentos em scripts é extremamente útil em cenários de segurança ofensiva, pois permite que uma mesma ferramenta seja reutilizada em diferentes situações. Entre as aplicações possíveis, destacam-se:

- Execução rápida de testes contra múltiplos alvos;

- Integração do script com outras ferramentas automatizadas;

- Customização de parâmetros de varredura sem necessidade de modificar o código;

- Criação de rotinas de automação mais flexíveis durante atividades de reconhecimento.

Dessa forma, a implementação de entrada de argumentos aumenta significativamente a versatilidade do script, permitindo que ele seja utilizado em diferentes etapas de um processo de análise de segurança.

### Itens de verificação

table[H]
\centering
tabular|l|c|p8cm|
\hline
**Critério** & **Status** & **Observação** 

\hline
Script aceita argumentos corretamente & **Atendido** & O script utiliza a estrutura getopts para interpretar argumentos fornecidos na linha de comando. 

\hline
Opções modificam o comportamento & **Atendido** & Os parâmetros permitem alterar o host analisado e a quantidade de pacotes enviados. 

\hline
Testes documentados & **Atendido** & Diferentes execuções foram realizadas e registradas na tabela de resultados. 

\hline
tabular
Itens de verificação da Parte 3
table

## Gerenciamento de processos

Em sistemas Linux, o gerenciamento de processos é uma habilidade fundamental para administradores e profissionais de segurança da informação. Durante atividades de segurança ofensiva, diversas ferramentas podem ser executadas simultaneamente, como scanners de rede, scripts de automação e ferramentas de coleta de informações. Dessa forma, compreender como iniciar, pausar, retomar e encerrar processos torna-se essencial para manter o controle do ambiente de testes.

Nesta etapa, o script desenvolvido anteriormente foi executado em segundo plano e seu comportamento foi controlado utilizando os comandos jobs, bg, fg e sinais enviados por meio do comando kill. Essas ferramentas permitem ao analista gerenciar processos em execução no terminal de maneira eficiente.

### Execução do script em segundo plano

A execução em segundo plano permite que um processo continue rodando sem bloquear o terminal. Isso é especialmente útil quando o script executa tarefas demoradas, como varreduras de rede ou testes repetitivos.

Para executar o script em segundo plano, foi utilizado o operador \& ao final do comando.

```bash
./scan.sh -h 192.168.0.1 -c 10 &
```
Após a execução, o sistema retorna um identificador de trabalho (*job ID*) e o identificador do processo (*PID*), indicando que o processo foi iniciado em segundo plano.

### Listagem de processos com jobs

O comando jobs foi utilizado para listar os processos que estão sendo executados em segundo plano no terminal atual.

```bash
jobs
```
Exemplo de saída:

```bash
[1]+  Running    ./scan.sh -h 192.168.0.1 -c 10 &
```
A saída mostra que o processo identificado como trabalho número 1 está em execução.

### Pausa do processo

Um processo em execução pode ser pausado utilizando o sinal SIGSTOP. No terminal interativo, também é possível utilizar a combinação de teclas:

```bash
CTRL + Z
```
Após a pausa, o processo passa para o estado de *Stopped*. O comando jobs pode ser utilizado novamente para confirmar a mudança de estado.

```bash
jobs
```
Exemplo de saída:

```bash
[1]+  Stopped    ./scan.sh -h 192.168.0.1 -c 10
```
### Retomada do processo

Depois de pausado, o processo pode ser retomado em segundo plano utilizando o comando bg.

```bash
bg %1
```
Nesse comando, \%1 representa o número do trabalho exibido pelo comando jobs. O processo volta a ser executado em segundo plano.

Caso seja necessário trazer o processo novamente para primeiro plano, pode-se utilizar:

```bash
fg %1
```
### Encerramento do processo

Para encerrar um processo em execução, foi utilizado o comando kill, que envia sinais ao processo identificado.

Primeiramente, obtém-se o identificador do processo:

```bash
jobs -l
```
Exemplo de saída:

```bash
[1]+  3452 Running    ./scan.sh -h 192.168.0.1 -c 10 &
```
Em seguida, o processo pode ser encerrado com:

```bash
kill 3452
```
Caso o processo não responda ao sinal padrão (SIGTERM), pode-se utilizar um sinal mais forte:

```bash
kill -9 3452
```
Esse comando envia o sinal SIGKILL, que força o encerramento imediato do processo.

### Resumo das operações realizadas

table[H]
\centering
tabular|l|p8cm|
\hline
**Ação** & **Comando utilizado** 

\hline
Execução em segundo plano & ./scan.sh -h 192.168.0.1 -c 10 \& 

\hline
Listagem de processos & jobs 

\hline
Pausa do processo & CTRL + Z 

\hline
Retomar em segundo plano & bg \%1 

\hline
Trazer para primeiro plano & fg \%1 

\hline
Encerrar processo & kill PID 

\hline
Encerramento forçado & kill -9 PID 

\hline
tabular
Resumo dos comandos utilizados para gerenciamento de processos
table

### Aplicação em segurança ofensiva

O gerenciamento adequado de processos é particularmente importante em ambientes de testes de segurança. Durante atividades de reconhecimento e enumeração, ferramentas como scanners de portas, scripts de automação e ferramentas de análise podem gerar processos longos ou simultâneos.

A capacidade de executar processos em segundo plano permite que o analista continue utilizando o terminal para outras tarefas enquanto ferramentas automatizadas continuam operando. Além disso, o controle de sinais permite pausar ou encerrar processos que estejam consumindo recursos excessivos ou que já tenham cumprido seu objetivo.

Essas habilidades contribuem para uma operação mais organizada e eficiente durante exercícios de **Red Team**.

### Itens de verificação

table[H]
\centering
tabular|l|c|p8cm|
\hline
**Critério** & **Status** & **Observação** 

\hline
Script executado em segundo plano & **Atendido** & O script foi iniciado utilizando o operador \&. 

\hline
Uso de jobs e sinais & **Atendido** & Foram utilizados os comandos jobs, bg, fg e kill. 

\hline
Compreensão sobre processos & **Atendido** & Foram demonstradas as etapas de iniciar, pausar, retomar e encerrar processos. 

\hline
tabular
Itens de verificação da Parte 4
table

## Conclusão

O desenvolvimento deste trabalho permitiu demonstrar a importância da automação e do domínio de scripts no ambiente Linux para atividades relacionadas à segurança ofensiva. Ao longo das etapas realizadas, foi possível observar como recursos básicos da linguagem Bash, como variáveis, operadores e estruturas de controle, podem ser utilizados para criar ferramentas simples capazes de automatizar tarefas repetitivas.

A implementação de estruturas condicionais e de repetição possibilitou que o script respondesse de maneira dinâmica a diferentes cenários, tornando sua execução mais inteligente e adaptável. Além disso, a utilização do mecanismo getopts permitiu a inclusão de argumentos de entrada, aumentando significativamente a flexibilidade do script e permitindo sua reutilização em diferentes situações de análise.

Outro aspecto relevante abordado foi o gerenciamento de processos no sistema operacional Linux. A execução de scripts em segundo plano, o uso de comandos como jobs, bg e fg, bem como o envio de sinais para controle de processos, demonstraram como é possível administrar múltiplas tarefas simultaneamente em um ambiente de linha de comando.

De modo geral, as atividades realizadas evidenciam que mesmo scripts relativamente simples podem representar ferramentas valiosas no contexto de segurança da informação. A automação de tarefas contribui para a eficiência das operações, reduz o tempo gasto em atividades repetitivas e permite que o profissional concentre seus esforços em análises mais complexas e estratégicas durante exercícios de segurança ofensiva.

Dessa forma, o domínio dessas técnicas constitui uma base importante para o desenvolvimento de habilidades mais avançadas em testes de intrusão, análise de vulnerabilidades e operações de *Red Team*.
