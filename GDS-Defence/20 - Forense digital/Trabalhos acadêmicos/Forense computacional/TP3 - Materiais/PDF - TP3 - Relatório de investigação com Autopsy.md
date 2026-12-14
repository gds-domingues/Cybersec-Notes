---
tipo: pdf-convertido
titulo_original: entrega_TP3
arquivo_origem: 99 - Anexos/Extraídos/Gabriel_Domingues_DR4_TP3/Entrega_TP3_Gabriel/entrega_TP3.pdf
sha256_pdf: 3b141737f4170e4a106a0c7cbb4f38095bd5003f7ef6491e99c6b066a2387c8d
paginas: 46
texto_extraido_caracteres: 68257
areas_relacionadas:
- area/resposta-a-incidentes
tags:
- area/forense-digital
- tipo/pdf-convertido
- origem/anexo
- estudo/pdf
- tema/forense
ocr: não necessário para texto digital
zip_origem: 99 - Anexos/Gabriel_Domingues_DR4_TP3.zip
trabalho_relacionado: 20 - Forense digital/Trabalhos acadêmicos/Forense computacional/TP3 - Linha do tempo de um caso no Autopsy.md
cobertura_conteudo: completa
responsavel: gds_area_20
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Conferir a quantidade de páginas e a fidelidade do texto convertido ao PDF original, incluindo tabelas, imagens e texto OCR.
papel_estudo: pdf
disciplina: Forense computacional
etapa: TP3
pratica_relacionada: gds-20-c1bf2face1
temas_anteriores:
- tema/dfir
- tema/seguranca-web
- tema/seguranca-de-redes
- tema/malware
areas_importadas:
- area/forense-digital
areas_de_origem:
- 19 - Resposta a incidentes
area_principal: 20 - Forense digital
ordem_etapa: 30
---
# PDF - TP3 - Relatório de investigação com Autopsy

[[00 - Início e mapas/Faculdade/Disciplina - Forense computacional|Forense computacional]]  ·  [[20 - Forense digital/Trabalhos acadêmicos/Forense computacional/TP3 - Linha do tempo de um caso no Autopsy|Trabalho]]

**PDF original:** [[99 - Anexos/Extraídos/Gabriel_Domingues_DR4_TP3/Entrega_TP3_Gabriel/entrega_TP3.pdf]]  
**Páginas:** 46 · **SHA-256:** `3b141737f4170e4a106a0c7cbb4f38095bd5003f7ef6491e99c6b066a2387c8d`  
**Área principal:** [[20 - Forense digital/Mapa - Forense digital|Forense digital]]
**Trabalho relacionado:** [[20 - Forense digital/Trabalhos acadêmicos/Forense computacional/TP3 - Linha do tempo de um caso no Autopsy|Gabriel Domingues DR4 TP3]]  
**Mapa do trabalho:** [[20 - Forense digital/Trabalhos acadêmicos/Forense computacional/TP3 - Materiais/Mapa mental - TP3 - Linha do tempo de um caso no Autopsy|Mapa mental do trabalho]]


## Índice do PDF

- Introdução (p. 4)
- Atividade 1 – Recuperação de arquivos e data carving (p. 4)
  - Fundamentação teórica (p. 4)
  - foremost_resultado.txt (p. 5)
  - scalpel_resultado.txt (p. 6)
  - photorec_resultado.txt (p. 7)
  - assinaturas_arquivo.txt (p. 8)
  - arquivo_interesse_forense.txt (p. 9)
  - flag_atividade1.txt (p. 10)
  - Comparação e limites da Atividade 1 (p. 10)
- Atividade 2 – Análise de memória com Volatility 3 (p. 10)
  - Fundamentação teórica (p. 10)
  - volatility_config.txt (p. 11)
  - volatility_perfil.txt (p. 12)
  - processos_ativos.txt (p. 13)
  - conexoes_rede.txt (p. 14)
  - modulos_injetados.txt (p. 15)
  - credenciais_dump.txt (p. 16)
  - flag_atividade2.txt (p. 17)
- Atividade 3 – Análise de malware e ransomware (p. 17)
  - Fundamentação teórica (p. 17)
  - artefatos_malware.txt (p. 18)
  - analise_estatica.txt (p. 19)
  - analise_dinamica.txt (p. 20)
  - iocs_persistencia.txt (p. 21)
  - indicadores_ransomware.txt (p. 22)
  - flag_atividade3.txt (p. 23)
- Atividade 4 – Autopsy Forensic Browser (p. 23)
  - Fundamentação teórica (p. 23)
  - autopsy_config.txt (p. 24)
  - autopsy_ingestao.txt (p. 25)
  - autopsy_timeline.txt (p. 26)
  - autopsy_artefatos.txt (p. 27)
  - relatorio_autopsy.html (p. 28)
  - flag_atividade4.txt (p. 29)
- Conclusão (p. 29)
- Referencial teórico ampliado (p. 29)
  - Preservação, aquisição e cadeia de custódia (p. 30)
  - Hashes e limites de identificação (p. 31)
  - Sistemas de arquivos, exclusão e espaço não alocado (p. 32)
  - Assinaturas e file carving (p. 33)
  - Validação de arquivos recuperados (p. 34)
  - Análise de memória volátil (p. 35)
  - Processos, conexões e coerência temporal (p. 36)
  - Regiões executáveis e inspeção de malware (p. 37)
  - Indicadores de ransomware e cautela causal (p. 38)
  - Análise de imagem de disco no Autopsy (p. 39)
  - Metadados temporais e timeline (p. 40)
  - Busca, classificação e priorização de artefatos (p. 41)
  - Reprodutibilidade e comparação de ferramentas (p. 42)
  - Relato técnico, limites e linguagem de conclusão (p. 43)
  - Glossário operacional (p. 44)
- Referências bibliográficas comentadas (p. 44)

## Conteúdo convertido

### Página 1

Forense Computacional: Disco,
Memória e Dispositivos Móveis




Nome: Gabriel Domingues  Turma: 26E4-4

Tema: TP3


Prof. Bruno Rodrigues
Instituto Infnet

### Página 2

Forense Computacional                                                TP3


Conteúdo


1  Introdução                                                                     3

2  Atividade 1 – Recuperação de arquivos e data carving                               3
    2.1  Fundamentação teórica .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .   3
    2.2  foremost_resultado.txt .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .   4
    2.3  scalpel_resultado.txt .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .   5
    2.4  photorec_resultado.txt .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .   6
    2.5  assinaturas_arquivo.txt   .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .   7
    2.6  arquivo_interesse_forense.txt  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .   8
    2.7  ﬂag_atividade1.txt  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .   9
    2.8  Comparação e limites da Atividade 1 .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .   9

3  Atividade 2 – Análise de memória com Volatility 3                                  9
    3.1  Fundamentação teórica .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .   9
    3.2  volatility_conﬁg.txt   .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  10
    3.3  volatility_perﬁl.txt  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  11
    3.4  processos_ativos.txt   .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  12
    3.5  conexoes_rede.txt   .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  13
    3.6  modulos_injetados.txt  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  14
    3.7  credenciais_dump.txt   .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  15
    3.8  ﬂag_atividade2.txt  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  16

4  Atividade 3 – Análise de malware e ransomware                                   16
    4.1  Fundamentação teórica .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  16
    4.2  artefatos_malware.txt  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  17
    4.3  analise_estatica.txt .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  18
    4.4  analise_dinamica.txt  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  19
    4.5  iocs_persistencia.txt  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  20
    4.6  indicadores_ransomware.txt .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  21
    4.7  ﬂag_atividade3.txt  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  22

5  Atividade 4 – Autopsy Forensic Browser                                          22
    5.1  Fundamentação teórica .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  22
    5.2  autopsy_conﬁg.txt  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  23
    5.3  autopsy_ingestao.txt .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  24
    5.4  autopsy_timeline.txt .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  25
    5.5  autopsy_artefatos.txt   .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  26
    5.6  relatorio_autopsy.html .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  27
    5.7  ﬂag_atividade4.txt  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  28

6  Conclusão                                                                    28

7  Referencial teórico ampliado                                                    28
    7.1  Preservação, aquisição e cadeia de custódia   .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  29
    7.2  Hashes e limites de identiﬁcação    .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  30
    7.3  Sistemas de arquivos, exclusão e espaço não alocado   .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  31
    7.4  Assinaturas e ﬁle carving    .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  32
    7.5  Validação de arquivos recuperados   .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  33
    7.6  Análise de memória volátil .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  34
    7.7  Processos, conexões e coerência temporal    .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  35
    7.8  Regiões executáveis e inspeção de malware .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  36
    7.9  Indicadores de ransomware e cautela causal   .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  37


                                          1

