---
tipo: trabalho-academico
status_documento: enunciado
origem: anexo-da-conversa
fonte_anexo: 99 - Anexos/Trabalhos acadêmicos/23bbd7e5 - enunciado.txt
areas_relacionadas:
- area/analise-de-malware-e-engenharia-reversa
- area/resposta-a-incidentes
tags:
- area/forense-digital
- tipo/trabalho-academico
- origem/anexo
- tecnologia/volatility
- tecnologia/autopsy
- tecnologia/foremost
- tecnologia/scalpel
- tecnologia/photorec
- estudo/trabalho
- tema/forense
- tema/data-carving
- tema/analise-de-memoria
cobertura_conteudo: completa
responsavel: gds_area_20
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Cotejar a conversão com o ZIP/PDF original e verificar se tabelas, figuras, código e entregáveis foram preservados.
id_pratica: gds-20-86ca36d61b
titulo_pratica: Recuperação de arquivos e análise de memória
origem_pratica: Proposta de estudo adaptada do material acadêmico. Consulte o enunciado original para os requisitos e critérios oficiais.
competencias_importadas:
- area/forense-digital
- area/analise-de-malware-e-engenharia-reversa
- area/resposta-a-incidentes
- tema/data-carving
- tema/analise-de-memoria
- tema/malware
- tema/ransomware
competencias:
- Interpretar artefatos
- Comparar evidências
pre_requisitos:
- Sistemas de arquivos
- Memória volátil
entrega_esperada: Quadro das quatro atividades com evidências de disco, memória e análise de artefatos.
criterios_avaliacao:
- Distingue dados recuperados de inferências sobre execução.
- Relaciona cada conclusão à sua fonte e ao grau de confiança.
papel_estudo: trabalho
disciplina: Forense computacional
etapa: TP3
temas_anteriores:
- tema/malware
- tema/ransomware
areas_importadas:
- area/forense-digital
- area/analise-de-malware-e-engenharia-reversa
- area/resposta-a-incidentes
areas_de_origem:
- 21 - Análise de malware e engenharia reversa
- 19 - Resposta a incidentes
area_principal: 20 - Forense digital
ordem_etapa: 30
---
# Forense computacional · TP3 - Recuperação de arquivos e análise de memória

[[00 - Início e mapas/Faculdade/Disciplina - Forense computacional|Forense computacional]]  ·  [[20 - Forense digital/Trabalhos acadêmicos/Forense computacional/TP3 - Materiais/Mapa mental - TP3 - Recuperação de arquivos e análise de memória|Mapa mental]]

> **Status:** este anexo contém o enunciado e as instruções, sem resultados ou evidências de execução. Mantido como trabalho planejado.

## Áreas relacionadas

- [[Mapa - Forense digital]]
- [[Mapa - Análise de malware e engenharia reversa]]
- [[Mapa - Resposta a incidentes]]

## Enunciado integral

