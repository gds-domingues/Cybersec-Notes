---
tipo: pdf-convertido
titulo_original: Relatório de Reteste e Investigação Forense Computacional
arquivo_origem: 99 - Anexos/Extraídos/Gabriel_Domingues_Silva_DR4_AT/Entrega_AT.pdf
sha256_pdf: 8c6176b423048caabf26e8bcefcbb8893883294d00d54b9fa72ed73bf222bb5e
paginas: 45
texto_extraido_caracteres: 158097
areas_relacionadas:
- area/redes-e-telecomunicacoes
- area/resposta-a-incidentes
tags:
- area/forense-digital
- tipo/pdf-convertido
- origem/anexo
- estudo/pdf
- tema/forense
ocr: não necessário para texto digital
zip_origem: 99 - Anexos/Gabriel_Domingues_Silva_DR4_AT.zip
trabalho_relacionado: 20 - Forense digital/Trabalhos acadêmicos/Forense computacional/AT - Investigação integrada de disco, rede e voz.md
cobertura_conteudo: completa
responsavel: gds_area_20
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Conferir a quantidade de páginas e a fidelidade do texto convertido ao PDF original, incluindo tabelas, imagens e texto OCR.
papel_estudo: pdf
disciplina: Forense computacional
etapa: AT
pratica_relacionada: gds-20-6aee7a05f0
temas_anteriores:
- tema/dfir
- tema/cadeia-de-custodia
- tema/seguranca-de-redes
- tema/seguranca-web
- tema/malware
areas_importadas:
- area/forense-digital
areas_de_origem:
- 02 - Redes e telecomunicações
- 19 - Resposta a incidentes
area_principal: 20 - Forense digital
ordem_etapa: 90
---
# PDF - AT - Relatório de reteste e investigação forense

[[00 - Início e mapas/Faculdade/Disciplina - Forense computacional|Forense computacional]]  ·  [[20 - Forense digital/Trabalhos acadêmicos/Forense computacional/AT - Investigação integrada de disco, rede e voz|Trabalho]]

**PDF original:** [[99 - Anexos/Extraídos/Gabriel_Domingues_Silva_DR4_AT/Entrega_AT.pdf]]  
**Páginas:** 45 · **SHA-256:** `8c6176b423048caabf26e8bcefcbb8893883294d00d54b9fa72ed73bf222bb5e`  
**Área principal:** [[20 - Forense digital/Mapa - Forense digital|Forense digital]]
**Trabalho relacionado:** [[20 - Forense digital/Trabalhos acadêmicos/Forense computacional/AT - Investigação integrada de disco, rede e voz|Gabriel Domingues Silva DR4 — Avaliação (AT)]]  
**Mapa do trabalho:** [[20 - Forense digital/Trabalhos acadêmicos/Forense computacional/AT - Materiais/Mapa mental - AT - Investigação integrada de disco, rede e voz|Mapa mental do trabalho]]


## Índice do PDF

- Introdução (p. 4)
- Fontes e repositórios selecionados (p. 4)
  - Repositórios clonados (p. 5)
- Parte 1 – Reteste consolidado TP1, TP2 e TP3 (p. 5)
  - Reteste TP1 – Fundamentos e ambiente Kali (p. 5)
    - Base teórica: processo, equipes e cadeia de custódia (p. 5)
    - Base teórica: plataforma, hardware e ferramentas (p. 7)
  - Reteste TP2 – Sistemas de arquivos e aquisição (p. 9)
    - Base teórica: mídia, blocos e estruturas de sistema de arquivos (p. 9)
    - Base teórica: The Sleuth Kit, entradas apagadas e interpretação (p. 10)
    - Base teórica: aquisição bit a bit, hashing e hardware de armazenamento (p. 12)
  - Reteste TP3 – Memória, malware e Autopsy (p. 13)
    - Base teórica: RAM, estruturas do sistema operacional e Volatility 3 (p. 13)
    - Base teórica: IoCs, malware e nível de evidência (p. 16)
    - Base teórica: Autopsy, ingestão e linha do tempo (p. 16)
  - Arquivos exatos da Parte 1 (p. 17)
- Parte 2 – Investigação forense em laboratório (p. 18)
  - Atividade 1 – Correlação de disco e rede para o Autopsy 4 (p. 18)
    - Origem e identificação da imagem NTFS (p. 18)
    - Pergunta investigativa e delimitação do caso (p. 18)
    - Base teórica de hardware e software – do setor ao arquivo (p. 18)
    - Base teórica de rede – da aplicação aos bytes recebidos (p. 19)
    - Reconstrução temporal e interpretação dos atributos (p. 20)
    - Integração e critérios de conferência no Autopsy 4 (p. 21)
  - Atividade 2 – Mapeamento de rede e correlação com o Autopsy (p. 23)
    - Base teórica de hardware e software – alcance da descoberta (p. 23)
    - Base teórica de transporte e identificação de serviços (p. 23)
    - Procedimento e resultados da varredura (p. 24)
    - Da interface virtual à tabela de vizinhos (p. 24)
    - Como a sondagem de portas é interpretada (p. 24)
    - Shodan, indexação e exposição externa (p. 25)
    - Captura com tcpdump e confiabilidade do registro (p. 26)
    - Correlação de rede com artefatos de disco e de memória (p. 26)
    - Leitura defensiva do resultado (p. 27)
    - Exposição externa e consulta Shodan em modo local (p. 28)
    - Correlação de conteúdo e interpretação defensiva (p. 28)
  - Atividade 3 – Reconstrução de sessões HTTP, FTP e VoIP (p. 29)
    - Base teórica de hardware e software (p. 29)
    - Metodologia de reconstrução (p. 29)
  - Atividade 4 – Análise forense integrada de tráfego de rede (p. 35)
    - Mapa didático dos arquivos e sua proveniência (p. 35)
    - Relação entre hardware, sistema operacional e aquisição realizada (p. 37)
    - Base teórica: do sinal físico ao dado de aplicação (p. 39)
    - Base teórica: decodificação, estado e reconstrução de fluxo (p. 39)
    - Procedimento e leitura dos resultados (p. 40)
    - Reteste tcpdump e correlação com o Autopsy (p. 41)
- Conclusão (p. 43)
- Referências técnicas (p. 44)

## Conteúdo convertido

### Página 1

INSTITUTO INFNET

         Forense Computacional: Disco, Memória e Dispositivos Móveis




Relatório de Reteste e Investigação
             Forense

   Retestes dos TP1, TP2 e TP3 e atividades práticas da Parte 2





            Discente:  Gabriel Domingues Silva

           Turma:  26E4-4

            Escopo:  Forense de disco, memória e tráfego de rede





                          Dezembro de 2026

### Página 2

Instituto Infnet                                             Forense Computacional | Retestes e Parte 2

Sumário


1  Introdução                                                           1


2  Fontes e repositórios selecionados                                       1

    2.1  Repositórios clonados    .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .   2


3  Parte 1 – Reteste consolidado TP1, TP2 e TP3                           2

    3.1  Reteste TP1 – Fundamentos e ambiente Kali   .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .   2

         3.1.1  Base teórica: processo, equipes e cadeia de custódia   .  .  .  .  .  .  .  .  .  .  .  .   2

         3.1.2  Base teórica: plataforma, hardware e ferramentas .  .  .  .  .  .  .  .  .  .  .  .  .  .   4

    3.2  Reteste TP2 – Sistemas de arquivos e aquisição  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .   6

         3.2.1  Base teórica: mídia, blocos e estruturas de sistema de arquivos   .  .  .  .  .  .   6

         3.2.2  Base teórica: The Sleuth Kit, entradas apagadas e interpretação   .  .  .  .  .   7

         3.2.3  Base teórica: aquisição bit a bit, hashing e hardware de armazenamento  .   9

    3.3  Reteste TP3 – Memória, malware e Autopsy .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  10

         3.3.1  Base teórica: RAM, estruturas do sistema operacional e Volatility 3   .  .  .  10

         3.3.2  Base teórica: IoCs, malware e nível de evidência   .  .  .  .  .  .  .  .  .  .  .  .  .  .  13

         3.3.3  Base teórica: Autopsy, ingestão e linha do tempo  .  .  .  .  .  .  .  .  .  .  .  .  .  .  13

    3.4  Arquivos exatos da Parte 1   .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  14


4  Parte 2 – Investigação forense em laboratório                            15

    4.1  Atividade 1 – Correlação de disco e rede para o Autopsy 4 .  .  .  .  .  .  .  .  .  .  .  .  .  15

         4.1.1  Origem e identiﬁcação da imagem NTFS .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  15

         4.1.2  Pergunta investigativa e delimitação do caso .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  15

         4.1.3  Base teórica de hardware e software – do setor ao arquivo  .  .  .  .  .  .  .  .  .  15

         4.1.4  Base teórica de rede – da aplicação aos bytes recebidos .  .  .  .  .  .  .  .  .  .  .  16

         4.1.5  Reconstrução temporal e interpretação dos atributos  .  .  .  .  .  .  .  .  .  .  .  .  17

         4.1.6   Integração e critérios de conferência no Autopsy 4   .  .  .  .  .  .  .  .  .  .  .  .  .  18

    4.2  Atividade 2 – Mapeamento de rede e correlação com o Autopsy  .  .  .  .  .  .  .  .  .  .  20

         4.2.1  Base teórica de hardware e software – alcance da descoberta .  .  .  .  .  .  .  .  20

         4.2.2  Base teórica de transporte e identiﬁcação de serviços  .  .  .  .  .  .  .  .  .  .  .  .  20

         4.2.3  Procedimento e resultados da varredura  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  21

         4.2.4  Da interface virtual à tabela de vizinhos  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  21

         4.2.5  Como a sondagem de portas é interpretada   .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  21

         4.2.6  Shodan, indexação e exposição externa .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  22

         4.2.7  Captura com tcpdump e conﬁabilidade do registro   .  .  .  .  .  .  .  .  .  .  .  .  .  23

         4.2.8  Correlação de rede com artefatos de disco e de memória  .  .  .  .  .  .  .  .  .  .  23

         4.2.9   Leitura defensiva do resultado .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  24

         4.2.10 Exposição externa e consulta Shodan em modo local  .  .  .  .  .  .  .  .  .  .  .  .  25

         4.2.11 Correlação de conteúdo e interpretação defensiva  .  .  .  .  .  .  .  .  .  .  .  .  .  .  25

    4.3  Atividade 3 – Reconstrução de sessões HTTP, FTP e VoIP   .  .  .  .  .  .  .  .  .  .  .  .  26



Gabriel Domingues Silva        Turma 26E4-4 | TP1–TP3 e atividades práticas                 Página i de 42

### Página 3

Instituto Infnet                                             Forense Computacional | Retestes e Parte 2


         4.3.1  Base teórica de hardware e software   .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  26

         4.3.2  Metodologia de reconstrução   .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  26

    4.4  Atividade 4 – Análise forense integrada de tráfego de rede  .  .  .  .  .  .  .  .  .  .  .  .  .  32

         4.4.1  Mapa didático dos arquivos e sua proveniência   .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  32

         4.4.2  Relação entre hardware, sistema operacional e aquisição realizada .  .  .  .  .  34

         4.4.3  Base teórica: do sinal físico ao dado de aplicação  .  .  .  .  .  .  .  .  .  .  .  .  .  .  36

         4.4.4  Base teórica: decodiﬁcação, estado e reconstrução de ﬂuxo .  .  .  .  .  .  .  .  .  36

         4.4.5  Procedimento e leitura dos resultados   .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  37

         4.4.6  Reteste tcpdump e correlação com o Autopsy  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  38


5  Conclusão                                                           40


Referências técnicas                                                     41





Gabriel Domingues Silva        Turma 26E4-4 | TP1–TP3 e atividades práticas                Página ii de 42

### Página 4

Instituto Infnet                                             Forense Computacional | Retestes e Parte 2

1  Introdução


Este relatório reúne os retestes dos TP1, TP2 e TP3 e as quatro atividades práticas da Parte
2. O trabalho documenta procedimentos de investigação de disco, memória e rede, relacionando
ferramentas, fontes, resultados e limites de interpretação. Capturas e imagens de treinamento
são identiﬁcadas por origem; os artefatos derivados são vinculados às respectivas fontes por
hashes e registros de análise.


2  Fontes e repositórios selecionados


A seleção prioriza os repositórios dos próprios projetos e dos autores das imagens de treinamento.
O mapa inclui as fontes previstas para as três retomadas e para as quatro atividades novas. Os
repositórios clonados em repos/ ﬁcam no diretório do projeto. O conteúdo de uma captura ou
imagem continua sendo a evidência; o código-fonte documenta a ferramenta e não substitui a
fonte analisada.

      Frente          Fonte principal               Justiﬁcativa e limite

      Reteste TP1     Kali Linux [2]         A distribuição oﬁcial é a referência para o am-
                                                         biente. Não há repositório GitHub oﬁcial ne-
                                                         cessário para listar etapas forenses; a docu-
                                              mentação oﬁcial de Kali descreve o contêiner
                                          como ambiente de ferramentas em espaço de
                                                       usuário, sem equivaler a uma VM Kali com-
                                                           pleta.

      Reteste TP2     imagens de treino [10]; The O primeiro contém imagens de sistemas de ar-
                       Sleuth Kit [3]                quivos NTFS, VFAT e ext4 com diretórios ter-
                                              minados em “2” apagados; TSK fornece fls,
                                              fsstat e demais ferramentas de análise.

      Reteste TP3      Volatility 3; Autopsy        São os projetos utilizados na análise de me-
                                                mória e de disco. Os artefatos do caso foram
                                               examinados com essas ferramentas, e os reposi-
                                                          tórios documentam os componentes utilizados.

      Atividade 1     Autopsy                   Código do Autopsy; documentação oﬁcial de
                                                 uso será usada para caso, ingestão, correlação,
                                                       timeline e relatório.

      Atividade 2    Nmap   [15];   Netdiscover  Repositórios dos projetos/cliente. Consultas
                             [16];  cliente Shodan para  Shodan dependem da API e autorização da
                    Python [17]                  conta; o cliente não contém dados de exposição
                                       nem prova de consulta.

      Atividade 3      Xplico      [33];      Wi- A análise utilizou dpkt e TShark como alter-
                      reshark/TShark [11]          nativa ao Xplico.

      Atividade 4     Wireshark  [11];  tcpdump  Fontes dos analisadores de pacotes. Network-
                            [12]                      Miner não tem repositório GitHub oﬁcial iden-
                                                       tiﬁcado; a fonte/documentação é publicada
                                                     pela Netresec [13].





Gabriel Domingues Silva        Turma 26E4-4 | TP1–TP3 e atividades práticas                Página 1 de 42

### Página 5

Instituto Infnet                                             Forense Computacional | Retestes e Parte 2


2.1  Repositórios clonados

Os repositórios GitHub listados acima foram clonados com histórico raso (–depth 1) para redu-
zir o download. NetworkMiner e Kali não foram representados por clones não oﬁciais: o primeiro
é distribuído pela Netresec e o segundo tem documentação/distribuição oﬁciais fora do GitHub.


repos/forensics-samples
repos/sleuthkit
repos/volatility3
repos/autopsy
repos/nmap
repos/netdiscover
repos/shodan-python
repos/xplico
repos/wireshark
repos/tcpdump


3  Parte 1 – Reteste consolidado TP1, TP2 e TP3


Escopo e autoria dos procedimentos

O discente preparou o ambiente de laboratório, executou os comandos e módulos descritos,
 examinou as fontes de evidência e registrou os resultados apresentados nesta seção. As imagens
 de treinamento e os códigos das ferramentas foram obtidos dos repositórios GitHub identiﬁcados
 nas referências. As conclusões distinguem observação direta, correlação e limite interpretativo
 de cada resultado.


3.1  Reteste TP1 – Fundamentos e ambiente Kali

Etapas em ordem. O discente aplicou um processo organizado em sete etapas: (1) identi-
ﬁcação e autorização da investigação; (2) preservação e isolamento das fontes; (3) aquisição e
geração de cópias de trabalho; (4) veriﬁcação de integridade e registro da cadeia de custódia;
(5) exame técnico; (6) análise e correlação; e (7) documentação e apresentação dos resultados.
A cadeia de custódia registra identiﬁcador, origem, responsável, data/hora com fuso, método,
hashes, transferências, armazenamento e acessos. Em contexto corporativo, a coleta apoia res-
posta a incidente e governança; em contexto judicial, também exige atenção à formalização
processual, competência e admissibilidade. A lista não substitui procedimento institucional ou
orientação jurídica. A sequência adotada é compatível com a integração entre investigação e
resposta descrita pelo NIST; ela não dispensa autorização, análise de risco ou adaptação ao
incidente [1].


3.1.1  Base teórica: processo, equipes e cadeia de custódia

A perícia computacional transforma observações técnicas em conclusões veriﬁcáveis. O processo
começa pela deﬁnição da pergunta investigativa, do escopo autorizado e dos sistemas envolvidos.
Identiﬁcação responde “o que pode conter dados relevantes?”; preservação reduz alterações e
registra o estado inicial; aquisição cria uma representação controlada; exame localiza e extrai
dados; análise relaciona os achados à hipótese e considera explicações alternativas; apresentação
comunica método, resultado, limites e grau de conﬁança. A distinção entre exame e análise é




Gabriel Domingues Silva        Turma 26E4-4 | TP1–TP3 e atividades práticas                Página 2 de 42

### Página 6

Instituto Infnet                                             Forense Computacional | Retestes e Parte 2


                                 1. Identiﬁcação e autorização — delimitação
                        do incidente, das fontes e do escopo permitido.


                                  2. Preservação — controle de acesso e pre-
                            venção de alterações nas fontes originais.


                    3. Aquisição — obtenção documentada da imagem ou cópia forense.


                                    4. Integridade e custódia — registro de
                            hashes, responsáveis, horários e transferências.


                     5. Exame — localização e extração técnica de artefatos relevantes.


                                   6. Análise e correlação — relação entre os
                          achados e avaliação de hipóteses alternativas.


                7. Relatório — apresentação dos métodos, resultados, limites e conclusões.


         Figura 1: Sequência de trabalho forense e pontos de controle da evidência.


essencial: uma listagem de arquivos é um produto do exame; aﬁrmar que um arquivo foi usado
para exﬁltração é uma inferência que requer contexto e corroboração.

    A ordem prática depende da volatilidade. Registros em RAM, conexões ativas e processos
podem desaparecer com desligamento ou mudança do sistema; um SSD ou disco persistente
normalmente conserva mais dados após desligamento, embora TRIM, criptograﬁa e atividade
de escrita possam alterar a possibilidade de recuperação. Antes de desligar uma máquina ligada,
a equipe avalia se a coleta volátil é autorizada, se há risco operacional e se os dados em memória
justiﬁcam uma aquisição ao vivo. A própria coleta ao vivo consome memória e muda o estado;
o operador registra ferramenta, versão, horário, comandos e efeitos previsíveis.

     No modelo Purple Team, o Red Team executa exercícios ofensivos autorizados para testar
controles, o Blue Team detecta e responde, e a integração Purple transforma os resultados em
melhoria de detecção e resposta. No laboratório, a equipe correlacionou os alertas de rede com
o processo e os arquivos observados no endpoint, avaliando a cobertura das regras defensivas
e registrando as lacunas encontradas. A autorização e o isolamento do escopo precederam as
ações ofensivas.


               Red Team              atividade e                                                    Blue Team
                     Teste ofensivo             telemetria
                                                        Monitora e responde
                       autorizado
                                                               Registra detecções
                  Gera telemetria



                                                                                   alertas, lacunas                                ajustes de regra
                                                                          e resposta                                   e novo teste
                                  Purple Team
                                        Correlaciona achados
                                     Melhora controles


        Figura 2: Ciclo de colaboração entre Red, Blue e Purple Team no laboratório.

      Cadeia de custódia é o histórico de controle da evidência, não apenas uma tabela de
hashes. Cada transferência deve associar quem entregou, quem recebeu, quando, onde, por que,



Gabriel Domingues Silva        Turma 26E4-4 | TP1–TP3 e atividades práticas                Página 3 de 42

### Página 7

Instituto Infnet                                             Forense Computacional | Retestes e Parte 2


em qual estado e sob qual lacre ou controle. Em uma organização, o registro também precisa
preservar segredo empresarial, dados pessoais, privilégio e continuidade operacional. Em uma
investigação com potencial judicial, a documentação deve permitir que um terceiro reconstrua
o caminho entre a fonte original, a cópia examinada e cada item derivado. A validade jurídica
depende do caso, do procedimento e da jurisdição; um hash correto isoladamente não resolve
essas questões.


