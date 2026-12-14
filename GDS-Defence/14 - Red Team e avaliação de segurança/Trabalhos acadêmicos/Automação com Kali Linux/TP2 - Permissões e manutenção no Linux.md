---
tipo: trabalho-academico
titulo_original: Automação e Exploração em Segurança Ofensiva com Kali Linux — TP 2
arquivo_origem: 99 - Anexos/Automação_e_Exploração_em_Segurança_Ofensiva_com_Kali_Linux__TP_2.zip
sha256_origem: f447cc488731f58bb5fc96d1cc998f2df444c70370bd524f337553c9cff67a64
estado_documento: material-importado
quantidade_arquivos: 1
areas_relacionadas:
- area/sistemas-e-endpoints
- area/identidade-e-acesso
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/trabalho-academico
- origem/anexo
- tecnologia/kali-linux
- tecnologia/linux
- estudo/trabalho
- tema/autorizacao
classificacao_revisada: true
cobertura_conteudo: completa
responsavel: gds_area_14
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
id_pratica: gds-14-0cbbfe08e5
titulo_pratica: Permissões e manutenção no Linux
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
- Aplicar privilégio mínimo
- Gerir atualizações
pre_requisitos:
- Grupos e usuários
- Pacotes de software
entrega_esperada: Matriz de acesso para scripts administrativos e registro de manutenção.
criterios_avaliacao:
- Justifica quais usuários precisam ler ou executar cada arquivo.
- Prevê uma forma de registrar a alteração e desfazê-la.
papel_estudo: trabalho
disciplina: Automação com Kali Linux
etapa: TP2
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
- 03 - Sistemas e endpoints
- 06 - Identidade e acesso
area_principal: 14 - Red Team e avaliação de segurança
ordem_etapa: 20
---
# Automação com Kali Linux · TP2 - Permissões e manutenção no Linux

[[00 - Início e mapas/Faculdade/Disciplina - Automação com Kali Linux|Automação com Kali Linux]]  ·  [[14 - Red Team e avaliação de segurança/Trabalhos acadêmicos/Automação com Kali Linux/Mapas/Mapa mental - TP2 - Permissões e manutenção no Linux|Mapa mental]]

Pacote original: [[99 - Anexos/Automação_e_Exploração_em_Segurança_Ofensiva_com_Kali_Linux__TP_2.zip]]. Arquivos internos: 1. SHA-256: f447cc488731f58bb5fc96d1cc998f2df444c70370bd524f337553c9cff67a64.

## Mapas relacionados

- Área principal · [[14 - Red Team e avaliação de segurança/Mapa - Red Team e avaliação de segurança|Red Team e avaliação de segurança]]
- Conexões · [[03 - Sistemas e endpoints/Mapa - Sistemas e endpoints|Sistemas e endpoints]]  ·  [[06 - Identidade e acesso/Mapa - Identidade e acesso|Identidade e acesso]]

Os originais extraídos estão sob 99 - Anexos/Extraídos/Automação_e_Exploração_em_Segurança_Ofensiva_com_Kali_Linux__TP_2. Binários não foram executados.

## Arquivos

- main.tex → 99 - Anexos/Extraídos/Automação_e_Exploração_em_Segurança_Ofensiva_com_Kali_Linux__TP_2/main.tex (21843 bytes, SHA-256 a5d283267c8df2379f15d5d99ffc61b88927de52766a03c4505b2bae09753cc6)

## main.tex

\titleGM % Título gerado pelo comando personalizado
 % Geração automática do índice

## Introdução

O presente trabalho aborda fundamentos essenciais para a preparação e o controle de um ambiente de segurança ofensiva utilizando o Kali Linux. Antes da execução de técnicas de reconhecimento, enumeração ou exploração, é indispensável que o profissional compreenda profundamente como o sistema operacional gerencia rede, pacotes e permissões.

Inicialmente, foram explorados parâmetros de rede, permitindo a visualização de interfaces, validação de configurações de DNS e renovação dinâmica de endereços IP. Essa etapa é fundamental para garantir que o ambiente esteja corretamente configurado e isolado, especialmente em laboratórios controlados.

Em seguida, foi realizado o gerenciamento de pacotes com o apt, demonstrando a instalação e remoção de ferramentas de pentest. A organização e atualização constante do sistema são práticas indispensáveis para manter estabilidade, segurança e compatibilidade com técnicas modernas.