### Página 3

Forense Computacional                                                TP3



   7.10 Análise de imagem de disco no Autopsy   .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  38
   7.11 Metadados temporais e timeline .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  39
   7.12 Busca, classiﬁcação e priorização de artefatos   .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  40
   7.13 Reprodutibilidade e comparação de ferramentas .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  41
   7.14 Relato técnico, limites e linguagem de conclusão    .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  42
   7.15 Glossário operacional .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  43

8  Referências bibliográﬁcas comentadas                                            43





                                          2

### Página 4

Forense Computacional                                                TP3


1  Introdução


A perícia computacional procura identiﬁcar, preservar, examinar e comunicar vestígios digitais de
forma reproduzível. Uma conclusão técnica depende da origem e integridade da fonte, do método
aplicado, da validação dos resultados e da possibilidade de repetir a análise. A distinção entre
observação e inferência é central: encontrar uma extensão incomum é uma observação; concluir que
houve criptograﬁa exige evidência adicional sobre o conteúdo.

Este relatório reúne as quatro atividades do TP3 em terceira pessoa. Cada subseção mantém o nome
do arquivo solicitado no enunciado e apresenta fundamento técnico, procedimento documentado,
resultados disponíveis e limites. As versões citadas são as registradas nas anotações fornecidas; não
se aﬁrma que sejam as versões mais recentes.

As fontes são distintas: pendrive-logistica.dd foi usada no carving; ws-log04-memoria.raw,
na análise de memória; a amostra didática svc_update, na análise de malware; e ws-log04.dd, no
Autopsy. O DVWA é uma aplicação web para treinamento e não fornece, por si só, as imagens de
disco ou memória examinadas aqui. Assim, seus resultados não são atribuídos ao DVWA.


2  Atividade 1 – Recuperação de arquivos e data carving


2.1  Fundamentação teórica

A exclusão lógica normalmente remove ou altera referências do sistema de arquivos, mas não apaga
imediatamente todos os bytes do arquivo. Enquanto os blocos não forem reutilizados, parte do
conteúdo pode permanecer na mídia. A recuperação baseada no sistema de arquivos tenta recons-
truir metadados e vínculos de diretório; o ﬁle carving procura estruturas diretamente nos setores,
inclusive quando a entrada original não está disponível.

O carving é útil em espaço não alocado e em sistemas de arquivos daniﬁcados, mas não reconstrói
toda a semântica do sistema de arquivos. Arquivos fragmentados podem ser recuperados parci-
almente, e dados sobrescritos deixam de estar disponíveis. A saída deve ser gravada em destino
separado; a imagem original deve permanecer sem alterações. Cada arquivo extraído precisa ser
validado e correlacionado com outros artefatos.





                                          3

### Página 5

Forense Computacional                                                TP3


2.2  foremost_resultado.txt

O Foremost procura assinaturas e regras de cabeçalho, rodapé ou estrutura deﬁnidas em sua con-
ﬁguração. A ferramenta percorre a imagem e tenta delimitar objetos compatíveis com os formatos
habilitados. A conﬁguração inﬂuencia a cobertura: tipos ausentes ou limites inadequados podem
deixar arquivos por recuperar ou produzir falsos positivos [1].

A imagem registrada foi /home/perito/evidencias/pendrive-logistica.dd, com 67.108.864 by-
tes e SHA-256 16a8b47fc708f226887847c4496a76fdcee925bca6a63ffa27c879a0098a1948. O
comando documentado foi:

foremost -i /home/perito/evidencias/pendrive-logistica.dd \
  -o /home/perito/casos/saida_foremost

A  conﬁguração  consultada   foi  /etc/foremost.conf;   a   auditoria   foi   conferida  em
saida_foremost/audit.txt. O registro indica seis arquivos:  três JPG, um PNG, um PDF
e um ZIP. Os oﬀsets anotados foram 2082304, 2095616 e 2108416 para JPG, 2121728 para PNG,
2124800 para PDF e 2125824 para ZIP. A auditoria também contém fragmentos associados a
“OPERACAO MARE ALTA - fase 3” e “cais 4 - galpao 7 - patio 2”. São pistas do cenário, não
identiﬁcação de pessoas nem prova isolada de atividade ilícita.





                                           4

### Página 6

Forense Computacional                                                TP3


2.3  scalpel_resultado.txt

O Scalpel aplica carving a partir dos tipos habilitados no arquivo de conﬁguração. O analista
deﬁne extensões, cabeçalhos e, quando aplicável, rodapés. Duas execuções só são comparáveis se a
imagem e as conﬁgurações forem conhecidas. A delimitação pelo primeiro rodapé encontrado pode
falhar quando o formato não tem tamanho ﬁxo ou os dados estão fragmentados.

A execução registrada foi Scalpel 1.60, com conﬁguração /home/perito/casos/scalpel.conf:

scalpel -c /home/perito/casos/scalpel.conf \
  -o /home/perito/casos/saida_scalpel \
  /home/perito/evidencias/pendrive-logistica.dd

O audit.txt registra quatro arquivos: três JPG e um PDF. Eles coincidem com quatro achados
do Foremost, nos oﬀsets 2082304, 2095616, 2108416 e 2124800. O PNG e o ZIP não aparecem na
saída do Scalpel nesta conﬁguração. A diferença é compatível com regras distintas; a contagem não
demonstra superioridade geral de uma ferramenta.





                                          5

### Página 7

Forense Computacional                                                TP3


2.4  photorec_resultado.txt

O PhotoRec é um recuperador baseado em assinaturas. Diferentemente de uma recuperação que
depende da árvore de diretórios, pode localizar conteúdo quando metadados do sistema de arquivos
estão ausentes ou daniﬁcados. Nomes e estrutura originais podem não ser recuperados; novos nomes
podem ser atribuídos aos itens encontrados [2]. A recuperação deve usar um destino separado, e
os arquivos precisam ser validados.

No registro da interface, foi selecionada a imagem pendrive-logistica.dd, a partição FAT32 LBA
[LOGISTICA], a opção Other e um diretório de destino separado. A tela informou seis arquivos
salvos. A listagem preservada contém três JPG, um PNG, um PDF e f0002104_anotacoes.zip, de
324 bytes. O diretório continha também report.xml, que não foi contado como arquivo recuperado.





                                          6

### Página 8

Forense Computacional                                                TP3


2.5  assinaturas_arquivo.txt

Uma assinatura, ou magic bytes, é uma sequência binária característica de um formato. Pode ser
mais conﬁável que a extensão, pois um nome pode ser alterado sem mudar o conteúdo. Carvers
procuram essas marcas para localizar inícios e, quando há regras de encerramento ou estrutura,
estimam limites do objeto.


                        Formato  Exemplo de assinatura inicial

                   JPEG    FF D8 FF
                 PNG     89 50 4E 47 0D 0A 1A 0A
                       ZIP      50 4B 03 04
                  PDF     25 50 44 46 (%PDF)


O registro relata inspeção do PNG recuperado com xxd. O cabeçalho começa com a assinatura
PNG e contém dimensões de 500 por 300 pixels. O Foremost consulta regras de cabeçalho, rodapé
e estrutura; o Scalpel aplica deﬁnições habilitadas; o PhotoRec identiﬁca padrões suportados. Uma
assinatura não garante integridade: bytes coincidentes dentro de outro conteúdo podem gerar falsos
positivos, e o carving não resolve sozinho a fragmentação.





                                          7

### Página 9

Forense Computacional                                                TP3


2.6  arquivo_interesse_forense.txt

A relevância de um arquivo é estabelecida por proveniência, integridade, contexto e correlação, não
apenas por seu nome. Textos recuperados podem orientar buscas por termos, horários ou locais
em outras fontes, mas devem ser tratados como pistas até haver conﬁrmação independente.

O  objeto  selecionado  foi  anotacoes.zip,  com  324  bytes,  listado  pelo  PhotoRec como
f0002104_anotacoes.zip. As anotações citadas mencionam “OPERACAO MARE ALTA - fase
3” e “cais 4 - galpao 7 - patio 2”. O conjunto pode orientar correlações adicionais, mas não prova
autoria, presença física nem ocorrência de crime.





                                          8

### Página 10

Forense Computacional                                                TP3


2.7  ﬂag_atividade1.txt

A ﬂag é um marcador textual solicitado pelo enunciado e não substitui comandos, auditoria ou
validação dos objetos recuperados. A frase exigida é:


                Recuperação de arquivos e data carving executados