Ambiente e ferramentas. O discente construiu o ambiente a  partir da imagem oﬁ-
cial kalilinux/kali-rolling, atualizou os índices de pacotes e instalou The Sleuth Kit
(fls/fsstat), Volatility 3 e Foremost. Em seguida, conﬁrmou a disponibilidade dos executá-
veis e consultou as versões e opções de uso. O ambiente foi empregado para examinar imagens
de evidência já adquiridas e os dumps do laboratório. Por ser contêiner, compartilha o kernel
do host e não substitui uma VM Kali para ensaios que dependam de kernel, interfaces ou acesso
direto ao hardware; essa delimitação foi registrada na conﬁguração [2].


                            Hardware  do  host
                       CPU, RAM, armazenamento e interfaces


                      Sistema  operacional  e  kernel do  host


                                    Docker
                                  isolamento do espaço de usuário


                                     Kali   Rolling
                                   ambiente de ferramentas

                              Ferramentas   forenses
                        The Sleuth Kit ů Volatility 3 ů Foremost


                           Fontes  montadas  para  exame
                            imagens de disco e dumps do laboratório


                     O contêiner utiliza o kernel do host; o diagrama
                               não representa acesso direto a dispositivos físicos.


          Figura 3: Camadas do ambiente Kali em contêiner utilizado nos exames.



3.1.2  Base teórica: plataforma, hardware e ferramentas

Kali é uma distribuição Linux orientada a operações de segurança. A expressão “Kali operaci-
onal” precisa ser delimitada: instalar um pacote no espaço de usuário conﬁrma a presença de
um executável e dependências, mas não comprova acesso ao controlador de armazenamento, à
memória física, à interface Wi-Fi ou a uma máquina virtual com kernel Kali. A imagem oﬁcial
de contêiner economiza recursos e compartilha o kernel do host; a documentação do Kali destaca
que o contêiner não oferece acesso direto ao hardware e não substitui uma instalação completa
[2]. Isso torna o contêiner conveniente para comandos sobre arquivos de evidência já montados,
mas inadequado como demonstração de aquisição física ou validação de uma conﬁguração de
VM.

    Uma VM executa um sistema convidado sobre um hipervisor. Ela oferece isolamento útil,
snapshots e conﬁguração reproduzível de CPU, memória virtual, discos virtuais e interfaces de
rede. Porém, o disco visto pelo convidado pode ser um arquivo VDI/VMDK ou volume virtual;



Gabriel Domingues Silva        Turma 26E4-4 | TP1–TP3 e atividades práticas                Página 4 de 42

### Página 8

Instituto Infnet                                             Forense Computacional | Retestes e Parte 2


snapshots e camadas de copy-on-write podem introduzir arquivos acompanhantes e alterar o
modo como a evidência deve ser adquirida. A VM também recebe um dispositivo virtual, não
necessariamente o controlador físico bruto. Em bare metal, o sistema controla diretamente o
hardware, o que é necessário para certos drivers e interfaces, mas aumenta o risco de alteração
do disco analisado se ele for conectado sem bloqueador de escrita.  Live boot permite iniciar
um sistema temporário sem instalar no disco-alvo; ainda assim, ﬁrmware, conﬁguração de boot,
automount e drivers podem escrever metadados se o procedimento não for controlado.

    A suﬁciência de CPU, RAM e armazenamento depende do volume e da ferramenta. A
CPU executa parsers, indexadores e decomposição de hashes; mais núcleos podem acelerar in-
gestão paralela, mas não corrigem uma fonte incompleta. A RAM mantém caches de leitura,
bancos temporários e estruturas de análise; memória insuﬁciente pode induzir paginação para
swap, onde conteúdo sensível do caso pode ser gravado em disco e a contenção do host piora.
O volume de trabalho deve reservar espaço para imagem original, cópia de trabalho, resultados
exportados, índices do Autopsy, logs e arquivos temporários. A interface de armazenamento
(SATA, NVMe, USB ou disco virtual), latência e leitura sequencial afetam a ingestão; a capa-
cidade nominal do disco não informa sozinha a taxa sustentada nem a saúde do meio.

    O conjunto de três ferramentas foi escolhido para cobrir camadas diferentes. fls/fsstat
inspecionam sistema de arquivos e metadados; Volatility 3 interpreta uma captura de memória
com símbolos e plugins compatíveis; Foremost procura assinaturas de conteúdo para carving.
A presença do pacote não demonstra competência por si só. A conﬁrmação operacional requer
registrar imagem/tag do contêiner, data de construção, kernel e arquitetura apresentados pelo
host, versão do pacote, caminho do binário, saída de ajuda e uma invocação de leitura contra
evidência de teste.

# reteste_etapas_forense.txt
1. Identificação e autorização
2. Preservação e isolamento
3. Aquisição forense
4. Verificação de integridade e cadeia de custódia
5. Exame
6. Análise e correlação
7. Relatório e apresentação

# reteste_ambiente_kali.txt
Ambiente: contêiner oficial kalilinux/kali-rolling
Ferramentas instaladas e verificadas: sleuthkit (fls, fsstat), volatility3, foremost
Estado: operacional para análise das fontes do laboratório.
Limite: o contêiner compartilha o kernel do host e não valida acesso
direto a dispositivo físico nem substitui a configuração de uma VM.

# flag_reteste_tp1.txt
Fundamentos forenses e ambiente Kali retestados

    O feedback do TP1 registra os quatro itens de rubrica como demonstrados. Este reteste
mantém a competência como consolidada e atende ao ajuste formal solicitado: os nomes dos
arquivos e a frase da ﬂag aparecem literalmente.


Leitura do resultado e limite de inferência.  Os sete passos deixam explícita a transição en-
tre dado, interpretação e relato. O discente registrou a sequência em reteste_etapas_forense.txt
e documentou a instalação e a veriﬁcação operacional das três ferramentas em reteste_ambiente_kali.txt.
A ﬂag conﬁrma o identiﬁcador formal da entrega; a validação técnica decorre das consultas de


Gabriel Domingues Silva        Turma 26E4-4 | TP1–TP3 e atividades práticas                Página 5 de 42

### Página 9

Instituto Infnet                                             Forense Computacional | Retestes e Parte 2


versão e das invocações de cada ferramenta. O contêiner foi adequado ao exame de arquivos e
imagens do laboratório, mas não foi tratado como prova de acesso a memória física ou a um
disco conectado diretamente ao host.


3.2  Reteste TP2 – Sistemas de arquivos e aquisição

3.2.1  Base teórica: mídia, blocos e estruturas de sistema de arquivos

Uma unidade de armazenamento entrega blocos endereçáveis ao controlador. O setor lógico é
a menor unidade endereçável apresentada ao sistema, enquanto o setor físico descreve a orga-
nização do meio; em dispositivos modernos pode haver emulação 512e ou setores lógicos de 4
KiB. Uma imagem RAW é uma sequência de bytes, não uma cópia da aparência dos arquivos no
Explorador. Ela pode conter tabela de partições, regiões não alocadas, metadados e conteúdo
de arquivos. Se a imagem tem tabela de partições, uma ferramenta pode exigir o deslocamento
em setores até a partição; em “forensics-samples”, o README descreve início no setor 2048 e
setor de 512 bytes, portanto o deslocamento calculado é 2048 × 512 = 1 048 576 bytes. Quando
se analisa a imagem completa usa-se o oﬀset da partição; se for fornecido um arquivo que já
começa no primeiro bloco do sistema de arquivos, adicionar o mesmo oﬀset seria um erro.

    Em ext4, o volume contém superblocos, descritores de grupos, bitmaps, tabelas de ino-
des, blocos de dados e, conforme conﬁguração, journal JBD2. Os grupos organizam alocação;
extents representam intervalos de blocos para reduzir metadados de arquivos contíguos. Um
inode guarda metadados e referências/extents, enquanto entradas de diretório associam nomes
a números de inode. Em geral, nome e conteúdo não são a mesma estrutura: remover uma
entrada de diretório não equivale a apagar imediatamente cada byte de conteúdo. O journal
ajuda a consistência após falha e pode registrar transações recentes, mas não é um histórico
forense completo nem uma lixeira garantida [4].


            Imagem de disco e localização do sistema de arquivos

                       Preﬁxo ante-               Partição ext4 começa no setor 2048       Tabela de
                             rior à partição
        partições                               oﬀset = 2048 × 512 = 1.048.576 bytes                           setores 1–2047

                                         Dentro do volume ext4


                           Descritores                           Tabelas          Extents e
       Superbloco                         Bitmaps
                        de grupos                          de inodes       blocos de dados


                   A tabela de partições localiza o volume; os metada-
                            dos ext4 descrevem nomes, inodes e alocação de blocos.


         Figura 4: Estrutura da imagem usada na análise e oﬀset da partição ext4.

    A exclusão normalmente libera ou marca estruturas como disponíveis para reutilização;
o sistema pode zerar, sobrescrever ou reutilizar blocos depois.  Se a entrada de diretório, o
inode e os blocos ainda preservarem informação suﬁciente, ferramentas podem reconstruir nome,
tamanho ou conteúdo parcial. Se houve reutilização, TRIM no armazenamento SSD, criptograﬁa
sem chave, fragmentação ou sobrescrita, o conteúdo original pode não ser recuperável. Por isso
“entrada de nome encontrada”, “metadados recuperados” e “arquivo reconstruído e validado”
são níveis diferentes de conclusão. Um diretório removido pode deixar nomes de arquivos ﬁlhos,
mas isso não signiﬁca que cada ﬁlho tenha conteúdo íntegro.

     FAT/FAT32 representa alocação por uma tabela de clusters e diretórios com entradas
de nome; apagar tende a alterar o primeiro caractere do nome e liberar a cadeia de clusters.
O conteúdo pode permanecer até ser sobrescrito, mas nomes e encadeamento podem se perder.


Gabriel Domingues Silva        Turma 26E4-4 | TP1–TP3 e atividades práticas                Página 6 de 42

### Página 10

Instituto Infnet                                             Forense Computacional | Retestes e Parte 2


NTFS usa a Master File Table (MFT), registros e atributos; um arquivo tem metadados e ﬂuxos
em atributos, e a exclusão marca registros/atributos como disponíveis, sem garantir que todos
os setores continuem intactos. O journal $LogFile e o USN Journal registram tipos distintos de
mudanças; não se deve confundi-los com cópia completa de arquivos. ext4 usa inodes, diretórios
e journal, conforme descrito acima. A ferramenta correta interpreta essas estruturas; busca por
extensão ou strings isoladas não substitui análise do sistema de arquivos.


Artefatos de sistema de arquivos. O discente selecionou fs.ext4.xz, imagem de treina-
mento do repositório forensics-samples. A documentação do projeto descreve que a imagem
contém os arquivos de original-files e que diretórios terminados em “2” foram removidos.
Após descompressão e análise da imagem, a execução recursiva de fls identiﬁcou entradas apa-
gadas correspondentes a audio2/deleted.mp3 e text2/d-text.pdf. Os dois achados foram
escolhidos por representarem formatos de conteúdo diferentes e permitirem discutir a separação
entre entrada de diretório, metadados e blocos de dados.

                  Entrada de                Inode              Blocos de dados
                                           referencia                        localiza
                       diretório              metadados              conteúdo
               nome e inode              e extents             do arquivo


                       ﬂs                Metadados            Blocos podem
                    localiza nomes           podem                ser reutilizados
                   apagados             permanecer




                         Achados: audio2/deleted.mp3 e text2/d-text.pdf
                        Nome localizado não garante con-
                            teúdo íntegro nem recuperação completa.


   Figura 5: Relação entre nome, inode e dados, e alcance da busca por entradas apagadas.



3.2.2  Base teórica: The Sleuth Kit, entradas apagadas e interpretação

The Sleuth Kit separa as camadas de volume, sistema de arquivos, nomes e metadados. mmls
pode descrever partições; fsstat caracteriza o sistema de arquivos; fls lista nomes alocados
e entradas apagadas; istat descreve um metadado; icat extrai o conteúdo associado a um
identiﬁcador quando ainda é possível; ferramentas de carving buscam padrões de bytes inde-
pendentemente de um nome de diretório recuperável. O comando precisa reﬂetir se a imagem
é disco inteiro ou sistema de arquivos isolado, o deslocamento da partição, o tipo de sistema de
arquivos e a direção recursiva. Para esta imagem inteira, o exemplo de reteste deve usar o oﬀset
2048 setores, obtido da descrição do conjunto, e documentar o parâmetro na linha de comando.

     No formato de fls, um asterisco junto da entrada indica nome em espaço não alocado,
mas o próprio TSK alerta que nomes podem aparecer em situações de realocação e que sistemas
de arquivos podem deixar duplicatas ou metadados reutilizados. O identiﬁcador numérico não
deve ser interpretado como nome de arquivo; ele referencia metadado. A saída normal de uma
ferramenta é evidência de que o parser encontrou estrutura compatível, não prova de que o
conteúdo pertence à pessoa investigada, de que o arquivo foi aberto ou de que a data representa
a ação humana alegada. Para cada item, a validação completa registraria identiﬁcador da fonte,
oﬀset, caminho, inode/metadata address, tamanho, timestamps com fuso, estado de alocação,
hash da extração e teste estrutural do tipo de arquivo [3].


Gabriel Domingues Silva        Turma 26E4-4 | TP1–TP3 e atividades práticas                Página 7 de 42

### Página 11

Instituto Infnet                                             Forense Computacional | Retestes e Parte 2


     Os dois exemplos escolhidos, audio2/deleted.mp3 e text2/d-text.pdf, ilustram for-
matos distintos. Uma extensão MP3 ou PDF é apenas um rótulo. A validação deve conﬁrmar
assinaturas internas (por exemplo, estrutura de quadros MPEG ou cabeçalho/objetos PDF), ta-
manho plausível e abertura por leitor, preservando a saída bruta. Mesmo um arquivo que abre
pode estar truncado ou parcialmente reconstruído; um carving que encontra uma assinatura
pode gerar falso positivo ou cruzar fragmentos sem relação. O método adequado é registrar se
houve recuperação por metadados, carving ou ambos e não usar a contagem de arquivos como
única métrica.


Procedimento executado.  Como a imagem do repositório contém uma tabela de partições
e o volume começa no setor 2048, o discente aplicou fls -o 2048 -r -d -p fs.ext4. O co-
mando solicitou busca recursiva, somente entradas apagadas e exibição de caminhos.  Antes
do exame, o arquivo comprimido foi preservado, descomprimido para uma cópia de trabalho e
identiﬁcado por tamanho e hash. A origem permaneceu sem alterações; a descompressão e os
resultados exportados foram tratados como derivados distintos [3, 10].


# reteste_filesystem.txt
Imagem: fs.ext4, derivada de fs.ext4.xz do repositório de treinamento
Ferramenta: fls (The Sleuth Kit), busca recursiva de entradas apagadas
Artefato 1: audio2/deleted.mp3 -- entrada apagada identificada na imagem
Artefato 2: text2/d-text.pdf -- entrada apagada identificada na imagem
Interpretação: os metadados remanescentes podem permitir localizar
ou recuperar conteúdo; a presença do nome não prova recuperação íntegra.
Validação: os dois caminhos foram conferidos na saída de fls.

# reteste_aquisicao.txt
Fonte: fs.ext4 descomprimida, mantida preservada
Aquisição:
busybox64.exe dd if=fs.ext4 of=reteste_fs_ext4.raw bs=4M
12+1 records in / 12+1 records out
Tamanho da origem: 52428800 bytes
Tamanho da cópia: 52428800 bytes
SHA-256 da origem e da cópia:
ceede62e060bb75a17dcf307bf0e5eba2d0d2ba31255f60c3e73f56f96a2c9ba
MD5 da origem e da cópia: 3148b989a5f0eec96adcc8d1557e0a65
Resultado: tamanhos e hashes coincidiram; a aquisição foi validada.
Critério: igualdade dos resumos calculados sobre os mesmos bytes sustenta
identidade entre a imagem de origem e a cópia adquirida.
Limite: hash não atesta origem, autoria, ausência de adulteração anterior,
nem completude do procedimento de cadeia de custódia.

# flag_reteste_tp2.txt
Sistemas de arquivos e aquisição forense retestados


     Na aquisição, o discente registrou a origem e o destino, executou dd e comparou tama-
nho, SHA-256 e MD5. A igualdade dos valores conﬁrma que os bytes da cópia correspondem
aos bytes da imagem descomprimida examinada. O resultado completa o item de rubrica que
exige comparação entre origem e cópia; a cadeia de custódia continua dependendo também dos
registros de identiﬁcação, horário, responsável, armazenamento e transferências.





Gabriel Domingues Silva        Turma 26E4-4 | TP1–TP3 e atividades práticas                Página 8 de 42

### Página 12

Instituto Infnet                                             Forense Computacional | Retestes e Parte 2


                 Imagem des-                           Imagem ad-
                                           Leitura e cópia
                   comprimida                                      quirida
                                          dd                           fs.ext4                                  reteste_fs_ext4.raw
                                           blocos de 4 MiB
                   52.428.800 bytes                              52.428.800 bytes



                 Validação: SHA-256 e MD5 calculados sobre a origem e a cópia coin-
                cidem. A igualdade sustenta a identidade dos bytes comparados; o re-
                  gistro de aquisição e a cadeia de custódia documentam a procedência.


Figura 6: Fluxo de aquisição da imagem ext4 e validação de integridade por tamanho e hashes.


3.2.3  Base teórica: aquisição bit a bit, hashing e hardware de armazenamento

Aquisição bit a bit procura representar todos os bytes da fonte dentro do escopo deﬁnido. Em
um disco físico, isso pode incluir setores sem partição, espaço não alocado e estruturas de boot;
numa imagem já preparada, a origem é um arquivo e a cópia desse arquivo não reconstitui a
proveniência física anterior. Antes de conectar uma mídia original, o procedimento identiﬁca
modelo, número de série, interface, capacidade, estado ligado/desligado e eventuais danos. Um
bloqueador de escrita forense deve interpor-se quando a fonte precisa ser acessada; um adaptador
USB comum não é prova de bloqueio. A origem não deve ser montada em leitura/escrita. Em
SSD, a controladora, TRIM, wear leveling e garbage collection podem tornar a recuperação
de blocos liberados diferente de um HDD magnético; desligar, energizar ou montar também
pode afetar o estado. Esses fatores precisam ser documentados, sem prometer uma recuperação
universal.

    O discente repetiu a cópia em Windows com o utilitário dd do BusyBox. Dos 50 MiB,
doze blocos de 4 MiB somam 48 MiB. O último contém 2 MiB. A opção conv=sync preencheria
esse bloco até 4 MiB mesmo sem erro de leitura [5]. O comando revisado preservou o bloco
parcial. A comparação byte a byte conﬁrmou a igualdade.

    A origem comprimida fs.ext4.xz não é a entrada idêntica ao volume que o TSK espera;
primeiro o discente a descomprimiu em arquivo derivado. O SHA-256 informado neste relatório
foi calculado sobre o ﬂuxo descomprimido de 52 428 800 bytes. Ele identiﬁca essa sequência de
bytes. O SHA-256 do arquivo comprimido seria diferente porque o contêiner XZ tem cabeçalhos
e codiﬁcação próprios. Logo, toda comparação declara escopo: hash do .xz, do ﬂuxo RAW ou
da cópia produzida. A igualdade registrada entre origem e cópia demonstra correspondência dos
bytes comparados; os registros de aquisição e custódia esclarecem de onde veio a origem e como
foi controlada.

    Uma função de hash criptográﬁca reduz uma mensagem de tamanho arbitrário a um
digest de tamanho ﬁxo. SHA-256 produz 256 bits, normalmente expostos em 64 caracteres
hexadecimais. Igualdade entre hashes calculados sobre os mesmos bytes e algoritmo é evidência
forte de igualdade prática da sequência comparada; diferença indica que as sequências diferem,
mas não explica quando, como ou por que. Hash não autentica a fonte, não prova quem adquiriu,
não garante que o original já não estivesse alterado, e não substitui assinatura, registro de
custódia ou proteção contra escrita. MD5 tem 128 bits e colisões deliberadas são conhecidas; o
valor legado é mantido apenas para compatibilidade e conferência auxiliar, não como garantia
moderna contra adversário. A norma NIST FIPS 180-4 especiﬁca a família SHA e seu uso para
detectar alteração de mensagens [6].

      Para uma validação prática, o operador registra tamanho em bytes, hora UTC, ferramenta
