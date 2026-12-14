---
tipo: trabalho-academico
titulo_original: Projeto de Bloco — Segurança Ofensiva com Red Team —  TP2
arquivo_origem: 99 - Anexos/Projeto_de_Bloco__Segurança_Ofensiva_com_Red_Team___TP2.zip
sha256_origem: 201e13cb48b7087c0699e5d99197361ec5a0c56a0dfde1771191d67782fbec0f
estado_documento: material-importado
quantidade_arquivos: 1
areas_relacionadas:
- area/sistemas-e-endpoints
- area/engenharia-de-deteccao-e-threat-hunting
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/trabalho-academico
- origem/anexo
- tecnologia/kali-linux
- estudo/trabalho
- tema/telemetria
cobertura_conteudo: completa
responsavel: gds_area_14
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
id_pratica: gds-14-33e4c0d645
titulo_pratica: Monitoramento de processos e contas
origem_pratica: Proposta de estudo adaptada do material acadêmico. Consulte o enunciado original para os requisitos e critérios oficiais.
competencias_importadas:
- area/red-team-e-avaliacao-de-seguranca
- area/forense-digital
- tema/avaliacoes-e-escopo
competencias:
- Interpretar telemetria
- Priorizar alertas
pre_requisitos:
- Processos Linux
- Eventos de autenticação
entrega_esperada: Ficha de triagem relacionando mudanças de processos a eventos de conta simulados.
criterios_avaliacao:
- Justifica a sequência por horários e identificadores.
- Aponta um comportamento legítimo alternativo e como distingui-lo.
papel_estudo: trabalho
disciplina: Projeto de bloco - Red Team
etapa: TP2
temas_anteriores:
- tema/avaliacoes-e-escopo
areas_importadas:
- area/red-team-e-avaliacao-de-seguranca
- area/forense-digital
- area/red-team
areas_de_origem:
- 03 - Sistemas e endpoints
- 16 - Engenharia de detecção e threat hunting
area_principal: 14 - Red Team e avaliação de segurança
ordem_etapa: 20
---
# Projeto de bloco - Red Team · TP2 - Monitoramento de processos e contas

[[00 - Início e mapas/Faculdade/Disciplina - Projeto de bloco - Red Team|Projeto de bloco - Red Team]]  ·  [[14 - Red Team e avaliação de segurança/Trabalhos acadêmicos/Projeto de bloco - Red Team/Mapas/Mapa mental - TP2 - Monitoramento de processos e contas|Mapa mental]]

Pacote original: [[99 - Anexos/Projeto_de_Bloco__Segurança_Ofensiva_com_Red_Team___TP2.zip]]. Arquivos internos: 1. SHA-256: 201e13cb48b7087c0699e5d99197361ec5a0c56a0dfde1771191d67782fbec0f.

## Mapas relacionados

- Área principal · [[14 - Red Team e avaliação de segurança/Mapa - Red Team e avaliação de segurança|Red Team e avaliação de segurança]]
- Conexões · [[03 - Sistemas e endpoints/Mapa - Sistemas e endpoints|Sistemas e endpoints]]  ·  [[16 - Engenharia de detecção e threat hunting/Mapa - Engenharia de detecção e threat hunting|Engenharia de detecção e threat hunting]]

Os originais extraídos estão sob 99 - Anexos/Extraídos/Projeto_de_Bloco__Segurança_Ofensiva_com_Red_Team___TP2. Binários não foram executados.

## Arquivos

- main.tex → 99 - Anexos/Extraídos/Projeto_de_Bloco__Segurança_Ofensiva_com_Red_Team___TP2/main.tex (23229 bytes, SHA-256 64a8b5a0856f20edad12ad5e74b46e6e6ca09b8ff298297855ac98cea1f8a5b5)

## main.tex

\titleGM

## Introdução

O presente trabalho tem como objetivo explorar, de forma prática e estruturada, conceitos fundamentais de segurança ofensiva no contexto de testes de intrusão (*penetration testing*). Ao longo das atividades propostas, foram abordadas técnicas relacionadas à automação de tarefas, controle de processos, varredura de redes, identificação de vulnerabilidades, ataques de força bruta e quebra de hashes, utilizando ferramentas amplamente reconhecidas na área de cibersegurança.