2.8  Comparação e limites da Atividade 1


 Ferramenta  JPG PNG  PDF  ZIP / total

 Foremost      3     1      1       1 / 6
 Scalpel       3     0      1      0 / 4
 PhotoRec     3     1      1      1 / 6


Foremost e PhotoRec localizaram seis itens; Scalpel, quatro. A comparação considera conﬁguração,
integridade dos arquivos e possibilidade de fragmentação ou sobrescrita. A imagem original deve
ser preservada e seus hashes registrados antes e depois de cópias de trabalho.


3  Atividade 2 – Análise de memória com Volatility 3


3.1  Fundamentação teórica

A memória RAM contém dados voláteis que podem desaparecer quando o equipamento é desli-
gado: processos, módulos, conexões, parâmetros de execução e partes de dados carregados. Um
dump representa um estado especíﬁco, não um histórico completo. Seu valor depende da aquisição,
integridade do arquivo e documentação de horário, fuso e ferramenta.

O Volatility 3 organiza a análise em plugins e interpreta o dump por meio de camadas e símbolos
que descrevem estruturas do sistema operacional. Processos podem ser comparados por métodos
diferentes; conexões podem ser associadas a PID e linha de comando; regiões executáveis podem ser
veriﬁcadas por conteúdo. A correlação reduz falsos positivos, mas não dispensa análise contextual
[3].





                                          9

### Página 11

Forense Computacional                                                TP3


3.2  volatility_conﬁg.txt

O registro informa Kali Linux e Volatility 3 Framework 2.28.2. O dump ws-log04-memoria.raw
foi descrito como RAW, com SHA-256 38f44e7d7217b34d26077707a8b84be330c44d42c409e766
d1d1eda21d40724e. A primeira descompactação de um arquivo gzip incompleto falhou; depois de
obter o arquivo íntegro, a descompactação foi concluída.

Hashes permitem conﬁrmar que a cópia analisada não mudou. O hash do arquivo compactado e
o do RAW são diferentes porque identiﬁcam sequências de bytes diferentes. Os valores não foram
comparados com um hash de referência do professor.





                                          10

### Página 12

Forense Computacional                                                TP3


3.3  volatility_perﬁl.txt

Em versões antigas do Volatility, a seleção de perﬁl podia ser uma etapa explícita. No Volatility 3,
a identiﬁcação do sistema e a resolução de símbolos são conduzidas pela arquitetura de plugins e
pelo mecanismo de automação. A saída de windows.info ajuda a caracterizar o sistema, mas deve
ser preservada integralmente quando detalhes de compilação forem necessários.

vol -f /home/perito/evidencias/ws-log04-memoria.raw windows.info


A saída preservada identiﬁcou um sistema Windows e carregou símbolos para análises posteriores.
Os detalhes de compilação e versão do kernel não foram reproduzidos e não são inferidos aqui.





                                          11

### Página 13

Forense Computacional                                                TP3


3.4  processos_ativos.txt

A listagem de processos fornece uma visão dos objetos recuperados da memória. pslist percorre
estruturas ligadas pelo sistema; psscan pode encontrar objetos que não aparecem na lista ativa,
inclusive processos encerrados ou ocultos. Uma entrada encontrada por varredura não signiﬁca
automaticamente que o processo estava ativo no instante do dump.

vol -f /home/perito/evidencias/ws-log04-memoria.raw windows.pslist

Entre os exemplos preservados estavam System (PID 4), Registry (PID 92), smss.exe (PID 320),
services.exe (PID 632) e lsass.exe (PID 652). O processo destacado foi svc_update.exe, PID
4236 e PPID 3712, com criação aproximada às 09:11:35 UTC de 25/10/2026. A linha de comando
associou a execução ao caminho em AppData e a beacon.ps1. Isso justiﬁca correlação, mas não
revela sozinho o conteúdo do script.





                                          12

### Página 14

Forense Computacional                                                TP3


3.5  conexoes_rede.txt

O plugin windows.netscan procura estruturas relacionadas a endpoints de rede no dump. Um es-
 tado ESTABLISHED indica uma sessão estabelecida conforme a estrutura encontrada; não demonstra
 conteúdo transmitido nem intenção. Endereços, portas, protocolo, PID e horário precisam ser lidos
em conjunto.

 Entre as dez linhas ESTABLISHED registradas, a conexão de interesse foi 192.168.66.131:49746
-> 198.51.100.23:4444, associada ao PID 4236 (svc_update.exe) às 09:18:35 UTC. O endereço
198.51.100.23 é reservado para documentação e representa um indicador ﬁctício do cenário, não
um destino real. A listagem integral de netscan não foi preservada.





                                          13

### Página 15

Forense Computacional                                                TP3


3.6  modulos_injetados.txt

O plugin windows.malware.malfind procura regiões com propriedades que podem estar associadas
a código injetado. A permissão PAGE_EXECUTE_READWRITE permite escrita e execução na mesma
região e merece atenção.  Aplicações legítimas, como compiladores JIT e depuradores, também
podem usá-la; a permissão isolada não conﬁrma injeção. Conteúdo, mapeamento e contexto do
processo devem ser investigados.

A saída registra regiões desse tipo em SearchApp.exe (PID 5616), svc_update.exe (PID 4236)
e powershell.exe (PID 3340). O processo de interesse também aparece na linha de comando e
conexão descritas anteriormente. Essa convergência aumenta a prioridade de análise; os hexdumps
completos não foram preservados.





                                          14

### Página 16

Forense Computacional                                                TP3


3.7  credenciais_dump.txt

Credenciais podem permanecer temporariamente em memória, mas sua recuperação depende do
sistema, do instante da captura, de privilégios e do plugin disponível. A ausência de saída de um
comando não comprova ausência de credenciais no dump.

vol -f /home/perito/evidencias/ws-log04-memoria.raw windows.hashdump

A ferramenta respondeu que windows.hashdump era uma opção inválida de plugin nessa instalação.
Nenhum hash de senha ou credencial foi extraído por esse comando. O resultado é uma tentativa
sem sucesso, não uma extração bem-sucedida.





                                          15

### Página 17

Forense Computacional                                                TP3


3.8  ﬂag_atividade2.txt

A ﬂag registra o requisito textual e não substitui dump, comandos, saídas ou análise crítica. A
frase exigida é:


                    Dump de memória analisado com Volatility 3


4  Atividade 3 – Análise de malware e ransomware


4.1  Fundamentação teórica

A análise estática examina o arquivo sem executá-lo e registra hashes, tipo, cabeçalhos, strings e
dependências. A dinâmica observa comportamento em ambiente controlado, comparando o estado
anterior e posterior da máquina e documentando processos, arquivos, conexões e alterações. Strings
podem sugerir intenção; observação dinâmica pode demonstrar ações realizadas.

Uma sandbox deve ser isolada da rede de produção, usar snapshots e trabalhar com amostras
autorizadas. É essencial distinguir artefato de execução e texto que apenas descreve uma ação.
Uma string com caminho de Registro não comprova que a chave foi criada; uma extensão associada
a ransomware não comprova cifragem. IoCs dependem de contexto e podem ter validade limitada
fora do cenário observado.





                                          16

### Página 18

Forense Computacional                                                TP3


4.2  artefatos_malware.txt

Artefatos possíveis incluem arquivos em diretórios de perﬁl, chaves de inicialização, tarefas agenda-
das, logs, processos e conexões. Cada item deve ser descrito com fonte e método de obtenção. A
presença de um nome em uma string não equivale a uma alteração conﬁrmada do sistema.

O conjunto didático relaciona svc_update.exe, beacon.ps1, PID 4236 e a conexão simulada no
dump. Também aparecem COMO_RECUPERAR.txt, extensão .vlock e referência textual a HKCU/S
oftware/Microsoft/Windows/CurrentVersion/Run. O material caracteriza a amostra como
inerte; a referência a autorun não demonstra alteração real do Registro. Logs integrais não foram
preservados.





                                          17

### Página 19

Forense Computacional                                                TP3


4.3  analise_estatica.txt

O SHA-256 identiﬁca uma sequência de bytes e ajuda a conﬁrmar que a amostra não mudou. O
MD5 aparece por compatibilidade, mas não deve ser usado como única garantia contra colisões
deliberadas. A identiﬁcação PE/ELF descreve formato e arquitetura; cabeçalhos informam propri-
edades do executável; imports mostram bibliotecas referenciadas; strings exibem texto embutido.
Nenhum desses elementos, isoladamente, prova que a função correspondente foi executada.