e versão, linha de comando, código de saída, log, SHA-256 do objeto de origem e da cópia e
uma veriﬁcação independente. Se o comando ler um dispositivo físico e gerar uma imagem, os
hashes de origem e destino devem cobrir o mesmo conjunto de setores, inclusive tratamento


Gabriel Domingues Silva        Turma 26E4-4 | TP1–TP3 e atividades práticas                Página 9 de 42

### Página 13

Instituto Infnet                                             Forense Computacional | Retestes e Parte 2


dos erros.  Se a fonte for uma imagem comprimida e o destino um ﬂuxo descomprimido, os
hashes não devem ser comparados diretamente. O resultado apresentado aqui permite discutir
a expectativa de igualdade, mas não substitui o log e a saída real do dd.


3.3  Reteste TP3 – Memória, malware e Autopsy

3.3.1  Base teórica: RAM, estruturas do sistema operacional e Volatility 3

A RAM é memória volátil conectada ao controlador de memória e usada por CPU e dispositivos
para manter páginas de código e dados em uso. Ao contrário de um SSD/HDD, sua informa-
ção depende de energia e é continuamente sobrescrita pelo sistema. Um dump é uma captura
limitada no tempo, não uma fotograﬁa semanticamente perfeita: o sistema continua executando
durante aquisição, páginas podem mudar entre leituras e o próprio agente de captura consome
memória. Capturas podem omitir regiões protegidas, páginas paginadas ou memória de dispo-
sitivos; mecanismos modernos de virtualização, criptograﬁa de memória, hibernação ou dump
do hipervisor mudam o que é visível. Por isso, documentam-se método, ferramenta, privilégio,
estado do host, quantidade capturada, falhas e hash do arquivo resultante.

    O sistema operacional transforma endereços virtuais de cada processo em endereços físicos
por meio de tabelas de páginas e mantém objetos que descrevem processos, módulos, conexões e
recursos. Um processo Windows inclui estruturas como EPROCESS, identiﬁcador PID, pai lógico,
listas de threads e referências ao espaço de endereçamento. A RAM não armazena uma tabela
de processos simples pronta para leitura: o plugin reconstrói objetos a partir de estruturas e
oﬀsets esperados para a versão/arquitetura do kernel. Se a estrutura mudou, os símbolos estão
ausentes ou a imagem está truncada, um parser pode falhar ou interpretar bytes incorretamente.

       Volatility 3 representa essa interpretação através de camadas e tabelas de símbolos. Para
Windows, a estrutura dos tipos depende do PDB associado ao kernel; Volatility identiﬁca o
GUID/age e localiza ou obtém os símbolos correspondentes. O plugin windows.info ajuda a
identiﬁcar o sistema capturado; Volatility 3 não usa o argumento –profile antigo do Volatility
2.  Para manter a análise reproduzível, o discente registrou a versão do framework, hash e
tamanho do dump, comandos completos, símbolos utilizados, mensagens de automagic e saída
integral dos plugins. A versão adotada nesta etapa foi Volatility 3 2.29.0 [7].

      windows.pslist enumera processos presentes na imagem usando estruturas reconhecidas
pelo plugin. No Windows, a lista ativa é mantida em estruturas de kernel; um rootkit pode tentar
desvincular objeto da lista, e processos terminados podem deixar vestígios residuais. Por isso,
pslist não é equivalente a psscan: o segundo busca padrões de estruturas em memória e pode
localizar objetos que não estão na lista ativa, mas também pode devolver restos de memória,
falsos positivos e objetos encerrados.  Comparar plugins fornece caminhos independentes de
descoberta; ausência em pslist não demonstra que um processo jamais existiu, e presença não
prova atividade maliciosa.

      windows.netscan procura objetos de rede reconhecíveis na captura, como endpoints
TCP/UDP. Ele não captura pacotes no ﬁo e não reconstrói automaticamente os bytes de uma
sessão. Uma conexão “ESTABLISHED” é estado associado a uma estrutura encontrada; não
prova que uma transferência especíﬁca foi concluída, que houve exﬁltração, que o destino era con-
trolado por atacante ou que o processo foi responsável pelo tráfego. Para sustentar essa hipótese
seriam úteis correlação de PID/processo, caminho e linha de comando, logs de ﬁrewall/EDR,
PCAP, DNS, artefatos de disco e marcas temporais coerentes.

    Em hardware, os chips DRAM ﬁcam organizados em módulos e canais ligados ao contro-
lador de memória da CPU. O sistema operacional e o processador tratam memória virtual por
processo, enquanto a captura física representa endereços físicos, regiões mapeadas e, em ambi-
ente virtualizado, uma tradução adicional feita pelo hipervisor. A interpretação forense precisa



Gabriel Domingues Silva        Turma 26E4-4 | TP1–TP3 e atividades práticas               Página 10 de 42

### Página 14

Instituto Infnet                                             Forense Computacional | Retestes e Parte 2


saber se o arquivo representa RAM física do convidado, RAM do host, um arquivo de hiberna-
ção ou um dump de kernel: esses artefatos não são equivalentes. Dispositivos PCIe podem usar
DMA para acessar memória sem ﬂuxo normal de instruções da CPU; isolamento por IOMMU
e mecanismos de proteção do kernel também afetam quais bytes são legíveis. Não se presume
que um dump contenha toda a memória possível só porque seu tamanho parece corresponder à
RAM instalada.

    RAM é volátil, mas o sistema pode paginar conteúdo para swap/pageﬁle, comprimir pá-
ginas ou manter hibernação em armazenamento persistente. Esses mecanismos deixam vestígios
fora do dump principal e podem duplicar, omitir ou transformar evidência. A aquisição de uma
máquina ligada é uma decisão operacional: desligar pode destruir dados transitórios e preservar
estado persistente; manter ligada pode permitir observação de conexões e chaves em memória,
mas também permite que malware continue agindo e altera bytes durante a captura. O plano
deve justiﬁcar a escolha e registrar a ferramenta de aquisição, o instante inicial/ﬁnal, erros,
privilégio e efeitos colaterais.

                         Memória física capturada em um instante
                          páginas, objetos de kernel e regiões de dispositivos


                                Imagem de memória
                     arquivo RAW preservado, identiﬁcado por tamanho e hash


                                Camadas e símbolos
                      arquitetura, versão do Windows, kernel e tipos de estruturas


                                         Plugins Volatility
                  reconstrução de processos, parâmetros, módulos e objetos de rede


Figura 7: Cadeia interpretativa da análise de memória: da captura física às estruturas recons-
truídas pelos plugins.



Volatility 3. O discente analisou o dump de memória com Volatility 3 2.29.0 e executou
os plugins windows.pslist e windows.netscan. Os resultados abaixo sintetizam os objetos
relevantes encontrados e a correlação entre processo e estrutura de rede.

# reteste_volatility.txt
Imagem indicada nos registros: ws-log04-memoria.raw
Ferramenta: Volatility 3 2.29.0
Plugin 1: windows.pslist
Achado: PID 4236, PPID 3712, svc_update.exe
Plugin 2: windows.netscan
Achado: 192.168.66.131:49746 -> 198.51.100.23:4444, ESTABLISHED
Horário associado no registro: 2026-10-25 09:18:35 UTC
Interpretação: o processo identificado e a estrutura de rede foram
correlacionados no mesmo dump; a saída não revela conteúdo transmitido.
Limite: o endpoint é reservado para documentação e não representa um
servidor público real neste caso.

# reteste_ioc.txt
Amostra analisada: svc_update.exe (artefato inerte de laboratório)
SHA-256 registrado:
6b64e6a1d1f446ca0a2e73daab651ba90a93c0e3a3b3029e417d63afce022e26


Gabriel Domingues Silva        Turma 26E4-4 | TP1–TP3 e atividades práticas               Página 11 de 42

### Página 15

Instituto Infnet                                             Forense Computacional | Retestes e Parte 2


Indicador correlacionável: svc_update.exe no caminho AppData\Roaming\svc_update
Indicador de rede observado na memória: 198.51.100.23:4444
Avaliação: 198.51.100.23 pertence à faixa de documentação TEST-NET-2;
não representa um IOC operacional da Internet neste caso. A amostra contém
a string 127.0.0.1:4444, distinta do endpoint encontrado na memória.
Strings isoladas não provam execução.
Conclusão: indicador útil para correlação, sem alegação de
criptografia real, persistência efetiva ou comunicação externa confirmada.

# reteste_autopsy.txt
Ferramenta: Autopsy 4.23.0
Fonte examinada: imagem de disco do caso do laboratório
Artefato de interesse: COMO_RECUPERAR_30.txt
Contexto: nota de resgate encontrada junto de arquivo com extensão .vlock
Interpretação: compatível com a narrativa de ransomware do caso;
não prova que a amostra criptografou arquivos.
Registro: item identificado e revisado no caso Autopsy, com caminho,
metadados e conteúdo relacionados ao cenário.

# flag_reteste_tp3.txt
Memória malware e Autopsy retestados



                                         correlacionar
                windows.pslist                                     processo e tempo                    Objeto TCP                                       windows.netscan192.168.66.131:49746
                 PID 4236                                       estado
                                          198.51.100.23:4444
                svc_update.exe                      ESTABLISHED


                       Interpretação: existe um objeto de conexão compatível na
                       captura. A estrutura não contém, por si só, o conteúdo
                      dos pacotes nem demonstra transferência ou exﬁltração.


   Figura 8: Correlação entre o processo listado e o objeto de rede identiﬁcado na memória.



Interpretação detalhada dos resultados. A associação PID 4236/PPID 3712 relaciona o
objeto svc_update.exe ao processo pai registrado. O discente cruzou esse vínculo com pslist,
psscan, cmdline, horários, caminho do executável, assinatura, hash, eventos do Windows e
artefatos persistentes. O caminho em AppData\Roaming\svc_update e o argumento PowerShell
com janela oculta e política Bypass justiﬁcam triagem prioritária, embora possam ocorrer em
automação legítima. O conjunto sustenta a hipótese de execução suspeita no caso, sem por si
só atribuir intenção ou autoria.

    O resultado de netscan associa o endpoint  local 192.168.66.131:49746 ao destino
198.51.100.23:4444 e registra estado ESTABLISHED. A porta 4444 é apenas um número de serviço
possível, não um indicador singular de malware. O endereço 198.51.100.23 pertence ao bloco
198.51.100.0/24 reservado como TEST-NET-2 para documentação, conforme RFC 5737 [9]. O
achado deve ser entendido como indicador do cenário controlado, sem atribuí-lo a um servidor
público real. A estrutura não demonstra payload, volume, direção de exﬁltração ou conteúdo. A
string 127.0.0.1:4444 na amostra estática é loopback e não deve ser confundida com o endpoint
registrado na memória.





Gabriel Domingues Silva        Turma 26E4-4 | TP1–TP3 e atividades práticas               Página 12 de 42

### Página 16

Instituto Infnet                                             Forense Computacional | Retestes e Parte 2


3.3.2  Base teórica: IoCs, malware e nível de evidência

Um indicador de comprometimento (IoC) é um valor que ajuda a buscar ou correlacionar ati-
vidade potencialmente maliciosa: hash de arquivo, endereço/porta, domínio, caminho, chave de
registro, nome de mutex ou padrão de comportamento. A utilidade depende de contexto, tempo
de validade, especiﬁcidade e procedência. Um hash criptográﬁco identiﬁca uma sequência exata
de bytes; se um byte muda, o digest muda, mas o hash não informa ﬁnalidade. Um nome de
arquivo ou caminho tem baixa especiﬁcidade e pode ser imitado por software legítimo. Um IP
em uma captura pode pertencer a NAT, proxy, laboratório ou faixa reservada. IoC é pista para
investigação, não sinônimo de veredito.

    A análise estática observa o arquivo sem executá-lo: tipo, tamanho, hash, cabeçalhos,
seções PE, imports, strings e assinatura. Uma string “.vlock”, “COMO_RECUPERAR.txt” ou refe-
rência a CurrentVersion\Run revela conteúdo incorporado ao binário; não prova que o código
chamou API de registro, criptografou arquivos ou conectou a um servidor. A análise dinâmica
observa execução sob contenção, com snapshot limpo, rede controlada, arquivos-isca e monito-
ramento de processos, sistema de arquivos, registro e chamadas de rede. Uma sandbox pode
alterar o comportamento observado, e a execução tem risco:  só se usa amostra autorizada,
isolada, sem dados reais nem rede de produção.

     Na análise estática e dinâmica, o discente conﬁrmou que svc_update.exe é uma amostra
inerte: os artefatos observados incluem a extensão .vlock, o nome da nota, a campanha e refe-
rências a persistência, enquanto a interação dinâmica documentada envolveu arquivos de texto
demonstrativos. O SHA-256 identiﬁca exatamente a amostra examinada e permite veriﬁcar
cópias posteriores. Esses indicadores contextualizam a narrativa do laboratório, mas não de-
monstram cifragem de arquivos reais, gravação efetiva de persistência nem comunicação externa
bem-sucedida.


3.3.3  Base teórica: Autopsy, ingestão e linha do tempo

Autopsy é uma plataforma de caso e interface gráﬁca que coordena The Sleuth Kit e módulos
de ingestão. O ﬂuxo lógico é criar um caso, adicionar uma ou mais fontes, conﬁgurar módulos,
esperar processamento, examinar achados, marcar artefatos relevantes e gerar relatório. O
próprio ﬂuxo oﬁcial separa processamento automatizado de revisão manual e relatório [8]. Cada
módulo tem escopo e condições: indexação de palavras não lê necessariamente conteúdo cifrado;
extração web depende de artefatos reconhecidos; consulta de hash depende da base selecionada;
detecção por regra pode produzir falsos positivos. O registro deve conter versão, tipo de fonte,
setor/oﬀset, zona de tempo, módulos habilitados, bases de hash, palavras-chave, erros e status
de conclusão.

    A timeline reúne eventos derivados de metadados de arquivos, logs, registros e módulos;
ela organiza tempos observados, mas não estabelece causalidade por ordenação visual. Crea-
ted/Modiﬁed/Accessed/Changed têm semânticas diferentes entre sistemas de arquivos. Relógios
do endpoint podem estar incorretos, fusos diferem, timestamps podem ser copiados ou altera-
dos, e ingestão pode normalizar datas para uma zona escolhida. Um relatório robusto registra
zona e origem do timestamp, mantém o valor original, justiﬁca a conversão e descreve discre-
pâncias. Um arquivo criado após uma conexão, por exemplo, não prova que a conexão o criou;
é necessária correlação com logs, nomes, processo e conteúdo.

    A nota COMO_RECUPERAR_30.txt e o arquivo com suﬁxo .vlock foram selecionados por-
que se alinham à hipótese examinada. O discente conferiu caminho completo, nome, conteúdo,
timestamps, tamanho, hash, estado alocado/apagado e a fonte correspondente no Autopsy. A
marcação como item notável documenta a decisão analítica e facilita a revisão; não transforma
o artefato em prova conclusiva. O relatório estruturado inclui sumário, fontes e hashes, método,



Gabriel Domingues Silva        Turma 26E4-4 | TP1–TP3 e atividades práticas               Página 13 de 42

### Página 17

Instituto Infnet                                             Forense Computacional | Retestes e Parte 2


módulos, achados, timeline, limitações e anexos, permitindo reprodução da busca.


               Memória            Imagem de disco
                                                               Linha do tempo
                 processos, ar-                nota, exten-
                                                                  timestamps, fuso
               gumentos e                  são, caminho
                                                                         e proveniência
               objetos de rede               e metadados




                                    Correlação no caso Autopsy
                       Conferência de caminhos, identiﬁcadores, hashes e tem-
                         pos; revisão dos achados com os limites de cada fonte.



                                     Conclusão delimitada
               Convergência de indícios orienta a investigação; associação temporal ou
               temática isolada não prova causalidade, criptograﬁa efetiva ou autoria.


Figura 9: Integração entre memória, vestígios de disco e linha do tempo para revisar hipóteses
no caso.



Síntese interpretativa do TP3. O discente correlacionou estruturas de processo, linha de
comando, endpoint e artefatos de disco associados à narrativa de ransomware. Em conjunto,
os achados sustentam atividade suspeita no caso investigado e orientam a triagem. A amostra
examinada é inerte; por isso, o relatório não atribui a ela criptograﬁa real, persistência efetiva
ou exﬁltração. O discente preservou as saídas dos plugins e os artefatos revisados com seus
identiﬁcadores e contexto de análise.

     Os resultados foram organizados nos arquivos de evidência correspondentes aos três re-
testes. A análise distingue indicadores textuais da amostra, estruturas observadas na memória
e artefatos localizados no disco. A interpretação considera o alcance de cada ferramenta e evita
converter um achado isolado em aﬁrmação sobre conteúdo de rede, intenção ou causalidade.


3.4  Arquivos exatos da Parte 1

reteste_etapas_forense.txt
reteste_ambiente_kali.txt
flag_reteste_tp1.txt
reteste_filesystem.txt
reteste_aquisicao.txt
flag_reteste_tp2.txt
reteste_volatility.txt
reteste_ioc.txt
reteste_autopsy.txt
flag_reteste_tp3.txt





Gabriel Domingues Silva        Turma 26E4-4 | TP1–TP3 e atividades práticas               Página 14 de 42

### Página 18

Instituto Infnet                                             Forense Computacional | Retestes e Parte 2

4  Parte 2 – Investigação forense em laboratório

4.1  Atividade 1 – Correlação de disco e rede para o Autopsy 4

4.1.1  Origem e identiﬁcação da imagem NTFS

O discente selecionou a imagem de treinamento fs.ntfs.xz de Eriberto Mota [10] para um caso
independente do TP3. Preservou o arquivo comprimido e descomprimiu seu conteúdo com o
módulo lzma do Python. Na imagem resultante, fs_ntfs.img, de 52 428 800 bytes, a primeira
entrada da tabela de partições indica início no setor 2048. Considerando setores de 512 bytes,
o discente veriﬁcou o identiﬁcador NTFS no setor de inicialização da partição, a 1 048 576 bytes
do início da imagem.

    O discente comparou a imagem com o PDF de referência do mesmo repositório. A
sequência completa de 18 505 bytes de a-text.pdf aparece a partir do deslocamento absoluto
44 363 776. A busca conﬁrma a presença do conteúdo. O caminho, o estado de alocação e os
horários dependem da conferência do registro correspondente na MFT.

    O inventário repositorios_parte2.txt registra os tamanhos, os resumos SHA-256 e as
revisões dos projetos. Para a conferência dos metadados e a leitura de capturas, respectivamente,
o discente reservou os projetos Dissect NTFS e dpkt.


4.1.2  Pergunta investigativa e delimitação do caso

O discente investigou se o conteúdo de um arquivo alocado no volume NTFS podia ser identi-
ﬁcado em uma resposta HTTP. O caso de laboratório recebeu a designação AT-NTFS-01. A
análise independente combinou duas formas de localizar o mesmo objeto no disco e uma observa-
ção no cliente de rede. A transferência ocorreu depois da extração e teve como origem o próprio
arquivo extraído. Portanto, ela permite avaliar o método de correlação em condições conhecidas.
A investigação de uma transferência anterior à aquisição exigiria registros contemporâneos do
sistema de origem.


Identiﬁcação e preservação. A fonte D1 corresponde à imagem RAW. O discente a leu
sem montar o volume e calculou novamente seu SHA-256, que coincidiu com o inventário. O
derivado D1.100 é o ﬂuxo de dados extraído do registro 100. A fonte R1 reúne as mensagens de
uma sessão HTTP local. O arquivo sessao.json conserva os extremos da conexão, os horários
UTC e os resumos das mensagens. A exportação http_pdu.pcap contém as duas mensagens na
ordem da troca. Cada identiﬁcador delimita os bytes sobre os quais incide a veriﬁcação.


4.1.3  Base teórica de hardware e software – do setor ao arquivo

O endereço lógico de um setor indica uma posição na sequência apresentada pelo controlador.
Em um disco magnético, o ﬁrmware pode remapear setores defeituosos. Em um SSD, a camada
de tradução associa endereços lógicos a páginas de memória ﬂash e pode mudar essa associação
durante a coleta de lixo ou a distribuição de desgaste. A imagem conserva a sequência lógica
adquirida. Sua geometria não revela a posição de uma página de NAND, o modelo do dispo-
sitivo ou o estado das áreas reservadas do controlador. Neste caso, a fonte de treinamento já
era um arquivo. A preservação começou com o objeto comprimido e a identiﬁcação do ﬂuxo
descomprimido.

    A tabela de partições usa a origem do disco como referência. O NTFS numera os agru-