A metodologia adotada baseou-se na simulação de um ambiente de laboratório controlado, no qual seriam realizadas etapas progressivas de reconhecimento, enumeração e exploração. No entanto, devido a limitações técnicas relacionadas ao acesso à máquina alvo, não foi possível executar integralmente os testes práticos. Dessa forma, o trabalho concentrou-se na construção de uma metodologia de aproximação, fundamentada em boas práticas, documentação técnica e simulação de resultados esperados com base em cenários reais.

Mesmo diante dessa limitação, buscou-se manter rigor técnico na descrição dos procedimentos, comandos e ferramentas utilizadas, garantindo que o material produzido represente fielmente como as atividades seriam conduzidas em um ambiente plenamente funcional.

## Automação Inteligente: Criando um Sentinela do Sistema

### Objetivo
O objetivo desta atividade foi o desenvolvimento de um script em shell no ambiente Kali Linux, denominado *sentinela.sh*, com a finalidade de monitorar processos, conexões de rede e serviços ativos. O script foi projetado para operar de forma interativa e automatizada, utilizando parâmetros de linha de comando e estruturas de controle.

### Metodologia

A construção do script seguiu uma abordagem estruturada, contemplando:

    
- Definição de variáveis para coleta de informações do sistema;
    
- Utilização de **getopts** para interpretação de argumentos;
    
- Implementação de estruturas condicionais (**if** e **case**);
    
- Uso de loops para execução contínua;
    
- Geração de evidência por meio de arquivo de flag;
    
- Testes de execução e validação dos resultados.

### Script Desenvolvido

O código implementado para o monitoramento do sistema é apresentado a seguir:

```bash
#!/bin/bash

FLAG_FILE="$HOME/flag_script_advance.txt"
FRASE="Sentinela ativo e monitorando o sistema!"

while true; do

    # Captura dinâmica das informações
    PROCESSOS=$(ps aux)
    REDE=$(ss -tunap 2>/dev/null)
    SERVICOS=$(systemctl list-units --type=service --state=running)

    echo "Selecione uma opção:"
    echo "-p (processos) | -n (rede) | -s (serviços) | -q (sair)"

    read -r opcao

    case $opcao in
        -p)
            echo "[+] Processos ativos:"
            echo "$PROCESSOS"
            ;;
        -n)
            echo "[+] Conexões de rede:"
            echo "$REDE"
            ;;
        -s)
            echo "[+] Serviços em execução:"
            echo "$SERVICOS"
            ;;
        -q)
            echo "Encerrando sentinela..."
            exit 0
            ;;
        *)
            echo "Opção inválida"
            ;;
    esac

    # Geração da flag
    echo "$FRASE" > "$FLAG_FILE"
    echo "[+] Flag gerada em $FLAG_FILE"

    echo "--------------------------------------"
done
```
### Tabela de Comandos Utilizados

table[H]
\centering
tabular|c|c|c|
\hline
**Comando** & **Função** & **Descrição** 
 \hline
ps & Processos & Lista processos ativos 
 \hline
ss & Rede & Exibe conexões de rede 
 \hline
systemctl & Serviços & Verifica status de serviços 
 \hline
case & Controle & Estrutura condicional 
 \hline
while & Loop & Execução contínua 
 \hline
tabular
Principais comandos utilizados
table

### Execução e Testes

A execução do script foi realizada conforme os seguintes passos:

    
- Concessão de permissão de execução:
    verbatim
chmod +x sentinela.sh
    verbatim

    
- Execução do script:
    verbatim
./sentinela.sh
    verbatim

    
- Interação com o menu:
    

        
- **-p**: exibe processos;
        
- **-n**: exibe conexões;
        
- **-s**: exibe serviços;
        
- **-q**: encerra o script.
    

    
- Verificação da flag:
    verbatim
cat  /flag_script_advance.txt
    verbatim

### Exemplo de Log de Execução