Os valores documentados foram:

  • ZIP: SHA-256 d0c2c28a7cef5886d2c839c7b36013932d160c30dc637a3e9e054656d5bf974d;
  • ELF Linux: SHA-256 205e4ce07fe8dd8dc67e705c3701327fb87a4bf19c6f46acac25987858
     040cf7;
  • PE Windows: SHA-256 6b64e6a1d1f446ca0a2e73daab651ba90a93c0e3a3b3029e417d63af
     ce022e26; MD5 fd4374ceae1025362ff768786fa82d14.

O executável Windows foi identiﬁcado como PE32+ x86-64. Imports registrados: ADVAPI32.dll,
KERNEL32.dll, msvcrt.dll e WS2_32.dll.  Strings de interesse incluem COMO_RECUPERAR.txt,
.vlock, OPERACAO MARE ALTA, 127.0.0.1:4444, autorun_simulado.txt e a chave Run do usuário.
Segundo o material didático, são referências a comportamentos simulados, não prova de criptograﬁa
ou persistência efetiva.





                                          18

### Página 20

Forense Computacional                                                TP3


4.4  analise_dinamica.txt

A dinâmica compara o estado basal da máquina com o estado posterior à interação controlada.
Um registro robusto inclui horário, snapshot, usuário, processos, arquivos criados ou alterados,
conexões, logs e hashes. Se um elemento não foi coletado, deve ser declarado como ausente, sem
preenchimento por suposição.

O registro descreve VM isolada no VirtualBox e script de preparação que conferia hash e montava
a cena, sem iniciar automaticamente a amostra. Foram observados a nota de resgate e o arquivo
textual de persistência simulada. O material aﬁrma que a amostra não escreve no Registro nem
cria tarefa agendada. Não há tabela completa dos processos ou conexões dessa execução; resultados
do dump da Atividade 2 não foram tratados como telemetria da VM.





                                          19

### Página 21

Forense Computacional                                                TP3


4.5  iocs_persistencia.txt

Um IoC é um elemento observável que pode auxiliar na identiﬁcação ou correlação de atividade
suspeita: hash, nome, caminho, endereço, porta ou chave de inicialização. Seu valor depende de
conﬁabilidade e especiﬁcidade. Um nome genérico tem pouco poder discriminatório; um hash pode
identiﬁcar precisamente uma amostra, mas não explica seu comportamento.

Os registros listam svc_update.exe, beacon.ps1, opções de execução oculta, região executável
e gravável, hashes, extensão .vlock, nota e referência textual a autorun. 198.51.100.23:4444
aparece no dump; 127.0.0.1:4444 aparece apenas como string no executável. São fontes distintas
e não devem ser fundidas como uma única conexão observada.





                                          20

### Página 22

Forense Computacional                                                TP3


4.6  indicadores_ransomware.txt

Uma investigação de ransomware não deve se basear apenas em extensão ou nota.  Indicadores
comportamentais podem incluir alterações em muitos arquivos num intervalo curto, mudanças de
conteúdo, aumento de entropia, remoção de cópias de recuperação e escrita em massa. A análise
deve comparar cópias de teste e hashes antes e depois, sem expor dados reais a uma amostra.

Neste caso didático foram registrados .vlock, COMO_RECUPERAR.txt, referências à operação Maré
Alta e persistência simulada. O material declara que a amostra é inerte e não realiza criptograﬁa
destrutiva. Também não há evidência documentada de arquivos efetivamente cifrados. Os sinais
são úteis para estudo, mas não comprovam cifragem real.





                                          21

### Página 23

Forense Computacional                                                TP3


4.7  ﬂag_atividade3.txt

A frase solicitada pelo enunciado é:


               Malware e ransomware analisados e IoCs documentados


5  Atividade 4 – Autopsy Forensic Browser


5.1  Fundamentação teórica

Uma imagem forense permite examinar uma fonte sem operar diretamente sobre o dispositivo
original. A documentação deve identiﬁcar origem, aquisição, hash, sistema de arquivos, fuso e
opções. A ingestão executa módulos que indexam dados e produzem resultados pesquisáveis. Busca
por palavras, identiﬁcação de tipos, comparação de hashes e linha do tempo ajudam a navegar o
conjunto, mas dependem das opções e bases escolhidas.

Uma linha do tempo reúne metadados temporais.  Eles podem indicar criação, modiﬁcação ou
acesso, mas não necessariamente execução de um programa. Fuso incorreto, relógio desalinhado e
cópia de arquivos afetam a interpretação. Itens notáveis devem ter caminho, metadados, evidência
e justiﬁcativa. Relatórios HTML precisam ser mantidos com seus arquivos auxiliares [4].





                                          22

### Página 24

Forense Computacional                                                TP3


5.2  autopsy_conﬁg.txt

O caso  foi criado no Autopsy 4.23.1 com ws-log04.dd, aproximadamente 1,0 GB, no fuso
America/Sao_Paulo. O registro descreve tabela DOS/MBR e partição iniciada no setor 2048;
a identiﬁcação complementar apontou NTFS e volume WS-LOG04. A ingestão terminou com status
COMPLETED.

O hash da imagem completa não foi preservado, portanto nenhum valor foi presumido. Os MD5
apresentados adiante identiﬁcam três arquivos, não a imagem inteira. Registrar o fuso é importante
para comparar horários com outras fontes.





                                          23

### Página 25

Forense Computacional                                                TP3


5.3  autopsy_ingestao.txt

A ingestão executa módulos sobre uma fonte. Hash Lookup compara hashes com bases conhecidas;
File Type Identiﬁcation confronta propriedades internas com a extensão; Keyword Search indexa
termos conﬁgurados. Um hit é uma ocorrência, não necessariamente um arquivo independente.
Resultados em $MFT e em área não alocada devem ser interpretados conforme a origem.

Foram registrados Hash Lookup, File Type Identiﬁcation e Keyword Search. A busca exata continha
vlock, RECUPERAR, svc_update, CORVO e MARE ALTA. O painel apresentou nove ocorrências: quatro
para vlock, duas para svc_update e três para mare alta; não mostrou hits para RECUPERAR ou
CORVO. As nove ocorrências não equivalem a nove arquivos. As evidências não permitem aﬁrmar
que Hash Lookup encontrou correspondências positivas.





                                          24

### Página 26

Forense Computacional                                                TP3


5.4  autopsy_timeline.txt

A linha do tempo ajuda a localizar agrupamentos e orientar correlações, mas não prova causalidade.
Dois eventos próximos podem ter origens independentes. É necessário saber qual metadado foi
exibido e em qual fuso horário.

O ﬁltro registrado cobriu 25/10/2026 a 27/10/2026 e mostrou 23 eventos.  Foram listados
svc_update.exe às 02:14 BRT de 25/10; dezoito arquivos .vlock às 02:16; duas notas às 02:17; e
autorun_export.txt com logs/eventos.txt às 08:02 de 26/10. Os horários são metadados da
imagem e, isoladamente, não provam execução nem criptograﬁa.





                                          25

### Página 27

Forense Computacional                                                TP3


5.5  autopsy_artefatos.txt

Marcar um item como notável facilita a revisão, mas o comentário deve explicar sua relevância.
Hash, tamanho, horário e caminho permitem identiﬁcar e contextualizar o artefato.  Extensão
incomum e nome chamativo não bastam para concluir que o conteúdo foi alterado.

Três itens foram marcados como Notable Item:

   1. COMO_RECUPERAR.txt – /Users/l.moreira/Desktop/; 332 bytes; MD5 6ebd37e0446f5395
     4192b8ca3832db9d. O texto menciona .vlock e identiﬁcador de vítima; o exercício informa
     que o contato é ﬁctício.
   2. doc_01.docx.vlock – /compartilhado/logistica/; 47 bytes; MD5 5124f9b5f2271c76c0
     ca365061a801cf. O conteúdo observado estava legível; a extensão não prova cifragem.
   3. svc_update.exe – /Users/l.moreira/AppData/Roaming/svc_update/; 72 bytes; MD5 e6
     7914a0c7f9d7941f4038919e7d7371. O conteúdo foi identiﬁcado como stub inerte e não foi
     executado na análise Autopsy.





                                          26

### Página 28

Forense Computacional                                                TP3


5.6  relatorio_autopsy.html

O HTML exportado organiza os resultados e depende dos arquivos auxiliares de content/. Manter
a pasta junto ao relatório conserva navegação, imagens e resumo. A cópia ﬁnal deve ser aberta
para veriﬁcar se links locais continuam funcionando.