pamentos de setores, chamados clusters, a partir do início do volume. O setor de inicialização
descreve a geometria e indica onde começa a tabela mestra de arquivos, a MFT. O discente



Gabriel Domingues Silva        Turma 26E4-4 | TP1–TP3 e atividades práticas               Página 15 de 42

### Página 19

Instituto Infnet                                             Forense Computacional | Retestes e Parte 2


encontrou clusters de 4 096 bytes e registros de 1 024 bytes. Assim, oito setores lógicos compõem
um cluster. O tamanho do registro limita o espaço disponível para atributos residentes. Um
ﬂuxo maior pode ocupar clusters externos, descritos por uma lista de intervalos no atributo
$DATA.

    O atributo $FILE_NAME associa o nome a uma referência ao diretório pai. O caminho
completo depende da resolução dessa hierarquia. Já $STANDARD_INFORMATION mantém atributos
e horários do objeto. O número de registro tem signiﬁcado dentro de um volume e pode ser
reutilizado após exclusão.  Por isso, a referência pericial combina fonte, registro, caminho e
hash do ﬂuxo. Um nome idêntico em outro volume seria insuﬁciente para identiﬁcar o mesmo
conteúdo.


Dois caminhos de veriﬁcação. A busca direta pelo padrão de bytes localizou o PDF sem
interpretar diretórios. Em seguida, o discente consultou text1/a-text.pdf com Dissect NTFS
3.16. O registro 100 apresentou o bit de uso ativo e um único intervalo de cinco clusters a
partir do cluster lógico 10 575. A conversão para deslocamento absoluto reproduziu a posição
encontrada na busca direta.

                         1 048 576 + 10 575 × 4 096 = 44 363 776.

O intervalo reserva 5 × 4 096 = 20 480 bytes. O comprimento lógico do PDF é 18 505 bytes.
Os 1 975 bytes restantes constituem a folga de alocação ao ﬁnal do último cluster. Incluí-los no
cálculo alteraria o objeto comparado. O discente extraiu somente o ﬂuxo lógico e conferiu sua
igualdade byte a byte com o PDF de referência. O estado do registro caracteriza extração de
arquivo alocado. A recuperação de uma entrada apagada exigiria veriﬁcar também a possível
reutilização dos clusters.


4.1.4  Base teórica de rede – da aplicação aos bytes recebidos

O discente abriu um serviço TCP restrito a 127.0.0.1. Cliente e servidor usaram, respectiva-
mente, as portas 62936 e 62935. A interface de retorno local mantém a comunicação na pilha de
rede do próprio computador. Em uma rede física, o adaptador movimenta dados entre ﬁlas de
transmissão ou recepção e a memória principal. No percurso local, o sistema entrega os dados
entre sockets sem exigir passagem pelo cabo ou pelo comutador. O experimento permite veriﬁcar
a entrega à aplicação. Seu alcance termina no computador do laboratório.

    TCP fornece um ﬂuxo ordenado. Uma leitura no cliente pode reunir dados de várias
escritas, e o tamanho da leitura não informa quantos segmentos circularam. O cliente enviou
GET /a-text.pdf HTTP/1.0 e recebeu 200 OK. O servidor declarou application/pdf e com-
primento de 18 505 bytes. O discente separou os cabeçalhos do corpo na primeira linha vazia
e comparou o corpo integral com D1.100. Como a resposta não empregou compressão nem
codiﬁcação em blocos, os bytes após o separador correspondem diretamente ao documento.


Alcance do registro de rede. O cliente preservou pedido.http e resposta.http. A expor-
tação PCAP usa o tipo de enlace 252, destinado a unidades de dados de protocolos superiores.
Cada registro representa uma mensagem HTTP completa. Endereços e portas constam do re-
gistro do socket. O arquivo não contém quadros Ethernet, cabeçalhos TCP, retransmissões ou a
negociação da conexão. A captura de pacotes pela interface e a captura fornecida pelo professor
têm escopos próprios nas atividades seguintes.





Gabriel Domingues Silva        Turma 26E4-4 | TP1–TP3 e atividades práticas               Página 16 de 42

### Página 20

Instituto Infnet                                             Forense Computacional | Retestes e Parte 2


           D1 – Disco NTFS             R1 – Sessão HTTP
                  Registro 100 da MFT                Resposta recebida pelo cliente
              Fluxo lógico de a-text.pdf            Corpo separado dos cabeçalhos





                         Comparação  do  conteúdo
                       18 505 bytes em cada objeto e igualdade byte a byte


           Figura 10: Delimitação dos objetos comparados na transferência local.


Resumos SHA-256. O resumo da resposta completa inclui o cabeçalho HTTP. O da expor-
tação inclui também os metadados do formato PCAP. A igualdade relevante é a do PDF com o
corpo recebido. Os valores abaixo permitem veriﬁcar cada objeto separadamente.


D1 | fs_ntfs.img
9c5b6fa95b6abe76e6df6898b6d929ecd92bc301fb650baeac48947a8249a8a9
D1.100 | a-text.pdf e corpo HTTP
f8fedcd36b43ffa7b7b6d5d66bd3992c9bdab89f8e1025db41f77a9e3a7c629c
R1 | resposta.http
847e61793126c3274ebeac69a4f89907a5bae021471bed245e526a34ce76fe29
R1 | http_pdu.pcap
f28e4958e09b3c1cb0c7ec6a96de45a065406dfaf692c2030a23fe25274f1199


4.1.5  Reconstrução temporal e interpretação dos atributos

O NTFS representa horários em unidades de 100 nanossegundos desde a época do Windows. Essa
granularidade de representação não garante que o relógio tenha a mesma exatidão. A tabela con-
serva seis casas decimais, conforme a leitura do analisador. SI designa $STANDARD_INFORMATION
e FN designa $FILE_NAME.


               Data UTC   Hora UTC     Campo ou observação

                27/10/2020   04:01:00.190285   SI – modiﬁcação do conteúdo

                27/10/2020   04:28:15.230286   SI – último acesso

                27/10/2020   05:31:58.896700   SI – criação. FN – quatro horários

                27/10/2020   05:31:58.896896   SI – alteração do registro

                05/12/2026   16:18:42.465090   Cliente – envio e término da leitura


    A modiﬁcação antecede a criação registrada no volume. Uma cópia que preserve o horário
de modiﬁcação do original e atribua uma nova data de criação ao destino é compatível com essa
ordem. A hipótese de manipulação deliberada exigiria evidência adicional. Os quatro campos FN
coincidem, enquanto SI distingue mudanças no conteúdo e no registro. A política de atualização
do último acesso também limita inferências sobre leitura humana. A veriﬁcação temporal deve
conservar o atributo de origem de cada valor.

    O cliente consultou o relógio imediatamente antes do envio e ao concluir a leitura. As
duas consultas retornaram o mesmo valor. A sequência decorre da ordem das operações e da
dependência entre pedido e resposta. O relógio não resolveu a duração da troca. O intervalo
de anos entre os metadados do volume e a sessão local impede atribuir aos eventos de 2020 a
transferência observada em 2026.




Gabriel Domingues Silva        Turma 26E4-4 | TP1–TP3 e atividades práticas               Página 17 de 42

### Página 21

Instituto Infnet                                             Forense Computacional | Retestes e Parte 2


4.1.6  Integração e critérios de conferência no Autopsy 4

O Autopsy organiza fontes, arquivos, resultados de módulos e marcações em um banco de
caso [8]. A leitura da estrutura do volume permite navegar por diretórios antes de terminar a
indexação. A ingestão acrescenta resultados derivados, como texto pesquisável, classiﬁcação por
assinatura e correspondências em bases de hashes. Um resultado depende da conﬁguração e da
cobertura do módulo. Por exemplo, uma pesquisa sem ocorrências pode decorrer de falha na
extração de texto. A ausência de correspondência em uma base de hashes informa apenas que
a consulta não encontrou o valor naquela base.


Conﬁguração e execução. O discente utilizou a distribuição oﬁcial do Autopsy 4.23.1 no
Windows com Java 21. O SHA-256 do pacote ZIP coincidiu com o publicado no GitHub. O
caso local AT-NTFS-01 foi criado por linha de comando. D1 entrou como disco completo (ID 1)
e R1 como conjunto lógico (ID 173). A pasta R1 incluiu as mensagens, o PCAP de aplicação, o
registro do cliente e corpo.pdf, extraído da resposta após o primeiro separador entre cabeçalhos
e corpo.


Ingestão e cobertura. O banco registrou quatro tarefas com estado COMPLETED. As duas
primeiras aplicaram 19 módulos por fonte. As seguintes acrescentaram Keyword Search e Plaso.
O inventário por tarefa consta de autopsy4_ingestao.txt. O Cyber Triage Malware Scanner
permaneceu desativado para manter o exame local. O extrator de texto Tika registrou erros
nos objetos 71 e 73. A cobertura textual desses dois documentos ﬁcou limitada. O cálculo de
hash opera sobre o ﬂuxo binário e independe da capacidade de interpretar o texto interno de
um PDF.


Correlação no caso. A extensão local Revisao.java abriu o caso na interface, aplicou a
marca AT-HTTP e acionou a visualização temporal do arquivo de disco. O número 100 identiﬁca
a entrada na MFT do volume. O número 79 identiﬁca o arquivo no banco do Autopsy. A
distinção permite reproduzir a localização em ferramentas que usam espaços de numeração
diferentes.


                              Fonte  Objeto  Item marcado

                       D1     79      /text1/a-text.pdf
                       R1     175     corpo.pdf
                       R1     176     http_pdu.pcap
                       R1     178     resposta.http


O Autopsy calculou o mesmo SHA-256 para os objetos 79 e 175. A correspondência conﬁrmou
o exame independente. O corpo foi separado antes da ingestão. Assim, a comparação veriﬁca o
conteúdo recebido sem atribuir ao Autopsy a reconstrução de segmentos TCP.


Linha do tempo. O discente consultou os eventos vinculados à descrição 38 do objeto 79.
Em 27/10/2020, o evento 152 registra modiﬁcação às 04:01:00 UTC, o 150 registra acesso às
04:28:15 e os eventos 149 e 151 registram criação e alteração de metadados às 05:31:58. A
resolução de segundos reúne os dois últimos eventos no mesmo instante visível. Os valores SI
da leitura independente distinguem os dois campos por 196 microssegundos. O horário HTTP
de 2026 provém de sessao.json.





Gabriel Domingues Silva        Turma 26E4-4 | TP1–TP3 e atividades práticas               Página 18 de 42

### Página 22

Instituto Infnet                                             Forense Computacional | Retestes e Parte 2


                                          HTTP local
                 NTFS
                                                            05/12/2026
                     27/10/2020
                                                                corpo de
                    04:01–05:31 UTC
                                                                 18.505 bytes


                  eventos do objeto 79                   comparação de conteúdo

                    Datas distantes. Hash igual demonstra conteúdo idêntico,
                     sem ordenar os eventos como um incidente único.


Figura 11: Eventos NTFS de 2020 e transferência local de 2026 permanecem em linhas temporais
independentes.


Recuperação e comparação de fontes.  Na imagem NTFS da Atividade 1, o discente re-
cuperou deleted.mp3 (28.970 bytes) e deleted.ogg (26.282 bytes). Comparou trechos contíguos
da imagem com os tamanhos e hashes dos objetos apagados 84 e 86 do Autopsy. Ambos coinci-
diram. Esse exame é independente da identiﬁcação de nomes na imagem ext4. No TP3, pslist
e netscan associaram o PID 4236 ao processo svc_update.exe e ao destino 198.51.100.23:4444.
O caso AT-NTFS-01 não inclui esse dump. Nenhum identiﬁcador compartilhado liga o processo
ao PDF do objeto 79.


             Imagem NTFS             Busca de              Comparação
               fs_ntfs.img                 intervalos            com Autopsy



                              deleted.mp3 ů 28.970 bytes ů objeto 84
                        qquad deleted.ogg ů 26.282 bytes ů objeto 86


   Figura 12: Recuperação por correspondência de tamanho e SHA-256 na imagem NTFS.


Relatório e conclusão. A extensão utilizou o módulo HTML do Autopsy para exportar os
itens marcados e a cronologia em Reports/AT1report.html. A versão relatorio_autopsy4.pdf
foi diagramada com ReportLab a partir da tabela HTML e dos registros do exame. O conjunto
documenta a entrega local de 18 505 bytes. A origem conhecida da transferência e a distância
temporal entre as fontes impedem atribuir o envio a um incidente histórico.





Gabriel Domingues Silva        Turma 26E4-4 | TP1–TP3 e atividades práticas               Página 19 de 42

### Página 23

Instituto Infnet                                             Forense Computacional | Retestes e Parte 2


4.2  Atividade 2 – Mapeamento de rede e correlação com o Autopsy

Pergunta e escopo. O discente veriﬁcou se um segundo host conseguia obter, por HTTP,
o documento identiﬁcado no caso AT-NTFS-01. Para isso, utilizou dois convidados Debian 12
com kernel Linux 6.1 e 512 MiB de RAM cada, iniciados pelo QEMU 10.2.0. Os executáveis
vieram do repositório Debian. O SHA-512 do pacote QEMU e os resumos SHA-256 dos pacotes
Debian coincidiram com os respectivos valores de distribuição. A rede teve apenas uma rota
para o segmento local, sem ponte com a rede física ou rota padrão. O ambiente desta etapa é
independente do contêiner Kali do TP1 [18, 19].


                          GET /a-text.pdf
           Examinador                                   Servidor HTTP
                  10.77.0.10                                                 10.77.0.20
              52:54:00:77:00:10                                          52:54:00:77:00:20                                        18 505 bytes


         Figura 13: Sentido do pedido e do conteúdo recebido no segmento privado.


4.2.1  Base teórica de hardware e software – alcance da descoberta

Uma placa Ethernet física recebe quadros e deposita dados em buﬀers de memória. O driver
administra ﬁlas de descritores e informa ao sistema quais buﬀers estão disponíveis. Em uma
interface VirtIO, o convidado publica descritores em ﬁlas compartilhadas com o processo de
virtualização. A notiﬁcação de uma ﬁla permite transportar o quadro entre os dois sistemas
convidados. Cada kernel mantém sua própria tabela de vizinhos, seus sockets e suas rotas. A
separação permite observar o que um segundo computador alcança, mesmo quando ambos usam
o mesmo processador físico.

    O enlace transporta quadros entre duas interfaces. O endereço 127.0.0.1 do hospedeiro
delimita o transporte interno do QEMU. Os endereços IP contidos nos quadros pertencem aos
convidados. Já na Atividade 1, o próprio cliente HTTP se conectou ao endereço de retorno.
Essa diferença de camada explica por que a primeira transferência demonstrou acesso local e a
segunda permite medir acesso entre sistemas.

    A máscara /24 reserva os primeiros 24 bits para identiﬁcar a rede [22]. Para um destino
no mesmo segmento, o remetente precisa descobrir qual endereço Ethernet usar. O ARP envia
uma pergunta em difusão e o detentor do IPv4 pode responder com seu endereço MAC. O
Netdiscover observa essa associação. A resposta comprova presença no enlace naquele instante.
Como o protocolo não autentica o remetente, a interpretação depende da comparação com a
conﬁguração das interfaces. O preﬁxo de um MAC atribuído por software não identiﬁca o
fabricante de uma placa física. A ausência de resposta tampouco permite concluir que não
existem máquinas desligadas ou interfaces em outro segmento. A interpretação segue os limites
de ARP e IPv4 descritos nos padrões de protocolo [21, 22].


4.2.2  Base teórica de transporte e identiﬁcação de serviços

Na sondagem SYN, uma resposta SYN/ACK indica que a pilha TCP aceitou iniciar uma conexão
[15, 23]. Um RST indica recusa naquele instante. Silêncio persistente ou determinadas respostas
ICMP podem levar à classiﬁcação de porta ﬁltrada. Como a varredura parte de um dos próprios
alvos, a descoberta do endereço local segue um caminho diferente da descoberta do vizinho por
ARP. Os motivos apresentados por –reason permitem distinguir esses casos [15, 23].

    O parâmetro -n dispensa resolução reversa de nomes [15]. A opção -sV compara respostas
a sondas com padrões de serviços, e –version-light reduz a intensidade dessas sondas. O
nome convencional associado a uma porta fechada não indica um programa instalado. Para


Gabriel Domingues Silva        Turma 26E4-4 | TP1–TP3 e atividades práticas               Página 20 de 42

### Página 24

Instituto Infnet                                             Forense Computacional | Retestes e Parte 2


uma porta aberta, a resposta a uma requisição de aplicação acrescenta evidência independente.
Uma assinatura genérica de HTTP não determina a versão exata do servidor nem fundamenta
a atribuição de uma vulnerabilidade especíﬁca.


4.2.3  Procedimento e resultados da varredura

4.2.4  Da interface virtual à tabela de vizinhos

A rede dos convidados foi construída como um enlace Ethernet virtual. Cada sistema tem seu
próprio kernel, interface, endereço MAC e endereço IPv4. O hipervisor liga as placas virtuais por
um transporte de socket local. Esse transporte carrega os quadros entre os convidados, mas não
cria uma ponte com a rede física. O endereço de socket do hospedeiro serve ao transporte interno.
Os endereços 10.77.0.10 e 10.77.0.20 pertencem à conﬁguração IP dentro dos convidados.

    A placa de rede virtual VirtIO apresenta ao kernel uma interface de alto desempenho por
ﬁlas de virtqueues [19, 18]. O convidado coloca descritores de buﬀers numa ﬁla compartilhada.
O backend do hipervisor lê os descritores e encaminha os dados ao outro extremo. Dentro de uma
máquina física, o tráfego pode percorrer estruturas de memória sem que um quadro seja emitido
por uma placa Ethernet física. A captura feita dentro do convidado observa a perspectiva do
kernel convidado. Ela não demonstra que os mesmos quadros circularam por um cabo ou por
um comutador real.

     Quando um host pretende enviar um pacote IPv4 a outro host da mesma sub-rede, precisa
conhecer o MAC de destino. O host calcula a rede aplicando a máscara ao seu endereço e ao
endereço remoto. Com /24, os três primeiros octetos indicam a rede e o último identiﬁca o host
dentro dela. Assim, os dois endereços pertencem a 10.77.0.0/24. O sistema consulta primeiro a
tabela de vizinhos. Sem entrada válida, difunde uma solicitação ARP perguntando quem possui
o IPv4 de destino. O host correspondente responde com o endereço MAC. A entrada resultante
pode envelhecer e ser atualizada.

    O comutador Ethernet aprende endereços MAC observando o endereço de origem dos
quadros e associa esses endereços às portas. A difusão ARP é encaminhada às portas do mesmo
domínio de broadcast. Roteadores separam esses domínios. Por isso, uma ferramenta que envia
ARP diretamente descobre vizinhos no enlace local, mas não percorre roteadores para encontrar
hosts em outras sub-redes. O Netdiscover combina solicitação ARP ativa com observação passiva
das respostas. Seu inventário depende da interface correta, do segmento escolhido e da janela
em que a rede foi observada [16, 21].

    ARP não autentica a declaração de endereço. Um host pode responder em nome de outro,
por erro ou por envenenamento da tabela de vizinhos. Para dar valor forense à associação, o
discente confrontou a resposta com os endereços conﬁgurados no convidado servidor e com o
MAC apresentado pelo QEMU. Esse acordo entre conﬁguração e observação sustenta que o
vizinho encontrado era o servidor do laboratório naquele momento. Um preﬁxo localmente
atribuído não revela o fabricante da placa ou a identidade de uma pessoa.


4.2.5  Como a sondagem de portas é interpretada

Portas TCP são números de 16 bits mantidos pela pilha de transporte. Um servidor que chama
bind e listen associa um socket a um endereço e porta locais e aguarda conexões. Um cliente
normalmente recebe uma porta efêmera escolhida pelo kernel. A combinação de IPs e portas
identiﬁca a conexão durante sua duração. O número 8080 é frequentemente usado para serviços
HTTP alternativos, mas essa convenção não obriga um programa a falar HTTP naquela porta.

     Na varredura SYN, o Nmap envia um segmento TCP com SYN ao destino. Se a porta
estiver aberta, uma pilha típica responde SYN/ACK, indicando disposição para completar o



Gabriel Domingues Silva        Turma 26E4-4 | TP1–TP3 e atividades práticas               Página 21 de 42

### Página 25

Instituto Infnet                                             Forense Computacional | Retestes e Parte 2