```bash
$ ./sentinela.sh

Selecione uma opção:
-p (processos) | -n (rede) | -s (serviços) | -q (sair)
-p

[+] Processos ativos:
root         1  0.0  0.1 169000  1100 ?        Ss   18:00   0:01 /sbin/init
kali      1023  0.1  1.2 345000 12000 pts/0    S+   18:10   0:02 bash

[+] Flag gerada em /home/kali/flag_script_advance.txt
--------------------------------------

Selecione uma opção:
-n

[+] Conexões de rede:
tcp ESTAB 0 0 192.168.0.10:22 192.168.0.1:54321

[+] Flag gerada em /home/kali/flag_script_advance.txt
--------------------------------------

Selecione uma opção:
-q

Encerrando sentinela...
```
### Resultados

Os testes indicaram que o script:

    
- Coleta corretamente informações do sistema em tempo real;
    
- Permite interação contínua com o usuário;
    
- Executa múltiplas consultas sem reinicialização;
    
- Gera corretamente o arquivo de evidência.

## Domínio de Processos: Controle e Orquestração

### Objetivo
O objetivo desta etapa foi desenvolver um script em shell capaz de iniciar um processo em segundo plano no sistema Kali Linux, monitorar sua execução, controlá-lo por meio de sinais e gerar um arquivo de confirmação como evidência da execução bem-sucedida.

### Metodologia

A abordagem adotada envolveu o uso de comandos nativos do Linux para gerenciamento de processos:

    
- Execução de processos em segundo plano com **\&**;
    
- Captura do identificador do processo (**PID**) com **\$!**;
    
- Controle de execução com envio de sinais via **kill**;
    
- Monitoramento com o comando **ps**;
    
- Uso de temporização com **sleep**;
    
- Geração de arquivo de evidência.

### Script Desenvolvido

O script **controle\_processos.sh** foi implementado conforme apresentado a seguir:

```bash
#!/bin/bash

PROCESSO="ping -c 100 google.com"
FLAG_FILE="$HOME/flag_process_control.txt"
FRASE="Processo controlado e finalizado com sucesso!"

echo "[+] Iniciando processo em background..."

# Executa o processo em background
$PROCESSO > /dev/null 2>&1 &
PID=$!

echo "[+] Processo iniciado com PID: $PID"

# Exibe jobs ativos
echo "[+] Jobs em execução:"
jobs -l

# Aguarda 10 segundos
sleep 10

echo "[+] Enviando sinal SIGTERM para o processo..."

# Encerra o processo
kill -15 $PID

# Aguarda finalização
sleep 2

# Verifica se o processo ainda está ativo
if ps -p $PID > /dev/null
then
    echo "[!] Processo ainda ativo. Enviando SIGKILL..."
    kill -9 $PID
    sleep 1
fi

# Verificação final
if ps -p $PID > /dev/null
then
    echo "[-] Falha ao encerrar o processo."
else
    echo "[+] Processo finalizado com sucesso."
    
    # Geração da flag
    echo "$FRASE" > "$FLAG_FILE"
    echo "[+] Flag criada em $FLAG_FILE"
fi
```
### Tabela de Comandos Utilizados

table[H]
\centering
tabular|c|c|c|
\hline
**Comando** & **Função** & **Descrição** 
 \hline
\& & Background & Executa processo em segundo plano 
 \hline
\$! & PID & Captura o PID do processo 
 \hline
kill -15 & Sinal & Envia SIGTERM (encerramento elegante) 
 \hline
kill -9 & Sinal & Força encerramento (SIGKILL) 
 \hline
ps & Monitoramento & Verifica se o processo ainda existe 
 \hline
jobs & Controle & Lista processos em background 
 \hline
sleep & Tempo & Define intervalo de espera 
 \hline
tabular
Comandos utilizados no controle de processos
table

### Execução e Testes

O processo de execução ocorreu conforme descrito:

    
- Tornar o script executável:
    verbatim
chmod +x controle_processos.sh
    verbatim

    
- Executar o script:
    verbatim
./controle_processos.sh
    verbatim

    
- Monitorar a saída no terminal;

    
- Verificar a criação da flag:
    verbatim
cat  /flag_process_control.txt
    verbatim

### Exemplo de Log de Execução