O registro informa que relatorio_autopsy.html foi gerado com a pasta content/. O relatório
reúne resultados de ingestão, busca e itens marcados. Os hashes apresentados identiﬁcam artefatos
individuais, não a imagem completa.





                                          27

### Página 29

Forense Computacional                                                TP3


5.7  ﬂag_atividade4.txt

A frase prevista no enunciado é:


             Análise forense com Autopsy executada e relatório gerado


6  Conclusão


As quatro atividades mostram que a interpretação forense depende do vínculo entre procedimento,
fonte e limites. O carving encontrou conjuntos diferentes conforme a conﬁguração; a memória
permitiu correlacionar processo, linha de comando, conexão e regiões suspeitas; a análise da amostra
distinguiu indicadores textuais de ações observadas; e o Autopsy organizou buscas, metadados
temporais e itens notáveis.

As conclusões permanecem proporcionais às evidências. A tentativa inválida de plugin não foi
descrita como extração bem-sucedida; uma permissão de memória não foi tratada como prova
isolada de injeção; a extensão .vlock não foi tomada como prova de cifragem; e fontes distintas
não foram fundidas como se fossem uma execução única.


7  Referencial teórico ampliado


Este referencial aprofunda conceitos que sustentam as quatro atividades. As tabelas sintetizam
critérios de análise; elas não substituem os resultados efetivamente registrados. As recomendações
metodológicas são apresentadas como princípios gerais e não como alegação de que todas as etapas
tenham sido executadas neste caso. A investigação digital deve documentar a proveniência, preser-
var a fonte, tornar explícitas as transformações e separar o dado observado da interpretação. Essas
práticas são compatíveis com as orientações de resposta a incidentes e de aquisição forense do NIST
e da SWGDE [6, 7, 10].





                                          28

### Página 30

Forense Computacional                                                TP3


7.1  Preservação, aquisição e cadeia de custódia

Uma análise defensável começa antes da interpretação. O examinador registra quem entregou a
fonte, quando e em que condição, identiﬁca o dispositivo ou arquivo recebido e mantém uma trilha
de movimentação e acesso. A cadeia de custódia permite explicar a continuidade do controle do
material e localizar alterações ocorridas durante o tratamento. O registro deve distinguir a mídia
original, a imagem forense, cópias de trabalho e exportações derivadas.

A aquisição deve ser adequada ao tipo de fonte. Em mídia de armazenamento, recomenda-se blo-
queio de escrita quando aplicável, aquisição bit a bit e validação por hash. Em memória volátil, a
coleta é sensível ao tempo: processos e conexões mudam enquanto o sistema está ativo, portanto
a ordem e o horário das ações precisam ser anotados.  Para dispositivos móveis, estado de blo-
queio, energia, conectividade e método de extração podem alterar o conjunto recuperável. O NIST
recomenda que planejamento, coleta, exame e relatório sejam tratados como etapas relacionadas
[6, 8, 10].


  Registro          Conteúdo mínimo              Finalidade

  Identiﬁcação          Código, tipo de fonte, capacidade  Evitar troca ou ambiguidade en-
                          e condição                            tre itens
  Recebimento          Origem, responsável, data, hora e  Documentar a proveniência
                        condição de lacre
  Aquisição             Ferramenta, versão, parâmetros e  Permitir revisão do método
                      mensagens de erro
  Integridade            Algoritmo,   hash   antes/depois  Detectar alterações não explica-
                     quando possível e escopo           das
  Acesso                Responsável, horário, motivo e có-  Acompanhar manuseio e reprodu-
                          pia utilizada                      ção


A ausência de um elemento de registro não autoriza inferir que houve adulteração; limita, porém,
o grau de certeza que se pode atribuir à continuidade e à reprodutibilidade.





                                          29

### Página 31

Forense Computacional                                                TP3


7.2  Hashes e limites de identiﬁcação

Uma função hash criptográﬁca mapeia uma entrada de tamanho variável para um resumo de tama-
nho ﬁxo. A comparação de resumos serve para veriﬁcar se duas sequências de bytes são iguais com
altíssima probabilidade operacional. O SHA-256 pertence à família padronizada no FIPS 180-4 [9].
O MD5 ainda aparece em bases legadas e identiﬁcadores de artefatos, mas não deve ser escolhido
como mecanismo moderno de segurança contra colisões.

O hash não informa autoria, intenção, data de criação, presença de malware ou signiﬁcado semân-
tico. Também não autentica, por si só, a cadeia de custódia: é necessário registrar qual arquivo foi
resumido, em que momento, por qual ferramenta e com que algoritmo. Em imagens de disco, con-
vém especiﬁcar se o resumo cobre o contêiner inteiro, cada segmento ou o ﬂuxo lógico reconstruído.
Em arquivos recuperados, o valor identiﬁca aquela saída particular; outra ferramenta pode gerar
conteúdo parcial ou metadados diferentes.


 Uso                 Interpretação correta

 Veriﬁcação de cópia   Resumos iguais sustentam que as sequências comparadas são idênticas.
 Consulta a conjunto  Uma correspondência sugere igualdade com a amostra cadastrada, con-
 conhecido             forme a qualidade da base.
 Identiﬁcação de item  O resumo funciona como identiﬁcador técnico, não como descrição do
                        conteúdo.
 Relato de divergência  Resumos diferentes indicam diferença nos bytes comparados, mas não
                       explicam sua causa.


Em relatórios, o algoritmo e o escopo do hash devem acompanhar o valor. Valores MD5 observados
em itens do Autopsy são transcritos como identiﬁcadores do exercício, sem lhes atribuir garantia
criptográﬁca moderna.





                                          30

### Página 32

Forense Computacional                                                TP3


7.3  Sistemas de arquivos, exclusão e espaço não alocado

Sistemas de arquivos mantêm estruturas para nomear objetos, localizar seus blocos e registrar
atributos. A exclusão costuma liberar referências ou marcar espaço como disponível; a ação não
equivale necessariamente à sobrescrita imediata de todo o conteúdo. O resultado depende do sistema
de arquivos, do padrão de uso, de operações posteriores e de recursos como TRIM em unidades de
estado sólido. Portanto, a recuperabilidade não pode ser presumida apenas a partir do fato de um
arquivo ter sido excluído.

O exame diferencia espaço alocado a arquivos, espaço não alocado e áreas não examinadas ou
inacessíveis. Metadados podem sobreviver sem conteúdo, e conteúdo pode sobreviver sem nome
ou caminho. Em NTFS, registros de metadados e atributos residentes/não residentes ajudam a
explicar a relação entre arquivo e clusters, mas fragmentação, compressão, criptograﬁa e corrupção
podem complicar reconstrução [12].


1. Metadado remanescente: pode sustentar nome, tamanho ou datas, mas não garante que os
   bytes estejam preservados.

2. Conteúdo remanescente: pode ser recuperado por carving sem nome ou diretório originais.

3. Sobrescrita: reduz ou elimina a possibilidade de recuperação das regiões substituídas.

4. Fragmentação: pode separar partes de um arquivo e comprometer a reconstrução por assina-
   tura.

5. Interpretação temporal: datas reﬂetem semântica e relógio do sistema; fuso e precisão preci-
  sam ser considerados.


O relatório deve informar qual dessas categorias corresponde ao resultado e evitar chamar qualquer
fragmento encontrado de arquivo íntegro.





                                          31

### Página 33

Forense Computacional                                                TP3


7.4  Assinaturas e ﬁle carving

O ﬁle carving identiﬁca estruturas de arquivo em sequências de bytes, frequentemente por cabeça-
lhos, rodapés, campos internos ou validação de formato. Uma assinatura é uma pista de localização,
não uma prova suﬁciente de que o objeto reconstruído seja válido. Falsos positivos podem ocorrer
quando a sequência aparece incidentalmente; arquivos sem assinatura conhecida podem passar des-
percebidos. Ferramentas como Foremost e PhotoRec implementam estratégias de recuperação com
diferentes conﬁgurações e critérios [1, 2].

A estratégia contígua assume que o objeto ocupa uma sequência contínua; a fragmentada procura
recompor partes separadas. O segundo caso é mais difícil porque muitos formatos não oferecem
informação completa para ordenar fragmentos. A literatura descreve validação de objetos e reco-
nhecimento de fragmentação como componentes relevantes do carving [11, 12]. Uma ferramenta
pode produzir conjuntos diferentes conforme tamanho mínimo, formatos habilitados, validação e
tratamento do espaço de entrada.


  Aspecto            Pergunta de controle          Efeito na conclusão

  Assinatura        O formato possui padrão reconhe-  Afeta detecção e falsos positivos.
                             cível?
  Limite             Há tamanho máximo ou rodapé  Afeta truncamento e agregação in-
                           válido?                            devida.
  Fragmentação      O arquivo pode ocupar regiões  Afeta  integridade da  reconstru-
                       não contíguas?                     ção.
  Validação         O objeto abre e sua estrutura in-  Aumenta conﬁança, sem provar
                          terna é coerente?                  origem.
  Conﬁguração          Quais regras estavam habilitadas?  Permite explicar diferenças entre
                                                             execuções.