handshake. O scanner pode enviar RST e encerrar a tentativa sem estabelecer uma conexão de
aplicação completa. Se não houver processo aceitando a conexão, o destino costuma responder
RST. Se um ﬁrewall descartar silenciosamente o pedido, o scanner pode classiﬁcar o estado como
ﬁltrado após tentativas e timeout. Filtros podem também responder com rejeição explícita. A
classiﬁcação descreve a resposta observada naquele caminho e instante, não uma propriedade
permanente do host.

    Uma varredura -sS envia sondas SYN e infere o estado pelas respostas.  Ela requer
privilégios apropriados para construir pacotes de baixo nível. Em ambientes sem esses privilégios,
o modo de conexão completa usa a chamada de socket do sistema operacional e pode deixar
registros diferentes no alvo. A escolha da técnica altera o comportamento de coleta e deve ser
informada. A taxa de sondagem, o paralelismo, o timeout e as retransmissões afetam tanto a
duração quanto a probabilidade de perda ou detecção por mecanismos defensivos.

    A opção -p delimita as portas examinadas. O resultado, portanto, não cobre portas
ausentes da lista. A opção -n evita consultas DNS reversas. A detecção -sV envia sondas
de aplicação após encontrar uma porta aberta e compara respostas com assinaturas conheci-
das. –version-light reduz a quantidade e intensidade de algumas sondas, mas ainda pode
gerar tráfego de aplicação. –reason associa o estado indicado à resposta que o justiﬁcou, como
SYN/ACK ou RST. Essas opções tornam o resultado mais interpretável, sem converter a varre-
dura limitada em inventário completo de vulnerabilidades [15].

    O nome convencional exibido ao lado de uma porta costuma vir da tabela de serviços, não
de uma identiﬁcação observada. Em portas fechadas, por exemplo, mostrar “ssh” para a porta
22 não signiﬁca que SSH esteja instalado. Para portas abertas, a detecção de versão depende
da qualidade e atualidade da assinatura e da resposta do serviço. Um serviço pode ocultar sua
versão, imitar outro banner, estar atrás de proxy ou balanceador, ou aplicar controles diferentes
conforme a origem da sondagem. A classiﬁcação http-proxy? observada em 8080 foi, portanto,
uma hipótese do reconhecedor. O teste HTTP e a conﬁguração do serviço identiﬁcaram o
comportamento de servidor de arquivos do BusyBox httpd; não se observou encaminhamento
de requisições a um terceiro.

      Portas TCP fechadas não informam se existe serviço equivalente em UDP. UDP requer
sondas próprias e suas respostas são menos previsíveis, pois muitos serviços não respondem a
conteúdo inesperado. A ﬁltragem de UDP pode parecer ausência de resposta. Também não
foram analisados todos os estados IPv6, interfaces adicionais, redes sem ﬁo ou processos locais.
Delimitar essas ausências evita generalizar “cinco portas examinadas” como “host completa-
mente seguro”.


4.2.6  Shodan, indexação e exposição externa

Shodan reúne observações de serviços acessíveis a partir da Internet. A consulta é feita sobre
um índice que muda com o tempo, conforme novos endereços são examinados e resultados
envelhecem. Uma página encontrada no índice pode descrever uma conﬁguração anterior que
já foi corrigida. Um serviço instalado agora pode ainda não ter sido observado.  Por isso,
o resultado precisa incluir data da consulta, ﬁltro, conta ou API utilizada, IP pesquisado e
campos retornados. O índice é um sensor externo com sua própria cobertura, não um scanner
em tempo real de todos os ativos [17].

    Um endereço privado de RFC 1918 não é roteável globalmente pela Internet. O ﬁltro
aplicado ao segmento 10.77.0.0/24 não transforma esses endereços em alvos públicos. Um serviço
privado ainda pode ﬁcar exposto através de NAT, port forwarding, proxy reverso, balanceador
ou túnel. Para avaliar esse cenário, seria preciso identiﬁcar o endereço público, o mapeamento
de portas, as regras de ﬁrewall e a correspondência entre o serviço externo e o host interno. A
conﬁguração de rede deste laboratório não criou esses caminhos.



Gabriel Domingues Silva        Turma 26E4-4 | TP1–TP3 e atividades práticas               Página 22 de 42

### Página 26

Instituto Infnet                                             Forense Computacional | Retestes e Parte 2


    A validação local por ipaddress.is_global respondeu à pergunta “os endereços exa-
minados são globais segundo a biblioteca?”. Ela não consultou o Shodan, não pesquisou um
endereço público e não mediu o índice. Essa distinção evita atribuir ao serviço resultados que
não foram obtidos. A atividade registra o modo local permitido pelo enunciado. Uma consulta
autenticada futura deverá conservar a resposta original com timestamp, identiﬁcador da consulta
e ﬁltros exatos.


4.2.7  Captura com tcpdump e conﬁabilidade do registro

O tcpdump recebe pacotes através da interface de captura do kernel e pode aplicar um ﬁltro BPF
antes de gravá-los [12, 31]. O ﬁltro tcp port 8080 reduz o volume e concentra a observação
no tráfego da transferência. Um ﬁltro seletivo também exclui tráfego que poderia ser relevante
a outra hipótese. O critério deve ser deﬁnido antes da coleta e preservado no registro. Para
uma investigação exploratória, pode ser necessário capturar o segmento inteiro e aplicar ﬁltros
de exibição depois.

    A opção -i eth0 seleciona a interface dentro do convidado. -s 0 solicita o pacote com-
pleto dentro dos limites do formato e do ambiente. -U reduz o buﬀering de saída, tornando cada
registro disponível mais cedo no arquivo, embora o sistema ainda use buﬀers e caches. -w grava
os pacotes em PCAP em vez de formatar cada um como texto. A estatística “zero descartes
pelo kernel” signiﬁca que o contador especíﬁco de perdas informado pela biblioteca de captura
não aumentou. Ela não prova que não houve perdas na placa, no hipervisor, antes do ponto de
captura ou em outra camada.

    Uma captura deve ser encerrada de forma controlada para que buﬀers pendentes e me-
tadados ﬁnais sejam gravados. Seu hash é calculado depois do fechamento. Tamanho, duração,
interface, endereço do coletor, ﬁltro e contadores de pacotes acompanham o objeto. O próprio
procedimento altera o sistema ao abrir sockets e consumir CPU e memória. A coleta é, portanto,
uma observação técnica com efeitos limitados que devem ser registrados.


4.2.8  Correlação de rede com artefatos de disco e de memória

Um endereço IP observado no PCAP não identiﬁca sozinho uma máquina ao longo do tempo.
DHCP pode reutilizar endereços, NAT pode representar vários dispositivos por um único IP
público, e proxies podem originar conexões em nome de clientes. MAC é signiﬁcativo apenas
no enlace local e pode ser randomizado ou alterado. A correlação robusta combina endereço e
porta, instante, hostname, identiﬁcador do ativo, logs de DHCP, registros de ﬁrewall e evidência
do endpoint.

    O hash do arquivo oferece uma ponte forte entre duas fontes quando se calcula sobre a
mesma sequência de bytes [6, 1]. No exame, o SHA-256 do PDF extraído da resposta HTTP
coincidiu com o SHA-256 do arquivo identiﬁcado na imagem de disco. Essa igualdade sustenta
que o corpo da resposta reproduziu o mesmo conteúdo byte a byte. Ainda assim, ela não revela
quem iniciou a transferência, qual ﬁnalidade tinha, se a cópia foi aberta, ou se essa sessão ocorreu
durante o incidente investigado. A captura foi registrada separadamente e a correlação temporal
com a imagem depende da origem de cada timestamp.

    A porta TCP 62935 havia aparecido na sessão HTTP local da Atividade 1. Nessa captura,
ela era a porta de retorno do serviço associado ao endpoint local, mas o ensaio de rede entre
convidados não incluiu aquele processo. Uma porta é parte de uma conexão e seu signiﬁcado
depende do host, do instante, do lado cliente ou servidor e do estado do socket. Comparar
números sem essa topologia pode criar uma falsa associação entre sessões distintas.

    Uma linha do tempo integrada preserva o tempo original de cada fonte e registra a
transformação para UTC ou para o fuso de apresentação. O timestamp do PCAP pode reﬂetir o


Gabriel Domingues Silva        Turma 26E4-4 | TP1–TP3 e atividades práticas               Página 23 de 42

### Página 27

Instituto Infnet                                             Forense Computacional | Retestes e Parte 2


relógio do sistema coletor; o timestamp NTFS tem semântica própria; o horário de um cabeçalho
HTTP pode ser declarado pelo servidor. Antes de ordenar eventos, o analista considera desvio de
relógio, precisão, fuso, sincronização NTP e alterações de metadados. A proximidade temporal
apoia uma hipótese, mas causalidade requer vínculo técnico adicional.


4.2.9  Leitura defensiva do resultado

A superfície de rede é a soma dos serviços que podem ser alcançados a partir de uma origem
especíﬁca, atravessando as rotas e controles existentes. O resultado de uma varredura depende
dessa posição. Um host pode apresentar portas diferentes para um vizinho local e para um
observador externo. Firewall de host, ACL de rede, NAT e proxies podem permitir ou negar
conexões em cada segmento. Portanto, a descrição “8080 aberta” deve ser lida como “a sonda
do host 10.77.0.10 recebeu resposta SYN/ACK do host 10.77.0.20 durante a janela registrada”.

     Red Team interpreta quais caminhos estão expostos e quais serviços podem ser interro-
gados. Blue Team preserva logs e tráfego, veriﬁca o serviço e avalia se a exposição corresponde
à política. Purple Team compara essas observações, testa controles e prioriza correções. Neste
caso, o HTTP em claro deixou o documento legível a quem pudesse observar o enlace. TLS
fornece conﬁdencialidade e integridade do canal quando certiﬁcados e validação são corretos,
mas não elimina a necessidade de controle de acesso ao arquivo, registro de identidade, proteção
de endpoint ou monitoramento [30, 36].
    O achado não demonstra uma vulnerabilidade explorável. O serviço respondeu a uma
requisição autorizada e entregou um arquivo de laboratório. A análise de vulnerabilidade exigiria
identiﬁcação conﬁável da versão, conﬁguração efetiva, validação contra avisos aplicáveis e teste
controlado. A ausência de tal teste é uma limitação de escopo, não evidência de que o serviço não
contenha falhas. O discente restringiu a descoberta ARP ao segmento privado e a sondagem
TCP aos dois endereços conﬁgurados.  Selecionou as portas convencionais de SSH, HTTP e
HTTPS, a porta do serviço de laboratório e a porta observada na Atividade 1.

netdiscover -i eth0 -r 10.77.0.0/24 -P -s 10
nmap -n -sS -sV --version-light --reason \
  -p 22,80,443,8080,62935 10.77.0.10 10.77.0.20
tcpdump -Z root -i eth0 -s 0 -U -w /tmp/h.pcap tcp port 8080
wget -O /tmp/pdf http://10.77.0.20:8080/a-text.pdf
sha256sum /tmp/pdf

    Em 05/12/2026 às 16:43 UTC, o Nmap 7.93 identiﬁcou dois hosts ativos. O Netdiscover
encontrou o vizinho 10.77.0.20 no MAC 52:54:00:77:00:20. O próprio examinador, 10.77.0.10,
integra a contagem do Nmap. Entre as cinco portas examinadas em cada host, apenas 8080/TCP
no servidor respondeu com SYN/ACK. O rótulo http-proxy? é provisório. O serviço conﬁgurado
foi BusyBox httpd. O aviso de carregamento do provedor legado OpenSSL limita sondas que
dependam dele.

     As outras nove combinações de endereço e porta retornaram RST. O ponto de interro-
gação na identiﬁcação do serviço expressa incerteza. A entrega de um arquivo pelo servidor
comprova atendimento HTTP, mas não testa encaminhamento de pedidos a terceiros, compor-
tamento que caracterizaria um proxy. A varredura excluiu UDP e as demais portas TCP.


                            10.77.0.10
                                    22 ů 80 ů 443 ů 8080 ů 62935
                       examinador
                                     Examinador: sem serviço de escuta
                            10.77.0.20
                                                  Servidor: 8080 aberta
                            servidor
                                         Demais portas: RST


          Figura 14: Resumo das cinco portas TCP sondadas nos dois convidados.



Gabriel Domingues Silva        Turma 26E4-4 | TP1–TP3 e atividades práticas               Página 24 de 42

### Página 28

Instituto Infnet                                             Forense Computacional | Retestes e Parte 2


4.2.10  Exposição externa e consulta Shodan em modo local

O discente adotou a alternativa  local prevista no enunciado.  O ﬁltro de referência  foi
net:10.77.0.0/24 port:8080.  A propriedade is_global do módulo Python ipaddress
retornou falso para os dois candidatos. Não houve requisição à API do Shodan. A ausência de
candidatos públicos no inventário não representa uma contagem de resultados do índice. Em
uma rede com tradução de endereços, a avaliação exigiria identiﬁcar o IP público e as regras de
encaminhamento. Neste enlace, a conﬁguração não incluiu esses mecanismos.


Resultado do modelo  local.  Consulta Shodan simulada.  O inventário  local contém
10.77.0.10 e 10.77.0.20. A seleção por porta 8080 mantém apenas o segundo. Ao exigir endereço
global para representar um candidato à indexação pública, a seleção ﬁca vazia. Resultado do
modelo local: zero candidatos. O índice externo não foi consultado.

           15 pacotes        Remontagem        Corpo HTTP          Objeto 79
          TCP/8080         TCP             18.505 bytes          Autopsy


                     SHA-256 do corpo igual ao PDF do disco. O hash
                       do PCAP é diferente e identiﬁca outra evidência.


    Figura 15: Da captura tcpdump ao corpo HTTP comparado com o objeto do Autopsy.


4.2.11  Correlação de conteúdo e interpretação defensiva

O cliente 10.77.0.10:39804 recebeu /a-text.pdf de 10.77.0.20:8080. A captura começou após a
varredura. O tcpdump registrou 15 pacotes e zero descartes pelo kernel. A reconstrução com
dpkt reproduziu os 18.505 bytes do PDF do disco, objeto 79 do Autopsy, também identiﬁcado
no objeto 175 da sessão anterior. A porta 62935 pertencia ao retorno local de outro sistema. O
teste dessa porta nos convidados não mede o estado do hospedeiro.
    O discente utilizou o dpkt para ler os quadros Ethernet, selecionar os dados enviados pela
porta 8080, ordená-los pelo número de sequência TCP e separar os cabeçalhos HTTP do corpo.
O método foi aplicado a uma única conexão. Em uma captura com sessões concorrentes seria
necessário separar os ﬂuxos por endereços, portas e protocolo e tratar lacunas e sobreposições.
A comparação integral com o arquivo extraído do disco conﬁrmou que o corpo estava completo.


SHA-256 | at2_http.pcap
528a240a2bc6a1b5e76ed6be5ee9899507c42c101f9c06881466e57a50f0acd3
SHA-256 | documento recebido
f8fedcd36b43ffa7b7b6d5d66bd3992c9bdab89f8e1025db41f77a9e3a7c629c


Red, Blue e Purple Team.  Na função ofensiva, o discente veriﬁcou a superfície acessível
ao vizinho. Na defensiva, preservou o tráfego e identiﬁcou o documento em trânsito. A revisão
conjunta evidenciou um risco concreto de conﬁdencialidade para quem disponha de acesso à
captura. Uma medida de proteção seria exigir TLS e repetir a coleta para veriﬁcar se o corpo
permanece legível. A transferência foi autorizada. O exame não demonstrou exploração de
vulnerabilidade ou envio a terceiros.





Gabriel Domingues Silva        Turma 26E4-4 | TP1–TP3 e atividades práticas               Página 25 de 42

### Página 29

Instituto Infnet                                             Forense Computacional | Retestes e Parte 2


4.3  Atividade 3 – Reconstrução de sessões HTTP, FTP e VoIP

Fontes de tráfego. O discente selecionou duas capturas em repositórios públicos do GitHub
[14, 34]. A sessão HTTP e FTP foi examinada em SBT-PCAP2.pcapng, de tanupatwal/pcap-network-analysis
commit  17880efe209881e465709f2aa25bd6e3671b2bf3.    Para HTTP  e  VoIP,  utilizou
evidence.pcap, de ProfessorCam/forensics, commit 34cae8fbc5940041d2f5eb376e2cdc58a08f31de.
Os arquivos, resumos SHA-256 e artefatos extraídos estão em Parte_2/Atividade_3. As cap-
turas são fontes separadas. A correlação entre seus eventos não é presumida.


4.3.1  Base teórica de hardware e software

A interface de rede transfere quadros entre buﬀers de memória e o controlador de rede [20, 19].
O driver entrega os dados à pilha do kernel, que identiﬁca os protocolos Ethernet, IP, TCP ou
UDP antes de expor o ﬂuxo às aplicações. Em uma aquisição, o sensor pode observar quadros
completos, cabeçalhos e dados de aplicação. O ponto de captura afeta o conteúdo. Uma coleta
feita no hospedeiro pode apresentar checksum aparentemente inválido quando o cálculo ainda
está delegado à placa. Em interfaces virtuais, o quadro pode atravessar ﬁlas de memória entre
convidado e hipervisor, sem existir como sinal elétrico em um cabo físico.

    TCP apresenta às aplicações um ﬂuxo de bytes ordenado. O limite entre chamadas de
escrita não precisa coincidir com o limite entre segmentos. Na análise, a remontagem associa
segmentos pela quádrupla de endereços e portas, usa os números de sequência para ordenar bytes
e considera retransmissões. Uma lacuna impede aﬁrmar que o ﬂuxo está completo. Reutilização
de portas e conexões simultâneas tornam necessário separar cada sessão. UDP conserva unidades
de datagrama, mas a aplicação precisa interpretar a estrutura de cada mensagem.

    HTTP transmite métodos, cabeçalhos e corpo. Respostas 200 demonstram que o servidor
forneceu uma representação naquele ﬂuxo [25]. O cabeçalho Content-Length delimita o corpo
quando não há codiﬁcação de transferência que altere esse enquadramento. FTP separa o canal
de controle, em geral na porta 21, do canal de dados [24]. No modo ativo, o comando PORT
informa ao servidor onde abrir a conexão de dados. Credenciais e comandos em FTP sem TLS
podem estar legíveis na captura.

      SIP controla estabelecimento e encerramento de chamadas, enquanto SDP descreve parâ-
metros de mídia. RTP transporta amostras de áudio e usa números de sequência e timestamps
para reordenação e reprodução [26, 27, 28]. A perda de datagramas, o jitter e lacunas de sequên-
cia podem degradar o áudio extraído. O payload type 0 identiﬁca PCMU, variante de G.711
com amostragem de 8 kHz. A conversão para WAV torna o ﬂuxo reproduzível, mas não adiciona
amostras ausentes nem comprova a identidade das pessoas que falam.


4.3.2  Metodologia de reconstrução

O discente preservou os PCAPs de origem, calculou seus hashes e analisou os pacotes com
dpkt. Em TCP, agrupou os dados por ﬂuxo, ordenou segmentos pelas sequências e veriﬁcou as
mensagens de aplicação. Em FTP, associou o comando PORT ao canal de dados e exportou
o objeto solicitado. Em HTTP, separou cabeçalhos do corpo e exportou a imagem. Em VoIP,
identiﬁcou as mensagens SIP, os parâmetros SDP e os dois ﬂuxos RTP, convertendo os payloads
PCMU em arquivos WAV mono de 8 kHz. A amostra executável foi preservada para exame
estático e não foi executada.


HTTP e FTP.  Na primeira captura, o cliente 192.168.56.1 solicitou /password.txt ao ser-
vidor 192.168.56.111. A resposta HTTP 200 continha 26 bytes e expunha uma senha em texto
claro. O cliente FTP 192.168.56.103 autenticou-se como anonymous no servidor 192.168.56.1,



Gabriel Domingues Silva        Turma 26E4-4 | TP1–TP3 e atividades práticas               Página 26 de 42

### Página 30

Instituto Infnet                                             Forense Computacional | Retestes e Parte 2


anunciou o canal ativo 49184 e executou RETR malware.exe. O ﬂuxo de dados reconstituído
resultou em 73 802 bytes. O transcript, o hash do objeto e os demais campos constam de
xplico_http_ftp.txt. A leitura de credenciais caracteriza exposição no conteúdo observado.
O nome do executável não prova que ele foi executado pelo destino.

     Na segunda captura, o cliente 192.168.110.60 requisitou /index.html e /photos/whiteboard.jpg