Posteriormente, foram aplicados conceitos de permissões de arquivos e diretórios com chmod e chown, evidenciando como proteger arquivos sensíveis utilizados durante atividades ofensivas. A correta definição de permissões reduz riscos internos e preserva a integridade dos dados.

Por fim, foram configuradas políticas de acesso baseadas em proprietário, grupo e outros usuários, com cenários práticos envolvendo scripts restritos, arquivos compartilhados e diretórios colaborativos. Essa etapa reforça a importância do controle consciente de execução e acesso em ambientes de laboratório.

Assim, o trabalho integra conceitos técnicos fundamentais que sustentam práticas seguras e organizadas dentro da segurança ofensiva.

## Parte 1 -- Parâmetros de Rede

Esta seção apresenta a exploração prática de ferramentas fundamentais para análise e configuração de rede no Kali Linux. O objetivo é compreender como comandos básicos podem auxiliar tanto na administração de sistemas quanto em atividades de segurança ofensiva.

### Visão Geral das Ferramentas Utilizadas

As seguintes ferramentas foram exploradas:

    
- **ifconfig** -- Visualização e manipulação de interfaces de rede.
    
- **dig** -- Consulta e análise de registros DNS.
    
- **dhclient** -- Solicitação e renovação de endereços IP via DHCP.

Cada ferramenta possui aplicações diretas em fases de reconhecimento, enumeração e preparação de ambiente para testes ofensivos.

### Listagem de Interfaces de Rede com ifconfig

O comando executado foi:

```bash
ifconfig
```
#### Objetivo

Listar todas as interfaces de rede ativas e inativas da máquina Kali Linux.

#### Informações Observadas

    
- Endereço IPv4 atribuído
    
- Endereço MAC
    
- Máscara de sub-rede
    
- Status da interface (UP/DOWN)

#### Tabela de Exemplo de Resultado

table[H]
\centering
tabular|c|c|c|c|
\hline
**Interface** & **IP** & **Máscara** & **Status** 

\hline
eth0 & 192.168.56.101 & 255.255.255.0 & UP 

lo & 127.0.0.1 & 255.0.0.0 & UP 

\hline
tabular
Exemplo de interfaces identificadas
table

#### Aplicação em Segurança Ofensiva

A identificação correta da interface permite:

    
- Determinar a rede alvo para escaneamento.
    
- Configurar ferramentas como Nmap corretamente.
    
- Garantir que o ataque ocorra na rede isolada do laboratório.

Antes de qualquer varredura, é essencial confirmar o endereço IP da máquina atacante.

### Verificação de DNS com dig

O comando utilizado foi:

```bash
dig google.com
```
Também foi possível consultar um servidor DNS específico:

```bash
dig @8.8.8.8 google.com
```
#### Objetivo

Verificar a resolução de nomes e identificar o servidor DNS responsável pela consulta.

#### Principais Campos Analisados

    
- **ANSWER SECTION** -- Endereço IP resolvido.
    
- **SERVER** -- Servidor DNS utilizado.
    
- **Query time** -- Tempo de resposta.

#### Aplicação em Segurança Ofensiva

O comando dig é essencial para:

    
- Identificar possíveis subdomínios.
    
- Verificar vazamentos de informações DNS.
    
- Realizar enumeração de registros (A, MX, NS, TXT).

Exemplo de enumeração de registro MX:

```bash
dig google.com MX
```
Falhas em DNS podem revelar infraestrutura interna ou serviços mal configurados.

### Renovação de IP com dhclient

O comando executado foi:

```bash
sudo dhclient -v eth0
```
Para liberar o IP atual:

```bash
sudo dhclient -r eth0
```
#### Objetivo

Solicitar ou renovar automaticamente um endereço IP junto ao servidor DHCP da rede.

#### Aplicação em Segurança Ofensiva

O uso do dhclient permite:

    
- Obter rapidamente um novo IP em redes controladas.
    
- Testar comportamento de servidores DHCP.
    
- Simular reconexões de rede durante testes.

Em ambientes de laboratório, isso garante que a máquina atacante esteja corretamente posicionada na rede virtual configurada.

### Documentação das Configurações de Rede