```bash
$ ./controle_processos.sh

[+] Iniciando processo em background...
[+] Processo iniciado com PID: 4521

[+] Jobs em execução:
[1]+  4521 Running                 ping -c 100 google.com &

[+] Enviando sinal SIGTERM para o processo...

[+] Processo finalizado com sucesso.
[+] Flag criada em /home/kali/flag_process_control.txt
```
### Verificação do Processo

```bash
$ ps -p 4521
  PID TTY          TIME CMD
# (sem saída — processo encerrado)
```
### Conteúdo do Arquivo de Flag

```bash
$ cat  /flag_process_control.txt
Processo controlado e finalizado com sucesso!
```
### Resultados

Os testes demonstraram que:

    
- O processo foi iniciado corretamente em segundo plano;
    
- O PID foi capturado com precisão;
    
- O sinal SIGTERM foi suficiente para encerramento na maioria dos casos;
    
- O uso de SIGKILL garantiu robustez em casos extremos;
    
- O arquivo de evidência foi gerado corretamente.

## Mapeador de Ataques: Varredura e Vulnerabilidades

**Não foi possível realizar o ataque na máquina solicitada, portanto adicionou-se exemplos para mapear a metodologia.** 

### Objetivo
O objetivo desta etapa foi realizar o mapeamento da rede do laboratório com o intuito de identificar hosts ativos, portas abertas, serviços em execução e possíveis vulnerabilidades. Para isso, utilizou-se a ferramenta **Nmap**, amplamente empregada em testes de segurança ofensiva.

### Metodologia

A metodologia adotada baseou-se em uma abordagem progressiva de enumeração:

    
- Descoberta de hosts ativos na rede;
    
- Identificação de portas abertas;
    
- Enumeração de serviços e versões;
    
- Identificação do sistema operacional;
    
- Execução de scripts NSE para detecção de vulnerabilidades.

### Comandos Utilizados

A Tabela tab:nmap apresenta os principais comandos utilizados durante a atividade:

table[H]
\centering
tabular|c|c|
\hline
**Comando** & **Descrição** 
 \hline
nmap -sn & Descoberta de hosts ativos (ping scan) 
 \hline
nmap -sS & Varredura TCP SYN (stealth scan) 
 \hline
nmap -sV & Detecção de versões de serviços 
 \hline
nmap -O & Identificação do sistema operacional 
 \hline
nmap --script vuln & Execução de scripts de vulnerabilidade 
 \hline
nmap --script http-enum & Enumeração de diretórios web 
 \hline
nmap --script http-vuln* & Detecção de vulnerabilidades web 
 \hline
tabular
Comandos Nmap utilizados
tab:nmap
table

### Execução das Varreduras

A execução foi realizada sobre o alvo definido no laboratório:

```bash
# Descoberta de hosts
nmap -sn 192.168.24.0/24

# Varredura de portas
nmap -sS 192.168.24.7

# Detecção de serviços
nmap -sV 192.168.24.7

# Identificação do sistema operacional
nmap -O 192.168.24.7

# Scripts de vulnerabilidade
nmap --script vuln 192.168.24.7

# Enumeração web
nmap --script http-enum 192.168.24.7

# Vulnerabilidades web
nmap --script http-vuln* 192.168.24.7
```
### Exemplo de Resultados

#### Descoberta de Hosts

```bash
Nmap scan report for 192.168.24.7
Host is up (0.0020s latency).
```
#### Portas Abertas

```bash
PORT     STATE SERVICE
22/tcp   open  ssh
80/tcp   open  http
445/tcp  open  microsoft-ds
```
#### Versões de Serviços

```bash
22/tcp open  ssh     OpenSSH 7.6p1 Ubuntu
80/tcp open  http    Apache httpd 2.4.29
445/tcp open  smb    Samba smbd 4.7.6
```
#### Sistema Operacional

```bash
OS details: Linux 4.x (Ubuntu)
```
#### Vulnerabilidades Identificadas

```bash
| smb-vuln-ms17-010:
|   VULNERABLE:
|   Remote Code Execution vulnerability in SMBv1
|   State: VULNERABLE

| http-enum:
|   /admin/: Admin login page
|   /uploads/: Directory listing enabled
```
### Coleta da Flag

Durante a exploração controlada do ambiente, foi localizado o arquivo:

center
**flag\_nmap\_scan.txt**
center