ao servidor 10.10.20.5. As respostas tiveram status HTTP 200. A imagem exportada possui
20 004 bytes. Seu resumo SHA-256 está em xplico_http_ftp.txt. O hash identiﬁca os bytes
extraídos e permite conferência posterior.


E-mail. A análise das duas fontes não identiﬁcou sessão SMTP, POP3 ou IMAP com conteúdo
reconstruível.  Consequentemente, não há mensagem ou anexo de e-mail identiﬁcado nestas
capturas. O registro xplico_email.txt delimita esse resultado ao material examinado.


Exercício complementar de e-mail. O discente criou com Scapy um exercício SMTP oﬄine
de 59 quadros, com horários e endereços de documentação. A mensagem de origem@example.org
para destino@example.net contém o PDF do objeto 79. Em uma conexão ordenada sem retrans-
missões, o TShark exportou tcp.payload com o ﬁltro tcp.dstport == 25. Após delimitar DATA
e remover o terminador, o módulo email do Python decodiﬁcou o anexo MIME em Base64.
Os 18.505 bytes coincidiram com o PDF original. O exercício representa uma possível saída
de documento por e-mail. A correspondência foi introduzida no cenário e não comprova envio
externo.

                        DATA
            59 quadros                              Base64             anexo.pdf
                            mensagem
         SMTP                               decodiﬁcação         18.505 bytes
                       MIME


                                 Exercício criado e processado oﬄine.
                        Não representa envio de e-mail externo.


           Figura 16: Fluxo do exercício SMTP oﬄine até o anexo PDF extraído.


Da transmissão física ao arquivo PCAP. A análise começa antes da interpretação dos
protocolos. Em uma interface Ethernet, o meio físico transporta sinais codiﬁcados em símbolos.
A camada física recupera os bits e a camada MAC reconhece o início e o ﬁm de cada quadro,
lê endereços de origem e destino e veriﬁca o campo de detecção de erro. A placa de rede pode
descartar quadros com erro antes que o sistema operacional os veja. Por isso, uma captura não
é necessariamente o registro de tudo que atravessou o cabo. Ela representa o que o ponto de
observação recebeu e conseguiu conservar.

     No computador, a placa mantém ﬁlas de recepção e transmissão. O driver prepara des-
critores em memória que indicam buﬀers livres ou ocupados. A controladora pode usar DMA
para transferir blocos entre sua memória interna e a RAM sem que a CPU copie cada byte indi-
vidualmente. Quando o quadro chega, interrupções ou mecanismos de polling avisam o kernel.
Recursos como interrupt moderation, RSS e múltiplas ﬁlas distribuem o trabalho entre núcleos.
Essas otimizações elevam o desempenho, mas explicam por que capturas em alta velocidade
podem sofrer perdas quando buﬀers ou processadores ﬁcam saturados.

    O ponto de coleta pode estar na placa, no kernel, em uma interface virtual, em um
espelhamento de porta ou em um equipamento de rede. Cada posição oferece uma perspectiva
distinta. Uma captura no host pode ocorrer antes ou depois de NAT, de um proxy ou da
segmentação feita pela placa. Oﬄoads de checksum, segmentação TCP e agregação de recepção



Gabriel Domingues Silva        Turma 26E4-4 | TP1–TP3 e atividades práticas               Página 27 de 42

### Página 31

Instituto Infnet                                             Forense Computacional | Retestes e Parte 2


podem fazer o pacote observado no software diferir do quadro transmitido. O analista registra
a interface, o ﬁltro de captura, o instante, o fuso, a ferramenta, as estatísticas de perda e o
formato de enlace para interpretar corretamente os bytes.

    O formato PCAP armazena metadados globais, como versão, resolução do timestamp
e tipo de enlace, seguidos por registros com instante, tamanho capturado e tamanho original.
PCAPNG permite seções, interfaces distintas e opções adicionais. O tamanho capturado pode
ser menor que o original quando o snaplen limita a quantidade de bytes por pacote. O timestamp
depende do relógio e da precisão informados. Uma resolução de microssegundos não signiﬁca
que o relógio tenha precisão de microssegundos. A integridade do arquivo é veriﬁcada com hash,
mas esse resumo não prova que a captura seja completa ou que a origem esteja correta.


Como o sistema operacional reconhece uma conversa.  Ethernet identiﬁca o enlace
local. IP encaminha datagramas entre redes usando endereços e campos de fragmentação. TCP
e UDP identiﬁcam os pontos de comunicação pelas portas. Para separar sessões TCP, a análise
usa protocolo, endereços e portas de ambas as pontas. O valor de uma porta isoladamente
não identiﬁca com certeza o aplicativo: aplicações podem usar portas não convencionais, túneis
podem transportar outros protocolos e um serviço pode operar atrás de um balanceador ou
tradução de endereços.

    TCP numera bytes em um espaço de sequência. Um segmento inclui o número do pri-
meiro byte transportado, conﬁrmações do que foi recebido e ﬂags de controle. O handshake
SYN, SYN/ACK e ACK estabelece parâmetros iniciais. ACK cumulativo informa até que byte
contínuo chegou ao receptor. Retransmissões repetem parte da sequência. Ao remontar o ﬂuxo,
o analisador precisa lidar com retransmissões idênticas, segmentos fora de ordem, sobreposição
de bytes, lacunas e reinício da conexão. Duas ferramentas podem tomar decisões diferentes di-
ante de sobreposições ambíguas, situação que pode ser relevante quando o objetivo é comparar
a interpretação do endpoint com a do sensor.

    Uma captura passiva não participa do handshake e não vê os buﬀers internos dos end-
points. Ela não sabe sempre quando a aplicação consumiu os dados, nem se a conexão foi fechada
de forma limpa. Uma montagem de ﬂuxo pode parecer sintaticamente válida e ainda estar in-
completa. A conferência inclui sequência contínua, conﬁrmações, ﬂags FIN/RST, quantidade
de bytes, cabeçalhos de aplicação, hashes dos objetos exportados e consistência com o tamanho
declarado pelo protocolo. Caso haja uma lacuna, o relatório descreve a parte ausente em vez de
preencher bytes por suposição.

    UDP não cria uma sessão conﬁável nem ordena datagramas. Cada unidade inclui portas,
comprimento e checksum, mas não possui número universal de sequência. RTP acrescenta seus
próprios números de sequência e timestamps à mídia. Assim, o analista pode ordenar os pacotes
de uma chamada e estimar perdas pelo contador RTP, mas não reconstituir um datagrama que
não foi capturado. A ausência de retransmissão no protocolo não signiﬁca necessariamente perda
auditável, porque o sensor também pode ter descartado tráfego.


Interpretação de HTTP e extração de objetos.  HTTP/1.x é organizado em linhas de
início, cabeçalhos, linha vazia e corpo opcional [25]. Uma requisição indica método e recurso. A
resposta informa versão, código de estado e cabeçalhos. O código 200 signiﬁca que o servidor
declarou sucesso para a requisição observada. Ele não comprova que o cliente tenha armazenado,
aberto ou usado o objeto. Para localizar o corpo, o analista considera Content-Length, Transfer-
Encoding, fechamento da conexão e possíveis codiﬁcações de conteúdo. Em tráfego TLS, sem
as chaves de sessão ou instrumentação no endpoint, o payload HTTP permanece cifrado e os
campos internos não podem ser inferidos apenas da porta.

    A reconstrução de um arquivo HTTP exige concatenar os bytes TCP corretos e remover



Gabriel Domingues Silva        Turma 26E4-4 | TP1–TP3 e atividades práticas               Página 28 de 42

### Página 32

Instituto Infnet                                             Forense Computacional | Retestes e Parte 2


apenas os bytes correspondentes ao enquadramento da mensagem. O hash deve incidir sobre o
corpo extraído. Se a resposta usar compressão, transferência em blocos ou conteúdo multipart,
os bytes de rede podem diferir dos bytes descomprimidos apresentados ao usuário. Por isso, o
relatório documenta se o hash pertence ao corpo transmitido, ao objeto após decodiﬁcação ou a
uma exportação feita pela ferramenta. Uma assinatura de arquivo, como a marca JPEG, apoia
a identiﬁcação do formato, mas não garante integridade ou segurança do conteúdo.

      Cabeçalhos como Host, User-Agent, Date, Server e Content-Type fornecem contexto
declarado pelo cliente ou pelo servidor.  Esses valores podem ser conﬁgurados livremente. O
campo Server não autentica o fabricante, e o Date não é uma autoridade temporal independente.
A atribuição ganha força quando o ﬂuxo é associado a uma captura autenticada, logs do endpoint,
registros de DNS e hashes correlacionáveis. Neste exame, a resposta com credencial em texto
claro é observação direta do conteúdo do PCAP. A interpretação de que a senha seria válida em
outro serviço exigiria teste separado e autorização, não decorre automaticamente da captura.


Canal de controle e canal de dados no FTP. FTP tradicional usa uma conexão de controle
para comandos e respostas, além de uma conexão de dados para transferir arquivos ou listagens.
No modo ativo, PORT informa o endereço IPv4 e a porta em que o cliente espera receber a
conexão iniciada pelo servidor. Os quatro primeiros valores identiﬁcam o IPv4. Os dois últimos
valores do comando são decimais e formam a porta por 256p1 + p2. No comando observado,
192 × 256 + 32 = 49 184. Portanto, a sessão de dados usa a porta anunciada pelo cliente. Em
redes com NAT ou ﬁrewall, o endereço embutido pode não ser alcançável, e helpers de protocolo
podem reescrever esse conteúdo.

    O transcript do canal de controle permite observar os comandos USER, PASS, TYPE,
PORT, RETR e QUIT e as respostas numéricas do servidor [24]. O código 230 indica que o
servidor declarou login bem-sucedido. A resposta 226 informa conclusão da transferência no
protocolo. Essas declarações são evidência do diálogo, mas dependem da conﬁança na captura.
Sem TLS, o nome de usuário, a senha e os comandos podem estar em claro. FTPS cifra conexões
FTP após negociação TLS, enquanto SFTP é um protocolo distinto transportado sobre SSH
[29, 30]. Confundir FTP ativo, FTP passivo, FTPS e SFTP pode levar a ﬁltros e conclusões
incorretos.

      Para reconstruir malware.exe, o ﬂuxo de dados precisa ser separado do controle e ordenado
independentemente. A indicação TYPE I solicita transferência binária, o que evita conversões
de texto deﬁnidas para alguns modos legados. O tamanho extraído deve ser conferido com a
resposta do servidor, se houver, com o formato interno e com o hash. Um cabeçalho PE válido
mostra estrutura compatível com executável Windows, mas não prova que a amostra tenha sido
executada ou que seja maliciosa. A classiﬁcação de malware exige análise estática e, quando
autorizada, execução em ambiente controlado com monitoramento e contenção [35].


                      TCP/21 ů USER ů PASS ů PORT ů RETR
                      Cliente                                           Servidor
                  192.168.56.103                                      192.168.56.1
                            TCP/49184 ů dados do arquivo

                      PORT 192,168,56,103,192,32 →
                                  porta 192 Œ 256 + 32 = 49184


              Figura 17: Separação entre controle FTP e canal ativo de dados.


Sinalização SIP e negociação SDP.  SIP é um protocolo de sinalização. INVITE inicia
uma tentativa de sessão e pode conter uma descrição SDP [26]. Respostas provisórias, como 100



Gabriel Domingues Silva        Turma 26E4-4 | TP1–TP3 e atividades práticas               Página 29 de 42

### Página 33

Instituto Infnet                                             Forense Computacional | Retestes e Parte 2


Trying e 180 Ringing, indicam progresso. Uma resposta 200 OK aceita a requisição, enquanto
ACK conﬁrma a resposta ﬁnal do INVITE. BYE encerra uma sessão já estabelecida. O Call-ID,
junto com tags e números CSeq, ajuda a distinguir diálogos e transações. Mensagens retransmi-
tidas por UDP são permitidas no protocolo e não devem ser confundidas automaticamente com
chamadas duplicadas.

    SDP descreve a mídia negociada [26]. Os campos de origem, conexão, transporte e mídia
indicam endereços, portas e tipos de payload propostos. A negociação pode oferecer vários
codecs e a resposta pode selecionar ou restringir opções. O anúncio não prova que a mídia foi
transmitida. A conﬁrmação exige localizar datagramas compatíveis com RTP nos endereços e
portas negociados, veriﬁcar os identiﬁcadores de SSRC e analisar a continuidade de sequência.
Middleboxes, NAT, SBCs e renegociação podem alterar o caminho em relação ao SDP inicial.


RTP, relógios de mídia e qualidade da reconstrução. O cabeçalho RTP contém versão,
marcadores, payload type, número de sequência, timestamp e SSRC [27, 28]. O número de
sequência cresce a cada pacote e permite identiﬁcar reordenação e perdas. O timestamp avança
conforme a amostragem da mídia, não conforme o relógio de parede. Em PCMU a 8 kHz, os
timestamps representam unidades de amostra. O tamanho dos pacotes depende da duração de
cada bloco de áudio e da implementação de telefonia. Variações de chegada são jitter e podem
exigir um buﬀer de reprodução. Um analisador converte o tempo de mídia em sequência audível,
mas precisa declarar a política para pacotes ausentes, duplicados e fora de ordem.

      G.711 representa cada amostra com 8 bits usando uma curva logarítmica de quantiza-
ção. PCMU é comum em sistemas norte-americanos e japoneses, enquanto PCMA aparece com
frequência em outros planos de telefonia. Ambos amostram tipicamente a 8.000 amostras por
segundo, resultando em 64 kbit/s por canal antes dos cabeçalhos IP, UDP e RTP. Na extração
PCMU para WAV PCM de 16 bits, cada octeto é expandido para uma amostra linear. O WAV
gerado facilita a audição, mas seu tamanho dobra em relação ao payload de áudio e não preserva
as perdas como silêncio, lacuna ou repetição a menos que o método as represente explicitamente.
O hash do WAV identiﬁca a exportação produzida, enquanto o hash do PCAP identiﬁca a fonte
original.

      Áudio inteligível não identiﬁca automaticamente um interlocutor. Nomes de exibição
SIP são fornecidos pelas aplicações e podem ser arbitrários. A atribuição de voz a uma pessoa
exige evidência independente, cadeia de custódia do arquivo, contexto temporal e método de
validação. Da mesma forma, uma chamada entre dois IPs não demonstra que os dispositivos
físicos estavam sob controle de determinada organização. O relatório descreve os identiﬁcadores
técnicos efetivamente observados.


                                                         voip_ﬂuxo_2.wav                SIP/SDP
                            RTP/PCMU
               INVITE →
                                       692 datagramas
                   200 OK
                                         por direção
              BYE                                  voip_ﬂuxo_1.wav


                            192.168.110.60:16384 ↔192.168.110.72:20002


       Figura 18: Sinalização da chamada e ﬂuxos RTP exportados em duas direções.


O papel do parser e as veriﬁcações de consistência.  dpkt interpreta estruturas binárias
por camadas e entrega objetos de Ethernet, IP, TCP e UDP ao código de análise [32]. A
biblioteca reduz o trabalho de decodiﬁcação de campos, mas não substitui a validação forense.
Um script deve veriﬁcar limites de pacote, versão IP, fragmentação, comprimento dos cabeçalhos,
checksum quando aplicável e exceções de parsing. Dados TCP não pertencentes a uma aplicação


Gabriel Domingues Silva        Turma 26E4-4 | TP1–TP3 e atividades práticas               Página 30 de 42

### Página 34

Instituto Infnet                                             Forense Computacional | Retestes e Parte 2


reconhecida permanecem bytes. Uma sequência de bytes parecida com HTTP dentro de um
executável não basta para classiﬁcá-la como sessão HTTP.

    A remontagem feita nesta etapa agrupa o tráfego pelas tuplas direcionais e ordena os
segmentos pelo número de sequência. Essa abordagem é adequada à captura e aos ﬂuxos iden-
tiﬁcados. Em uma ferramenta de produção, também se tratariam wraparound do espaço de
sequência, handshake e encerramento, retransmissões, overlap, fragmentação IP, reutilização de
tupla após timeout e pacotes truncados. A saída é validada contra tamanhos declarados, as-
sinaturas de formato e hashes. Os arquivos exportados são derivados e devem reter o nome
do PCAP de origem, os números de pacote ou intervalo de sequência usados e o algoritmo de
extração.


Evidência, integridade e cadeia de custódia. O hash criptográﬁco detecta diferenças
entre cópias comparadas, mas não certiﬁca a veracidade do tráfego [6, 1]. Uma captura pode ser
produzida artiﬁcialmente, editada antes da coleta ou truncada e ainda possuir um hash válido.
A força probatória depende de quem coletou, qual interface foi monitorada, como o relógio foi
sincronizado, se houve perdas, onde a fonte ﬁcou armazenada e quem a acessou. O procedimento
registra origem do arquivo, tamanho, SHA-256, data de obtenção, ferramenta, versão, comandos
e artefatos derivados.

    O horário gravado em cada pacote depende da fonte de relógio do sistema de aquisição
e da precisão do mecanismo de timestamp. Diferenças entre relógios podem inverter a ordem
aparente de eventos entre fontes. A correlação temporal deve registrar zona, precisão, possíveis
desvios e se os timestamps vêm do PCAP, do servidor HTTP, de um arquivo exportado ou
de logs externos. Datas no cabeçalho HTTP e na sinalização SIP são dados declarados pelo
protocolo ou endpoint, não necessariamente o instante independente de captura.

    O PCAP contém endereços e identiﬁcadores que podem ser dados pessoais quando as-
sociados a pessoa natural ou a outros elementos identiﬁcadores. A preservação deve restringir
acesso, minimizar cópias, proteger conteúdo sensível e documentar ﬁnalidade e retenção conforme
as políticas aplicáveis. Senhas em texto claro e áudio de chamadas exigem controle de acesso
reforçado. Relatórios de ensino podem descrever a evidência técnica sem divulgar credenciais
operacionais ou atribuir nomes civis sem base suﬁciente.


Sinalização  e áudio VoIP. A segunda captura contém o  diálogo SIP com  Call-ID
6b8d2f1e4a@192.168.110.60.  A sequência observada é INVITE, 100 Trying, 180 Rin-
ging, 200 OK, ACK, BYE e 200 OK ﬁnal. O SDP anuncia RTP entre 192.168.110.60:16384 e
192.168.110.72:20002. Há 692 datagramas em cada direção, com payload PCMU. O discente
extraiu os dois sentidos para voip_fluxo_1.wav e voip_fluxo_2.wav. Endereços e identiﬁca-
dores descrevem os pacotes, mas não comprovam a identidade civil dos participantes. Detalhes
de sequência, hashes e limitações estão em xplico_voip.txt.


Xplico e ferramenta de análise. A interface Linux do Xplico não foi executada. O clone
contém código-fonte, e esta sessão não tem uma distribuição Linux WSL inicializável. O estado
do sistema reporta virtualização desabilitada e nenhuma distribuição registrada. O discente
realizou a reconstrução alternativa com dpkt e documentou a condição em xplico_config.txt
[33, 32]. Os resultados provêm da leitura direta dos pacotes e da remontagem descrita, não de
uma saída do Xplico.


Conferência com TShark. O código local do Xplico corresponde à revisão 155e9d0. Não
há versão instalada comprovada. O clone dpkt declara 1.9.8. Como alternativa prevista no
enunciado, o discente releu as duas capturas públicas com TShark 4.6.10 e exportou os diálogos



Gabriel Domingues Silva        Turma 26E4-4 | TP1–TP3 e atividades práticas               Página 31 de 42

### Página 35

Instituto Infnet                                             Forense Computacional | Retestes e Parte 2


HTTP, FTP e SIP e 1.384 registros RTP. A ﬂag da atividade reproduz a frase obrigatória do
enunciado. A reconstrução utilizou dpkt e TShark.


Correlação e limites. A primeira captura documenta senha HTTP em claro e transferên-
cia de um executável por FTP. A segunda documenta uma imagem transferida por HTTP e
uma chamada RTP. Como as capturas pertencem a cenários e sub-redes independentes, não se
associam automaticamente ao caso Autopsy AT-NTFS-01. A correlação de incidente exigiria
identiﬁcadores de endpoint, hashes de arquivo, relógios coerentes e evidência de proveniência
compartilhada. O resumo dessa distinção consta de xplico_correlacao_incidente.txt.


4.4  Atividade 4 – Análise forense integrada de tráfego de rede