No exercício, a variação entre ferramentas e parâmetros é parte do resultado; não deve ser reduzida
a uma disputa por qual ferramenta recuperou mais arquivos.





                                          32

### Página 34

Forense Computacional                                                TP3


7.5  Validação de arquivos recuperados

A validação deve considerar múltiplas propriedades independentes. Primeiro, veriﬁca-se se o tama-
nho e a estrutura são plausíveis para o formato. Depois, tenta-se abrir o objeto com leitor adequado,
observando avisos, conteúdo visível e consistência interna. Quando possível, comparam-se metada-
dos, assinaturas e regiões recuperadas com a fonte. Um arquivo que abre parcialmente pode ainda
estar truncado; um arquivo estruturalmente válido pode ter origem diferente da hipótese inicial.

O registro deve guardar o nome de saída atribuído pela ferramenta, o identiﬁcador de origem,
oﬀsets ou setores de início e ﬁm quando disponíveis, tamanho, hash, regra aplicada e resultado da
validação. Se a ferramenta não fornece oﬀsets ou se a execução original não está acompanhada
do log, isso precisa ser indicado como limite. A validação não deve introduzir edição do artefato:
qualquer conversão, extração ou normalização deve ser feita em cópia derivada e documentada.


1. Conﬁrmar que a extensão e o tipo detectado concordam com a estrutura interna.

2. Distinguir recuperação completa, parcial, fragmento e falso positivo provável.

3. Veriﬁcar se o conteúdo esperado é legível, sem tratar legibilidade como prova de integridade
   total.

4. Registrar erros do leitor e limitações do parser, em vez de omiti-los.

5. Manter o arquivo bruto recuperado separado de versões convertidas para visualização.


Essas veriﬁcações permitem formular conclusões graduadas, como “estrutura compatível”, “aber-
tura parcial” ou “conteúdo não validado”, em vez de um rótulo binário de sucesso.





                                          33

### Página 35

Forense Computacional                                                TP3


7.6  Análise de memória volátil

A memória RAM registra um estado transitório do sistema. Processos, módulos, conexões e objetos
podem desaparecer ou mudar depois do desligamento. Uma imagem de memória é uma captura
desse estado em um instante e pode conter dados incompletos, páginas ausentes ou artefatos residu-
ais. A análise com Volatility 3 depende da identiﬁcação do sistema e do uso de símbolos e plugins
apropriados; a documentação oﬁcial enfatiza a necessidade de compatibilidade e interpretação con-
textual [3, 13].

A lista de processos não é uma linha do tempo completa de execução. A presença de um processo
indica que estruturas compatíveis foram encontradas; sua ausência pode decorrer de descarrega-
mento, corrupção, limitações da captura ou diferenças de perﬁl. A análise deve correlacionar nome,
PID, PPID, caminho, linha de comando, horário quando disponível, objeto de processo e relações
com outros artefatos.


 Artefato         Questão que ajuda a responder

 Processos ativos    Que estruturas de processo estavam presentes no momento capturado?
 Linha de comando  Com quais argumentos o processo foi iniciado, se os dados sobreviveram?
 Conexões de rede   Que endpoints e estados são associados às estruturas recuperadas?
 Regiões de memória  Há páginas com permissões ou conteúdo que justiﬁcam inspeção adicional?
 Módulos e DLLs    Que componentes aparecem vinculados ao processo ou ao sistema?


A análise de memória deste trabalho é descrita a partir dos registros disponíveis para a imagem
indicada; nenhum dado foi inventado para preencher campos que não constavam desses registros.





                                          34

### Página 36

Forense Computacional                                                TP3


7.7  Processos, conexões e coerência temporal

A interpretação de atividade em memória exige correlação, pois cada plugin observa uma parte
do estado. O plugin pslist lista estruturas de processos reconhecidas; outros métodos podem
encontrar objetos ocultos ou inconsistentes. O plugin netscan identiﬁca estruturas associadas a
sockets e endpoints no espaço de memória, mas uma linha detectada não demonstra, isoladamente,
que uma comunicação foi concluída ou que houve exﬁltração [14, 15].

A correlação temporal compara horários, processos pais e ﬁlhos, argumentos, destino de rede e
vestígios em disco.  Relógios podem divergir, valores podem estar ausentes e a ordem de coleta
pode afetar o estado. Convém construir uma tabela de eventos com fonte e precisão, preservando
o horário bruto e registrando conversões de fuso. Uma divergência não deve ser “corrigida” sem
explicar a regra aplicada.


  Campo             Registro recomendado      Cuidado interpretativo

  Horário bruto          Valor exatamente como expor-  Pode usar UTC, hora local ou reló-
                        tado                              gio impreciso.
  Fonte                  Plugin, arquivo ou log que con-  Evidências  diferentes não têm a
                     tém o dado                mesma semântica.
  Processo             PID, PPID, imagem e caminho  PID pode ser reutilizado ao longo
                      quando presentes              do tempo.
  Endpoint              Endereço, porta e estado obser-  Estrutura residual não equivale a
                        vados                            sessão ativa.
   Inferência             Relação proposta entre eventos  Deve ser separada das observações
                                                                 diretas.


Conclusões sobre rede devem especiﬁcar o que foi observado e o que permanece desconhecido, como
volume transferido, conteúdo da comunicação ou conﬁrmação pelo sistema remoto.





                                          35

### Página 37

Forense Computacional                                                TP3


7.8  Regiões executáveis e inspeção de malware

Permissões de memória como escrita e execução podem merecer investigação, mas não são exclusi-
vas de código malicioso. JIT, depuradores, empacotadores e mecanismos legítimos podem produzir
regiões incomuns. O plugin malfind procura indicadores associados a regiões suspeitas; seus resul-
tados são candidatos à revisão, não vereditos automáticos [16].

A inspeção de uma amostra em disco deve começar por identiﬁcação e hash, análise estática e extra-
ção de strings, imports e estruturas. Arquivos pequenos podem ser stubs, amostras incompletas ou
conteúdo didático. Strings que mencionam criptograﬁa ou persistência não demonstram que essas
ações ocorreram. A execução dinâmica, quando autorizada e necessária, deve usar ambiente iso-
lado e plano de contenção; este relatório não aﬁrma execução dinâmica quando os registros indicam
apenas análise estática.


1. Identiﬁcar hash, tamanho, tipo aparente, origem e método de obtenção.

2. Registrar se a amostra foi executada; se não, dizer explicitamente que a análise é estática.

3. Separar strings, imports e metadados observados de comportamento inferido.

4. Avaliar persistência por evidência direta e correlacionada; uma chave ou nome suspeito isolado
   não basta.

5. Relacionar técnicas a taxonomias como MITRE ATT&CK apenas como enquadramento, sem
   tratar uma correspondência textual como conﬁrmação de técnica [24].


A linguagem de classiﬁcação deve ser proporcional à evidência e deixar claro o que a amostra, por
seu tamanho e condição, permite demonstrar.





                                          36

### Página 38

Forense Computacional                                                TP3


7.9  Indicadores de ransomware e cautela causal

Extensões incomuns, notas de resgate e arquivos com nomes padronizados podem compor um
conjunto de indicadores associados a ransomware. Cada indicador tem explicações alternativas e
valor probatório diferente. Uma nota pode ser criada como artefato de teste; uma extensão pode
ser alterada sem criptograﬁa; um arquivo pequeno pode conter um marcador em vez de dados
cifrados. O guia da CISA recomenda combinar prevenção, detecção, resposta e recuperação, mas
uma recomendação operacional não substitui a prova do evento especíﬁco [25].