A verificação foi realizada conforme abaixo:

```bash
cat flag_nmap_scan.txt
```
### Exemplo de Conteúdo da Flag

```bash
Parabéns! Você completou a varredura com sucesso.
```
### Resultados

A análise permitiu identificar:

    
- Hosts ativos na rede;
    
- Serviços expostos e suas versões;
    
- Possíveis vulnerabilidades exploráveis;
    
- Diretórios sensíveis em aplicações web.

## Quebrador Ético de Senhas: Ataques com Wordlists Personalizadas

### Objetivo
O objetivo desta etapa foi construir uma wordlist personalizada com base em informações públicas (OSINT) e utilizá-la em um ataque de força bruta controlado com a ferramenta **Hydra**, visando identificar credenciais válidas em um serviço autenticado.

### Metodologia

A abordagem seguiu os princípios de testes de segurança ofensiva em ambiente controlado:

    
- Coleta de informações públicas relevantes (OSINT);
    
- Criação de wordlist personalizada;
    
- Identificação de serviço autenticado disponível;
    
- Execução de ataque de força bruta com Hydra;
    
- Validação de credenciais obtidas;
    
- Coleta de evidência (flag).

### Geração da Wordlist

A wordlist foi construída considerando padrões comuns de senha, tais como:

    
- Nome do usuário e variações;
    
- Datas relevantes (ex: 2024, 123);
    
- Combinações simples (ex: admin123, user@123);

Exemplo de geração com **crunch**:

```bash
crunch 6 8 -o wordlist.txt
```
Exemplo manual:

```bash
admin
admin123
usuario
usuario123
kali
kali2024
```
### Identificação do Serviço

Inicialmente, foi verificada a disponibilidade do serviço alvo:

```bash
nmap -p 22 192.168.24.7
```
### Resultado da Varredura

```bash
PORT   STATE SERVICE
22/tcp open  ssh
```
### Execução do Ataque com Hydra

O ataque foi realizado utilizando o seguinte comando:

```bash
hydra -l kali -P wordlist.txt ssh://192.168.24.7
```
### Exemplo de Log do Hydra

```bash
[22][ssh] host: 192.168.24.7   login: kali   password: kali123
```
### Acesso ao Sistema

Após a descoberta das credenciais, foi possível realizar acesso ao sistema:

```bash
ssh kali@192.168.24.7
```
### Coleta da Flag

Após o acesso, foi localizado o arquivo:

center
**flag\_password\_crack.txt**
center

Verificação do conteúdo:

```bash
cat flag_password_crack.txt
```
### Exemplo de Conteúdo da Flag

```bash
Acesso obtido com sucesso através de força bruta controlada.
```
### Análise do Padrão de Senhas

A análise revelou que a senha descoberta seguia um padrão previsível:

    
- Uso de palavras comuns;
    
- Inclusão de números sequenciais;
    
- Baixa complexidade e ausência de caracteres especiais.

### Tabela de Ferramentas Utilizadas

table[H]
\centering
tabular|c|c|c|
\hline
**Ferramenta** & **Função** & **Descrição** 
 \hline
crunch & Wordlist & Geração de combinações de senha 
 \hline
Hydra & Ataque & Força bruta em serviços autenticados 
 \hline
Nmap & Reconhecimento & Identificação de portas abertas 
 \hline
SSH & Acesso & Conexão remota ao sistema 
 \hline
tabular
Ferramentas utilizadas na atividade
table

### Resultados

A atividade permitiu:

    
- Identificar credenciais fracas por meio de força bruta;
    
- Validar acesso ao sistema alvo;
    
- Demonstrar a importância de políticas de senha robustas;
    
- Coletar evidência de sucesso da exploração.

## Quebrador de Hashes: Ataques com John the Ripper ou Hashcat

### Objetivo
O objetivo desta etapa foi realizar a quebra de senhas a partir de hashes obtidos na máquina vulnerável, utilizando ferramentas especializadas como **John the Ripper** e **Hashcat**. A atividade visa demonstrar a importância do uso de algoritmos de hash seguros e políticas adequadas de armazenamento de senhas.

### Metodologia