estamos fazendo um relatório na terceira pessoa para responder algumas questóes de segurança da informação, sabendo que vc é um especialiista em segurança da informação em forense, responda as perguntas em caixa de código latéx, sabendo que o cabeçalho já está pronto:\
\
\documentclass[11pt]{article}\
\usepackage{graphicx}\
\usepackage{multicol}\
\usepackage[letterpaper,margin=1in,bottom=1in]{geometry}\
\usepackage{float}\
\usepackage{hyperref}\
\usepackage{mathrsfs}\
\usepackage{amsmath,amscd,amssymb}\
\usepackage[utf8]{inputenc}\
\usepackage[portuguese]{babel}\
\bibliographystyle{plainnat}\
\usepackage{url}\
\usepackage[all,cmtip]{xy}\
\usepackage{bbm}\
\usepackage{tabularx}\
\usepackage{ragged2e}\
\usepackage[backend=biber, style=numeric, sorting=nty]{biblatex}\
\usepackage{hyperref}\
\
\newcommand\*{\titleGM}{\begingroup\
\hbox{\
\hspace\*{0.2\textwidth}\
\rule{1pt}{\textheight}\
\hspace\*{0.05\textwidth}\
\parbox[b]{0.75\textwidth}{\
{\noindent\Huge\bfseries Forense Computacional: Disco, Memória e Dispositivos Móveis \\\\[2\baselineskip]}\
{\large \textit{\textbf{Nome:} Gabriel Domingues Silva \ \ \ \ \textbf{Turma:} 26E4-4}}\\\\[1\baselineskip]\
{\large \textbf{Tema: TP3}} \\\\[4\baselineskip]\
{\large \textsc{Prof. Bruno Rodrigues}} \\\\\
\vspace{0.5\textheight}\
{\noindent Instituto Infnet}\\\\[\baselineskip]\
}}\
\endgroup}\
\
\begin{document}\
\
\titleGM\
\tableofcontents\
\
responda as perguntas na terceira pessoa usando as partes como sections e os tópicos em subsections, use tabelas (tabular) negrito, listas, tudo para que o relatório fique o mais apresentável possível, não precisa escrever o cabeçalho, ele já está pronto, ignore salvar em arquivos .txt, crie a subsection com o nome do arquivo pedido para fazermos em apenas 1 documento apenas\\



Visão geral
Este é o seu terceiro Teste de Performance. O objetivo é aprofundar as competências forenses desenvolvidas nos TPs anteriores, avançando para recuperação de arquivos excluídos, análise de dumps de memória com Volatility 3, análise de malware e ransomware e uso do Autopsy Forensic Browser para investigação forense completa de imagens de disco.

Todas as atividades devem ser realizadas em ambiente isolado e com alvos autorizados pelo professor.

Orientações Gerais

Execute todas as atividades somente em laboratórios isolados ou em máquinas fornecidas pelo professor.
Registre cada etapa com evidências textuais e visuais.
Entregue uma pasta com seu nome contendo todos os arquivos solicitados e um arquivo resumo final chamado entrega_TP3.pdf que criaremos em latéx.
Atividade 1 Recuperação de Arquivos e Data Carving

Objetivo

Recuperar arquivos excluídos e realizar data carving em imagens forenses com Foremost, Scalpel e PhotoRec, identificando fragmentos de arquivos por assinaturas em disco.

Etapas obrigatórias

Executar recuperação de arquivos excluídos com Foremost na imagem forense fornecida. Registrar comando, configuração e resultado em foremost_resultado.txt.
Executar data carving com Scalpel na mesma imagem. Comparar resultados com Foremost. Registrar em scalpel_resultado.txt.
Executar recuperação com PhotoRec e documentar tipos de arquivo recuperados. Registrar em photorec_resultado.txt.
Documentar o conceito de assinatura de arquivo (magic bytes) e como cada ferramenta a utiliza para identificar fragmentos em disco. Registrar em assinaturas_arquivo.txt.
Identificar ao menos um arquivo de interesse forense recuperado e documentar sua relevância para a investigação simulada. Registrar em arquivo_interesse_forense.txt.
Criar o arquivo flag_atividade1.txt contendo a frase exata: Recuperação de arquivos e data carving executados
Entrega parcial — Atividade 1

foremost_resultado.txt
scalpel_resultado.txt
photorec_resultado.txt
assinaturas_arquivo.txt
arquivo_interesse_forense.txt
flag_atividade1.txt
Atividade 2 Análise de Memória com Volatility 3

Objetivo

Analisar dumps de memória com Volatility 3, extraindo processos ativos, conexões de rede, artefatos de malware, módulos injetados e credenciais em trânsito para reconstrução de atividade em tempo de execução.

Etapas obrigatórias

Instalar e configurar Volatility 3 no ambiente Kali. Registrar versão e configuração em volatility_config.txt.
Identificar o sistema operacional do dump de memória fornecido com o plugin windows.info (ou linux.banner, conforme o dump). Registrar comando e resultado em volatility_perfil.txt.
Extrair lista de processos ativos no momento do dump. Salvar saída em processos_ativos.txt.
Extrair conexões de rede ativas e recentes no dump. Salvar saída em conexoes_rede.txt.
Identificar módulos injetados ou processos suspeitos no dump. Documentar em modulos_injetados.txt.
Tentar extrair credenciais em trânsito ou hashes de senha presentes no dump. Documentar resultado em credenciais_dump.txt.
Criar o arquivo flag_atividade2.txt contendo a frase exata: Dump de memória analisado com Volatility 3
Entrega parcial — Atividade 2