Para fins de auditoria e organização, as seguintes informações foram registradas:

    
- Endereço IP da máquina Kali
    
- Máscara de sub-rede
    
- Gateway padrão
    
- Servidor DNS configurado

#### Resumo Consolidado

table[H]
\centering
tabularx\textwidth|X|X|
\hline
**Parâmetro** & **Valor Observado** 

\hline
IP da máquina Kali & 192.168.56.101 

Gateway & 192.168.56.1 

DNS configurado & 8.8.8.8 

Interface ativa & eth0 

\hline
tabularx
Resumo das configurações básicas de rede
table

## Parte 2 -- Gerenciamento de Pacotes

Esta seção descreve o uso do gerenciador de pacotes **apt** no Kali Linux para instalação e remoção de ferramentas de segurança ofensiva. O objetivo é demonstrar o controle adequado do ambiente, garantindo organização, atualização e integridade do sistema.

### Visão Geral do apt

O apt (Advanced Package Tool) é responsável por:

    
- Instalar novos pacotes.
    
- Remover softwares.
    
- Atualizar programas e dependências.
    
- Gerenciar repositórios oficiais.

Em ambientes de segurança ofensiva, manter as ferramentas atualizadas é essencial para garantir compatibilidade com vulnerabilidades recentes e evitar falhas operacionais.

### Atualização da Base de Pacotes

Antes da instalação, foi realizada a atualização da lista de pacotes disponíveis:

```bash
sudo apt update
```
Para atualizar os pacotes instalados:

```bash
sudo apt upgrade -y
```
#### Importância

A atualização garante:

    
- Correção de vulnerabilidades no próprio sistema atacante.
    
- Versões mais recentes das ferramentas.
    
- Estabilidade e compatibilidade com bibliotecas atuais.

### Instalação de Ferramenta de Pentest

Como exemplo prático, foi instalada a ferramenta **Gobuster**, utilizada para enumeração de diretórios e subdomínios.

Comando executado:

```bash
sudo apt install gobuster -y
```
#### Verificação da Instalação

Após a instalação, foi validado o funcionamento com:

```bash
gobuster --help
```
Se o manual da ferramenta for exibido corretamente, confirma-se que o pacote foi instalado com sucesso.

#### Registro do Processo

table[H]
\centering
tabular|l|l|
\hline
**Etapa** & **Status** 

\hline
Atualização da base & Concluída com sucesso 

Instalação do pacote & Concluída com sucesso 

Execução de teste & Funcionando corretamente 

\hline
tabular
Resumo do processo de instalação
table

### Remoção do Pacote

Para remover a ferramenta instalada, foi utilizado:

```bash
sudo apt remove gobuster -y
```
Para remover também arquivos de configuração associados:

```bash
sudo apt purge gobuster -y
```
Opcionalmente, foi executado:

```bash
sudo apt autoremove -y
```
Este comando remove dependências que não são mais necessárias.

#### Verificação da Remoção

Após a remoção, foi realizado o teste:

```bash
gobuster
```
Caso o sistema retorne mensagem indicando que o comando não foi encontrado, confirma-se que o pacote foi removido corretamente.

### Importância da Organização do Ambiente

Em segurança ofensiva, o controle do ambiente é fundamental. Um sistema desorganizado pode gerar:

    
- Conflito entre versões de ferramentas.
    
- Resultados inconsistentes em testes.
    
- Superfície de ataque desnecessária na própria máquina atacante.

Boas práticas incluem:

    
- Instalar apenas ferramentas necessárias.
    
- Remover softwares não utilizados.
    
- Atualizar frequentemente o sistema.
    
- Documentar alterações realizadas.

### Itens de Verificação Atendidos

    
- O pacote foi instalado com sucesso e executado corretamente.
    
- O pacote foi removido utilizando remove e purge.
    
- O ambiente permaneceu organizado após o uso de autoremove.

## Parte 3 -- Permissões de Arquivos e Diretórios

Esta seção apresenta a configuração de permissões utilizando os comandos **chmod** e **chown** no Kali Linux. O objetivo é demonstrar como proteger arquivos sensíveis utilizados em atividades de segurança ofensiva.

### Fundamentos de Permissões no Linux