A hipótese de criptograﬁa deve ser confrontada com conteúdo antes/depois, entropia interpretada
com cautela, amostras de arquivos, comportamento observado e consistência temporal. Alta en-
tropia não é exclusiva de cifragem: compressão e formatos multimídia também podem produzi-la.
Uma extensão adicionada não prova transformação criptográﬁca. Uma nota de resgate caracteriza
o texto encontrado, não a identidade de seu autor.


 Observação             Formulação prudente

 Extensão adicionada       “O nome termina em extensão incomum; o conteúdo requer vali-
                               dação.”
 Nota de resgate              “Foi encontrado texto que se apresenta como nota de resgate.”
 Conteúdo ilegível         “O leitor não interpretou o conteúdo; causas alternativas perma-
                             necem.”
 Arquivo pequeno legível    “O conteúdo observado permanece legível; a extensão não prova
                                cifragem.”
 Múltiplas fontes coerentes   “O conjunto sustenta a hipótese, com os limites descritos.”


Essa escala de linguagem evita transformar indícios individuais em aﬁrmação causal não demons-
trada.





                                          37

### Página 39

Forense Computacional                                                TP3


7.10  Análise de imagem de disco no Autopsy

O Autopsy organiza fontes, ingestão, pesquisa, visualização de metadados, timeline e itens notáveis.
A ingestão pode executar módulos com funções distintas; o resultado depende da seleção de módulos,
dos ﬁltros e das bases conﬁguradas. A documentação do projeto descreve o ﬂuxo de criação de caso,
inclusão da fonte, ingestão e revisão dos resultados [17, 18, 19].

Uma busca por nome ou palavra-chave tem escopo limitado pela consulta, codiﬁcação, indexação
e conteúdo acessível. A busca não encontrar um termo não prova sua ausência em setores não
indexados, arquivos cifrados ou regiões não examinadas. Hash lookup depende da base utilizada e
da conﬁguração; uma correspondência é uma relação de conjunto conhecido e requer avaliação da
procedência da base [20, 21].


1. Deﬁnir caso, fuso horário, idioma e identiﬁcadores da fonte antes da ingestão.

2. Anotar módulos habilitados, versões, ﬁltros e erros apresentados.

3. Interpretar resultados de busca considerando o escopo e a indexação.

4. Preservar caminho, tamanho, hashes e datas disponíveis ao exportar itens.

5. Marcar um item como notável com comentário que explique o nexo com a pergunta examinada.

6. Conferir resumo da fonte e timeline sem tratar a ordenação visual como prova causal [22].


No caso descrito, a revisão usa os achados textuais transcritos; o HTML exportado continua sendo
um artefato auxiliar e não substitui a imagem fonte.





                                          38

### Página 40

Forense Computacional                                                TP3


7.11  Metadados temporais e timeline

Datas de criação, modiﬁcação e acesso possuem semânticas diferentes, dependem do sistema de
arquivos e podem ser alteradas por cópia, restauração, conﬁguração de relógio ou ação de usuário.
Uma timeline é uma ferramenta de organização temporal e correlação, não uma sequência completa
de ações humanas. O Autopsy permite apresentar eventos de fontes diferentes, mas a interpretação
depende de contexto e normalização [22].

Para comparar eventos, registra-se o campo bruto, o formato, a zona de tempo presumida e a
conversão aplicada. A precisão disponível deve ser mantida: não se deve atribuir segundos quando
a fonte só registra minutos. Datas ausentes ou contraditórias permanecem como tais. Uma ordem
aparente pode decorrer de diferenças de relógio, atraso de gravação ou atualização de metadados.


  Tipo de dado        Pergunta                    Limite

  Modiﬁcação           Quando o conteúdo foi reportado  Não identiﬁca necessariamente
                      como alterado?               quem alterou.
  Criação              Quando o registro ou arquivo foi  Cópias podem produzir novas
                            criado no contexto do sistema?     datas.
  Acesso              Há registro de leitura ou acesso?   Pode ser desabilitado ou atuali-
                                                        zado automaticamente.
  Evento de processo     Quando a estrutura informa início  Pode faltar ou reﬂetir relógio in-
                        ou término?                         correto.


Uma narrativa temporal é mais forte quando vários artefatos independentes concordam e cada fonte
tem semântica explicitada.





                                          39

### Página 41

Forense Computacional                                                TP3


7.12  Busca, classiﬁcação e priorização de artefatos

A triagem organiza grandes conjuntos por critérios explícitos:  palavras-chave, extensões, datas,
caminhos, tipos e hashes. A priorização reduz o tempo para localizar itens relevantes, mas cria
risco de viés quando o pesquisador busca apenas termos que conﬁrmem uma hipótese. É recomen-
dável registrar consultas positivas e negativas, sinônimos, variações de idioma e escopo dos dados
pesquisados.

Classiﬁcação automática deve ser vista como apoio.  Extensão não garante formato; nome não
garante função; caminho comum pode conter arquivo atípico.  Resultados devem ser agrupados
por categorias que não confundam criticidade e certeza. Uma tabela de triagem pode registrar
categoria, critério e ação de validação sem elevar automaticamente um item à condição de prova
conclusiva.


 Prioridade           Critério operacional          Tratamento

 Alta                  Relação direta com a hipótese e ori-  Validar conteúdo, metadados e con-
                   gem veriﬁcável                       texto.
 Média                 Indicador plausível, porém ambí-  Buscar corroboradores  e  explica-
                     guo                                ções alternativas.
 Baixa                 Correspondência genérica ou auto-  Documentar como triagem e evitar
                      matizada                             inferência isolada.
 Pendente              Evidência insuﬁciente ou erro de  Registrar lacuna e possível procedi-
                           leitura                         mento futuro.


As categorias descrevem a ﬁla de revisão, não o valor jurídico ou a veracidade ﬁnal do item.





                                          40

### Página 42

Forense Computacional                                                TP3


7.13  Reprodutibilidade e comparação de ferramentas

A reprodutibilidade exige que outra pessoa consiga compreender os dados de entrada, as versões,
os parâmetros e os passos que produziram cada resultado. Em ferramentas forenses, a comparação
deve ser feita com entradas equivalentes, conﬁgurações documentadas e critérios deﬁnidos antes
da execução.  Diferenças de saída podem decorrer de regras de assinatura, tratamento de erros,
validação, ﬁltros ou nomeação, e não necessariamente de falha.

Uma comparação robusta inclui conjunto de teste conhecido, casos com arquivos contíguos e frag-
mentados, arquivos truncados, falsos positivos e documentação da ferramenta. A contagem de
saídas é uma métrica insuﬁciente: pode premiar falsos positivos e arquivos duplicados. O trabalho
acadêmico deve distinguir os resultados obtidos na atividade dos testes de validação publicados por
terceiros.


1. Registrar versão exata, sistema operacional e linha de comando ou opções gráﬁcas.

2. Fixar a mesma fonte de entrada e documentar qualquer conversão prévia.

3. Preservar logs, mensagens de erro, ﬁltros e conﬁguração.

4. Comparar tipos, integridade, fragmentação, falsos positivos e hashes, além de contagens.

5. Repetir a execução em cópia controlada e explicar resultados divergentes.


O procedimento descrito nos arquivos do TP3 é apresentado como registro do exercício e não como
benchmark independente das ferramentas.





                                          41

### Página 43

Forense Computacional                                                TP3


7.14  Relato técnico, limites e linguagem de conclusão

Um relatório técnico permite que o leitor acompanhe a transição entre fonte, método, resultado e
conclusão. Cada aﬁrmação deve apontar para uma observação ou para uma inferência identiﬁcada.
Termos como “comprovado”, “executado” e “criptografado” pedem evidência mais forte do que
nomes, extensões ou alertas automatizados. A recomendação é declarar a resposta, a base factual,
as alternativas consideradas e as limitações.

As limitações podem incluir ausência da fonte bruta, logs incompletos, captura parcial, falta de
metadados de aquisição, ferramenta sem versão registrada, conteúdo inacessível e impossibilidade
de validar uma reconstrução. Explicitar limite não invalida automaticamente o restante; esclarece
o alcance da conclusão. A resposta a incidentes deve integrar preparação, detecção, contenção,
recuperação e aprendizado, articulando o exame técnico com o contexto organizacional [7, 6].


 Classe             Exemplo de formulação

 Observação          “A ferramenta listou o processo com PID informado na captura.”
 Inferência            “A relação entre processo e endpoint é compatível com atividade de
                             rede.”
 Limite              “O registro não demonstra conteúdo transferido nem sucesso da cone-
                            xão.”
 Conclusão           “O conjunto sustenta a hipótese nos limites descritos.”


A conclusão do TP3 adota esse padrão, distinguindo o que consta nos arquivos de trabalho e o que
seria necessário veriﬁcar em uma investigação completa.





                                          42

### Página 44

Forense Computacional                                                TP3