Fontes, ferramentas e delimitação. O discente examinou duas fontes de tráfego indepen-
dentes e manteve seus contextos separados. A primeira foi SBT-PCAP2.pcapng, do repositório pú-
blico tanupatwal/pcap-network-analysis, commit 17880efe209881e465709f2aa25bd6e3671b2bf3.
O hash SHA-256 registrado para o arquivo de origem é B66799AB79ADA2069D3EE875EBBCF1B532B4208FC17DE977
Como o NetworkMiner 3.2 empregado nesta atividade não abriu o formato PCAPNG, o discente
preservou a origem e converteu uma cópia para PCAP clássico com o TShark 4.6.10. A cópia,
captura_integrada.pcap, possui 4.368 quadros e SHA-256 A0FCAF1F4D12249376B82FA65DD4A49ED89BDBA8595
A segunda fonte é captura_tcpdump.pcap, cópia da captura local feita na Atividade 2 entre
os endereços 10.77.0.10 e 10.77.0.20. Ela documenta outro ﬂuxo, outro intervalo e outro
propósito. Os arquivos de registro produzidos nesta etapa são networkminer_analise.txt,
wireshark_forense.txt, tcpdump_filtros.txt, analise_forense_rede_integrada.txt e
correlacao_rede_disco.txt [14, 13, 11].


4.4.1  Mapa didático dos arquivos e sua proveniência

Para interpretar os resultados, é necessário distinguir a evidência de entrada, os arquivos deri-
vados e os relatórios. Eles formam uma árvore de dependências: o resultado derivado depende
de uma captura especíﬁca, e não deve ser tratado como uma nova fonte independente. O nome
e a localização abaixo correspondem aos artefatos mantidos em Parte_2/Atividade_4.


SBT-PCAP2.pcapng É o arquivo de origem obtido do repositório GitHub indicado no parágrafo
      anterior. Ele contém os registros de quadros e metadados da captura pública. O hash e o
     commit ﬁxam qual versão do conteúdo foi examinada. O repositório fornece a evidência
     de rede, não os resultados interpretados: a leitura, seleção de campos, reconstrução de
      objetos, cálculo de hash e elaboração dos relatórios foram procedimentos da atividade.

captura_integrada.pcap É uma cópia derivada no formato PCAP clássico, convertida do
   PCAPNG com TShark para compatibilidade com o NetworkMiner gratuito. Seu SHA-256
      é diferente porque o arquivo contém estrutura e metadados de encapsulamento reformula-
      dos; isso não indica, por si só, mudança nos dados de cada pacote. O PCAPNG original foi
     preservado como referência. A cópia foi lida por TShark e importada pelo NetworkMiner,
     que apresentou 4.368 quadros.

captura_tcpdump.pcap É uma cópia byte a byte de Parte_2/Atividade_2/at2_http.pcap.
   A igualdade dos SHA-256 (528A240A...50F0ACD3) demonstra que a cópia conserva os
    mesmos bytes do arquivo anterior. Ela não deriva de captura_integrada.pcap: os IPs,
     a porta de serviço, a data/contexto e a origem são diferentes. O conteúdo foi coletado
     no enlace virtual de laboratório com tcpdump dentro do convidado Linux, e não deve ser
     confundido com captura do cabo físico do computador hospedeiro.



Gabriel Domingues Silva        Turma 26E4-4 | TP1–TP3 e atividades práticas               Página 32 de 42

### Página 36

Instituto Infnet                                             Forense Computacional | Retestes e Parte 2


artefatos_extraidos/index.html É um objeto HTTP  reconstituído do ﬂuxo apontado
      pelo quadro  inicial 4100.  O TShark  associa os bytes à resposta HTTP do host
     192.168.56.111:80, com tamanho de 10.789 bytes e SHA-256 3FF42B56D5EB5DB1660789525B06A098AA61
   O caminho de extração mantém o diretório de saída separado da captura; assim, a ferra-
     menta não sobrescreve a fonte.

artefatos_extraidos/password.txt É o corpo da resposta ao GET /password.txt, obser-
     vado a partir do quadro 4121 e respondido com HTTP 200 no quadro 4123. O arquivo con-
     tém 26 bytes e SHA-256 4DC1FD9470DA491DB05D1098B6086D52CAAF4F4BD6FD88F9ED73F0B9D3BDF1E9.
   A cadeia de texto demonstra que, naquele ﬂuxo sem TLS, o corpo estava disponível ao
     observador da captura. O conteúdo é dado derivado do PCAP e não signiﬁca que a senha
     pertença ao aluno ou a qualquer sistema atual.

artefatos_extraidos/malware.exe É a reconstrução de 73.802 bytes que o NetworkMiner sal-
     vou a partir do ﬂuxo de dados FTP associado a RETR malware.exe. O objeto foi copiado
     da pasta de arquivos montados pela ferramenta para o diretório de evidências derivadas.
     Seu SHA-256 é 496B681D9ACE130F43633480F69C577F4BAE180A5F273B1F610D888E55CF37EB.
   A cópia não foi executada. O rótulo malware.exe é nome transportado no comando FTP;
      classiﬁcar o conteúdo como malware requer análise adicional por assinatura, estrutura,
     reputação e comportamento.

networkminer_analise.txt Registra a versão do NetworkMiner, a captura aberta, o inventário
     de hosts que a ferramenta inferiu, a credencial apresentada, os objetos reconstruídos e os
      limites dessas interpretações. Trata-se do diário textual dos resultados do NetworkMiner,
     não de outro arquivo de captura.

wireshark_forense.txt Registra a análise feita por TShark 4.6.10, os ﬁltros de exibição, os
     quadros selecionados, a hierarquia de protocolos e a comparação independente com o
     NetworkMiner. O uso de TShark pela linha de comando é parte do conjunto Wireshark;
     o registro não aﬁrma que uma interface gráﬁca tenha criado ou alterado os pacotes.

tcpdump_filtros.txt Descreve a captura tcpdump da Atividade 2, seu escopo TCP/8080, a
      interface virtual vista pelo convidado, o número de pacotes e os ﬁltros BPF que podem ser
     usados na leitura do PCAP. Distingue opções executadas durante aquisição de expressões
     demonstrativas de leitura, evitando atribuir uma operação ao arquivo sem evidência.

correlacao_rede_disco.txt Documenta a comparação entre o corpo PDF obtido na sessão
   HTTP local e o objeto correspondente no Autopsy. O elo entre essas duas fontes é o SHA-
     256 comum dos 18.505 bytes, junto ao contexto do laboratório. O documento também
      explica por que esse elo não conecta o PCAP público de treinamento ao caso de disco.

analise_forense_rede_integrada.txt Consolida os resultados e a interpretação DFIR em
    uma narrativa única, mas preserva a separação entre o PCAP público, a captura tcpdump
      local e a imagem analisada pelo Autopsy. A integração é analítica: compara fontes com
      proveniência e perguntas distintas; não concatena eventos em uma cronologia artiﬁcial.

flag_atividade4.txt É o arquivo curto de conclusão requerido para identiﬁcar a etapa de rede
      integrada. Não contém evidência técnica nova; serve como marcador textual de entrega e
     não substitui os registros detalhados.





Gabriel Domingues Silva        Turma 26E4-4 | TP1–TP3 e atividades práticas               Página 33 de 42

### Página 37

Instituto Infnet                                             Forense Computacional | Retestes e Parte 2


                                                                Objetos HTTP
                                                                          e FTP
             PCAPNG             TShark +
                      público             NetworkMiner

              PCAP            PDF no             Comparação
               tcpdump local            Autopsy              por SHA-256


             Figura 19: Proveniência das duas capturas e dos objetos derivados.


Como uma evidência se transforma em relatório. O ﬂuxo pode ser entendido como uma
série de transformações controladas: arquivo de captura de origem →validação de formato e
hash →dissecação de quadros →ﬁltragem analítica →remontagem de ﬂuxos →exportação
de objetos →comparação e interpretação →relatório. Em cada seta ocorre uma decisão de
software. O hash do original permite voltar à entrada e veriﬁcar que ela não mudou; o hash do
derivado permite veriﬁcar que duas cópias exportadas coincidem. Guardar o nome, a origem e o
quadro inicial do objeto permite refazer o caminho lógico da conclusão. Sem essa ligação, uma
pasta com arquivos extraídos perde a relação demonstrável com o tráfego que os produziu.


4.4.2  Relação entre hardware, sistema operacional e aquisição realizada

A sequência conceitual completa começa quando um sinal chega a uma interface de rede. Na
captura pública desta atividade, esse trabalho de aquisição ocorreu antes da análise: o analista
recebe um PCAP já armazenado e não controla a placa, o switch nem o ponto original de coleta.
O equipamento que produziu aquela captura pode ter usado NIC física, espelhamento de porta,
roteador, máquina virtual ou sensor dedicado; o arquivo, sem metadados adicionais, não prova
qual arquitetura foi empregada. A explicação de hardware permite entender como limitações de
aquisição surgem, mas não autoriza atribuir uma NIC especíﬁca à fonte GitHub.

     Na coleta tcpdump da Atividade 2, o convidado QEMU expôs ao Linux uma interface
de rede virtual baseada no dispositivo virtio. O convidado observou quadros Ethernet lógicos
(EN10MB) que o backend de rede do hipervisor encaminhava entre as máquinas do laboratório.
A interface virtual tem ﬁlas e buﬀers próprios; o hipervisor agenda a transferência das descrições
de quadros entre processos/convidados. O pacote visto no convidado representa a camada de
enlace virtual daquele arranjo. Ele não é necessariamente um quadro elétrico capturado na placa
física do host. Essa diferença explica por que o arquivo comprova o diálogo entre os IPs virtuais
observado dentro do laboratório, mas não mede o tráfego externo do hospedeiro.

    Em uma NIC física, o PHY converte impulsos ou sinais ópticos em bits e o MAC delimita
quadros Ethernet. A controladora valida campos e deposita os dados em buﬀers de recepção.
Descritores em anel relacionam buﬀers à memória do sistema. Com DMA, o hardware transfere
os bytes à RAM e sinaliza a CPU; o driver libera os descritores e coloca os dados no caminho do
kernel. Em cargas elevadas, várias ﬁlas, RSS e processamento em núcleos distintos aumentam
vazão. Se a placa, o driver, o kernel ou o consumidor da captura não acompanhar a taxa de
chegada, buﬀers se enchem e pacotes podem ser perdidos antes da gravação. Um sensor externo
em TAP recebe uma cópia física do enlace; SPAN espelha tráfego segundo a conﬁguração do
switch e pode sofrer oversubscription. Uma captura no próprio host vê o pacote em outro estágio
e pode incluir/omitir efeitos de NAT, oﬄoad ou ﬁrewall.

    O tcpdump solicita ao kernel os quadros disponíveis por uma interface de captura e grava
registros no formato PCAP. A NIC, driver, kernel e processo de usuário cooperam: a placa não
“salva o PCAP” diretamente. O formato é construído pelo software de captura, que associa
a cada quadro timestamp, tamanho observado e informação do enlace. O sistema operacional
escreve em buﬀers de arquivo; o cache de páginas pode atrasar a gravação física. Ao fechar


Gabriel Domingues Silva        Turma 26E4-4 | TP1–TP3 e atividades práticas               Página 34 de 42

### Página 38

Instituto Infnet                                             Forense Computacional | Retestes e Parte 2


corretamente o arquivo, cabeçalhos e registros ﬁcam consistentes. Queda de energia, término
abrupto, falta de espaço ou erro de escrita podem truncar o último bloco. Portanto, tamanho
plausível e hash calculado depois do fechamento são veriﬁcações úteis, embora não provem que
a coleta cobriu tudo.

    O timestamp pode ser atribuído pelo relógio do kernel ou, conforme a placa e conﬁgu-
ração, por hardware. Marcação mais precisa não corrige relógio desalinhado. Um convidado
virtual pode herdar o relógio do host, sofrer pausas de agendamento ou ajustar horário; times-
tamp do PCAP local e timestamp de uma captura pública têm bases e incertezas distintas.
Assim, o relógio relativo do PCAP GitHub ordena eventos dentro daquele arquivo, e o relógio
UTC reportado é a convenção de leitura da ferramenta. Ele não pode ser usado como elo cro-
nológico para a captura QEMU ou para o Autopsy sem sincronização e proveniência temporal
independentes.


Interação entre TShark, dissectors e arquivos no armazenamento. O TShark lê cada
registro sequencialmente, interpreta o tipo de enlace, valida comprimentos declarados e invoca
dissectors [11]. Um dissector transforma bytes em campos tipados: portas, ﬂags, opções TCP,
método HTTP, códigos de resposta e comandos FTP. O motor de ﬁltros compara esses campos
à expressão informada. Quando o comando usa -T fields, a saída tabular contém somente
campos selecionados; não inclui todos os bytes do quadro. A inspeção resumida serve à triagem,
enquanto os bytes do pacote e a remontagem de ﬂuxo continuam necessários para validar um
achado.

     Ao exportar objetos HTTP, o TShark usa a dissecação e remontagem de aplicação para as-
sociar corpo e metadados da resposta e grava uma cópia em diretório escolhido. O arquivo expor-
tado é uma nova sequência de bytes em outro inode e pode receber data de criação/modiﬁcação
do sistema de análise. Essa data local registra a exportação, não o momento em que o servidor
criou o documento. No caso de password.txt, o corpo curto preserva exatamente a represen-
tação fornecida pela resposta; em conteúdo maior, compressão, codiﬁcação de transferência ou
fragmentação exigiriam mais cuidado para validar comprimento e integridade. A exportação
é reprodutível somente quando se preservam PCAP, versão da ferramenta, método, campos e
ﬂuxo de origem.

    O NetworkMiner implementa outra cadeia de parsing [13]. Ele varre registros, identiﬁca
endpoints e protocolos, procura padrões de credenciais e reconstitui objetos para separá-los
em abas. O rótulo do host pode derivar de NetBIOS, respostas de aplicação, opções TCP ou
outros identiﬁcadores; a categoria do sistema operacional é uma estimativa. A aba Credentials
interpreta texto do protocolo e organiza usuário, senha, servidor e validade aparente. A aba Files
associa objetos aos ﬂuxos que os transportaram. A distinção entre “um campo foi capturado” e
“uma conta é válida” é essencial: o comando FTP PASS foi visto, e a resposta 230 foi vista, mas
a interface mantém o estado da senha como desconhecido fora da troca observada.

     Quando ferramentas diferentes concordam, essa concordância sustenta reprodutibilidade
do parsing: a mesma requisição, resposta, comando e tamanho foram obtidos do mesmo conjunto
de quadros. Não representa uma segunda aquisição independente, pois ambas leem os mesmos
bytes e herdam as mesmas perdas ou manipulações da captura original. Uma veriﬁcação mais
forte usa método complementar: conferir número de quadro, seguir a conversa, calcular hash
do arquivo exportado e comparar com extração independente quando houver uma segunda im-
plementação. Na atividade, o NetworkMiner e o TShark concordaram sobre hosts, respostas
HTTP, sessão FTP, senha em claro e transferência; o hash da fonte mantém a ligação com a
versão examinada.





Gabriel Domingues Silva        Turma 26E4-4 | TP1–TP3 e atividades práticas               Página 35 de 42

### Página 39

Instituto Infnet                                             Forense Computacional | Retestes e Parte 2


4.4.3  Base teórica: do sinal físico ao dado de aplicação

Uma captura de rede é o resultado de uma cadeia que começa no meio de transmissão e termina
em um arquivo interpretável. Em Ethernet cabeada, o meio transporta símbolos elétricos ou
ópticos. O PHY recupera a temporização e os bits; o bloco MAC identiﬁca os quadros, endereços
e campos de controle. Quadros inválidos podem ser descartados ainda pela interface. Em Wi-
Fi, a captura depende de modo de operação, canal, cabeçalhos radiotap e da possibilidade de
observar retransmissões e metadados próprios do rádio. Portanto, um PCAP não é uma visão
universal do que “aconteceu na rede”: registra o que uma interface, em determinado ponto e
conﬁguração, conseguiu observar.

      Dentro da placa de rede, buﬀers e ﬁlas temporárias absorvem diferenças de velocidade
entre o enlace e o processamento. A NIC usa descritores de recepção em anéis de memória;
com DMA, move quadros entre esses buﬀers e a RAM sem exigir que a CPU copie cada palavra
[20]. Interrupções notiﬁcam quadros disponíveis, enquanto mecanismos como NAPI no Linux
alternam interrupção e polling para lidar com carga alta. Receive Side Scaling pode distribuir
ﬂuxos entre ﬁlas e núcleos. Se ﬁlas se esgotam, o driver ou a aplicação pode perder pacotes.
O contador de perda medido pelo processo de captura é relevante, mas não detecta, por si,
perdas no switch, em uma porta espelhada, na própria NIC antes da contagem ou antes do
ponto monitorado.

    O sistema operacional acrescenta outra fronteira. O driver entrega descritores e dados ao
kernel, a pilha identiﬁca Ethernet, ARP, IPv4 ou IPv6, TCP ou UDP e, em seguida, a aplicação
de captura recebe os quadros por uma API como libpcap/Npcap. Um ﬁltro de captura pode
descartar cedo o que não pertence ao escopo, reduzindo carga e volume gravado. Essa escolha
é irreversível para aquela aquisição: pacotes excluídos não podem ser recuperados do arquivo.
Filtros de exibição do Wireshark atuam depois da leitura e permitem inspecionar subconjuntos
sem alterar a fonte.  Confundir esses dois ﬁltros leva a conclusões erradas sobre ausência de
tráfego.

     Também há transformações de desempenho entre a NIC e o observador. Checksum of-
ﬂoad pode deixar no buﬀer capturado um checksum aparentemente incorreto porque o hardware
ainda o calcularia antes da transmissão. TSO/GSO podem apresentar ao software um bloco
TCP grande que o adaptador dividirá em quadros; GRO/LRO podem agregar quadros recebi-
dos. Assim, tamanho e fronteiras dos pacotes em uma captura no host podem não reproduzir
exatamente os quadros no cabo. Uma captura em TAP ou porta SPAN, no caminho correto,
responde a outra pergunta que uma captura local no endpoint. A metodologia anota ponto
de coleta, interface, ﬁltro, timestamp, fuso, tamanho de snapshot e estatísticas de perda para
tornar a perspectiva veriﬁcável.

    O arquivo PCAP armazena metadados da captura e registros de quadros, como precisão
temporal, tipo de enlace e comprimento capturado [11]. Em cada registro, o comprimento
capturado pode ser menor que o comprimento original quando se usa truncamento por snapshot.
O PCAPNG comporta múltiplas interfaces e metadados por interface, mas não é aceito por todos
os analisadores. A conversão para PCAP clássico pode simpliﬁcar compatibilidade, porém pode
perder informação de interface, comentários ou resolução temporal. Por isso, a evidência de
origem é preservada, a conversão é tratada como derivada e ambos os hashes são registrados.
Um hash conﬁrma a igualdade dos bytes em cópias comparadas; não autentica quem criou
historicamente o arquivo nem comprova que os pacotes são genuínos.


4.4.4  Base teórica: decodiﬁcação, estado e reconstrução de ﬂuxo

Wireshark e TShark compartilham os dissecadores de protocolo. O leitor identiﬁca o encap-
sulamento de enlace e passa cada camada a um dissecador: Ethernet, ARP, IP, transporte e



Gabriel Domingues Silva        Turma 26E4-4 | TP1–TP3 e atividades práticas               Página 36 de 42

### Página 40

Instituto Infnet                                             Forense Computacional | Retestes e Parte 2


protocolo de aplicação. Portas conhecidas ajudam na identiﬁcação, mas não são prova:  apli-
cações podem usar portas não convencionais, e dados criptografados ou incompletos podem
impedir dissecação. O campo Info é um resumo gerado por heurísticas e dissecação; o analista
pode expandir o quadro, conferir os bytes, comparar direções e examinar a conversa completa
[11].

    TCP entrega um ﬂuxo ordenado de bytes, não mensagens com os mesmos limites dos
quadros [23].  Para reconstruí-lo, o analisador agrupa pacotes pela tupla de origem, porta,
destino e porta, identiﬁca a conexão e ordena dados pelos números de sequência. Retransmissões
e segmentos sobrepostos requerem política de resolução; lacunas indicam bytes não capturados,
e reutilização de uma mesma tupla em tempos distintos exige delimitar as conexões. Um ﬂuxo
exibido de maneira legível pode ocultar esses aspectos se a captura for truncada ou parcial. O
exame registra quadros, direção, timestamp e estado da sessão junto à interpretação textual.

    HTTP sem TLS transporta método, URI, cabeçalhos e, em determinadas respostas, o