volatility_config.txt
volatility_perfil.txt
processos_ativos.txt
conexoes_rede.txt
modulos_injetados.txt
credenciais_dump.txt
flag_atividade2.txt
Atividade 3 Análise de Malware e Ransomware

Objetivo

Examinar artefatos de sistema, amostras de malware e indicadores de ransomware utilizando técnicas de análise estática e dinâmica para identificar comportamento malicioso e vetores de persistência.

Etapas obrigatórias

Identificar e documentar artefatos de sistema associados a infecções por malware: registro, arquivos temporários, autorun e logs de eventos. Registrar em artefatos_malware.txt.
Realizar análise estática de amostra de malware autorizada: strings, hashes, cabeçalhos PE e imports. Salvar resultado em analise_estatica.txt.
Realizar análise dinâmica em sandbox isolada: comportamento, conexões, arquivos criados e processos iniciados. Registrar em analise_dinamica.txt.
Identificar indicadores de comprometimento (IoCs) e vetores de persistência da amostra. Documentar em iocs_persistencia.txt.
Identificar indicadores de ransomware: extensões alteradas, notas de resgate e comportamento de criptografia. Registrar em indicadores_ransomware.txt.
Criar o arquivo flag_atividade3.txt contendo a frase exata: Malware e ransomware analisados e IoCs documentados
Entrega parcial — Atividade 3

artefatos_malware.txt
analise_estatica.txt
analise_dinamica.txt
iocs_persistencia.txt
indicadores_ransomware.txt
flag_atividade3.txt
Atividade 4 Autopsy Forensic Browser

Objetivo

Utilizar o Autopsy Forensic Browser para indexação, pesquisa e análise forense de imagens de disco, aproveitando módulos de ingestão, linha do tempo e identificação de artefatos.

Etapas obrigatórias

Instalar e configurar o Autopsy no ambiente Kali. Criar novo caso e importar imagem de disco fornecida. Registrar configuração em autopsy_config.txt.
Executar módulos de ingestão disponíveis: hash lookup, keyword search e file type identification. Documentar resultados em autopsy_ingestao.txt.
Utilizar a linha do tempo do Autopsy para identificar atividades suspeitas no período de interesse. Registrar em autopsy_timeline.txt.
Identificar ao menos três artefatos de interesse forense na imagem analisada. Documentar cada um com evidência em autopsy_artefatos.txt.
Gerar relatório forense estruturado pelo Autopsy. Salvar como relatorio_autopsy.pdf ou relatorio_autopsy.html.
Criar o arquivo flag_atividade4.txt contendo a frase exata: Análise forense com Autopsy executada e relatório gerado
Entrega parcial — Atividade 4

autopsy_config.txt
autopsy_ingestao.txt
autopsy_timeline.txt
autopsy_artefatos.txt
Salvar como relatorio_autopsy.txt, relatorio_autopsy.pdf ou relatorio_autopsy.html.
flag_atividade4.txt



faça a atividade 1 em latéx e depois iremos criar os arquivos txt e programas no final do trabalho, todas as respostas serão um ambiente simulado com as versões mais recentes das aplicações, vamos usar um docker da aplicação DVWA para as simulações, crie respostas como se vc tivesse os resultados, pode procurar na internet por soluções para facilitar a busca de possíveis respostas simuladas, vamos deixar os códigos pedidos na atividade 1 no próprio latéx e expllicar passo a passo como cada um funciona e derivar todas as respostas simuladas

## Registro de execução

Anexe resultados observados, ferramenta e versão, ambiente, horário e hash das evidências quando disponíveis. Não represente resultados simulados como evidências reais.