7.15  Glossário operacional


  Termo             Deﬁnição de trabalho

   Aquisição              Processo de obter uma representação de dados de uma fonte, com
                      método documentado.
  Carving               Recuperação de objetos a partir de padrões e estruturas de bytes,
                      sem depender integralmente dos metadados originais.
  Cadeia de custódia      Registro de origem, controle, transferências e acessos ao material
                        examinado.
  Hash               Resumo determinístico de uma sequência de bytes, usado para com-
                         paração e identiﬁcação técnica.
  Imagem de disco        Representação lógica ou física de dados de uma mídia, conforme
                      método e formato de aquisição.
  Imagem de memória    Captura de estado volátil de RAM em determinado momento.
   Indicador            Dado que orienta a investigação, mas cujo valor depende de validação
                           e contexto.
   Ingestão               Processamento automatizado de uma fonte por módulos conﬁgurados
                   em ferramenta forense.
  Metadado              Atributo que descreve ou contextualiza um objeto, como nome, ca-
                        minho, tamanho ou data.
  Não alocado           Espaço que o sistema de arquivos não atribui atualmente a arquivo
                              ativo.
  Observação          Dado diretamente registrado por uma fonte ou ferramenta, sem ex-
                            plicação causal adicional.
   Inferência               Interpretação que relaciona observações a uma hipótese, sujeita a
                             alternativas e limites.
   Falso positivo          Resultado que satisfaz um critério de detecção, mas não corresponde
                        ao objeto ou fenômeno pretendido.
   Validação              Veriﬁcação da coerência de um resultado por estrutura, conteúdo,
                      método ou fonte independente.


O glossário uniformiza o uso dos termos nas quatro atividades; não altera o signiﬁcado especíﬁco
atribuído pela ferramenta ao campo exportado.


8  Referências bibliográﬁcas comentadas


As referências abaixo sustentam os conceitos metodológicos e descrevem ferramentas e formatos
mencionados. A documentação do fabricante/projeto descreve comportamento e opções; normas e
guias institucionais apresentam recomendações; artigos acadêmicos discutem métodos e limites. A
referência bibliográﬁca não demonstra, por si, que um procedimento foi executado neste caso.





                                          43

### Página 45

Forense Computacional                                                TP3


Referências


[1] Foremost. File carving tool and conﬁguration. Repositório do projeto. https://github.com/k
   orczis/foremost

[2] CGSecurity. PhotoRec: recovering deleted ﬁles. Documentação oﬁcial. https://www.cgsecuri
   ty.org/testdisk_doc/photorec.html

[3] Volatility Foundation. Volatility 3 documentation. https://volatility3.readthedocs.io/e
   n/stable/

[4] Sleuth Kit Labs. Autopsy digital forensics. https://www.autopsy.com/

[5] U.S. Department of Homeland Security. Test Report for Graphic File Carving Tool Scalpel 1.60.
   2024. https://www.dhs.gov/sites/default/files/2024-09/24_0919_st_test_report_f
   or_graphic_file_carving_tool_scalpel_1.60.pdf

[6] KENT, K.; CHEVALIER, S.; GRANCE, T.; DANG, H. Guide to Integrating Forensic Techni-
   ques into Incident Response. NIST SP 800-86, 2006. DOI: https://doi.org/10.6028/NIST.S
   P.800-86. Guia de referencia para integrar preservacao, coleta, exame e resposta a incidentes.

[7] NIST. Incident Response Recommendations and Considerations for Cybersecurity Risk Mana-
   gement: A CSF 2.0 Community Proﬁle. SP 800-61 Rev. 3, 2025. DOI: https://doi.org/10.6
   028/NIST.SP.800-61r3. Atualiza orientacoes para preparar, detectar, responder e recuperar.

[8] AARON, M.; RUDOLF, K.; POLLITT, M. Guidelines on Mobile Device Forensics. NIST SP
   800-101 Rev. 1, 2014. DOI: https://doi.org/10.6028/NIST.SP.800-101r1. Referencia
    institucional para aquisicao e exame de dispositivos moveis.

[9] NIST. Secure Hash Standard (SHS). FIPS PUB 180-4, 2015. DOI: https://doi.org/10.602
   8/NIST.FIPS.180-4. Especiﬁca a familia SHA usada para resumos criptograﬁcos.

[10] SWGDE. Best Practices for Computer Forensic Acquisitions. 17-F-002-2.1, 2025. https://
   www.swgde.org/wp-content/uploads/2025/09/2025-08-05-Best-Practices-for-Compu
   ter-Forensic-Acquisitions-17-F-002-2.1.pdf. Recomenda documentacao e controle de
    aquisicao.

[11] GARFINKEL, S. L. Carving Contiguous and Fragmented Files with Object Validation. In:
    Digital Forensics Research Workshop, 2007. https://dfrws.org/sites/default/files/sess
   ion-files/2007_USA_paper-carving_contiguous_and_fragmented_files_with_object_v
   alidation.pdf. Discute carving, fragmentacao e validacao estrutural.

[12] DFRWS. A Contemporary Investigation of NTFS File Fragmentation. 2021. https://dfrws.
   org/wp-content/uploads/2021/01/2021_APAC_paper-a_contemporary_investigation_
   of_ntfs_file_fragmentation.pdf. Estudo sobre fragmentacao em NTFS e implicacoes para
   recuperacao.

[13] VOLATILITY FOUNDATION. Volatility 3: Windows Getting Started Tutorial. https://
   volatility3.readthedocs.io/en/stable/getting-started-windows-tutorial.html.
   Tutorial oﬁcial de identiﬁcacao e analise de imagens Windows.




                                          44

### Página 46

Forense Computacional                                                TP3



[14] VOLATILITY FOUNDATION. Windows pslist plugin documentation. https://volatility
   3.readthedocs.io/en/stable/volatility3.plugins.windows.pslist.html. Descreve a
   listagem de processos reconhecidos.

[15] VOLATILITY FOUNDATION. Windows netscan plugin documentation. https://volatili
   ty3.readthedocs.io/en/stable/volatility3.plugins.windows.netscan.html. Descreve
   a busca de estruturas de rede em memoria.

[16] VOLATILITY FOUNDATION. Windows malﬁnd plugin documentation. https://volatili
   ty3.readthedocs.io/en/stable/_modules/volatility3/plugins/windows/malware/malf
   ind.html. Descreve a identiﬁcacao de regioes de memoria candidatas a investigacao.

[17] SLEUTH KIT LABS. Autopsy Workﬂow. User Documentation 4.23.0. https://www.sleuth
   kit.org/autopsy/docs/user-docs/4.23.0/workflow_page.html. Fluxo de criacao de caso,
   ingestao e revisao.

[18] SLEUTH KIT LABS. Ingest Modules. User Documentation 4.2. https://www.sleuthkit.or
   g/autopsy/docs/user-docs/4.2/ingest_page.html. Apresenta modulos automatizados e
   processamento de fontes.

[19] SLEUTH KIT LABS. Data Source Summary. User Documentation 4.23.0. https://www.sleu
   thkit.org/autopsy/docs/user-docs/4.23.0/data_source_summary_page.html. Descreve
   informacoes de resumo da fonte.

[20] SLEUTH KIT LABS. File Search. User Documentation 4.23.0. https://www.sleuthkit.or
   g/autopsy/docs/user-docs/4.23.0/file_search_page.html. Descreve pesquisa e seus
    ﬁltros no Autopsy.

[21] SLEUTH KIT LABS. Hash Lookup. User Documentation 4.23.0. https://sleuthkit.org/au
   topsy/docs/user-docs/4.23.0/hash_db_page.html. Explica consulta a conjuntos de hash.

[22] SLEUTH KIT LABS. Timeline. User Documentation. https://sleuthkit.org/autopsy/do
   cs/user-docs/4.0/timeline_page.html. Apresenta a visualizacao e organizacao temporal de
    eventos.

[23] MICROSOFT. PE Format. Windows App Development Documentation. https://learn.micr
   osoft.com/en-us/windows/win32/debug/pe-format. Referencia estrutural para executaveis
    portaveis Windows.

[24] MITRE. Boot or Logon Autostart Execution: Registry Run Keys / Startup Folder (T1547.001).
  ATT&CK. https://attack.mitre.org/techniques/T1547/001/. Taxonomia para enquadrar
    possivel persistencia por inicializacao.

[25] CISA. Ransomware Guide: Executive One-Pager and Technical Document. https://www.ci
   sa.gov/sites/default/files/publications/Ransomware_Executive_One-Pager_and_Tec
   hnical_Document-FINAL.pdf. Orientacao de resposta, mitigacao e recuperacao.





                                          45