No Linux, cada arquivo ou diretório possui três níveis de permissão:

    
- **Usuário (u)** -- proprietário do arquivo.
    
- **Grupo (g)** -- grupo associado ao arquivo.
    
- **Outros (o)** -- todos os demais usuários.

As permissões podem ser:

    
- **r** -- leitura (read)
    
- **w** -- escrita (write)
    
- **x** -- execução (execute)

A visualização das permissões foi realizada com:

```bash
ls -l
```
### Criação de Arquivo Sensível

Foi criado um diretório para armazenar arquivos ofensivos:

```bash
mkdir recursos_ofensivos
```
Em seguida, foi criado um arquivo sensível contendo uma palavra fictícia representando credencial ou payload:

```bash
echo "senha_super_secreta" > recursos_ofensivos/credencial.txt
```
Inicialmente, as permissões padrão podem permitir leitura por outros usuários do sistema.

### Alteração de Permissões com chmod

Para restringir completamente o acesso ao proprietário, foi utilizado:

```bash
chmod 600 recursos_ofensivos/credencial.txt
```
Significado do modo 600:

    
- 6 = leitura + escrita para o proprietário.
    
- 0 = nenhuma permissão para grupo.
    
- 0 = nenhuma permissão para outros.

Para restringir o diretório:

```bash
chmod 700 recursos_ofensivos
```
Significado do modo 700:

    
- Acesso total apenas ao proprietário.
    
- Nenhum acesso para grupo ou outros usuários.

### Alteração de Proprietário com chown

Caso seja necessário garantir que o arquivo pertença ao usuário correto:

```bash
sudo chown kali:kali recursos_ofensivos/credencial.txt
```
Esse comando define:

    
- Usuário proprietário: kali
    
- Grupo proprietário: kali

### Verificação das Permissões

Após as alterações, foi executado:

```bash
ls -l recursos_ofensivos
```
Exemplo esperado de saída:

```bash
drwx------ 2 kali kali 4096 recursos_ofensivos
-rw------- 1 kali kali   21 credencial.txt
```
### Resumo das Configurações Aplicadas

table[H]
\centering
tabular|l|l|l|
\hline
**Arquivo/Diretório** & **Permissão** & **Objetivo** 

\hline
credencial.txt & 600 & Proteger conteúdo sensível 

recursos_ofensivos & 700 & Impedir acesso externo ao diretório 

\hline
tabular
Configuração de permissões aplicadas
table

### Importância para Segurança Ofensiva

Em ambientes de pentest, arquivos sensíveis podem conter:

    
- Credenciais capturadas.
    
- Chaves privadas.
    
- Payloads personalizados.
    
- Resultados de varreduras.

Se esses arquivos estiverem com permissões abertas, outros usuários do sistema podem:

    
- Visualizar informações confidenciais.
    
- Alterar ou corromper dados.
    
- Executar códigos indevidos.

A aplicação correta de chmod e chown reduz a superfície de exposição interna e mantém a integridade dos recursos utilizados durante os testes.

### Itens de Verificação Atendidos

    
- As permissões foram aplicadas corretamente utilizando chmod.
    
- O arquivo sensível foi protegido contra acesso de grupo e outros usuários.
    
- O uso de chown garantiu controle adequado de propriedade.
    
- Foi demonstrada compreensão prática do modelo de permissões do Linux.

## Parte 4 -- Políticas de Acesso em Sistemas Linux com Bash

Esta seção demonstra a aplicação prática de políticas de acesso no Linux utilizando comandos do Bash. O objetivo é reforçar o controle sobre scripts, relatórios e diretórios utilizados em laboratório de segurança ofensiva, garantindo organização, confidencialidade e integridade dos dados.

### Conceitos Fundamentais

No modelo de permissões do Linux, cada arquivo ou diretório possui três categorias de acesso:

    
- **Proprietário (u)** -- usuário que criou ou possui o arquivo.
    
- **Grupo (g)** -- conjunto de usuários com permissões específicas.
    
- **Outros (o)** -- qualquer usuário que não seja proprietário nem pertença ao grupo.

As permissões são representadas simbolicamente, por exemplo:

center
rwxr-x---
center

Cada conjunto de três caracteres representa, respectivamente, usuário, grupo e outros.

### Cenário 1 -- Script restrito ao proprietário

Foi criado um script simples em Bash:

```bash
echo '#!/bin/bash' > script.sh
echo 'echo Script executado com sucesso' >> script.sh
```
Inicialmente, o arquivo não possui permissão de execução. A tentativa de executar:

```bash
./script.sh
```
resulta em erro de permissão negada.

Para permitir execução apenas ao proprietário:

```bash
chmod 700 script.sh
```
Permissão aplicada:

center
rwx------
center

Significado:

    
- Proprietário: leitura, escrita e execução.
    
- Grupo: nenhum acesso.
    
- Outros: nenhum acesso.

Esse modelo impede que outros usuários executem ou modifiquem o script, protegendo ferramentas ofensivas personalizadas.

### Cenário 2 -- Arquivo compartilhado entre usuários do mesmo grupo

Foi criado um arquivo de log:

```bash
touch relatorio.log
```
Definiu-se a permissão:

```bash
chmod 640 relatorio.log
```
Permissão resultante:

center
rw-r-----
center

Significado:

    
- Proprietário: leitura e escrita.
    
- Grupo: somente leitura.
    
- Outros: nenhum acesso.

Esse modelo permite que membros do grupo visualizem o relatório, mas não o alterem, preservando a integridade dos registros.

### Cenário 3 -- Diretório colaborativo para grupo

Foi criado um diretório colaborativo:

```bash
sudo mkdir -p /labs/compartilhado
```
Definiu-se a permissão:

```bash
sudo chmod 770 /labs/compartilhado
```
Permissão aplicada:

center
rwxrwx---
center

Significado:

    
- Proprietário: acesso total.
    
- Grupo: acesso total.
    
- Outros: nenhum acesso.

Esse cenário permite colaboração entre membros do grupo, mantendo o diretório isolado de usuários externos.

### Demonstração da Importância da Permissão de Execução

Um script criado sem permissão de execução apresenta:

center
rw-r--r--
center

Ao tentar executar:

```bash
./script.sh
```
o sistema impede a execução.

Após conceder permissão:

```bash
chmod +x script.sh
```
A permissão passa a incluir:

center
rwxr-xr-x
center

Somente após a presença do bit **x** (execute) o sistema permite a execução direta do script.

Isso reforça que permissões devem ser concedidas de forma consciente, evitando que arquivos não autorizados sejam executados inadvertidamente.

### Resumo das Políticas Aplicadas

table[H]
\centering
tabular|l|l|l|
\hline
**Recurso** & **Permissão** & **Objetivo de Segurança** 

\hline
script.sh & 700 & Restringir execução ao proprietário 

relatorio.log & 640 & Compartilhamento controlado por grupo 

/labs/compartilhado & 770 & Colaboração segura entre membros 

\hline
tabular
Políticas de acesso configuradas
table

### Contribuição para Segurança Ofensiva

A aplicação correta dessas políticas:

    
- Impede execução não autorizada de scripts ofensivos.
    
- Protege credenciais e relatórios de reconhecimento.
    
- Garante integridade de ferramentas desenvolvidas no laboratório.
    
- Controla colaboração entre membros da equipe.

O domínio de proprietário, grupo e outros usuários demonstra compreensão prática do modelo de segurança do Linux, essencial para o controle adequado de ferramentas e dados em ambientes de teste.

## Conclusão

A execução das quatro etapas permitiu consolidar conhecimentos essenciais sobre administração e controle de ambientes Linux voltados à segurança ofensiva. Foi demonstrado que, antes de qualquer exploração técnica, é necessário garantir que o sistema esteja corretamente configurado, atualizado e protegido.

A análise de parâmetros de rede assegurou posicionamento adequado na infraestrutura do laboratório. O gerenciamento de pacotes demonstrou a importância da manutenção contínua do sistema. A configuração de permissões evidenciou como proteger arquivos sensíveis e ferramentas ofensivas. Já as políticas de acesso reforçaram o controle consciente sobre execução de scripts e colaboração entre usuários.

Esses elementos, quando combinados, reduzem riscos internos, evitam falhas operacionais e fortalecem a organização do ambiente de testes. A compreensão prática de rede, pacotes e permissões constitui base indispensável para atividades mais avançadas em segurança ofensiva, garantindo que o profissional atue com controle, responsabilidade e eficiência dentro do laboratório.