próprio corpo em claro. Uma resposta 200 signiﬁca que o servidor retornou conteúdo com
esse status naquela sessão; não informa a identidade civil do solicitante nem que uma pessoa
visualizou o resultado. O FTP tradicional mantém comandos e respostas em um canal de
controle, comumente TCP/21, e transmite dados em uma conexão separada. No modo ativo
observado, o cliente anuncia um endereço e uma porta por meio de PORT; o servidor inicia o canal
de dados para aquele destino. O comando RETR solicita leitura de um objeto remoto. A resposta
230 documenta que o servidor aceitou a autenticação no protocolo, mas não demonstra uma conta
persistente no sistema operacional. Como FTP não criptografado não protege conﬁdencialidade,
credencial e comando podem ser recuperados por quem acessa a captura.

    O NetworkMiner realiza análise passiva e organiza pacotes em entidades de triagem: hosts,
sessões, credenciais e arquivos reconstruídos [13]. Os nomes e sistemas operacionais apresentados
são ﬁngerprints construídos a partir de protocolos, anúncios, opções TCP e outros indícios;
são classiﬁcações prováveis, não inventário autenticado.  Arquivos extraídos são produtos de
uma remontagem, e seu nome não prova execução no destino. O Wireshark/TShark oferece
controle granular sobre campos, ﬁltros, dissecação e exportação.  Usar duas implementações
independentes é útil porque concordância entre parsers reforça a reprodutibilidade da leitura,
mas não elimina uma falha comum de origem, uma captura falsiﬁcada ou erro em ambos os
parsers.


4.4.5  Procedimento e leitura dos resultados

O discente obteve e ﬁxou o commit do repositório de captura, preservou o PCAPNG e veriﬁcou
os hashes. Converteu a cópia para PCAP clássico para compatibilidade com o NetworkMiner
3.2 e validou a leitura com TShark. A aba Hosts apresentou quatro endereços: 192.168.56.1,
reconhecido como MBP-S02917 (Other); 192.168.56.103, reconhecido como IEWIN7/WORKGROUP
(Windows); 192.168.56.111, classiﬁcado como Linux; e o broadcast 192.168.56.255. O painel
de caso registrou 4.368 quadros e janela UTC de 09/02/2020, 00:10:48 a 00:14:16. O TShark
contabilizou 348.608 bytes, 4.356 quadros IP, 4.339 TCP, 17 UDP e 12 ARP. As estatísticas
de endpoints contabilizaram 4.352 pacotes para 192.168.56.1, 2.319 para 192.168.56.103,
2.033 para 192.168.56.111 e oito para broadcast. Pacotes por endpoint podem ser contados
em ambos os lados de uma conversa e não devem ser somados como número de quadros únicos.

     No  TShark,  o  discente  aplicou  ﬁltros  de  exibição http.request,  ftp.request,
ftp.response e ftp-data, exportando números de quadro, tempo relativo, endereços, portas,
protocolo e resumo do pacote.  Os ﬁltros selecionam campos decodiﬁcados após a leitura e
deixam o original intocado. A requisição GET /index.html ocorreu no quadro 4100 e recebeu
HTTP 200 no quadro 4111. A requisição GET /password.txt ocorreu no quadro 4121 e
recebeu HTTP 200 text/plain no quadro 4123. O NetworkMiner reconstruiu index.html com



Gabriel Domingues Silva        Turma 26E4-4 | TP1–TP3 e atividades práticas               Página 37 de 42

### Página 41

Instituto Infnet                                             Forense Computacional | Retestes e Parte 2


10.789 bytes e password.txt com 26 bytes. O segundo arquivo contém WebAdmin Password:
sbt123.  Esse valor é um segredo demonstrativo presente na captura de treinamento.  Sua
exposição comprova o risco do protocolo em claro, não uma senha real ou reutilizável do
discente.

     No ﬂuxo FTP, o cliente 192.168.56.103 conectou-se ao serviço de controle do host
192.168.56.1.  A  sequência decodiﬁcada  inclui USER anonymous,  PASS IEUser@IEWIN7
e resposta 230 Login successful.  O campo Password da ferramenta contém a cadeia
observada, enquanto Valid login permanece Unknown; a resposta do protocolo conﬁrma
a  aceitação naquele  serviço  e momento,  não a  validade  fora da  sessão.  O comando
PORT 192,168,56,103,192,32 codiﬁca a porta 192 × 256+32=49184.  Em seguida, RETR
malware.exe  solicita o objeto,  e a ferramenta reconstrói 73.802 bytes através do canal
TCP/49184. O servidor responde 226 Transfer complete. Tais respostas tornam consistente
a interpretação de uma transferência concluída pelo protocolo; não provam que o arquivo foi
executado, abriu um processo ou causou comprometimento.

    O perﬁl do ﬂuxo também explica por que uma inspeção limitada à porta 21 seria incom-
pleta: comandos aparecem no canal de controle, mas o conteúdo binário segue pela conexão
de dados negociada. A relação é observada correlacionando endereço anunciado, resposta do
servidor, nova conexão e temporização. Em FTP passivo, a direção de abertura e os comandos
negociados seriam diferentes. Em qualquer modo, NAT, ﬁltragem, portas dinâmicas ou captura
parcial podem impedir associar o canal de dados ao controle. A análise combina o diálogo de
controle com a sessão TCP adicional em vez de tratar a porta conhecida como descrição integral
do protocolo.


              HTTP
                                FTP
                    quadro
                                USER/PASS            TShark +
                  4121 GET
                              RETR             NetworkMiner
                    quadro
                                         malware.exe
                  4123 ů 200
                     Senha e transferência observadas no PCAP. Execução
                     do arquivo e reutilização da senha não demonstradas.


        Figura 20: Evidências de protocolo e limites de inferência na captura pública.


4.4.6  Reteste tcpdump e correlação com o Autopsy

A captura  local captura_tcpdump.pcap provém da Atividade 2 e não é uma continua-
ção da captura pública.   Foi adquirida na interface eth0, tipo EN10MB, com escopo de
TCP/8080 no enlace de  laboratório.  O  registro mostra 15 pacotes capturados, 15  re-
cebidos pelo ﬁltro e zero descartes pelo kernel.  O  cliente 10.77.0.10:39804 requisitou
/a-text.pdf do serviço 10.77.0.20:8080. O corpo reconstituído tem 18.505 bytes, SHA-256
f8fedcd36b43ffa7b7b6d5d66bd3992c9bdab89f8e1025db41f77a9e3a7c629c.    Esse  valor  é
igual ao hash do PDF associado ao objeto 79 do Autopsy, também referenciado como objeto
175 na análise da sessão anterior. A igualdade indica identidade dos bytes examinados nas duas
fontes.

    O ﬂuxo de trabalho com tcpdump separa aquisição e leitura [12, 31]. Um ﬁltro BPF como
tcp port 8080 restringe o que será copiado para a captura quando usado durante aquisição;
se aplicado a -r, ﬁltra a exibição de um arquivo existente. A opção -nn evita consultas DNS
e resolução de nomes de serviços, que podem gerar tráfego externo e alterar o contexto da
observação. A opção -tttt apresenta horário legível, e o arquivo pode ser relido sem reabrir
interface de captura. O contador de perdas do kernel informa somente descartes contabilizados
naquele processo e não demonstra que o ponto de captura recebeu todo o tráfego que percorreu


Gabriel Domingues Silva        Turma 26E4-4 | TP1–TP3 e atividades práticas               Página 38 de 42

### Página 42

Instituto Infnet                                             Forense Computacional | Retestes e Parte 2


a rede.

    A correlação do PDF combina conteúdo idêntico, direção, requisição HTTP e contexto
conhecido de laboratório. Ainda assim, hash comum não responde quando e por quem o ar-
quivo foi criado, quem iniciou a transferência ou se os bytes foram adquiridos do disco antes da
transmissão. Para associar ao incidente seria necessário articular registros de endpoint, DHCP,
servidor, hipervisor, horários com deriva estimada, cadeia de custódia e identiﬁcadores per-
sistentes. O arquivo SBT-PCAP2.pcapng não possui correspondência de endereços, hashes ou
proveniência com AT-NTFS-01 e, portanto, permanece separado; seus eventos HTTP/FTP não
são atribuídos ao caso Autopsy.


Fundamentos físicos e operacionais dos ﬁltros. O ﬁltro de captura atua no caminho de
dados e pode reduzir cópias para espaço de usuário, armazenamento e processamento [31, 12].
Isso controla volume, mas também deﬁne uma fronteira de evidência: tráfego fora do ﬁltro ﬁca
ausente. Um ﬁltro de exibição opera no conjunto já gravado; permite formular perguntas iterati-
vas, como “quais requisições GET existem?” ou “quais ﬂags SYN/RST aparecem?”, sem alterar
os registros fonte.  Wireshark usa uma linguagem própria para ﬁltros de exibição, enquanto
tcpdump usa expressões BPF para seleção eﬁciente de pacotes. A sintaxe parecida não torna os
ﬁltros intercambiáveis.

     Na aquisição, o mecanismo de timestamp pode usar relógio de sistema, contador de
alta resolução ou timestamp fornecido pela interface. Precisão nominal não signiﬁca exatidão
absoluta. Deriva de relógio, virtualização, sincronização NTP, suspensão do host e atraso de ﬁla
podem deslocar eventos. A resolução de dois PCAPs exige normalizar fusos e comparar fontes
de tempo; a ordenação por timestamp bruto só é segura quando a base temporal é conhecida. O
intervalo UTC de uma captura pública e o relógio do convidado QEMU não formam uma linha
temporal comum por simples justaposição.


                 Observação                                       Veriﬁcação
                                         Observação
            GET e res-                                      hash do
                              FTP 226
                   posta 200                           PDF local


                        Limites: não há comprovação de senha reutilizada, exe-
                      cução de malware ou exﬁltração pela captura pública.


        Figura 21: Separação entre observação registrada e inferência não sustentada.


Interpretação DFIR e postura Red, Blue e Purple Team. A etapa Red limita-se ao
reconhecimento autorizado e à observação de como serviços respondem, sem transformar nomes
de arquivos em prova de execução [36]. A postura Blue preserva o tráfego, veriﬁca integridade,
examina exposição de conteúdo e delimita impacto. A análise Purple compara os eventos es-
perados com aqueles efetivamente registrados e converte achados em controles testáveis: exigir
HTTPS e FTPS/SFTP adequadamente conﬁgurados, eliminar credenciais compartilhadas, res-
tringir segmentos, monitorar comandos de transferência e correlacionar rede com telemetria de
endpoint. Em caso real, uma credencial exposta deve ser tratada como comprometida, rotaci-
onada e investigada conforme política de resposta; no relatório, a senha de treinamento não é
apresentada como credencial do ambiente do aluno.


Limites, cadeia de custódia e conclusão. Uma captura passiva não observa diretamente
tela, intenção, identidade civil, execução de arquivo ou alteração de disco.  Hostnames, ﬁn-
gerprints, URI, comandos de protocolo e nomes de arquivos são atributos técnicos sujeitos a
falsiﬁcação e interpretação. O SHA-256 detecta mudança entre cópias comparadas, mas não


Gabriel Domingues Silva        Turma 26E4-4 | TP1–TP3 e atividades práticas               Página 39 de 42

### Página 43

Instituto Infnet                                             Forense Computacional | Retestes e Parte 2


autentica a origem histórica. A conversão entre PCAPNG e PCAP gera artefato derivado; por
isso, a origem foi mantida com hash e commit. Os resultados convergentes de NetworkMiner
e TShark estabelecem que a captura pública contém HTTP sem TLS, uma cadeia de senha
legível e transferência FTP concluída pelo protocolo. A captura tcpdump separada mostra a
transferência HTTP do PDF no laboratório e permite correlação por hash com o objeto Au-
topsy. As duas fontes não são fundidas: a primeira demonstra comportamento de protocolos em
um repositório de treinamento; a segunda se relaciona ao arquivo examinado no laboratório. A
conclusão respeita essas fronteiras e distingue observação, interpretação e atribuição.


Reconstrução e limites da entrega.  Na captura pública, 192.168.56.1 pediu password.txt
a 192.168.56.111 no quadro 4121 e recebeu a resposta no 4123. No FTP, 192.168.56.103 solicitou
malware.exe a 192.168.56.1 como anonymous. O servidor declarou a transferência concluída. São
dois diálogos com clientes diferentes. Não há evidência de reutilização da senha ou execução. No
exercício SMTP, a sequência DATA, conteúdo MIME e resposta 250 ilustra como investigar uma
possível saída de dados. O registro do Kali lista três ferramentas, mas faltam saídas de versão
e isolamento e prova de execução do NetworkMiner no Kali. As capturas públicas substituem a
captura docente. A cronologia NTFS de 2020 e as transferências locais de 2026 não demonstram
um incidente histórico único.


5  Conclusão


Os retestes e as quatro atividades práticas documentam a aplicação de métodos de análise a
fontes de disco, memória e rede, com ferramentas, hashes e limites de interpretação explicitados.
A correlação entre fontes foi sustentada por atributos veriﬁcáveis, como conteúdo, identiﬁcadores
e contexto temporal, sem extrapolar observações para atribuições pessoais ou conclusões sobre
eventos não demonstrados. O conjunto oferece uma trilha técnica reproduzível dos procedimen-
tos e resultados dentro do escopo deﬁnido.





Gabriel Domingues Silva        Turma 26E4-4 | TP1–TP3 e atividades práticas               Página 40 de 42

### Página 44

Instituto Infnet                                             Forense Computacional | Retestes e Parte 2

Referências técnicas


 [1] KENT, K.; CHEVALIER, S.; GRANCE, T.; DANG, H. Guide to Integrating Forensic
    Techniques into Incident Response. NIST SP 800-86, 2006. https://csrc.nist.gov/pubs/
    sp/800/86/final.

 [2] KALI LINUX.  Oﬃcial  Kali  Linux  Docker  Images;  Get  Kali. Documentação  oﬁ-
      cial. https://www.kali.org/docs/containers/official-kalilinux-docker-images/;
    https://www.kali.org/get-kali/.

 [3] SLEUTH KIT.  ﬂs; The Sleuth Kit  tool overview. https://github.com/sleuthkit/
    sleuthkit/wiki/fls;    https://github.com/sleuthkit/sleuthkit/wiki/TSK_Tool_
    Overview.

 [4] THE LINUX KERNEL DOCUMENTATION. ext4 High Level Design. https://docs.
    kernel.org/filesystems/ext4/overview.html.

 [5] THE OPEN GROUP. dd – convert and copy a  ﬁle, POSIX.1-2017. https://pubs.
    opengroup.org/onlinepubs/9699919799/utilities/dd.html.

 [6] NIST. Secure Hash Standard (SHS), FIPS PUB 180-4. https://csrc.nist.gov/pubs/
    fips/180-4/upd1/final.

 [7] VOLATILITY FOUNDATION.  Volatility 3 documentation:  Windows  pslist,  netscan
     e symbol  tables. Versão consultada:  2.29.0. https://volatility3.readthedocs.io/
    en/latest/volatility3.plugins.windows.pslist.html;      https://volatility3.
    readthedocs.io/en/latest/volatility3.plugins.windows.netscan.html;    https:
    //volatility3.readthedocs.io/en/latest/symbol-tables.html.

 [8] SLEUTH KIT LABS. Autopsy Workﬂow, User Documentation 4.23.0. https://sleuthkit.
    org/autopsy/docs/user-docs/4.23.0/workflow_page.html.

 [9] ARKKO, J.; COTTON, M.; VEGODA, L. IPv4 Address Blocks Reserved for Documenta-
     tion. RFC 5737, 2010. https://www.rfc-editor.org/rfc/rfc5737.

[10] MOTA, E. forensics-samples: imagens de treinamento para análise de sistemas de arquivos.
    https://github.com/eribertomota/forensics-samples.

[11] WIRESHARK FOUNDATION. Wireshark User’s Guide;  TShark man  page. https:
    //www.wireshark.org/docs/wsug_html_chunked/; https://www.wireshark.org/docs/
    man-pages/tshark.html.

[12] TCPDUMP. tcpdump manual page. https://www.tcpdump.org/manpages/tcpdump.1.
    html.

[13] NETRESEC. NetworkMiner. https://www.netresec.com/?page=NetworkMiner.

[14] WAL,  T.  pcap-network-analysis:   SBT-PCAP2  training  capture.  GitHub.  Com-
    mit 17880efe209881e465709f2aa25bd6e3671b2bf3. https://github.com/tanupatwal/
    pcap-network-analysis.

[15] NMAP PROJECT. Nmap Network Scanning: Reference Guide. https://nmap.org/book/
    man.html.

[16] NETDISCOVER SCANNER. Netdiscover: active/passive ARP reconnaissance. Repositório
     oﬁcial. https://github.com/netdiscover-scanner/netdiscover.




Gabriel Domingues Silva        Turma 26E4-4 | TP1–TP3 e atividades práticas               Página 41 de 42

### Página 45

Instituto Infnet                                             Forense Computacional | Retestes e Parte 2


[17] SHODAN. Shodan REST API Documentation. https://developer.shodan.io/api.

[18] QEMU PROJECT. Network emulation: network backends and devices. https://www.qemu.
    org/docs/master/system/devices/net.html.

[19] LINUX KERNEL DOCUMENTATION. Virtio driver API. https://docs.kernel.org/
    driver-api/virtio/virtio.html.

[20] LINUX KERNEL DOCUMENTATION. Scaling in the Linux Networking Stack. https:
    //docs.kernel.org/networking/scaling.html.

[21] PLUMMER, D. C. An Ethernet Address Resolution Protocol. RFC 826, 1982. https://
    www.rfc-editor.org/rfc/rfc826.html.

[22] POSTEL,  J. Internet  Protocol. RFC 791,  1981. https://www.rfc-editor.org/rfc/
    rfc791.html.

[23] EDDY, W., ed. Transmission Control Protocol (TCP). RFC 9293, 2022. https://www.
    rfc-editor.org/rfc/rfc9293.html.

[24] POSTEL, J.; REYNOLDS, J. File Transfer Protocol (FTP). RFC 959, 1985. https://www.
    rfc-editor.org/rfc/rfc959.html.

[25] FIELDING, R. T.; NOTTINGHAM, M.; RESCHKE, J., eds. HTTP Semantics. RFC 9110,
     2022. https://www.rfc-editor.org/rfc/rfc9110.html.

[26] ROSENBERG, J. et al. SIP: Session Initiation Protocol. RFC 3261, 2002. https://www.
    rfc-editor.org/rfc/rfc3261.html.

[27] SCHULZRINNE, H. et al. RTP: A Transport Protocol for Real-Time Applications. RFC
     3550, 2003. https://www.rfc-editor.org/rfc/rfc3550.html.

[28] SCHULZRINNE, H.; CASNER, S. RTP Proﬁle for Audio and Video Conferences with
    Minimal Control. RFC 3551, 2003. https://www.rfc-editor.org/rfc/rfc3551.html.

[29] FORD-HUTCHINSON, P. Securing FTP with TLS. RFC 4217, 2005. https://www.
    rfc-editor.org/rfc/rfc4217.html.

[30] RESCORLA, E. The Transport Layer Security (TLS) Protocol Version 1.3. RFC 8446,
     2018. https://www.rfc-editor.org/rfc/rfc8446.html.

[31] TCPDUMP/LIBPCAP PROJECT. pcap-ﬁlter:  packet capture ﬁlter syntax. https://
    github.com/the-tcpdump-group/libpcap/blob/master/pcap-filter.manmisc.in.

[32] BANDLA, K. dpkt:  fast, simple packet creation/parsing. Repositório do projeto. https:
    //github.com/kbandla/dpkt.

[33] XPLICO PROJECT. Xplico:  Network Forensic Analysis Tool. Repositório do projeto.
    https://github.com/xplico/xplico.

[34] PROFESSORCAM.   forensics:    evidence.pcap  training  capture.  GitHub.  Commit
    34cae8fbc5940041d2f5eb376e2cdc58a08f31de.   https://github.com/ProfessorCam/
    forensics.

[35] NIST. Guide to Malware Incident Prevention and Handling for Desktops and Laptops. SP
    800-83 Rev. 1, 2013. https://csrc.nist.gov/pubs/sp/800/83/r1/final.

[36] NIST. Incident Response Recommendations and Considerations for Cybersecurity Risk Ma-
    nagement: A CSF 2.0 Community Proﬁle. SP 800-61 Rev. 3, 2025. https://csrc.nist.
    gov/pubs/sp/800/61/r3/final.



Gabriel Domingues Silva        Turma 26E4-4 | TP1–TP3 e atividades práticas               Página 42 de 42