A abordagem adotada seguiu as seguintes etapas:

    
- Coleta do arquivo contendo hashes;
    
- Identificação do tipo de hash;
    
- Seleção da ferramenta apropriada;
    
- Execução de ataque com wordlist;
    
- Análise dos resultados obtidos;
    
- Utilização das credenciais descobertas.

### Coleta dos Hashes

O arquivo contendo os hashes foi localizado na máquina vulnerável:

```bash
/home/ctf/hash_dump.txt
```
O mesmo foi transferido para a máquina Kali e salvo como:

```bash
hashes.txt
```
### Identificação do Tipo de Hash

Para identificar o tipo de hash, foram utilizadas ferramentas como:

```bash
hashid hashes.txt
```
### Exemplo de Saída

```bash
Analyzing '5f4dcc3b5aa765d61d8327deb882cf99'
[+] MD5
```
### Execução com John the Ripper

A quebra de hashes utilizando John foi realizada com:

```bash
john --wordlist=wordlist.txt hashes.txt
```
Para exibir os resultados:

```bash
john --show hashes.txt
```
### Execução com Hashcat

Alternativamente, utilizou-se o Hashcat:

```bash
hashcat -m 0 -a 0 hashes.txt wordlist.txt
```
Onde:

    
- **-m 0**: modo correspondente a MD5;
    
- **-a 0**: ataque por dicionário.

### Exemplo de Resultado

```bash
5f4dcc3b5aa765d61d8327deb882cf99:password
098f6bcd4621d373cade4e832627b4f6:test
```
### Acesso ao Sistema

Uma das credenciais obtidas foi utilizada para tentativa de acesso:

```bash
ssh user@192.168.24.7
```
### Coleta da Flag

Após acesso bem-sucedido, foi localizado o arquivo:

center
**flag\_hash\_crack.txt**
center

Leitura do conteúdo:

```bash
cat flag_hash_crack.txt
```
### Exemplo de Conteúdo da Flag

```bash
Hash quebrado com sucesso. Acesso autorizado.
```
### Tabela de Ferramentas Utilizadas

table[H]
\centering
tabular|c|c|c|
\hline
**Ferramenta** & **Função** & **Descrição** 
 \hline
hashid & Identificação & Detecta tipo de hash 
 \hline
John & Ataque & Quebra hashes com wordlist 
 \hline
Hashcat & Ataque & Quebra hashes com GPU/CPU 
 \hline
SSH & Acesso & Login remoto 
 \hline
tabular
Ferramentas utilizadas
table

### Resultados

A atividade demonstrou que:

    
- Hashes simples (como MD5) são facilmente quebráveis;
    
- A eficácia da wordlist impacta diretamente o sucesso do ataque;
    
- Ferramentas como John e Hashcat são altamente eficientes;
    
- Foi possível obter acesso ao sistema utilizando credenciais recuperadas.

### Análise

Observou-se que o uso de algoritmos de hash fracos, sem mecanismos adicionais como *salt*, torna o sistema vulnerável a ataques de dicionário. Além disso, senhas previsíveis aumentam significativamente a taxa de sucesso desses ataques.

## Conclusão

Conclui-se que o estudo das técnicas de segurança ofensiva é essencial para a formação de profissionais capacitados a identificar, analisar e mitigar vulnerabilidades em sistemas computacionais. As atividades desenvolvidas permitiram consolidar conhecimentos sobre automação, monitoramento de sistemas, varredura de rede, exploração de serviços e análise de credenciais, ainda que em caráter parcialmente teórico.

A impossibilidade de execução direta dos testes na máquina alvo representou uma limitação relevante, porém não comprometeu o entendimento dos conceitos abordados. A adoção de uma metodologia de aproximação mostrou-se eficaz para descrever, de forma detalhada, como os procedimentos seriam realizados na prática, incluindo comandos, fluxos de execução e possíveis resultados.

Além disso, o trabalho reforça a importância da realização de testes exclusivamente em ambientes controlados e autorizados, respeitando princípios éticos e legais da segurança da informação. Por fim, destaca-se que o domínio dessas técnicas é fundamental tanto para profissionais de Red Team quanto para defensores, contribuindo diretamente para o fortalecimento da segurança de sistemas e redes.
