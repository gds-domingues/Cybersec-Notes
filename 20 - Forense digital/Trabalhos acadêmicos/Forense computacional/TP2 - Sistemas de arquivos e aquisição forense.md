---
tipo: trabalho-academico
titulo_original: Forense Computacional — Disco — Memória e Dispositivos Móveis —  TP2
arquivo_origem: 99 - Anexos/Forense_Computacional__Disco__Memória_e_Dispositivos_Móveis___TP2.zip
sha256_origem: d080445c7bfbb84d11bb7ab55cf370cbba8d0fde5fe3104a447845d86449377b
estado_documento: material-importado
quantidade_arquivos: 25
areas_relacionadas:
- area/sistemas-e-endpoints
tags:
- area/forense-digital
- tipo/trabalho-academico
- origem/anexo
- tecnologia/kali-linux
- estudo/trabalho
- tema/forense
- tema/sistemas-de-arquivos
classificacao_revisada: true
cobertura_conteudo: completa
responsavel: gds_area_20
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Cotejar a conversão com o ZIP/PDF original e verificar se tabelas, figuras, código e entregáveis foram preservados.
id_pratica: gds-20-2192d34248
titulo_pratica: Sistemas de arquivos e aquisição forense
origem_pratica: Proposta de estudo adaptada do material acadêmico. Consulte o enunciado original para os requisitos e critérios oficiais.
competencias_importadas:
- area/forense-digital
- area/resposta-a-incidentes
- area/analise-de-malware-e-engenharia-reversa
- area/nuvem-e-plataformas
- tema/dfir
- tema/dispositivos-moveis
competencias:
- Comparar sistemas de arquivos
- Justificar aquisição
pre_requisitos:
- Metadados
- Integridade digital
entrega_esperada: Quadro de FAT32, NTFS e ext4 com uma estratégia de aquisição para cada cenário.
criterios_avaliacao:
- Relaciona estruturas de metadados às possibilidades de recuperação.
- Justifica a escolha do método e o registro de integridade.
papel_estudo: trabalho
disciplina: Forense computacional
etapa: TP2
temas_anteriores:
- tema/dfir
- tema/dispositivos-moveis
areas_importadas:
- area/forense-digital
- area/resposta-a-incidentes
- area/analise-de-malware-e-engenharia-reversa
- area/nuvem-e-plataformas
areas_de_origem:
- 03 - Sistemas e endpoints
area_principal: 20 - Forense digital
ordem_etapa: 20
---
# Forense computacional · TP2 - Sistemas de arquivos e aquisição forense

[[00 - Início e mapas/Faculdade/Disciplina - Forense computacional|Forense computacional]]  ·  [[20 - Forense digital/Trabalhos acadêmicos/Forense computacional/TP2 - Materiais/Mapa mental - TP2 - Sistemas de arquivos e aquisição forense|Mapa mental]]  ·  [[20 - Forense digital/Trabalhos acadêmicos/Forense computacional/TP2 - Materiais/PDF - TP2 - A1.01 - Ambiente Wine|A1.01 - Ambiente Wine]]  ·  [[20 - Forense digital/Trabalhos acadêmicos/Forense computacional/TP2 - Materiais/PDF - TP2 - A1.02 - Fluxo de análise|A1.02 - Fluxo de análise]]  ·  [[20 - Forense digital/Trabalhos acadêmicos/Forense computacional/TP2 - Materiais/PDF - TP2 - A1.03 - Confiabilidade|A1.03 - Confiabilidade]]  ·  [[20 - Forense digital/Trabalhos acadêmicos/Forense computacional/TP2 - Materiais/PDF - TP2 - A2.01 - FAT32|A2.01 - FAT32]]  ·  [[20 - Forense digital/Trabalhos acadêmicos/Forense computacional/TP2 - Materiais/PDF - TP2 - A2.02 - NTFS|A2.02 - NTFS]]  ·  [[20 - Forense digital/Trabalhos acadêmicos/Forense computacional/TP2 - Materiais/PDF - TP2 - A2.03 - ext4|A2.03 - ext4]]  ·  [[20 - Forense digital/Trabalhos acadêmicos/Forense computacional/TP2 - Materiais/PDF - TP2 - A3.01 - Ciclo DFIR|A3.01 - Ciclo DFIR]]  ·  [[20 - Forense digital/Trabalhos acadêmicos/Forense computacional/TP2 - Materiais/PDF - TP2 - A3.02 - Triagem|A3.02 - Triagem]]  ·  [[20 - Forense digital/Trabalhos acadêmicos/Forense computacional/TP2 - Materiais/PDF - TP2 - A3.03 - LGPD|A3.03 - LGPD]]  ·  [[20 - Forense digital/Trabalhos acadêmicos/Forense computacional/TP2 - Materiais/PDF - TP2 - A4.01 - Aquisição|A4.01 - Aquisição]]  ·  [[20 - Forense digital/Trabalhos acadêmicos/Forense computacional/TP2 - Materiais/PDF - TP2 - A4.02 - Hashes|A4.02 - Hashes]]  ·  [[20 - Forense digital/Trabalhos acadêmicos/Forense computacional/TP2 - Materiais/PDF - TP2 - A4.03 - Cadeia de custódia|A4.03 - Cadeia de custódia]]

Pacote original: [[99 - Anexos/Forense_Computacional__Disco__Memória_e_Dispositivos_Móveis___TP2.zip]]. Arquivos internos: 25. SHA-256: d080445c7bfbb84d11bb7ab55cf370cbba8d0fde5fe3104a447845d86449377b.

## Mapas relacionados

- Área principal · [[20 - Forense digital/Mapa - Forense digital|Forense digital]]
- Conexões · [[03 - Sistemas e endpoints/Mapa - Sistemas e endpoints|Sistemas e endpoints]]

Os originais extraídos estão sob 99 - Anexos/Extraídos/Forense_Computacional__Disco__Memória_e_Dispositivos_Móveis___TP2. Binários não foram executados.

## Arquivos

- figuras/A1_01_ambiente_wine.dot → 99 - Anexos/Extraídos/Forense_Computacional__Disco__Memória_e_Dispositivos_Móveis___TP2/figuras/A1_01_ambiente_wine.dot (766 bytes, SHA-256 86b641ce9c72d9371a2aa527fa7c10ce97077a181ac8f42bf1912b66d926735d)
- main.tex → 99 - Anexos/Extraídos/Forense_Computacional__Disco__Memória_e_Dispositivos_Móveis___TP2/main.tex (195424 bytes, SHA-256 b574d28cc5c4242b5c3c72f33fc2dd2490e1bd8d9a2d3f32f974fbb6674ed3aa)
- figuras/A4_03_custodia.pdf → 99 - Anexos/Extraídos/Forense_Computacional__Disco__Memória_e_Dispositivos_Móveis___TP2/figuras/A4_03_custodia.pdf (13447 bytes, SHA-256 78f72f2dc5fcbf6ad38d9eea6b556a2045c17bcdf725c0ad8279e86222f15ced)
- figuras/A4_03_custodia.dot → 99 - Anexos/Extraídos/Forense_Computacional__Disco__Memória_e_Dispositivos_Móveis___TP2/figuras/A4_03_custodia.dot (885 bytes, SHA-256 cf1ab7196ab7221f340834ed09191f6e579f53f280f10f76a4fa619fffd48321)
- figuras/A4_02_hashes.pdf → 99 - Anexos/Extraídos/Forense_Computacional__Disco__Memória_e_Dispositivos_Móveis___TP2/figuras/A4_02_hashes.pdf (14212 bytes, SHA-256 745ad5e3e67e8888d0dbab0171d45b192697f1d07f9c3f2352c17d635d5fcd86)
- figuras/A4_02_hashes.dot → 99 - Anexos/Extraídos/Forense_Computacional__Disco__Memória_e_Dispositivos_Móveis___TP2/figuras/A4_02_hashes.dot (899 bytes, SHA-256 44d74cfb550a9b03b604501fec88182687231b67df3699e41a117732b3e75342)
- figuras/A4_01_aquisicao.pdf → 99 - Anexos/Extraídos/Forense_Computacional__Disco__Memória_e_Dispositivos_Móveis___TP2/figuras/A4_01_aquisicao.pdf (14212 bytes, SHA-256 ad598edb0616fdd1e03616266e5ad6e1fd162ca0f7d0cab7b73e287b74e3482f)
- figuras/A4_01_aquisicao.dot → 99 - Anexos/Extraídos/Forense_Computacional__Disco__Memória_e_Dispositivos_Móveis___TP2/figuras/A4_01_aquisicao.dot (896 bytes, SHA-256 2533017e5f7d2263709fb93dbd60fbb73a73bf380893d972e27945deef57d4f6)
- figuras/A3_03_lgpd.pdf → 99 - Anexos/Extraídos/Forense_Computacional__Disco__Memória_e_Dispositivos_Móveis___TP2/figuras/A3_03_lgpd.pdf (12880 bytes, SHA-256 08a9acff4df421692bff8c5c9ff01232d06993138b425bef93d9647c7822e878)
- figuras/A3_03_lgpd.dot → 99 - Anexos/Extraídos/Forense_Computacional__Disco__Memória_e_Dispositivos_Móveis___TP2/figuras/A3_03_lgpd.dot (919 bytes, SHA-256 22675cb91654bf6fbd09fa0796b155de72ca9f5462fba61ed18b9420a9c1196c)
- figuras/A3_02_triagem.pdf → 99 - Anexos/Extraídos/Forense_Computacional__Disco__Memória_e_Dispositivos_Móveis___TP2/figuras/A3_02_triagem.pdf (10341 bytes, SHA-256 560c3604446bdfbafc22b3d011424a5c427416a0498005ccb2458f11afacd701)
- figuras/A3_02_triagem.dot → 99 - Anexos/Extraídos/Forense_Computacional__Disco__Memória_e_Dispositivos_Móveis___TP2/figuras/A3_02_triagem.dot (889 bytes, SHA-256 e1059f41ff183689bd2a031eb358016de98eaaf8970e06e5dc34e88841f452ff)
- figuras/A3_01_ciclo_dfir.pdf → 99 - Anexos/Extraídos/Forense_Computacional__Disco__Memória_e_Dispositivos_Móveis___TP2/figuras/A3_01_ciclo_dfir.pdf (11624 bytes, SHA-256 ba1fd8eae6a1998141f4c0a5b847ca30903e4ce9e17c302f1ece2a0edbd0467c)
- figuras/A3_01_ciclo_dfir.dot → 99 - Anexos/Extraídos/Forense_Computacional__Disco__Memória_e_Dispositivos_Móveis___TP2/figuras/A3_01_ciclo_dfir.dot (839 bytes, SHA-256 5a0eb4eaedf11b07a199be38f36831b876868bc07dfb08b63371cfab930af5f9)
- figuras/A2_03_ext4.pdf → 99 - Anexos/Extraídos/Forense_Computacional__Disco__Memória_e_Dispositivos_Móveis___TP2/figuras/A2_03_ext4.pdf (9464 bytes, SHA-256 49ae297623ba35d0f501c2b335abff4084428d3293edac76f7bb66ef714777ee)
- figuras/A2_03_ext4.dot → 99 - Anexos/Extraídos/Forense_Computacional__Disco__Memória_e_Dispositivos_Móveis___TP2/figuras/A2_03_ext4.dot (861 bytes, SHA-256 c56342b3370ee4250b80db1f29b528f9e85ef358534fc75abb4fdfc276eb8f7a)
- figuras/A2_02_ntfs.pdf → 99 - Anexos/Extraídos/Forense_Computacional__Disco__Memória_e_Dispositivos_Móveis___TP2/figuras/A2_02_ntfs.pdf (10887 bytes, SHA-256 ef5deb9766f25c9ccaad29e32dc629534ae610822148f9fa3da2f09633558b96)
- figuras/A2_02_ntfs.dot → 99 - Anexos/Extraídos/Forense_Computacional__Disco__Memória_e_Dispositivos_Móveis___TP2/figuras/A2_02_ntfs.dot (878 bytes, SHA-256 f6d82bf1811ae75a7dbc30d73bdf3da2dab49f4cb9c26738fccdca83f786afc0)
- figuras/A2_01_fat32.pdf → 99 - Anexos/Extraídos/Forense_Computacional__Disco__Memória_e_Dispositivos_Móveis___TP2/figuras/A2_01_fat32.pdf (10368 bytes, SHA-256 e43f29d87c061584b673465422dda74d6eea8006e48b428dffea8dc92a6116a2)
- figuras/A2_01_fat32.dot → 99 - Anexos/Extraídos/Forense_Computacional__Disco__Memória_e_Dispositivos_Móveis___TP2/figuras/A2_01_fat32.dot (887 bytes, SHA-256 346e3d0b52cd6d2bfa762bbd4b517d551bbf4755f4d27950dca7aa2a7ecb9740)
- figuras/A1_03_confiabilidade.pdf → 99 - Anexos/Extraídos/Forense_Computacional__Disco__Memória_e_Dispositivos_Móveis___TP2/figuras/A1_03_confiabilidade.pdf (11499 bytes, SHA-256 eaadaf0fb4c34987a8ebabd6e556115cab3e3c153dedd462ee9c132c965d0aa1)
- figuras/A1_03_confiabilidade.dot → 99 - Anexos/Extraídos/Forense_Computacional__Disco__Memória_e_Dispositivos_Móveis___TP2/figuras/A1_03_confiabilidade.dot (894 bytes, SHA-256 d972992960644b725cb9be83a6c9954914649f93e037d11cd81993b3efd89002)
- figuras/A1_02_fluxo_analise.pdf → 99 - Anexos/Extraídos/Forense_Computacional__Disco__Memória_e_Dispositivos_Móveis___TP2/figuras/A1_02_fluxo_analise.pdf (14380 bytes, SHA-256 3824cad1f2245ed6b7e997793cd1383324d8557329eb40e5dc11cfcba1ac6f89)
- figuras/A1_02_fluxo_analise.dot → 99 - Anexos/Extraídos/Forense_Computacional__Disco__Memória_e_Dispositivos_Móveis___TP2/figuras/A1_02_fluxo_analise.dot (874 bytes, SHA-256 72d9fa5e6f6a5d6ba35d9d9795f12871cc6980771deb222331ec80e171e982f6)
- figuras/A1_01_ambiente_wine.pdf → 99 - Anexos/Extraídos/Forense_Computacional__Disco__Memória_e_Dispositivos_Móveis___TP2/figuras/A1_01_ambiente_wine.pdf (12746 bytes, SHA-256 879892200942ee2207e794f617c59096199a394cc76480b63ab5c6b6a5b2515e)

## figuras/A1_01_ambiente_wine.dot

digraph G {
graph [rankdir=TB,bgcolor="white",pad="0.25",nodesep="0.22",ranksep="0.30",fontname="DejaVu Sans"];
node [shape=box,style="rounded,filled",color="#117C83",fillcolor="#F2F7FA",fontname="DejaVu Sans",fontsize=12,penwidth=1.4,margin="0.20,0.13"];
edge [color="#117C83",penwidth=1.8,arrowsize=0.72];
n0 [label="Kali Linux",shape=box,fillcolor="#117C83",fontcolor="white"];
n1 [label="Verificar arquitetura",shape=box,fillcolor="#F2F7FA",fontcolor="#233044"];
n0 -> n1;
n2 [label="Instalar Wine + dependências",shape=box,fillcolor="#F2F7FA",fontcolor="#233044"];
n1 -> n2;
n3 [label="Criar prefixo isolado",shape=box,fillcolor="#F2F7FA",fontcolor="#233044"];
n2 -> n3;
n4 [label="Validar winecfg",shape=box,fillcolor="#117C83",fontcolor="white"];
n3 -> n4;
}

## main.tex

\titleGM

## Introdução
tp2nota\small**Eixo metodológico:** preparação do ambiente $\rightarrow$ análise de sistemas de arquivos $\rightarrow$ resposta a incidentes $\rightarrow$ aquisição e validação. Base técnica: 1, 7, 19, 20.tp2nota

A investigação forense digital constitui uma das principais
disciplinas da Segurança da Informação, sendo responsável
pela identificação, preservação, aquisição, análise e
documentação de evidências digitais relacionadas a
incidentes de segurança, atividades suspeitas, falhas
operacionais e possíveis violações de políticas ou
dispositivos legais.

O crescimento da dependência de sistemas computacionais
e da quantidade de informações armazenadas em dispositivos
digitais tornou indispensável a utilização de metodologias
capazes de garantir a integridade das evidências, a
rastreabilidade dos procedimentos e a confiabilidade
técnica dos resultados obtidos.

Nesse contexto, a computação forense não se limita à
recuperação de arquivos ou à identificação de atividades
maliciosas. Sua aplicação envolve o conhecimento da
estrutura dos sistemas operacionais, dos mecanismos de
armazenamento, dos sistemas de arquivos, das técnicas
de aquisição de dados e dos processos de resposta a
incidentes de segurança da informação.

O presente Trabalho Prático 2 (TP2) teve como objetivo
estudar e integrar diferentes procedimentos utilizados
em investigações forenses digitais, estabelecendo uma
sequência metodológica que compreende a preparação do
ambiente de análise, a interpretação de estruturas de
armazenamento, a aplicação de frameworks de resposta
a incidentes e a aquisição e validação de evidências.

O desenvolvimento do trabalho foi organizado em quatro
atividades complementares, utilizando como ambiente
principal o sistema operacional Kali Linux, ferramentas
de análise forense de código aberto e aplicações
especializadas originalmente desenvolvidas para
Microsoft Windows.

Para proporcionar maior consistência técnica,
reprodutibilidade e continuidade entre as atividades,
adotou-se como principal fonte de artefatos o
repositório público *forensics-samples*,
mantido por João Eriberto Mota Filho e disponibilizado
na plataforma GitHub:

center
<https://github.com/eribertomota/forensics-samples>
center

O repositório reúne imagens de armazenamento preparadas
para estudos e experimentações em computação forense,
permitindo examinar estruturas de sistemas de arquivos
e artefatos relacionados à exclusão de dados.

Entre os materiais selecionados, destacam-se as imagens:

    
- fs.vfat: imagem utilizada para o
    estudo do sistema de arquivos FAT32;

    
- fs.ntfs: imagem utilizada para o
    estudo do sistema de arquivos NTFS;

    
- fs.ext4: imagem utilizada para o
    estudo do sistema de arquivos ext4.

A escolha dessas imagens permitiu trabalhar com três
sistemas de arquivos amplamente associados a diferentes
ambientes computacionais, possibilitando a comparação
de suas estruturas internas, mecanismos de alocação,
metadados e procedimentos de exclusão e recuperação
de arquivos.

Além das imagens de referência, o repositório contém
materiais e informações relacionados à preparação dos
artefatos, fornecendo uma base documental para a
interpretação dos resultados e para a reprodução
dos procedimentos de análise.

A utilização de artefatos provenientes de uma fonte
pública e identificável contribui para a transparência
metodológica, uma vez que permite consultar a origem
dos materiais, examinar sua organização e reproduzir
as operações em outros ambientes de investigação.

Para preservar a continuidade do trabalho, as imagens
selecionadas foram mantidas como fontes de referência
ao longo das atividades, enquanto os arquivos de
trabalho, registros de análise, hashes e cópias
forenses foram organizados separadamente.

Essa distinção é fundamental, pois permite diferenciar
as evidências originais disponibilizadas pelo
repositório dos materiais derivados durante os
procedimentos de investigação.

### Organização metodológica do trabalho

A primeira atividade, denominada
**Wine no Kali Linux**, concentrou-se na
preparação do ambiente para execução de aplicações
Windows em sistemas GNU/Linux.

O Wine foi estudado como uma camada de compatibilidade
capaz de executar determinadas aplicações Windows
sem a necessidade de inicializar uma instalação
completa desse sistema operacional.

A atividade contemplou os procedimentos de instalação,
configuração de um prefixo dedicado, execução de
ferramentas de inspeção hexadecimal e avaliação
das limitações técnicas de aplicações forenses
executadas por meio dessa camada.

Também foram discutidas as diferenças entre
a utilização de ferramentas Windows em ambiente
nativo e sua execução por meio do Wine, especialmente
quanto ao acesso a dispositivos físicos, à
compatibilidade com APIs e à confiabilidade
dos resultados.

Essa etapa estabeleceu a base operacional
necessária para compreender os riscos
relacionados à compatibilidade de ferramentas
em procedimentos de investigação digital.

A segunda atividade, denominada
**Análise de Sistemas de Arquivos**,
concentrou-se no exame das estruturas
internas dos sistemas FAT32, NTFS e ext4.

A análise do FAT32 abordou o setor de inicialização,
os parâmetros de organização do volume, a File
Allocation Table e as entradas de diretório.

No NTFS, foram examinados os conceitos relacionados
à Master File Table (MFT), aos atributos de arquivos,
aos metadados e aos Alternate Data Streams (ADS).

No ext4, foram estudados o superbloco, os grupos
de blocos, os inodes, os extents e os mecanismos
de journaling.

A atividade também estabeleceu uma comparação
entre os procedimentos de exclusão e recuperação
de arquivos nos três sistemas, considerando
a permanência de metadados, a reutilização
de estruturas e a possibilidade de recuperação
de conteúdo anteriormente removido.

Para apoiar os procedimentos, foram empregados
conceitos e comandos do conjunto de ferramentas
The Sleuth Kit, incluindo mmls,
fsstat, fls, istat
e icat.

A terceira atividade, denominada
**Frameworks DFIR e Resposta a Incidentes**,
ampliou o escopo da análise técnica para o
gerenciamento estruturado de incidentes
de segurança da informação.

O trabalho utilizou como referência as boas
práticas do National Institute of Standards
and Technology (NIST), especialmente as
orientações relacionadas à resposta a incidentes
e à investigação forense digital.

Para integrar os procedimentos, foi estabelecido
o caso de estudo **DFIR-001**, envolvendo
a investigação de uma possível exclusão não
autorizada de arquivos em ambiente institucional.

O caso foi utilizado como cenário metodológico
para organizar a identificação, preservação,
triagem e análise de evidências digitais.

As imagens FAT32, NTFS e ext4 foram utilizadas
como fontes independentes para o estudo dos
artefatos de exclusão e recuperação, sem pressupor
que representassem necessariamente dispositivos
pertencentes a um mesmo incidente real.

A atividade contemplou a organização operacional
das fases de preparação, identificação, contenção,
erradicação, recuperação e lições aprendidas,
além da elaboração de um plano de resposta,
de uma matriz de priorização de evidências
e de um formulário de cadeia de custódia.

Também foi examinada a relação entre a
investigação forense e a Lei Geral de Proteção
de Dados Pessoais, Lei nº 13.709/2018,
considerando os princípios de segurança,
prevenção, responsabilização e prestação de contas.

Foram igualmente abordadas as obrigações
relacionadas à comunicação de incidentes
de segurança, conforme o artigo 48 da LGPD
e a Resolução CD/ANPD nº 15/2024.

A quarta atividade, denominada
**Aquisição Forense com dd, dcfldd e FTK Imager**,
concentrou-se nos mecanismos de aquisição
bit a bit e na validação da integridade
das evidências digitais.

O estudo contemplou o GNU dd, utilizado
para realizar cópias de dados em nível
de bytes, e o dcfldd, que incorpora
funcionalidades adicionais de aquisição
forense e cálculo de hashes.

Também foi examinada a ferramenta FTK Imager,
considerando seus procedimentos de aquisição,
inspeção e verificação de imagens.

As imagens de referência do repositório
foram utilizadas como fontes para definir
procedimentos de aquisição em formato RAW,
permitindo estabelecer critérios de comparação
entre diferentes ferramentas.

A integridade das cópias foi abordada por
meio dos algoritmos SHA-256 e MD5,
com prioridade ao SHA-256 como mecanismo
principal de verificação criptográfica.

Além da comparação de hashes, foram considerados
os tamanhos dos arquivos, os registros de execução,
os possíveis erros de leitura e a documentação
das operações realizadas.

A atividade também contemplou a organização
de uma cadeia de custódia específica para
as aquisições, incluindo identificação das
fontes, das cópias, dos responsáveis e dos
procedimentos de validação.

### Finalidade e integração das atividades

As quatro atividades foram estruturadas
para representar etapas complementares
de um fluxo de investigação forense digital.

Inicialmente, prepara-se um ambiente
compatível com as ferramentas necessárias.
Em seguida, examinam-se as estruturas
dos sistemas de arquivos para compreender
a organização e a persistência dos dados.

Posteriormente, os resultados técnicos
são incorporados a um processo estruturado
de resposta a incidentes, com procedimentos
de triagem, documentação e preservação.

Por fim, são estudadas as técnicas de
aquisição e verificação de integridade,
essenciais para garantir a confiabilidade
das cópias utilizadas nas análises.

A metodologia adotada enfatiza a
reprodutibilidade dos comandos, a
identificação da procedência dos artefatos,
a separação entre fontes e cópias de trabalho
e a documentação das operações.

Também se estabelece a distinção entre
resultados efetivamente observados,
resultados esperados e hipóteses
investigativas, evitando atribuições
de autoria ou conclusões que não possam
ser sustentadas pelas evidências disponíveis.

Dessa maneira, o TP2 busca demonstrar
que a investigação forense digital
constitui um processo integrado,
no qual conhecimentos técnicos,
procedimentos operacionais,
verificação de integridade
e requisitos legais devem
ser considerados conjuntamente.

A finalidade central do trabalho é,
portanto, compreender e documentar
uma metodologia de investigação
digital tecnicamente fundamentada,
capaz de contribuir para a análise
de incidentes, a preservação
de evidências e a produção
de resultados rastreáveis
e reproduzíveis.

% ============================================================
% TP2 — ATIVIDADE 1
% WINE NO KALI LINUX
%
% Base de evidencias:
% https://github.com/eribertomota/forensics-samples
%
% ============================================================

## Wine no Kali Linux
\noindenttpTeal\small**Referências-chave:** 4, 5\par

% ============================================================
% ARQUIVO 1 — wine_instalacao.txt
% ============================================================

### wine\_instalacao.txt

tp2nota\small**Fundamentação documental:** 2, 4, 5. Os procedimentos são apresentados com base nas fontes citadas e devem ser confrontados com os registros da execução.tp2nota

#### 1. Identificação do ambiente

A preparação inicial compreende a identificação
do sistema operacional, da arquitetura,
do kernel e dos recursos computacionais
disponíveis.

A1_01_ambiente_wineWine — preparação do ambiente (elaboração própria).A1_01_ambiente_wine

Os seguintes comandos permitem registrar
essas informações:

```bash
cat /etc/os-release
uname -a
uname -m
hostnamectl
free -h
lsblk
```
O ambiente de referência apresenta
as características descritas
na Tabela tab:tp2_ambiente_wine.

table[H]
\centering
\small
Características da estação de análise
tab:tp2_ambiente_wine

tabularx\textwidth|p4.0cm|X|
\hline
**Componente** & **Configuração** 

\hline
Sistema operacional & Kali Linux 2026.3 

\hline
Arquitetura & AMD64 / x86\_64 

\hline
Ambiente gráfico & Xfce 

\hline
Hipervisor & Oracle VirtualBox 

\hline
Processadores virtuais & 4 vCPUs 

\hline
Memória RAM & 8 GB 

\hline
Armazenamento & 80 GB 

\hline
Hostname & kali-forense 

\hline
Usuário & analista 

\hline
Distribuição de pacotes & Kali Rolling 

\hline
tabularx
table

A utilização de uma máquina virtual permite
separar o ambiente de análise do sistema
operacional hospedeiro e facilita
a restauração de estados anteriores.

Entretanto, a virtualização não substitui
os mecanismos de proteção de evidências
nem garante isolamento absoluto
contra aplicações maliciosas.

#### 2. Atualização do gerenciador de pacotes

A atualização dos índices dos repositórios
é realizada por meio do APT.

```bash
sudo apt update
```
O procedimento consulta os repositórios
configurados no Kali Linux e identifica
as versões disponíveis dos pacotes.

Para examinar a versão candidata do Wine:

```bash
apt-cache policy wine
apt-cache policy wine64
apt-cache policy wine32
```
A versão 10.0 foi identificada
como referência no repositório
de pacotes do Kali Linux.

A versão efetivamente instalada
deve ser confirmada após
a conclusão do procedimento,
pois a distribuição Kali Rolling
recebe atualizações contínuas.

#### 3. Habilitação de suporte multiarch

O suporte a aplicações Windows de 32 bits
pode exigir bibliotecas adicionais
da arquitetura i386.

A habilitação dessa arquitetura
é realizada por:

```bash
sudo dpkg --add-architecture i386
sudo apt update
```
A verificação pode ser realizada
utilizando:

```bash
dpkg --print-foreign-architectures
```
A presença da arquitetura
i386 indica que
o gerenciador de pacotes
está preparado para instalar
bibliotecas correspondentes.

A arquitetura adicional
não altera a arquitetura
principal do sistema operacional.

#### 4. Instalação do Wine

A instalação dos componentes
necessários pode ser realizada
utilizando os pacotes oficiais
do Kali Linux.

```bash
sudo apt install -y \
    wine \
    wine64 \
    wine32:i386 \
    winetricks
```
Os pacotes desempenham
funções complementares.

table[H]
\centering
\small
Componentes utilizados na instalação do Wine
tab:tp2_pacotes_wine

tabularx\textwidth|p3.2cm|X|
\hline
**Pacote** & **Finalidade** 

\hline
wine &
Disponibiliza a camada de compatibilidade
e os comandos principais. 

\hline
wine64 &
Fornece suporte à execução
de componentes Windows de 64 bits. 

\hline
wine32:i386 &
Disponibiliza componentes necessários
à execução de aplicações de 32 bits. 

\hline
winetricks &
Auxilia na instalação e configuração
de componentes adicionais. 

\hline
tabularx
table

A instalação de componentes adicionais
por meio do Winetricks deve ocorrer
somente quando exigida pela aplicação,
pois bibliotecas externas podem
modificar o comportamento do ambiente.

#### 5. Verificação da instalação

Após a instalação,
a versão do Wine
pode ser identificada por:

```bash
wine --version
```
A consulta dos pacotes instalados
é realizada por:

```bash
dpkg-query -W \
    wine \
    wine64 \
    wine32
```
O caminho do executável
pode ser identificado por:

```bash
command -v wine
```
A documentação da versão
é importante porque diferentes
implementações podem apresentar
comportamentos distintos
na execução de ferramentas
Windows.

#### 6. Criação de um prefix forense

O Wine utiliza diretórios
denominados *prefixes*
para armazenar configurações
e estruturas que representam
um ambiente Windows.

Para a atividade,
foi definido um prefix
dedicado à investigação forense.

```bash
mkdir -p "$HOME/.wine-forense"

export WINEPREFIX="$HOME/.wine-forense"
export WINEARCH=win64

wineboot --init
```
O prefix utiliza
a arquitetura de 64 bits.

Sua configuração
pode ser acessada por:

```bash
WINEPREFIX="$HOME/.wine-forense" \
winecfg
```
A utilização de um prefix
dedicado reduz a interferência
de aplicações não relacionadas
à investigação.

Também facilita
a documentação das bibliotecas,
das configurações e das
alterações realizadas
durante os testes.

#### 7. Configuração de segurança

O Wine pode permitir
que aplicações Windows
acessem diretórios
do sistema Linux.

Consequentemente,
uma aplicação executada
pelo Wine não deve ser
considerada automaticamente
isolada do sistema hospedeiro.

Para reduzir a exposição
das evidências, recomenda-se:

    
- Executar o Wine
    sem privilégios administrativos.

    
- Utilizar um prefix
    dedicado à atividade.

    
- Não disponibilizar
    dispositivos físicos
    originais para a aplicação.

    
- Utilizar cópias
    verificadas das imagens.

    
- Restringir o acesso
    aos diretórios de evidências.

    
- Evitar a execução
    de programas Windows
    de origem desconhecida.

A configuração dos mapeamentos
de unidades pode ser examinada
no diretório:

```bash
ls -la \
"$HOME/.wine-forense/dosdevices"
```
Mapeamentos amplos,
como aqueles que permitem
acesso à raiz do sistema Linux,
devem ser avaliados
antes da utilização
de aplicações não confiáveis.

A proteção de evidências
deve ser implementada
no sistema operacional
e não depender exclusivamente
das configurações do Wine.

% ============================================================
% REPOSITORIO DE EVIDENCIAS
% ============================================================

#### 8. Seleção do repositório forense

A base de evidências
selecionada para a atividade
corresponde ao projeto:

```bash
eribertomota/forensics-samples
```
Endereço:

```bash
https://github.com/eribertomota/forensics-samples
```
O projeto foi desenvolvido
para disponibilizar arquivos
e imagens de sistemas
de arquivos utilizados
em atividades educacionais
e testes de ferramentas
forenses.

Entre os materiais
disponibilizados,
destacam-se:

    
- Imagens FAT32.
    
- Imagens NTFS.
    
- Imagens ext4.
    
- Imagens exFAT.
    
- Imagens Btrfs.
    
- Imagens ext2.
    
- Imagem com múltiplas partições.
    
- Documentos PDF, DOCX e ODT.
    
- Fotografias e arquivos gráficos.
    
- Arquivos de áudio e vídeo.
    
- Artefatos removidos intencionalmente.

A seleção desse conjunto
permite trabalhar com
arquivos cuja procedência
e estrutura de preparação
estão documentadas
pelo mantenedor do projeto.

#### 9. Obtenção do repositório

Inicialmente, devem ser
instaladas as dependências
necessárias ao laboratório.

```bash
sudo apt install -y \
    git \
    xz-utils \
    sleuthkit \
    xxd \
    coreutils \
    file
```
A estrutura principal
do laboratório
é criada por:

```bash
mkdir -p "$HOME/tp2-forense"

cd "$HOME/tp2-forense"
```
O repositório pode ser
obtido por:

```bash
git clone \
https://github.com/eribertomota/forensics-samples.git
```
Após a obtenção,
o diretório é acessado por:

```bash
cd forensics-samples
```
A identificação da revisão
do repositório
é realizada utilizando:

```bash
git rev-parse HEAD
```
O identificador do commit
deve ser preservado
na documentação técnica.

Esse registro permite
identificar a revisão
exata dos arquivos
utilizados na investigação.

#### 10. Identificação das evidências

A listagem dos arquivos
de sistemas de arquivos
pode ser realizada por:

```bash
find . -maxdepth 1 \
    -type f \
    -name 'fs.*.xz' \
    -print
```
A estrutura documentada
do repositório inclui:

```bash
fs.btrfs.xz
fs.exfat.xz
fs.ext2.xz
fs.ext4.xz
fs.multiple.xz
fs.ntfs.xz
fs.vfat.xz
```
Para o TP2,
foram selecionadas
as seguintes evidências:

table[H]
\centering
\small
Imagens selecionadas do repositório
tab:tp2_imagens_repositorio

tabularx\textwidth|p3cm|p2.5cm|X|
\hline
**Arquivo** &
**Sistema** &
**Finalidade** 

\hline
fs.vfat.xz &
FAT32 &
Análise de estruturas FAT,
diretórios e dados excluídos. 

\hline
fs.ntfs.xz &
NTFS &
Análise de MFT, atributos
e metadados. 

\hline
fs.ext4.xz &
ext4 &
Análise de inodes,
superbloco e journal. 

\hline
fs.multiple.xz &
Múltiplos &
Identificação de partições
e sistemas de arquivos. 

\hline
tabularx
table

#### 11. Preparação das imagens

As imagens devem ser
descompactadas preservando
os arquivos originais.

```bash
xz -dk fs.vfat.xz
xz -dk fs.ntfs.xz
xz -dk fs.ext4.xz
xz -dk fs.multiple.xz
```
A opção -k
preserva o arquivo compactado.

A opção -d
realiza a descompactação.

Os arquivos resultantes
são utilizados
nas atividades de análise.

#### 12. Registro de integridade

A integridade das imagens
deve ser documentada
por meio de hashes
criptográficos.

```bash
sha256sum \
    fs.vfat \
    fs.ntfs \
    fs.ext4 \
    fs.multiple
```
Para preservar o registro:

```bash
sha256sum \
    fs.vfat \
    fs.ntfs \
    fs.ext4 \
    fs.multiple \
    > ../hashes_origem.sha256
```
Os valores calculados
identificam o conteúdo
das imagens utilizadas.

O registro deve ser
mantido juntamente
com a identificação
do commit do repositório.

A correspondência entre
hashes obtidos em momentos
distintos permite verificar
se houve alteração
detectável nos arquivos.

#### 13. Identificação das partições

A documentação do repositório
informa que as imagens
individuais possuem
uma partição iniciada
no setor 2048.

Considerando setores
de 512 bytes:

\[
2048 \times 512 = 1.048.576
\]

Portanto, o deslocamento
inicial da partição
corresponde a:

\[
1.048.576\ bytes
\]

A estrutura de partições
deve ser confirmada por:

```bash
mmls fs.vfat
mmls fs.ntfs
mmls fs.ext4
mmls fs.multiple
```
A utilização do comando
mmls permite
identificar os setores
de início e término
das partições.

O deslocamento efetivo
deve ser confirmado
antes de qualquer operação
de montagem ou análise.

#### 14. Registro consolidado

A Tabela tab:tp2_instalacao_consolidada
resume os componentes
da preparação.

table[H]
\centering
\small
Registro da preparação do ambiente
tab:tp2_instalacao_consolidada

tabularx\textwidth|p4cm|X|
\hline
**Elemento** & **Identificação** 

\hline
Sistema operacional &
Kali Linux 2026.3 

\hline
Wine &
Versão 10.0 como referência;
confirmar por wine --version 

\hline
Arquitetura &
AMD64 com suporte multiarch 

\hline
Prefix &
\$HOME/.wine-forense 

\hline
Base de evidências &
eribertomota/forensics-samples 

\hline
Controle de versão &
Commit obtido por
git rev-parse HEAD 

\hline
Sistemas selecionados &
FAT32, NTFS e ext4 

\hline
Algoritmo de integridade &
SHA-256 

\hline
Ferramenta de partições &
The Sleuth Kit — mmls 

\hline
tabularx
table

% ============================================================
% ARQUIVO 2 — wine_ferramenta_forense.txt
% ============================================================

### wine\_ferramenta\_forense.txt

tp2nota\small**Fundamentação documental:** 1, 5, 7. Os procedimentos são apresentados com base nas fontes citadas e devem ser confrontados com os registros da execução.tp2nota

#### 1. Ferramenta selecionada

Para a análise de compatibilidade,
foi selecionado o WinHex,
uma ferramenta Windows
destinada à inspeção
hexadecimal de arquivos
e estruturas binárias.

A1_02_fluxo_analiseInspeção — origem até resultado (elaboração própria).A1_02_fluxo_analise

A utilização da ferramenta
permite examinar diretamente
o conteúdo dos arquivos
sem depender exclusivamente
da interpretação fornecida
pelo sistema de arquivos.

Entre as funcionalidades
relevantes, destacam-se:

    
- Visualização de bytes.
    
- Identificação de assinaturas.
    
- Navegação por offsets.
    
- Inspeção de cabeçalhos.
    
- Pesquisa de sequências.
    
- Exame de arquivos binários.
    
- Comparação de conteúdo.

O executável deve ser obtido
por meio de distribuição
autorizada pelo fornecedor,
respeitando-se os requisitos
de licenciamento.

A avaliação concentra-se
nas funcionalidades de leitura
de arquivos e imagens forenses.

Operações de aquisição física
e recursos dependentes
de drivers Windows
não são considerados
equivalentes à execução
nativa sem validação específica.

#### 2. Preparação dos diretórios

A organização da atividade
utiliza diretórios específicos
para aplicações, evidências
e registros de execução.

```bash
mkdir -p \
"$HOME/tp2-forense/ferramentas/windows"

mkdir -p \
"$HOME/tp2-forense/evidencias/trabalho"

mkdir -p \
"$HOME/tp2-forense/relatorios/atividade1"
```
O executável autorizado
da ferramenta deve ser
armazenado no diretório:

```bash
 /tp2-forense/ferramentas/windows/
```
#### 3. Seleção da evidência

A imagem NTFS foi selecionada
como evidência principal
para o exame hexadecimal.

O arquivo utilizado é:

```bash
fs.ntfs
```
A escolha do NTFS
permite relacionar
a inspeção hexadecimal
com estruturas relevantes
da investigação digital,
incluindo:

    
- Master Boot Record.
    
- Setor de inicialização NTFS.
    
- BIOS Parameter Block.
    
- Assinatura OEM.
    
- Master File Table.
    
- Metadados de arquivos.

A análise inicial
concentra-se na estrutura
de particionamento
e no setor de inicialização
do volume NTFS.

#### 4. Preparação da cópia de trabalho

A imagem original
deve permanecer preservada.

A cópia destinada
à análise é criada por:

```bash
cp \
"$HOME/tp2-forense/forensics-samples/fs.ntfs" \
"$HOME/tp2-forense/evidencias/trabalho/fs.ntfs"
```
A integridade da cópia
pode ser verificada
utilizando:

```bash
sha256sum \
"$HOME/tp2-forense/forensics-samples/fs.ntfs"

sha256sum \
"$HOME/tp2-forense/evidencias/trabalho/fs.ntfs"
```
Os dois valores
devem ser idênticos.

A igualdade dos hashes
indica que os conteúdos
dos arquivos correspondem
no momento da verificação.

#### 5. Restrição de escrita

A cópia de trabalho
pode ser configurada
sem permissão convencional
de escrita.

```bash
chmod 400 \
"$HOME/tp2-forense/evidencias/trabalho/fs.ntfs"
```
A verificação é realizada por:

```bash
stat -c '%A %U:%G %n' \
"$HOME/tp2-forense/evidencias/trabalho/fs.ntfs"
```
A configuração de permissões
reduz o risco de modificações
acidentais por aplicações
executadas sem privilégios.

Entretanto, essa medida
não equivale a um bloqueador
físico de escrita e não
constitui proteção absoluta
contra processos privilegiados.

#### 6. Execução da ferramenta via Wine

A aplicação pode ser
inicializada utilizando
o prefix forense.

```bash
export WINEPREFIX="$HOME/.wine-forense"

wine \
"$HOME/tp2-forense/ferramentas/windows/WinHex.exe"
```
Durante a execução,
o arquivo fs.ntfs
deve ser aberto
exclusivamente para leitura.

A interface da aplicação
deve ser utilizada
para navegar pelos offsets
da imagem de disco.

O procedimento permite
comparar a interpretação
hexadecimal com os resultados
obtidos por ferramentas
nativas do Kali Linux.

#### 7. Análise da estrutura MBR

As imagens individuais
do repositório possuem
uma partição iniciada
no setor 2048.

O primeiro setor
da imagem representa
a área inicial do disco,
na qual se encontra
a estrutura de particionamento
correspondente ao formato
utilizado pelo arquivo.

Para examinar
os primeiros 512 bytes
utilizando ferramenta
nativa do Linux:

```bash
xxd -l 512 \
"$HOME/tp2-forense/evidencias/trabalho/fs.ntfs"
```
A estrutura convencional
de um Master Boot Record
possui 512 bytes.

Entre os campos relevantes,
destacam-se:

table[H]
\centering
\small
Estrutura convencional do MBR
tab:tp2_mbr_wine

tabularx\textwidth|p3cm|p3cm|X|
\hline
**Offset** &
**Tamanho** &
**Descrição** 

\hline
0x000--0x1BD &
446 bytes &
Área de código de inicialização
e campos associados. 

\hline
0x1BE--0x1FD &
64 bytes &
Tabela com quatro entradas
de partição de 16 bytes. 

\hline
0x1FE--0x1FF &
2 bytes &
Assinatura convencional
55 AA. 

\hline
tabularx
table

A assinatura 55 AA
deve ser verificada
diretamente na imagem.

Sua presença isolada
não comprova a validade
de toda a estrutura
de particionamento.

#### 8. Localização do setor NTFS

A documentação do repositório
indica o início da partição
no setor 2048.

Considerando setores
de 512 bytes:

\[
O = 2048 \times 512
\]

\[
O = 1.048.576\ bytes
\]

Assim, o setor inicial
do volume NTFS
está localizado no offset:

\[
0x00100000
\]

A inspeção pode ser
realizada no WinHex
navegando até esse
deslocamento absoluto
da imagem.

A confirmação independente
pode ser realizada
utilizando:

```bash
xxd \
-s 1048576 \
-l 512 \
"$HOME/tp2-forense/evidencias/trabalho/fs.ntfs"
```
Esse comando apresenta
os 512 bytes iniciais
do volume NTFS.

#### 9. Identificação da assinatura NTFS

O setor de inicialização
NTFS possui uma identificação
OEM convencional.

A sequência ASCII é:

```bash
NTFS
```
Sua representação
no campo OEM ID
corresponde a:

```bash
4E 54 46 53 20 20 20 20
```
A sequência ocupa
oito bytes e normalmente
se encontra no offset
relativo 0x03
do setor de inicialização
NTFS.

Considerando o início
da partição no offset
0x00100000,
o campo é esperado
no offset absoluto:

\[
0x00100000 + 0x03 = 0x00100003
\]

O comando de verificação
é apresentado a seguir:

```bash
xxd \
-s 1048579 \
-l 8 \
"$HOME/tp2-forense/evidencias/trabalho/fs.ntfs"
```
A identificação da assinatura
permite verificar
a correspondência
entre o volume examinado
e a estrutura NTFS.

#### 10. Exame do BIOS Parameter Block

O setor de inicialização
NTFS contém parâmetros
utilizados na organização
do volume.

Entre eles, destacam-se:

    
- Bytes por setor.
    
- Setores por cluster.
    
- Quantidade total de setores.
    
- Localização da MFT.
    
- Localização da cópia da MFT.
    
- Informações sobre registros
    do sistema de arquivos.

A Tabela tab:tp2_ntfs_bpb
apresenta alguns campos
relevantes.

table[H]
\centering
\small
Campos selecionados do setor de boot NTFS
tab:tp2_ntfs_bpb

tabularx\textwidth|p2.6cm|p2.5cm|X|
\hline
**Offset relativo** &
**Tamanho** &
**Campo** 

\hline
0x03 &
8 bytes &
Identificação OEM. 

\hline
0x0B &
2 bytes &
Bytes por setor. 

\hline
0x0D &
1 byte &
Setores por cluster. 

\hline
0x28 &
8 bytes &
Total de setores do volume. 

\hline
0x30 &
8 bytes &
Cluster inicial da MFT. 

\hline
0x38 &
8 bytes &
Cluster inicial da MFTMirr. 

\hline
0x40 &
1 byte &
Parâmetro de tamanho
dos registros da MFT. 

\hline
tabularx
table

Os campos multibyte
devem ser interpretados
considerando a codificação
*little-endian*
utilizada pelo NTFS.

A interpretação correta
dos valores é necessária
para localizar estruturas
internas do volume.

#### 11. Validação com The Sleuth Kit

Para comparar os resultados
da inspeção hexadecimal,
utiliza-se o The Sleuth Kit.

A identificação
das partições é realizada por:

```bash
mmls \
"$HOME/tp2-forense/evidencias/trabalho/fs.ntfs"
```
A análise do sistema
de arquivos pode ser
realizada utilizando:

```bash
fsstat \
-o 2048 \
"$HOME/tp2-forense/evidencias/trabalho/fs.ntfs"
```
O comando fsstat
permite identificar
informações relacionadas
ao volume NTFS.

A comparação deve considerar:

    
- Offset inicial
    da partição.

    
- Tamanho do setor.

    
- Tamanho do cluster.

    
- Localização da MFT.

    
- Quantidade de setores.

    
- Identificação
    do sistema de arquivos.

A correspondência
entre os campos
interpretados manualmente
e os resultados
do The Sleuth Kit
constitui um procedimento
de validação cruzada.

#### 12. Análise complementar de arquivo gráfico

Além da imagem NTFS,
o repositório disponibiliza
arquivos gráficos
utilizados na construção
das imagens de teste.

Um dos arquivos
documentados é:

```bash
original-files/pic1/debian.png
```
O arquivo pode ser
inspecionado utilizando
o WinHex por meio do Wine.

A assinatura convencional
de um arquivo PNG é:

```bash
89 50 4E 47 0D 0A 1A 0A
```
Essa assinatura
é composta por oito bytes.

A verificação independente
pode ser realizada por:

```bash
xxd -l 16 \
original-files/pic1/debian.png
```
O tipo identificado
pelo sistema Linux
pode ser consultado por:

```bash
file \
original-files/pic1/debian.png
```
A inspeção permite
comparar a identificação
do formato de arquivo
por assinatura hexadecimal
e por ferramenta nativa.

#### 13. Registro dos procedimentos

A Tabela tab:tp2_wine_validacao
consolida os procedimentos
de verificação definidos
para a atividade.

table[H]
\centering
\scriptsize
Procedimentos de validação da análise via Wine
tab:tp2_wine_validacao

tabularx\textwidth|p3.0cm|X|X|
\hline
**Elemento** &
**Procedimento** &
**Referência de validação** 

\hline
Imagem NTFS &
Abertura hexadecimal
no WinHex. &
Leitura de bytes
e navegação por offsets. 

\hline
MBR &
Inspeção do setor inicial. &
Comparação com
mmls. 

\hline
Boot sector &
Inspeção no offset
1.048.576. &
Comparação com
fsstat. 

\hline
OEM ID &
Leitura da assinatura NTFS. &
Sequência
NTFS seguida
de espaços. 

\hline
Arquivo PNG &
Inspeção do cabeçalho. &
Assinatura PNG convencional. 

\hline
Integridade &
SHA-256 antes e depois. &
Correspondência dos hashes. 

\hline
tabularx
table

#### 14. Verificação final da integridade

Após a análise,
o hash da imagem
de trabalho deve ser
calculado novamente.

```bash
sha256sum \
"$HOME/tp2-forense/evidencias/trabalho/fs.ntfs"
```
O resultado deve
ser comparado
com o hash obtido
antes da abertura
no WinHex.

A igualdade entre
os valores confirma
que não houve alteração
detectável no conteúdo
da imagem durante
o intervalo avaliado.

A integridade da evidência
deve ser verificada
independentemente
da aparente normalidade
da execução da aplicação.

% ============================================================
% ARQUIVO 3 — wine_limitacoes.txt
% ============================================================

### wine\_limitacoes.txt

tp2nota\small**Fundamentação documental:** 5, 6. Os procedimentos são apresentados com base nas fontes citadas e devem ser confrontados com os registros da execução.tp2nota

#### 1. Avaliação das limitações

A utilização de aplicações
Windows por meio do Wine
apresenta limitações
que devem ser consideradas
em investigações forenses.

A compatibilidade depende
das APIs utilizadas
pela aplicação,
das bibliotecas disponíveis
e das características
do ambiente Linux.

A execução de uma
interface gráfica
não representa,
isoladamente,
a validação de todas
as funcionalidades
de uma ferramenta forense.

#### 2. Acesso a dispositivos físicos

Uma das principais limitações
está relacionada
ao acesso de baixo nível
a dispositivos físicos.

Ferramentas Windows
podem utilizar drivers
especializados para acessar:

    
- Discos físicos.
    
- Volumes.
    
- Setores.
    
- Dispositivos removíveis.
    
- Interfaces de armazenamento.

O Wine não disponibiliza
um kernel Windows completo.

Consequentemente,
funcionalidades dependentes
de drivers específicos
podem não operar
de maneira equivalente
ao ambiente nativo.

#### 3. Compatibilidade de APIs

Aplicações forenses
podem depender
de interfaces específicas
do Windows.

Entre os componentes
relevantes, destacam-se:

    
- APIs Win32.
    
- APIs Win64.
    
- Bibliotecas DLL.
    
- Interfaces COM.
    
- Componentes .NET.
    
- Drivers de kernel.
    
- Serviços do Windows.

A implementação parcial
ou incompatível
desses componentes
pode provocar falhas
ou comportamentos diferentes
dos observados
em uma instalação nativa.

#### 4. Representação dos sistemas de arquivos

O Wine permite
que aplicações Windows
acessem arquivos
disponibilizados
pelo sistema Linux.

Entretanto,
os sistemas de arquivos
apresentam diferenças
na representação
de atributos e metadados.

Entre os aspectos
que exigem atenção,
destacam-se:

    
- Permissões de acesso.

    
- Timestamps.

    
- Links simbólicos.

    
- Sensibilidade
    a maiúsculas e minúsculas.

    
- Alternate Data Streams.

    
- Atributos específicos
    do NTFS.

    
- Identificadores
    de arquivos.

Essas diferenças
podem afetar
a interpretação
de determinados artefatos.

Por esse motivo,
a análise direta
de imagens de disco
é preferível
à dependência exclusiva
da representação
do sistema de arquivos
fornecida pelo ambiente
de compatibilidade.

#### 5. Riscos de alteração de evidências

Aplicações Windows
executadas por meio
do Wine podem realizar
operações de escrita
em arquivos acessíveis.

Essas operações
podem incluir:

    
- Modificação de arquivos.
    
- Criação de temporários.
    
- Atualização de configurações.
    
- Geração de caches.
    
- Alteração de arquivos auxiliares.

A utilização de uma
cópia de trabalho
reduz o risco
de comprometimento
da evidência preservada.

Entretanto,
a proteção contra escrita
deve ser aplicada
de maneira independente
da ferramenta utilizada.

#### 6. Limitações de interpretação

A inspeção hexadecimal
de um arquivo
é uma operação
relativamente direta,
pois envolve a leitura
e apresentação de bytes.

Entretanto,
funcionalidades
de interpretação
de sistemas de arquivos
podem depender
de componentes adicionais.

Por exemplo,
a identificação
de uma assinatura NTFS
não comprova
que todos os metadados
do volume foram
interpretados corretamente.

Da mesma forma,
a identificação
de um cabeçalho PNG
não garante
que a estrutura completa
do arquivo esteja íntegra.

#### 7. Matriz de riscos

A Tabela tab:tp2_riscos_wine
apresenta os principais
riscos relacionados
à execução de ferramentas
forenses pelo Wine.

table[H]
\centering
\scriptsize
Riscos técnicos associados ao Wine
tab:tp2_riscos_wine

tabularx\textwidth|p2.5cm|X|X|
\hline
**Risco** &
**Consequência potencial** &
**Mitigação** 

\hline
Drivers incompatíveis &
Indisponibilidade
de operações físicas. &
Utilização de ambiente
nativo validado. 

\hline
Bibliotecas ausentes &
Falhas de execução. &
Verificação de dependências. 

\hline
Escrita acidental &
Alteração de evidências. &
Cópias de trabalho
e restrição de escrita. 

\hline
Metadados divergentes &
Interpretação incorreta. &
Validação cruzada. 

\hline
Acesso amplo ao Linux &
Exposição de arquivos. &
Restrição de permissões
e isolamento. 

\hline
Compatibilidade parcial &
Resultados inconsistentes. &
Testes por funcionalidade. 

\hline
tabularx
table

#### 8. Limitações específicas do procedimento

No procedimento estabelecido,
a análise utiliza
uma imagem NTFS
armazenada como arquivo.

Essa abordagem
não exige acesso direto
ao dispositivo físico original.

Consequentemente,
a inspeção hexadecimal
pode ser avaliada
sem depender
de funcionalidades
de aquisição física.

Entretanto,
a leitura bem-sucedida
de um arquivo de imagem
não comprova
que a aplicação
conseguiria adquirir
um dispositivo físico
por meio do Wine.

Essa distinção
é fundamental
para a interpretação
dos resultados
e para a definição
dos limites da atividade.

% ============================================================
% ARQUIVO 4 — wine_vs_windows_nativo.txt
% ============================================================

### wine\_vs\_windows\_nativo.txt

tp2nota\small**Fundamentação documental:** 5, 20. Os procedimentos são apresentados com base nas fontes citadas e devem ser confrontados com os registros da execução.tp2nota

#### 1. Critérios de comparação

A avaliação da confiabilidade
forense deve considerar
as características
do ambiente de execução
e os requisitos
da ferramenta utilizada.

A1_03_confiabilidadeDecisão — Wine ou Windows nativo (elaboração própria).A1_03_confiabilidade

Para comparar
o Wine no Kali Linux
com a execução nativa
no Windows,
foram estabelecidos
os seguintes critérios:

    
- Compatibilidade da aplicação.
    
- Acesso ao sistema operacional.
    
- Suporte a drivers.
    
- Acesso a dispositivos físicos.
    
- Interpretação de arquivos.
    
- Integridade das evidências.
    
- Reprodutibilidade.
    
- Documentação.

#### 2. Execução nativa no Windows

A execução nativa
permite que a ferramenta
utilize diretamente
as interfaces
disponibilizadas
pelo Windows.

Essa abordagem
geralmente oferece
maior compatibilidade
para aplicações
desenvolvidas
especificamente
para esse sistema.

Entre suas vantagens,
destacam-se:

    
- Utilização de APIs nativas.
    
- Suporte a drivers Windows.
    
- Maior compatibilidade
    com recursos especializados.
    
- Acesso a interfaces
    de armazenamento suportadas.
    
- Possibilidade de utilizar
    configurações homologadas
    pelo fornecedor.

Entretanto,
a execução nativa
não garante
a integridade
das evidências.

O sistema operacional
e as aplicações
também podem realizar
operações de escrita.

A utilização de
bloqueadores de escrita
e a verificação
de hashes permanecem
necessárias.

#### 3. Execução pelo Wine

A execução pelo Wine
permite utilizar
determinadas aplicações
Windows em uma estação
Kali Linux.

Essa abordagem
apresenta vantagens
relacionadas à integração
com ferramentas nativas
e à flexibilidade
do laboratório.

Entre elas,
destacam-se:

    
- Execução de aplicações
    Windows compatíveis.

    
- Utilização de
    ferramentas Linux
    no mesmo ambiente.

    
- Criação de prefixos
    separados.

    
- Facilidade de
    comparação entre
    ferramentas.

    
- Menor necessidade
    de sistemas operacionais
    adicionais.

Entretanto,
a compatibilidade
deve ser verificada
para cada funcionalidade
utilizada.

#### 4. Comparação técnica

table[H]
\centering
\scriptsize
Wine no Kali Linux e execução nativa no Windows
tab:tp2_wine_windows_comparacao

tabularx\textwidth|p2.5cm|X|X|
\hline
**Critério** &
**Wine no Kali** &
**Windows nativo** 

\hline
Arquitetura &
Camada de compatibilidade. &
Execução nativa. 

\hline
APIs &
Implementações do Wine. &
Interfaces oficiais Windows. 

\hline
Drivers &
Compatibilidade limitada
com drivers Windows. &
Suporte conforme
o sistema e o fornecedor. 

\hline
Acesso físico &
Dependente do Linux
e da compatibilidade. &
Acesso por interfaces
nativas disponíveis. 

\hline
Leitura hexadecimal &
Possível em aplicações
compatíveis. &
Suportada por aplicações
nativas compatíveis. 

\hline
Aquisição forense &
Exige validação específica. &
Pode utilizar mecanismos
nativos, também sujeitos
à validação. 

\hline
Metadados &
Possíveis diferenças
de representação. &
Comportamento conforme
as APIs Windows. 

\hline
Integridade &
Exige proteção e hashes. &
Exige proteção e hashes. 

\hline
Reprodutibilidade &
Depende das versões
e configurações. &
Depende das versões
e configurações. 

\hline
tabularx
table

#### 5. Validação cruzada com ferramentas nativas

A confiabilidade
dos resultados obtidos
por meio do Wine
pode ser avaliada
pela comparação
com ferramentas
nativas do Kali Linux.

Para a imagem NTFS,
foram selecionadas
as seguintes ferramentas:

    
- xxd.
    
- file.
    
- mmls.
    
- fsstat.
    
- sha256sum.

A Tabela tab:tp2_validacao_cruzada
apresenta a finalidade
de cada ferramenta.

table[H]
\centering
\small
Ferramentas de validação cruzada
tab:tp2_validacao_cruzada

tabularx\textwidth|p3cm|X|
\hline
**Ferramenta** &
**Finalidade** 

\hline
xxd &
Visualização hexadecimal
de arquivos. 

\hline
file &
Identificação de formatos
e assinaturas. 

\hline
mmls &
Análise da estrutura
de partições. 

\hline
fsstat &
Interpretação de estruturas
do sistema de arquivos. 

\hline
sha256sum &
Verificação de integridade
do conteúdo. 

\hline
tabularx
table

#### 6. Procedimento de comparação

A comparação técnica
deve seguir uma sequência
padronizada.

    
- Identificar
    a imagem NTFS.

    
- Registrar
    seu hash SHA-256.

    
- Confirmar
    o início da partição.

    
- Abrir a imagem
    no WinHex pelo Wine.

    
- Examinar
    o setor de boot.

    
- Identificar
    a assinatura NTFS.

    
- Consultar
    os mesmos offsets
    utilizando xxd.

    
- Comparar
    os parâmetros
    com fsstat.

    
- Encerrar
    a aplicação Windows.

    
- Recalcular
    o hash SHA-256.

Esse procedimento
permite avaliar
a consistência
da leitura hexadecimal
sem depender exclusivamente
de uma única ferramenta.

#### 7. Confiabilidade da inspeção hexadecimal

A inspeção hexadecimal
de arquivos de imagem
é uma operação
que pode ser validada
por comparação direta
dos bytes apresentados.

Quando duas ferramentas
independentes apresentam
os mesmos dados
para os mesmos offsets,
obtém-se uma evidência
de consistência
da leitura realizada.

Entretanto,
a equivalência
de leitura hexadecimal
não comprova
a equivalência
de funcionalidades
mais complexas,
como:

    
- Aquisição física.
    
- Recuperação de arquivos.
    
- Interpretação de metadados.
    
- Análise de ADS.
    
- Reconstrução de estruturas NTFS.
    
- Operações com drivers.

Cada funcionalidade
deve ser validada
separadamente.

#### 8. Recomendação técnica

Para inspeção
de arquivos binários
e imagens forenses,
o Wine pode constituir
uma alternativa
complementar,
desde que a aplicação
apresente compatibilidade
adequada e os resultados
sejam verificados.

Para operações
que dependem
de drivers Windows
ou acesso físico
especializado,
recomenda-se utilizar
um ambiente nativo
oficialmente suportado.

A seleção da plataforma
deve considerar
a preservação
das evidências,
a confiabilidade
da ferramenta
e a possibilidade
de reproduzir
os procedimentos.

% ============================================================
% ARQUIVO 5 — flag_atividade1.txt
% ============================================================

### flag\_atividade1.txt

tp2nota\small**Fundamentação documental:** 1. Os procedimentos são apresentados com base nas fontes citadas e devem ser confrontados com os registros da execução.tp2nota

O marcador de conclusão
da atividade corresponde
à seguinte frase exata:

center

minipage0.88\textwidth
\centering
**Wine configurado para ferramentas forenses Windows**
minipage

center

A frase deverá ser preservada
integralmente no arquivo
flag\_atividade1.txt,
sem alterações
de grafia ou pontuação.

% ============================================================
% TP2 — ATIVIDADE 2
% ANÁLISE DE SISTEMAS DE ARQUIVOS
%
% Base de evidências:
% github.com/eribertomota/forensics-samples
%
% Referências metodológicas:
% The Sleuth Kit — documentação oficial
% HaiND — Lesson 3.1: The Sleuth Kit and Autopsy
% Portland State University — The Sleuth Kit
%
% ============================================================

## Análise de Sistemas de Arquivos
\noindenttpTeal\small**Referências-chave:** 1, 7, 10\par

% ============================================================
% 1 — fat_analise.txt
% ============================================================

### fat\_analise.txt

tp2nota\small**Fundamentação documental:** 1, 7, 10. Os procedimentos são apresentados com base nas fontes citadas e devem ser confrontados com os registros da execução.tp2nota

#### 1. Fundamentação do FAT32

O FAT32, sigla para File Allocation Table de 32 bits,
é um sistema de arquivos amplamente utilizado em
dispositivos removíveis, cartões de memória e
equipamentos que exigem compatibilidade entre
diferentes sistemas operacionais.

A2_01_fat32FAT32 — caminho dos metadados (elaboração própria).A2_01_fat32

Sua organização utiliza uma tabela de alocação
responsável por representar a sequência de clusters
associados aos arquivos.

Cada arquivo possui uma entrada de diretório
que armazena informações como nome, atributos,
tamanho e cluster inicial.

A tabela FAT permite identificar os clusters
subsequentes que compõem o conteúdo do arquivo.

Dessa forma, a leitura de um arquivo pode envolver
a consulta de sua entrada de diretório e o
acompanhamento da cadeia de clusters
registrada na tabela de alocação.

#### 2. Identificação da imagem FAT32

A imagem selecionada corresponde ao arquivo:

```bash
fs.vfat
```
O arquivo integra o repositório:

```bash
https://github.com/eribertomota/forensics-samples
```
A imagem é distribuída em formato compactado:

```bash
fs.vfat.xz
```
A preparação pode ser realizada por:

```bash
cd  /tp2-forense/forensics-samples

xz -dk fs.vfat.xz
```
A opção -k preserva
o arquivo compactado original.

A identificação do formato da imagem
pode ser realizada por:

```bash
file fs.vfat

img_stat fs.vfat

stat -c '%n %s bytes' fs.vfat
```
O comando img\_stat permite
examinar informações relacionadas
ao formato da imagem utilizada.

#### 3. Registro de integridade

Antes da análise, deve ser calculado
o hash SHA-256 da imagem.

```bash
sha256sum fs.vfat
```
O resultado deve ser preservado em:

```bash
sha256sum fs.vfat \
  > ../hashes_fat32.sha256
```
O registro do hash permite
verificar posteriormente
se o conteúdo da imagem
permaneceu inalterado.

O valor SHA-256 é específico
dos bytes da imagem obtida
e deve ser extraído
diretamente do arquivo.

#### 4. Identificação das partições

A estrutura de particionamento
é examinada utilizando:

```bash
mmls fs.vfat
```
Conforme a documentação
do repositório, as imagens
individuais possuem uma partição
iniciada no setor 2048.

Considerando setores de 512 bytes:

\[
O = S \times B
\]

Em que:

    
- $O$: deslocamento em bytes;
    
- $S$: setor inicial;
    
- $B$: tamanho do setor.

Portanto:

\[
O = 2048 \times 512
\]

\[
O = 1.048.576\ bytes
\]

Esse deslocamento corresponde
ao início do volume FAT32
dentro da imagem de disco.

A confirmação deve ser realizada
pela coluna Start
apresentada pelo mmls.

#### 5. Análise do setor de inicialização

O setor de inicialização do FAT32
contém informações utilizadas
para interpretar a organização
do volume.

Entre os principais campos,
destacam-se:

    
- Bytes por setor;
    
- Setores por cluster;
    
- Setores reservados;
    
- Quantidade de tabelas FAT;
    
- Tamanho de cada FAT;
    
- Cluster inicial do diretório raiz;
    
- Identificação do volume;
    
- Assinatura do setor.

A leitura hexadecimal
do setor inicial do volume
pode ser realizada por:

```bash
xxd -s 1048576 -l 512 fs.vfat
```
O comando posiciona a leitura
no deslocamento de 1.048.576 bytes
e apresenta os 512 bytes seguintes.

A Tabela tab:fat32_boot
apresenta campos relevantes
da estrutura FAT32.

table[H]
\centering
\small
Campos relevantes do setor de boot FAT32
tab:fat32_boot

tabularx\textwidth|p2.5cm|p2.5cm|X|
\hline
**Offset** &
**Tamanho** &
**Descrição** 

\hline
0x0B &
2 bytes &
Quantidade de bytes por setor. 

\hline
0x0D &
1 byte &
Quantidade de setores por cluster. 

\hline
0x0E &
2 bytes &
Quantidade de setores reservados. 

\hline
0x10 &
1 byte &
Quantidade de tabelas FAT. 

\hline
0x24 &
4 bytes &
Tamanho de cada tabela FAT32
em setores. 

\hline
0x2C &
4 bytes &
Cluster inicial do diretório raiz. 

\hline
0x1FE &
2 bytes &
Assinatura convencional
55 AA. 

\hline
tabularx
table

Os campos multibyte devem ser
interpretados considerando
a representação little-endian.

A leitura incorreta dessa
representação pode produzir
valores incompatíveis
com a geometria do volume.

#### 6. Organização das regiões FAT32

O FAT32 apresenta três
regiões lógicas principais:

    
- Região reservada:
    contém o setor de inicialização
    e estruturas auxiliares.

    
- Região das tabelas FAT:
    armazena os registros
    de alocação dos clusters.

    
- Região de dados:
    contém os clusters associados
    aos arquivos e diretórios.

A localização da região de dados
pode ser calculada por:

\[
D = R + (N \times F)
\]

Em que:

    
- $D$: setor inicial da região de dados;
    
- $R$: quantidade de setores reservados;
    
- $N$: número de tabelas FAT;
    
- $F$: tamanho de cada tabela FAT.

O resultado representa
um deslocamento relativo
ao início do volume.

Para obter o setor absoluto
na imagem de disco,
deve-se adicionar
o setor inicial da partição.

#### 7. Análise com fsstat

A ferramenta fsstat
permite interpretar
as estruturas internas
do sistema de arquivos.

O comando utilizado é:

```bash
fsstat -o 2048 fs.vfat
```
O parâmetro -o 2048
informa o deslocamento
da partição em setores.

O resultado permite identificar
informações como:

    
- Tipo de sistema de arquivos;
    
- Tamanho do setor;
    
- Tamanho do cluster;
    
- Região reservada;
    
- Localização das tabelas FAT;
    
- Intervalos de setores;
    
- Região de dados.

O relatório produzido
pela ferramenta pode ser
armazenado utilizando:

```bash
fsstat -o 2048 fs.vfat \
  > ../relatorios/atividade2/fat_fsstat.txt
```
#### 8. Análise das entradas de diretório

No FAT32, as entradas de diretório
possuem estrutura convencional
de 32 bytes para registros curtos.

Entre os campos presentes,
destacam-se:

    
- Nome curto do arquivo;
    
- Extensão;
    
- Atributos;
    
- Datas e horários;
    
- Cluster inicial;
    
- Tamanho do arquivo.

A listagem de arquivos
pode ser realizada utilizando:

```bash
fls -o 2048 fs.vfat
```
Para realizar uma listagem recursiva:

```bash
fls -r -p -o 2048 fs.vfat
```
O parâmetro -r
permite percorrer subdiretórios.

O parâmetro -p
apresenta os caminhos
dos arquivos identificados.

#### 9. Identificação de arquivos excluídos

O repositório utilizado
foi preparado com diretórios
removidos após a cópia
dos arquivos de referência.

Entre os diretórios
removidos durante a preparação,
destacam-se:

```bash
audio2/
movie2/
pic2/
text2/
```
A listagem de entradas
excluídas pode ser realizada por:

```bash
fls -r -d -p -o 2048 fs.vfat
```
O parâmetro -d
restringe a listagem
às entradas classificadas
como excluídas.

No FAT32, a exclusão
convencional pode modificar
o primeiro byte da entrada
de diretório para o valor:

```bash
E5
```
Esse marcador indica
que a entrada foi liberada
para reutilização.

A exclusão também pode
liberar a cadeia de clusters
anteriormente associada
ao arquivo.

Entretanto, os bytes
do conteúdo podem permanecer
fisicamente presentes
até serem sobrescritos.

#### 10. Interpretação forense

A recuperação de dados FAT32
depende da preservação
das entradas de diretório,
dos clusters e da ausência
de sobrescrita.

Arquivos contíguos
podem apresentar
maior facilidade
de recuperação quando
a posição inicial
e o tamanho permanecem
identificáveis.

Arquivos fragmentados
podem exigir procedimentos
mais complexos,
especialmente quando
a cadeia de clusters
foi removida da FAT.

A existência de uma
entrada excluída
não garante que o conteúdo
correspondente permaneça
integralmente recuperável.

A análise deve distinguir
entre identificação
de metadados remanescentes
e recuperação efetiva
do conteúdo.

% ============================================================
% 2 — ntfs_mft_analise.txt
% ============================================================

### ntfs\_mft\_analise.txt

tp2nota\small**Fundamentação documental:** 7, 12, 13. Os procedimentos são apresentados com base nas fontes citadas e devem ser confrontados com os registros da execução.tp2nota

#### 1. Fundamentação do NTFS

O New Technology File System,
conhecido como NTFS,
é um sistema de arquivos
desenvolvido pela Microsoft
e utilizado amplamente
em instalações Windows.

A2_02_ntfsNTFS — estrutura de evidências (elaboração própria).A2_02_ntfs

Sua organização utiliza
uma estrutura central
denominada Master File Table,
ou MFT.

A MFT armazena registros
que descrevem arquivos
e diretórios existentes
no volume.

Esses registros contêm
atributos relacionados
à identificação,
à localização,
ao conteúdo e aos
metadados dos arquivos.

O NTFS também disponibiliza
recursos como:

    
- Permissões de acesso;
    
- Atributos de arquivos;
    
- Registro de alterações;
    
- Journaling;
    
- Alternate Data Streams;
    
- Arquivos de metadados;
    
- Recursos de compressão;
    
- Suporte a arquivos esparsos.

A análise da MFT
é particularmente relevante
para reconstruir atividades
e identificar registros
associados a arquivos
existentes ou excluídos.

#### 2. Preparação da imagem NTFS

A imagem selecionada
corresponde ao arquivo:

```bash
fs.ntfs
```
A descompactação
é realizada por:

```bash
xz -dk fs.ntfs.xz
```
O hash SHA-256
deve ser calculado por:

```bash
sha256sum fs.ntfs
```
O resultado deve ser
preservado juntamente
com a identificação
do commit do repositório.

#### 3. Identificação da partição

A estrutura da imagem
pode ser examinada por:

```bash
mmls fs.ntfs
```
O setor inicial
documentado corresponde
ao setor 2048.

Assim:

\[
2048 \times 512 = 1.048.576
\]

O setor de inicialização
NTFS pode ser examinado
utilizando:

```bash
xxd -s 1048576 -l 512 fs.ntfs
```
A assinatura OEM
convencional corresponde a:

```bash
NTFS
```
Sua representação
hexadecimal é:

```bash
4E 54 46 53 20 20 20 20
```
#### 4. Estrutura da Master File Table

A Master File Table
contém registros associados
aos objetos do sistema
de arquivos.

Cada registro possui
um cabeçalho e
uma sequência de atributos.

Em configurações comuns,
os registros da MFT
possuem 1024 bytes,
embora esse valor
deva ser confirmado
na imagem examinada.

Os registros ativos
costumam apresentar
a assinatura:

```bash
FILE
```
Em representação hexadecimal:

```bash
46 49 4C 45
```
A assinatura identifica
a estrutura de um registro,
mas não determina,
isoladamente,
que o registro esteja
íntegro ou ativo.

#### 5. Atributos da MFT

Os arquivos NTFS
são representados
por conjuntos de atributos.

A Tabela tab:ntfs_atributos
apresenta atributos
relevantes à investigação.

table[H]
\centering
\small
Atributos relevantes da MFT
tab:ntfs_atributos

tabularx\textwidth|p2.8cm|p3.3cm|X|
\hline
**Código** &
**Atributo** &
**Finalidade** 

\hline
0x10 &
\$STANDARD\_INFORMATION &
Armazena timestamps
e outros metadados. 

\hline
0x20 &
\$ATTRIBUTE\_LIST &
Relaciona atributos
distribuídos em registros. 

\hline
0x30 &
\$FILE\_NAME &
Armazena nomes,
referências e timestamps. 

\hline
0x80 &
\$DATA &
Representa o conteúdo
ou fluxos de dados. 

\hline
0x90 &
\$INDEX\_ROOT &
Estrutura de índices. 

\hline
0xA0 &
\$INDEX\_ALLOCATION &
Armazena índices
não residentes. 

\hline
0xB0 &
\$BITMAP &
Representa informações
de alocação. 

\hline
tabularx
table

#### 6. Identificação dos metadados NTFS

A ferramenta fsstat
permite identificar
informações estruturais
do volume NTFS.

```bash
fsstat -o 2048 fs.ntfs
```
Entre as informações
de interesse, destacam-se:

    
- Tamanho do setor;
    
- Tamanho do cluster;
    
- Número de série do volume;
    
- Intervalo de registros MFT;
    
- Localização da MFT;
    
- Localização da MFTMirr;
    
- Informações de alocação.

O resultado pode ser
preservado utilizando:

```bash
fsstat -o 2048 fs.ntfs \
  > ../relatorios/atividade2/ntfs_fsstat.txt
```
#### 7. Listagem de arquivos e diretórios

A listagem inicial
do volume pode ser
realizada por:

```bash
fls -o 2048 fs.ntfs
```
Para percorrer
os diretórios:

```bash
fls -r -p -o 2048 fs.ntfs
```
A ferramenta apresenta
identificadores associados
aos registros de metadados.

No NTFS, esses identificadores
permitem relacionar
as entradas de diretório
aos registros correspondentes
na MFT.

#### 8. Análise de registros da MFT

O comando istat
permite examinar
um registro específico.

Sua sintaxe é:

```bash
istat -o 2048 fs.ntfs <ID_MFT>
```
O identificador
ID\_MFT
deve ser obtido
a partir da listagem
realizada com fls.

Entre as informações
apresentadas, podem constar:

    
- Estado de alocação;
    
- Número do registro;
    
- Identificador de sequência;
    
- Referências a diretórios;
    
- Timestamps;
    
- Atributos residentes;
    
- Atributos não residentes;
    
- Endereços de clusters.

A interpretação dos registros
deve considerar que diferentes
atributos podem armazenar
informações temporais
distintas.

#### 9. Análise de timestamps

O NTFS utiliza diferentes
campos temporais
para registrar eventos
associados aos arquivos.

Entre os principais,
destacam-se:

    
- Criação;
    
- Modificação do conteúdo;
    
- Alteração de metadados;
    
- Último acesso.

Os atributos
\$STANDARD\_INFORMATION
e \$FILE\_NAME
podem armazenar
conjuntos distintos
de timestamps.

A comparação desses valores
pode auxiliar na identificação
de inconsistências,
operações de movimentação
e alterações de metadados.

Entretanto, divergências
entre timestamps
não representam
automaticamente
evidência de manipulação.

A interpretação deve
considerar o comportamento
do sistema operacional,
as operações executadas
e as características
do sistema de arquivos.

#### 10. Alternate Data Streams

O NTFS permite
associar múltiplos fluxos
de dados a um mesmo arquivo.

Esse recurso é conhecido
como Alternate Data Streams,
ou ADS.

O fluxo principal
de um arquivo normalmente
corresponde ao atributo
de dados sem nome.

Fluxos adicionais
podem possuir
identificadores específicos.

Um exemplo de representação
de fluxo alternativo é:

```bash
documento.txt:metadados
```
Nesse exemplo,
metadados
representa um fluxo
associado ao arquivo
documento.txt.

A existência de ADS
não representa,
isoladamente,
atividade maliciosa.

Entretanto, fluxos alternativos
podem ser utilizados
para armazenar informações
que não aparecem
na visualização convencional
de determinados gerenciadores
de arquivos.

#### 11. Identificação de fluxos NTFS

A identificação
de atributos e fluxos
pode ser realizada
por meio da análise
dos registros MFT.

O procedimento utiliza:

```bash
fls -r -p -o 2048 fs.ntfs
```
Após identificar
um registro relevante:

```bash
istat -o 2048 fs.ntfs <ID_MFT>
```
A presença de atributos
\$DATA nomeados
pode indicar fluxos
alternativos.

A imagem selecionada
não deve ser considerada
portadora de ADS adicionais
sem que esses atributos
sejam efetivamente
identificados.

A análise deve distinguir
entre o suporte estrutural
do NTFS a ADS
e a presença concreta
desses fluxos
na evidência examinada.

#### 12. Análise de arquivos excluídos

O repositório utilizado
contém diretórios
removidos durante
a preparação das imagens.

A listagem de entradas
excluídas é realizada por:

```bash
fls -r -d -p -o 2048 fs.ntfs
```
A operação permite
identificar registros
de arquivos e diretórios
que permanecem reconhecíveis
após a exclusão.

A existência de registros
remanescentes na MFT
pode permitir
a recuperação de:

    
- Nomes de arquivos;
    
- Referências a diretórios;
    
- Timestamps;
    
- Atributos;
    
- Localização de dados;
    
- Conteúdo não sobrescrito.

A recuperação depende
da preservação
das estruturas e
dos clusters associados.

#### 13. Recuperação por identificador

Após identificar
um registro recuperável,
o conteúdo pode ser
extraído utilizando:

```bash
icat -o 2048 fs.ntfs <ID_MFT> \
  > arquivo_recuperado.bin
```
O identificador
deve corresponder
ao registro efetivamente
identificado durante
a análise.

O arquivo recuperado
deve ser armazenado
fora do diretório
das evidências originais.

Sua integridade
pode ser registrada por:

```bash
sha256sum arquivo_recuperado.bin
```
O resultado deve
ser interpretado
considerando o estado
do registro e
a possibilidade
de sobrescrita
dos clusters.

% ============================================================
% 3 — ext4_inodes_analise.txt
% ============================================================

### ext4\_inodes\_analise.txt

tp2nota\small**Fundamentação documental:** 14, 15, 16. Os procedimentos são apresentados com base nas fontes citadas e devem ser confrontados com os registros da execução.tp2nota

#### 1. Fundamentação do ext4

O Fourth Extended Filesystem,
conhecido como ext4,
é um sistema de arquivos
amplamente utilizado
em distribuições GNU/Linux.

A2_03_ext4ext4 — estrutura e recuperação (elaboração própria).A2_03_ext4

Sua organização utiliza
inodes para armazenar
metadados relacionados
a arquivos e diretórios.

O ext4 também emprega
grupos de blocos,
bitmaps de alocação,
estruturas de extensão
e mecanismos de journaling.

Esses recursos permitem
gerenciar o armazenamento
de arquivos e contribuir
para a consistência
do sistema de arquivos.

#### 2. Preparação da imagem ext4

A imagem selecionada
corresponde ao arquivo:

```bash
fs.ext4
```
A descompactação
é realizada por:

```bash
xz -dk fs.ext4.xz
```
O hash SHA-256
deve ser calculado por:

```bash
sha256sum fs.ext4
```
O registro deve ser
preservado para
verificação posterior.

#### 3. Identificação da partição

A estrutura de partições
pode ser examinada por:

```bash
mmls fs.ext4
```
O início documentado
da partição corresponde
ao setor 2048.

Portanto:

\[
2048 \times 512 = 1.048.576
\]

O deslocamento inicial
do volume é:

\[
1.048.576\ bytes
\]

#### 4. Estrutura do superbloco

O superbloco contém
informações essenciais
à interpretação
do sistema de arquivos.

Entre elas, destacam-se:

    
- Quantidade de inodes;
    
- Quantidade de blocos;
    
- Tamanho dos blocos;
    
- Blocos por grupo;
    
- Inodes por grupo;
    
- Estado do sistema de arquivos;
    
- Identificador UUID;
    
- Recursos habilitados;
    
- Informações de journaling.

No ext4,
o superbloco principal
é localizado a 1024 bytes
do início do sistema
de arquivos.

Considerando o deslocamento
da partição:

\[
O_SB = 1.048.576 + 1024
\]

\[
O_SB = 1.049.600\ bytes
\]

A leitura hexadecimal
pode ser realizada por:

```bash
xxd -s 1049600 -l 1024 fs.ext4
```
A assinatura convencional
da família ext
corresponde ao valor:

```bash
EF53
```
No armazenamento
little-endian,
a sequência de bytes
é apresentada como:

```bash
53 EF
```
O campo de assinatura
está localizado
no deslocamento relativo
0x38
do superbloco.

#### 5. Validação do superbloco

A ferramenta fsstat
permite interpretar
os campos estruturais
do ext4.

```bash
fsstat -o 2048 fs.ext4
```
O resultado permite
identificar informações
relacionadas ao superbloco,
aos grupos de blocos
e aos metadados
do sistema de arquivos.

A saída pode ser
registrada por:

```bash
fsstat -o 2048 fs.ext4 \
  > ../relatorios/atividade2/ext4_fsstat.txt
```
#### 6. Organização dos grupos de blocos

O ext4 organiza
o armazenamento
em grupos de blocos.

Cada grupo pode conter
estruturas relacionadas
à alocação e
ao gerenciamento
dos dados.

Entre elas,
destacam-se:

    
- Bitmap de blocos;
    
- Bitmap de inodes;
    
- Tabela de inodes;
    
- Blocos de dados;
    
- Metadados auxiliares.

A organização em grupos
permite distribuir
os metadados
e reduzir determinados
custos de acesso.

A Tabela tab:ext4_estruturas
resume os principais
componentes.

table[H]
\centering
\small
Estruturas relevantes do ext4
tab:ext4_estruturas

tabularx\textwidth|p3.4cm|X|
\hline
**Estrutura** &
**Finalidade** 

\hline
Superbloco &
Armazena parâmetros gerais
do sistema de arquivos. 

\hline
Descritores de grupos &
Identificam estruturas
dos grupos de blocos. 

\hline
Bitmap de blocos &
Representa o estado
de alocação dos blocos. 

\hline
Bitmap de inodes &
Representa o estado
de alocação dos inodes. 

\hline
Tabela de inodes &
Armazena registros
de metadados. 

\hline
Blocos de dados &
Armazenam conteúdo
de arquivos e diretórios. 

\hline
Journal &
Registra informações
transacionais de metadados,
conforme o modo utilizado. 

\hline
tabularx
table

#### 7. Estrutura dos inodes

O inode é responsável
por armazenar informações
associadas a um arquivo
ou diretório.

Entre os campos
relevantes à análise
forense, destacam-se:

    
- Tipo do objeto;
    
- Permissões;
    
- Identificador do proprietário;
    
- Identificador do grupo;
    
- Tamanho;
    
- Contagem de links;
    
- Timestamps;
    
- Endereçamento dos dados;
    
- Atributos adicionais.

O inode não armazena,
necessariamente,
o nome do arquivo.

Os nomes são associados
aos inodes por meio
das entradas de diretório.

Essa separação é relevante
para compreender
o funcionamento
da exclusão de arquivos.

#### 8. Identificação dos inodes

A listagem de arquivos
pode ser realizada por:

```bash
fls -o 2048 fs.ext4
```
Para percorrer
os diretórios:

```bash
fls -r -p -o 2048 fs.ext4
```
Os identificadores
apresentados permitem
localizar os inodes
associados aos objetos.

A análise de um inode
específico é realizada por:

```bash
istat -o 2048 fs.ext4 <INODE>
```
O valor INODE
deve ser obtido
na listagem da imagem.

#### 9. Interpretação dos timestamps

O ext4 pode armazenar
diferentes informações
temporais associadas
aos arquivos.

Entre elas,
destacam-se:

    
- atime:
    último acesso;

    
- mtime:
    última modificação
    do conteúdo;

    
- ctime:
    última alteração
    de metadados;

    
- crtime:
    criação do inode,
    quando disponível.

A interpretação
desses valores
deve considerar
o comportamento
do sistema operacional
e as opções de montagem.

A ausência de atualização
de determinados timestamps
não significa necessariamente
que o arquivo não tenha
sido acessado.

#### 10. Estruturas de extensão

O ext4 utiliza
extents para representar
intervalos de blocos
associados aos arquivos.

Uma extensão descreve
uma sequência contígua
de blocos.

Essa abordagem reduz
a necessidade
de armazenar referências
individuais para
cada bloco de dados.

Na análise forense,
as informações
de extensão podem
auxiliar na localização
do conteúdo armazenado.

Entretanto,
a exclusão de arquivos
pode modificar
ou remover referências
necessárias à reconstrução
das extensões anteriores.

#### 11. Análise do journal

O ext4 pode utilizar
um journal para registrar
informações relacionadas
às operações de atualização
do sistema de arquivos.

O journal contribui
para a recuperação
de consistência
após interrupções
inesperadas.

Dependendo da configuração,
pode registrar metadados
e, em determinados modos,
informações relacionadas
aos dados dos arquivos.

O journal não deve
ser interpretado
como um histórico completo
de todas as operações.

Sua capacidade
de recuperação depende
do modo de journaling,
da reutilização
dos registros
e do estado do volume.

#### 12. Identificação do journal

As informações gerais
do sistema de arquivos
podem ser examinadas por:

```bash
fsstat -o 2048 fs.ext4
```
Também é possível
examinar a imagem
utilizando ferramentas
especializadas da família ext.

Para evitar modificações,
a inspeção deve ocorrer
sobre cópias de trabalho
e em modo somente leitura.

A presença de journal
não garante a recuperação
de arquivos excluídos.

Sua análise deve
ser interpretada
em conjunto
com os inodes,
os diretórios
e os blocos de dados.

#### 13. Identificação de arquivos excluídos

A listagem de entradas
excluídas pode ser
realizada por:

```bash
fls -r -d -p -o 2048 fs.ext4
```
O resultado deve
ser examinado
para identificar
referências remanescentes
a arquivos removidos.

No ext4,
a exclusão pode envolver:

    
- Remoção da entrada
    de diretório.

    
- Atualização da contagem
    de links do inode.

    
- Liberação do inode
    quando não existem
    referências restantes.

    
- Liberação dos blocos
    associados ao conteúdo.

    
- Atualização de bitmaps
    e metadados.

A recuperação depende
da preservação
das informações necessárias
à localização dos dados.

#### 14. Recuperação de conteúdo

Quando um inode
e seus blocos
permanecem acessíveis,
o conteúdo pode ser
extraído utilizando:

```bash
icat -o 2048 fs.ext4 <INODE> \
  > arquivo_recuperado.bin
```
A operação deve
ser direcionada
a um arquivo de saída
fora da imagem original.

A recuperação
deve ser validada
por inspeção
do conteúdo
e cálculo de hash.

A ausência de recuperação
por inode não comprova
que todos os bytes
tenham sido eliminados
fisicamente do dispositivo.

% ============================================================
% 4 — exclusao_dados_recuperacao.txt
% ============================================================

### exclusao\_dados\_recuperacao.txt

tp2nota\small**Fundamentação documental:** 7, 8, 10. Os procedimentos são apresentados com base nas fontes citadas e devem ser confrontados com os registros da execução.tp2nota

#### 1. Conceito de exclusão lógica

A exclusão convencional
de um arquivo
não implica necessariamente
a eliminação imediata
de todos os bytes
que compõem seu conteúdo.

Em diversos sistemas
de arquivos,
a exclusão modifica
estruturas de metadados
e libera regiões
para reutilização.

Os dados podem permanecer
presentes no armazenamento
até que sejam sobrescritos
ou descartados
por mecanismos específicos.

A possibilidade
de recuperação depende
das características
do sistema de arquivos,
do dispositivo e
das operações posteriores
à exclusão.

#### 2. Exclusão no FAT32

No FAT32,
a exclusão convencional
pode modificar
o primeiro byte
da entrada de diretório
para o marcador
0xE5.

Além disso,
a cadeia de clusters
associada ao arquivo
pode ser liberada
na tabela FAT.

O conteúdo pode permanecer
nos clusters anteriormente
utilizados.

A recuperação depende
da preservação
dos dados e
das informações necessárias
à reconstrução
do arquivo.

Arquivos fragmentados
podem apresentar
maiores dificuldades
de recuperação.

#### 3. Exclusão no NTFS

No NTFS,
a exclusão pode envolver
a atualização do estado
de alocação do registro MFT
e a liberação dos clusters
anteriormente utilizados.

O registro MFT
pode permanecer
parcialmente preservado
até sua reutilização.

Isso pode permitir
a identificação de:

    
- Nome do arquivo;
    
- Referência ao diretório;
    
- Timestamps;
    
- Atributos;
    
- Localização anterior dos dados.

A recuperação
depende da preservação
dos registros
e dos clusters.

A presença
de metadados remanescentes
não garante
a integridade
do conteúdo recuperado.

#### 4. Exclusão no ext4

No ext4,
a exclusão pode remover
a referência do diretório
ao inode correspondente.

Quando a contagem
de links atinge zero
e não existem referências
abertas que mantenham
o arquivo ativo,
o sistema pode liberar
o inode e seus blocos.

A liberação
das estruturas de alocação
pode dificultar
a reconstrução
do conteúdo.

Dependendo
das condições do volume,
fragmentos de dados
podem permanecer
no armazenamento.

Entretanto,
a recuperação
de arquivos excluídos
no ext4 pode ser
mais complexa
quando os metadados
de endereçamento
são removidos.

#### 5. Comparativo dos mecanismos

table[H]
\centering
\scriptsize
Comparação dos mecanismos de exclusão
tab:exclusao_comparativo

tabularx\textwidth|p2cm|X|X|X|
\hline
**Critério** &
**FAT32** &
**NTFS** &
**ext4** 

\hline
Metadados &
Entradas de diretório
e tabela FAT. &
Registros MFT
e atributos. &
Inodes e entradas
de diretório. 

\hline
Exclusão &
Marca entrada
e libera clusters. &
Atualiza estado
de alocação. &
Remove referências
e libera recursos. 

\hline
Recuperação &
Depende de entradas
e clusters. &
Depende de MFT
e clusters. &
Depende de inodes,
blocos e referências. 

\hline
Fragmentação &
Pode dificultar
a reconstrução. &
Pode exigir
reconstrução dos runs. &
Pode exigir
reconstrução de extents. 

\hline
Journaling &
Não possui journal
nativo equivalente. &
Possui estruturas
de journaling. &
Pode utilizar journal
JBD2. 

\hline
tabularx
table

#### 6. Influência da sobrescrita

A sobrescrita
representa um fator
importante na recuperação.

Quando os blocos
anteriormente utilizados
são reutilizados
para armazenar
novos dados,
o conteúdo antigo
pode ser substituído.

A recuperação integral
de um arquivo
pode tornar-se inviável
quando seus blocos
foram sobrescritos.

A recuperação parcial
pode permanecer possível
quando somente parte
dos dados foi substituída.

#### 7. Influência do TRIM

Em dispositivos SSD,
comandos de descarte
como TRIM podem
informar ao dispositivo
que determinadas regiões
não contêm mais
dados necessários.

O comportamento posterior
depende do dispositivo,
do controlador,
do sistema operacional
e da implementação
do armazenamento.

Consequentemente,
a exclusão de arquivos
em dispositivos SSD
pode apresentar
características distintas
daquelas observadas
em discos magnéticos.

A presença de TRIM
não permite concluir,
isoladamente,
que todos os dados
foram imediatamente
eliminados fisicamente.

#### 8. Estratégias de recuperação

A recuperação forense
pode utilizar diferentes
abordagens.

    
- Recuperação baseada
    em metadados.

    
- Recuperação baseada
    em registros excluídos.

    
- Reconstrução
    de cadeias de clusters.

    
- Reconstrução
    de extents.

    
- File carving.

    
- Análise de áreas
    não alocadas.

    
- Análise de estruturas
    transacionais remanescentes.

A seleção da técnica
depende do sistema
de arquivos
e do estado
das evidências.

#### 9. File carving

O file carving
consiste na identificação
e recuperação de dados
a partir de padrões
e estruturas reconhecíveis.

A técnica pode utilizar
assinaturas de arquivos
para localizar conteúdos
em regiões não alocadas.

Entre os formatos
frequentemente examinados,
destacam-se:

    
- JPEG;
    
- PNG;
    
- PDF;
    
- ZIP;
    
- MP4;
    
- Documentos Office.

Entretanto,
a identificação
de uma assinatura
não garante
a recuperação
de um arquivo completo.

Arquivos fragmentados,
sobrescritos ou
sem estruturas finais
identificáveis
podem apresentar
limitações de recuperação.

#### 10. Aplicação ao repositório

O repositório
forensics-samples
possui arquivos
de referência
e diretórios removidos
durante a criação
das imagens.

Essa característica
permite comparar
os arquivos originalmente
inseridos com
os artefatos remanescentes
nos sistemas de arquivos.

Os diretórios removidos
documentados incluem:

```bash
audio2/
movie2/
pic2/
text2/
```
A comparação pode
ser realizada utilizando
as listagens:

```bash
fls -r -d -p -o 2048 fs.vfat

fls -r -d -p -o 2048 fs.ntfs

fls -r -d -p -o 2048 fs.ext4
```
A presença de arquivos
na estrutura original
do repositório
não garante que
todos sejam recuperáveis
em cada imagem.

A recuperação deve
ser avaliada individualmente
para cada sistema
de arquivos.

% ============================================================
% 5 — analise_filesystem_ferramenta.txt
% ============================================================

### analise\_filesystem\_ferramenta.txt

tp2nota\small**Fundamentação documental:** 1, 9, 10. Os procedimentos são apresentados com base nas fontes citadas e devem ser confrontados com os registros da execução.tp2nota

#### 1. Ferramenta selecionada

Para a análise dos sistemas
de arquivos foi selecionado
o The Sleuth Kit,
um conjunto de ferramentas
de código aberto
destinado à investigação
de volumes e sistemas
de arquivos.

O conjunto permite
examinar imagens de disco
sem depender da montagem
convencional das partições.

Entre suas ferramentas,
destacam-se:

    
- mmls;
    
- fsstat;
    
- fls;
    
- istat;
    
- icat;
    
- ils;
    
- blkls;
    
- mactime.

Cada ferramenta atua
sobre uma camada
específica da estrutura
de armazenamento.

#### 2. Instalação

A instalação
pode ser realizada
utilizando o APT.

```bash
sudo apt update

sudo apt install -y \
    sleuthkit \
    xz-utils \
    coreutils
```
A versão instalada
pode ser consultada por:

```bash
mmls -V
fsstat -V
fls -V
```
A documentação
da versão utilizada
é importante
para a reprodutibilidade
dos procedimentos.

#### 3. Metodologia de análise

O procedimento
foi organizado
em cinco camadas.

table[H]
\centering
\small
Camadas de análise com The Sleuth Kit
tab:tsk_camadas

tabularx\textwidth|p3cm|p3cm|X|
\hline
**Camada** &
**Ferramenta** &
**Finalidade** 

\hline
Volume &
mmls &
Identificação das partições. 

\hline
Sistema de arquivos &
fsstat &
Interpretação das estruturas. 

\hline
Nomes &
fls &
Listagem de arquivos
e diretórios. 

\hline
Metadados &
istat &
Exame de inodes
e registros MFT. 

\hline
Conteúdo &
icat &
Extração de dados
associados a registros. 

\hline
tabularx
table

#### 4. Identificação das partições

A primeira etapa
consiste em identificar
as partições das imagens.

```bash
mmls fs.vfat

mmls fs.ntfs

mmls fs.ext4
```
O repositório documenta
o início das partições
no setor 2048.

Esse valor deve
ser confirmado
antes da análise
das estruturas internas.

#### 5. Identificação dos sistemas de arquivos

A segunda etapa
consiste em examinar
os sistemas de arquivos.

```bash
fsstat -o 2048 fs.vfat

fsstat -o 2048 fs.ntfs

fsstat -o 2048 fs.ext4
```
Os resultados
permitem comparar
as estruturas
de armazenamento.

A Tabela tab:tsk_comparacao
apresenta os elementos
de interesse.

table[H]
\centering
\small
Elementos analisados por sistema de arquivos
tab:tsk_comparacao

tabularx\textwidth|p2.5cm|X|
\hline
**Sistema** &
**Elementos analisados** 

\hline
FAT32 &
Setor de boot,
tabelas FAT,
clusters e diretórios. 

\hline
NTFS &
Setor de boot,
MFT, atributos,
clusters e metadados. 

\hline
ext4 &
Superbloco,
grupos de blocos,
inodes, extents
e journal. 

\hline
tabularx
table

#### 6. Listagem de arquivos

A terceira etapa
consiste em listar
os arquivos presentes
nas imagens.

```bash
fls -r -p -o 2048 fs.vfat

fls -r -p -o 2048 fs.ntfs

fls -r -p -o 2048 fs.ext4
```
A listagem recursiva
permite identificar
diretórios e arquivos
reconhecidos
pelas ferramentas.

#### 7. Identificação de arquivos excluídos

A quarta etapa
consiste em localizar
entradas excluídas.

```bash
fls -r -d -p -o 2048 fs.vfat

fls -r -d -p -o 2048 fs.ntfs

fls -r -d -p -o 2048 fs.ext4
```
Os resultados
devem ser comparados
com os diretórios
documentados
no repositório.

A análise deve
identificar os registros
remanescentes
e avaliar
a possibilidade
de recuperação.

#### 8. Análise de metadados

Após a identificação
de um arquivo relevante,
seu registro pode ser
examinado por:

```bash
istat -o 2048 fs.vfat <ID>

istat -o 2048 fs.ntfs <ID>

istat -o 2048 fs.ext4 <ID>
```
O identificador
deve ser obtido
a partir do resultado
do comando fls.

A interpretação
dos metadados
depende do sistema
de arquivos examinado.

#### 9. Extração de arquivos

A extração de conteúdo
pode ser realizada
por meio do comando
icat.

Exemplo de sintaxe:

```bash
icat -o 2048 fs.ntfs <ID> \
  > recuperado.bin
```
A operação
deve utilizar
um identificador
efetivamente localizado
na imagem.

O arquivo de saída
deve ser armazenado
em diretório separado
das evidências originais.

#### 10. Verificação do arquivo recuperado

Após a extração,
o conteúdo pode ser
identificado por:

```bash
file recuperado.bin

stat -c '%s bytes' recuperado.bin

sha256sum recuperado.bin
```
A identificação
do formato
pode auxiliar
na avaliação
da recuperação.

Entretanto,
o reconhecimento
de uma assinatura
não garante
que o arquivo
esteja completo.

#### 11. Análise de espaço não alocado

O The Sleuth Kit
também permite
extrair regiões
não alocadas.

O comando utilizado é:

```bash
blkls -o 2048 fs.ntfs \
  > espaco_nao_alocado.raw
```
O arquivo produzido
pode ser utilizado
em procedimentos
de file carving.

A operação deve
ser realizada
em ambiente
com armazenamento
suficiente para
receber os dados
extraídos.

#### 12. Construção de linha do tempo

O The Sleuth Kit
permite gerar
registros temporais
a partir dos metadados
dos sistemas de arquivos.

A geração
de um bodyfile
pode ser realizada por:

```bash
fls -r -m "/" -o 2048 fs.ntfs \
  > ntfs_bodyfile.txt
```
O arquivo produzido
pode ser processado
por mactime.

```bash
mactime -b ntfs_bodyfile.txt \
  > ntfs_timeline.txt
```
A linha do tempo
permite organizar
eventos associados
aos arquivos.

Sua interpretação
deve considerar
as diferenças
entre os timestamps
e as configurações
temporais utilizadas.

#### 13. Registro automatizado das análises

Para padronizar
a documentação,
pode ser utilizado
um procedimento Bash
que execute os comandos
principais para cada imagem.

```bash
#!/usr/bin/env bash

set -Eeuo pipefail
umask 077

BASE="$HOME/tp2-forense"
IMAGENS="$BASE/forensics-samples"
SAIDA="$BASE/relatorios/atividade2"

mkdir -p "$SAIDA"

for SISTEMA in vfat ntfs ext4; do

    IMG="$IMAGENS/fs.$SISTEMA"

    echo "Analisando: $IMG"

    sha256sum "$IMG" \
        > "$SAIDA/$SISTEMA.sha256"

    mmls "$IMG" \
        > "$SAIDA/$SISTEMA.mmls.txt"

    fsstat -o 2048 "$IMG" \
        > "$SAIDA/$SISTEMA.fsstat.txt"

    fls -r -p -o 2048 "$IMG" \
        > "$SAIDA/$SISTEMA.fls.txt"

    fls -r -d -p -o 2048 "$IMG" \
        > "$SAIDA/$SISTEMA.deleted.txt"

done

echo "Analises finalizadas."
```
O procedimento
gera registros
separados para
cada sistema
de arquivos.

A utilização
de comandos padronizados
facilita a comparação
dos resultados.

#### 14. Critérios de validação

A confiabilidade
da análise depende
da verificação
dos resultados
e da preservação
das evidências.

Os critérios
estabelecidos incluem:

    
- Identificação
    da origem das imagens.

    
- Registro
    do commit
    do repositório.

    
- Cálculo
    de hashes SHA-256.

    
- Confirmação
    dos offsets
    das partições.

    
- Identificação
    dos sistemas de arquivos.

    
- Análise
    de metadados.

    
- Identificação
    de entradas excluídas.

    
- Recuperação
    de conteúdo
    quando possível.

    
- Verificação
    dos arquivos recuperados.

    
- Preservação
    dos registros
    produzidos.

Esses critérios
permitem documentar
a sequência de análise
e reproduzir
os procedimentos
em futuras investigações.

% ============================================================
% 6 — flag_atividade2.txt
% ============================================================

### flag\_atividade2.txt

tp2nota\small**Fundamentação documental:** 1. Os procedimentos são apresentados com base nas fontes citadas e devem ser confrontados com os registros da execução.tp2nota

O marcador de conclusão
da atividade corresponde
à frase exata:

center

minipage0.90\textwidth
\centering
**Sistemas de arquivos FAT NTFS e ext4 analisados**
minipage

center

A frase deve ser
preservada integralmente
no arquivo
flag\_atividade2.txt,
sem alterações
de grafia ou pontuação.

% ============================================================
% TP2 — ATIVIDADE 3
% FRAMEWORKS DFIR E RESPOSTA A INCIDENTES
%
% Repositório de evidências:
% https://github.com/eribertomota/forensics-samples
%
% Metodologias:
% NIST SP 800-61 Rev. 3
% NIST SP 800-86
% ISO/IEC 27037
% ISO/IEC 27042
% MITRE ATT&CK
% LGPD — Lei 13.709/2018
% Resolução CD/ANPD nº 15/2024
% ============================================================

## Frameworks DFIR e Resposta a Incidentes
\noindenttpTeal\small**Referências-chave:** 19, 20, 23\par

% ============================================================
% ARQUIVO 1 — dfir_fases.txt
% ============================================================

### dfir\_fases.txt

tp2nota\small**Fundamentação documental:** 19, 20, 21. Os procedimentos são apresentados com base nas fontes citadas e devem ser confrontados com os registros da execução.tp2nota

#### 1. Fundamentação do framework DFIR

O Digital Forensics and Incident Response
combina metodologias de investigação digital
e procedimentos de resposta a incidentes.

A3_01_ciclo_dfirDFIR — ciclo de resposta (elaboração própria).A3_01_ciclo_dfir

A resposta a incidentes concentra-se
na identificação, contenção e recuperação
dos sistemas afetados.

A investigação forense concentra-se
na preservação e análise de evidências
que permitam compreender o incidente.

Essas atividades são complementares
e devem ser coordenadas para evitar
a destruição de informações relevantes.

O NIST SP 800-61 Rev. 3 integra a resposta
a incidentes às funções do Cybersecurity
Framework 2.0.

Para fins operacionais, o processo pode
ser organizado nas seguintes etapas:

    
- Preparação;
    
- Identificação;
    
- Contenção;
    
- Erradicação;
    
- Recuperação;
    
- Lições aprendidas.

Essas etapas representam uma organização
operacional do processo de resposta
e não necessariamente uma sequência
estritamente linear.

Determinadas atividades podem ocorrer
simultaneamente, conforme a gravidade
e as características do incidente.

#### 2. Preparação

A preparação compreende as medidas
adotadas antes da ocorrência
ou identificação de um incidente.

Entre seus objetivos, destacam-se
a definição de responsabilidades,
a disponibilidade de ferramentas
e o estabelecimento de procedimentos
para preservação de evidências.

No ambiente de referência,
a preparação contempla:

    
- Estação Kali Linux 2026.3;
    
- Ferramentas The Sleuth Kit;
    
- Repositório de evidências identificado;
    
- Diretórios separados por investigação;
    
- Procedimentos de cálculo de hashes;
    
- Formulários de cadeia de custódia;
    
- Registro de comandos e resultados;
    
- Critérios de priorização de evidências.

A estrutura de trabalho
pode ser organizada por:

```bash
mkdir -p  /tp2-forense/casos/DFIR-001

mkdir -p \
 /tp2-forense/casos/DFIR-001/evidencias

mkdir -p \
 /tp2-forense/casos/DFIR-001/analises

mkdir -p \
 /tp2-forense/casos/DFIR-001/relatorios

mkdir -p \
 /tp2-forense/casos/DFIR-001/hashes

mkdir -p \
 /tp2-forense/casos/DFIR-001/logs
```
A separação dos diretórios
reduz o risco de mistura
entre evidências, arquivos
de trabalho e relatórios.

#### 3. Identificação

A identificação consiste
no reconhecimento de eventos
que possam representar
um incidente de segurança.

No cenário analisado,
o evento inicial corresponde
à comunicação de ausência
de arquivos armazenados
em uma estação institucional.

A identificação deve considerar:

    
- Relato do usuário;
    
- Histórico de alterações;
    
- Registros de autenticação;
    
- Logs de acesso;
    
- Metadados dos arquivos;
    
- Registros de exclusão;
    
- Possíveis indicadores de comprometimento.

A existência de arquivos excluídos
não comprova, isoladamente,
a ocorrência de atividade maliciosa.

A investigação deve determinar
se a exclusão decorreu de operação
legítima, erro operacional
ou ação não autorizada.

As imagens do repositório
permitem examinar os artefatos
remanescentes após operações
de exclusão, mas não permitem
atribuir autoria ou intenção
sem evidências adicionais.

#### 4. Contenção

A contenção tem como objetivo
reduzir a continuidade
e o impacto do incidente.

As medidas devem considerar
a preservação das evidências
e a necessidade de manter
serviços essenciais disponíveis.

Entre as medidas possíveis,
destacam-se:

    
- Restringir acessos suspeitos;
    
- Isolar sistemas comprometidos;
    
- Preservar registros voláteis;
    
- Suspender credenciais comprometidas;
    
- Impedir alterações nas evidências;
    
- Registrar todas as intervenções.

O isolamento de um equipamento
deve considerar os riscos
de perda de evidências voláteis.

Em determinados incidentes,
o desligamento imediato
pode eliminar informações
presentes exclusivamente
na memória RAM.

Consequentemente,
a estratégia de contenção
deve ser definida conforme
o tipo de ameaça e
as condições do ambiente.

#### 5. Erradicação

A erradicação compreende
a remoção das causas
que permitiram a ocorrência
do incidente.

Entre as atividades possíveis,
destacam-se:

    
- Remoção de software malicioso;
    
- Correção de vulnerabilidades;
    
- Revogação de credenciais;
    
- Remoção de mecanismos de persistência;
    
- Atualização de sistemas;
    
- Correção de permissões;
    
- Revisão de configurações inseguras.

No cenário de exclusão
de arquivos, a erradicação
depende da identificação
da causa do evento.

Caso a exclusão tenha ocorrido
por erro operacional,
as medidas corretivas
podem envolver revisão
de permissões e procedimentos.

Caso seja identificado
comprometimento de credenciais,
a resposta deverá contemplar
a revogação de sessões,
a alteração de credenciais
e a investigação de acessos.

#### 6. Recuperação

A recuperação busca restabelecer
a operação normal dos sistemas,
garantindo que as causas
do incidente tenham sido tratadas.

Entre as medidas possíveis,
destacam-se:

    
- Restauração de arquivos;
    
- Recuperação de backups;
    
- Validação de integridade;
    
- Testes funcionais;
    
- Monitoramento reforçado;
    
- Confirmação da eliminação
    das causas do incidente.

A recuperação de arquivos
excluídos pode utilizar
ferramentas forenses,
desde que os dados
permaneçam recuperáveis.

Entretanto, a recuperação
operacional e a preservação
forense possuem finalidades
distintas.

Os arquivos recuperados
para restabelecimento
do serviço não devem
substituir as evidências
originais preservadas.

#### 7. Lições aprendidas

A etapa de lições aprendidas
consiste na avaliação
das causas, consequências
e respostas adotadas.

Seu objetivo é identificar
oportunidades de melhoria
nos processos organizacionais.

Entre os elementos avaliados,
destacam-se:

    
- Tempo de identificação;
    
- Tempo de contenção;
    
- Qualidade das evidências;
    
- Efetividade das ferramentas;
    
- Comunicação entre equipes;
    
- Adequação dos controles;
    
- Necessidade de treinamento;
    
- Melhorias em backup e recuperação.

A documentação produzida
deve contribuir para
a atualização dos procedimentos
de resposta a incidentes.

#### 8. Matriz das fases DFIR

table[H]
\centering
\scriptsize
Fases operacionais do processo DFIR
tab:dfir_fases

tabularx\textwidth|p2.3cm|X|X|
\hline
**Fase** &
**Objetivo** &
**Evidência documental** 

\hline
Preparação &
Estabelecer recursos e procedimentos. &
Inventário e plano de resposta. 

\hline
Identificação &
Reconhecer eventos suspeitos. &
Alertas, logs e registros. 

\hline
Contenção &
Reduzir o impacto do incidente. &
Registro das ações de isolamento. 

\hline
Erradicação &
Remover a causa do incidente. &
Relatório de correções. 

\hline
Recuperação &
Restabelecer os serviços. &
Testes e validações. 

\hline
Lições aprendidas &
Aprimorar os controles. &
Relatório pós-incidente. 

\hline
tabularx
table

% ============================================================
% ARQUIVO 2 — plano_resposta_incidente.txt
% ============================================================

### plano\_resposta\_incidente.txt

tp2nota\small**Fundamentação documental:** 19, 20, 23. Os procedimentos são apresentados com base nas fontes citadas e devem ser confrontados com os registros da execução.tp2nota

#### 1. Identificação do incidente

O plano de resposta
foi estruturado para
um cenário envolvendo
a identificação de
arquivos excluídos
de uma estação
de trabalho institucional.

O caso recebeu
o identificador:

center
**DFIR-001**
center

O evento inicial
consiste no relato
de ausência de arquivos
armazenados em
diretórios de trabalho.

A investigação busca
determinar a extensão
da perda de dados,
identificar artefatos
remanescentes e avaliar
a possibilidade de recuperação.

#### 2. Descrição do cenário

Uma estação de trabalho
institucional apresentou
ausência de arquivos
anteriormente armazenados
em diretórios utilizados
para atividades administrativas.

O responsável pelo equipamento
comunicou a ocorrência
à equipe de segurança
da informação.

A equipe iniciou
o processo de triagem
para determinar
se a remoção decorreu
de falha operacional,
erro humano ou
atividade não autorizada.

Para a análise forense,
foram selecionadas
as imagens disponibilizadas
pelo repositório
forensics-samples.

As imagens utilizadas
correspondem aos sistemas:

    
- FAT32;
    
- NTFS;
    
- ext4.

Essas imagens permitem
examinar diferentes
mecanismos de exclusão
e persistência de metadados.

O cenário não pressupõe
que as três imagens
representem necessariamente
dispositivos pertencentes
a uma mesma estação real.

Elas constituem fontes
independentes de evidências
para comparação dos mecanismos
de armazenamento e recuperação.

#### 3. Classificação inicial

A classificação inicial
considera a possibilidade
de comprometimento
da integridade
e disponibilidade
dos arquivos.

A confidencialidade
também deverá ser avaliada
caso existam indícios
de acesso ou divulgação
não autorizada.

table[H]
\centering
\small
Classificação inicial do incidente
tab:dfir_classificacao

tabularx\textwidth|p4cm|X|
\hline
**Critério** & **Classificação** 

\hline
Identificador & DFIR-001 

\hline
Categoria &
Possível exclusão não autorizada de arquivos 

\hline
Ativo afetado &
Estação de trabalho institucional 

\hline
Impacto principal &
Integridade e disponibilidade 

\hline
Confidencialidade &
A determinar 

\hline
Prioridade inicial &
Média, sujeita à reavaliação 

\hline
Estado &
Em investigação 

\hline
tabularx
table

A classificação
deve ser reavaliada
conforme novas
informações sejam
identificadas.

#### 4. Objetivos da investigação

O plano estabelece
os seguintes objetivos:

    
- Preservar as evidências digitais.

    
- Identificar os arquivos excluídos.

    
- Examinar os metadados remanescentes.

    
- Avaliar a possibilidade
    de recuperação dos arquivos.

    
- Determinar se existem
    indicadores de atividade suspeita.

    
- Documentar os procedimentos.

    
- Avaliar impactos operacionais.

    
- Identificar eventuais
    obrigações relacionadas à LGPD.

#### 5. Identificação das evidências

A base de evidências
corresponde ao repositório:

```bash
https://github.com/eribertomota/forensics-samples
```
As imagens selecionadas são:

```bash
fs.vfat
fs.ntfs
fs.ext4
```
A identificação
da revisão do repositório
deve ser realizada por:

```bash
cd  /tp2-forense/forensics-samples

git rev-parse HEAD
```
O identificador do commit
deve ser registrado
para permitir
a reprodução
da análise.

#### 6. Preservação das evidências

Antes da análise,
os hashes das imagens
devem ser calculados.

```bash
sha256sum fs.vfat
sha256sum fs.ntfs
sha256sum fs.ext4
```
Os valores devem
ser preservados
em registro específico.

```bash
sha256sum \
    fs.vfat \
    fs.ntfs \
    fs.ext4 \
    > ../casos/DFIR-001/hashes/origem.sha256
```
A análise deve ocorrer
sobre cópias de trabalho,
mantendo-se os arquivos
de referência preservados.

#### 7. Identificação de partições

A primeira etapa
da análise técnica
consiste em identificar
as partições.

```bash
mmls fs.vfat

mmls fs.ntfs

mmls fs.ext4
```
A documentação
do repositório
indica o início
das partições individuais
no setor 2048.

Esse deslocamento
deve ser confirmado
em cada imagem
antes da análise.

#### 8. Identificação de arquivos excluídos

A investigação utiliza
o comando fls
para identificar
entradas excluídas.

```bash
fls -r -d -p -o 2048 fs.vfat

fls -r -d -p -o 2048 fs.ntfs

fls -r -d -p -o 2048 fs.ext4
```
Os resultados devem
ser comparados
com os diretórios
documentados
no repositório.

Entre os diretórios
removidos durante
a preparação das imagens,
destacam-se:

```bash
audio2/
movie2/
pic2/
text2/
```
A existência
de uma entrada excluída
não comprova
a intenção do usuário
nem a ocorrência
de atividade maliciosa.

A atribuição de autoria
depende de evidências
adicionais.

#### 9. Análise dos metadados

Após a identificação
dos registros relevantes,
a análise utiliza
o comando istat.

```bash
istat -o 2048 fs.ntfs <ID_MFT>

istat -o 2048 fs.ext4 <INODE>
```
O procedimento permite
examinar os metadados
associados aos arquivos.

Entre os elementos
de interesse, destacam-se:

    
- Identificadores;
    
- Timestamps;
    
- Estado de alocação;
    
- Tamanho;
    
- Localização de dados;
    
- Atributos;
    
- Referências a diretórios.

#### 10. Recuperação de arquivos

A recuperação pode
ser realizada utilizando
o comando icat,
quando os metadados
necessários permanecem
disponíveis.

Exemplo de sintaxe:

```bash
icat -o 2048 fs.ntfs <ID_MFT> \
  > arquivo_recuperado.bin
```
Os arquivos recuperados
devem ser armazenados
em diretório separado
das evidências originais.

O hash do conteúdo
recuperado deve ser
calculado para permitir
sua identificação posterior.

#### 11. Plano de ações

table[H]
\centering
\scriptsize
Plano de resposta ao incidente DFIR-001
tab:dfir_plano_acoes

tabularx\textwidth|p2.3cm|X|X|
\hline
**Etapa** &
**Ação** &
**Responsável** 

\hline
Identificação &
Registrar o evento
e os ativos envolvidos. &
Equipe de segurança 

\hline
Preservação &
Calcular hashes
e proteger evidências. &
Analista forense 

\hline
Triagem &
Priorizar fontes de dados. &
Equipe DFIR 

\hline
Análise &
Examinar estruturas
e metadados. &
Analista forense 

\hline
Contenção &
Restringir atividades
que possam ampliar o impacto. &
Equipe de resposta 

\hline
Recuperação &
Restaurar arquivos
quando apropriado. &
Equipe de suporte 

\hline
Documentação &
Consolidar evidências
e conclusões. &
Responsável pelo caso 

\hline
tabularx
table

#### 12. Critérios de encerramento

O incidente poderá
ser considerado
tecnicamente encerrado
quando:

    
- As evidências relevantes
    estiverem preservadas.

    
- Os procedimentos
    estiverem documentados.

    
- A extensão do impacto
    tiver sido avaliada.

    
- As medidas
    de contenção e correção
    tiverem sido concluídas.

    
- A recuperação
    tiver sido validada.

    
- As obrigações
    de comunicação
    tiverem sido avaliadas.

    
- O relatório final
    tiver sido consolidado.

A ausência de evidências
suficientes para atribuição
de autoria deve ser
expressamente registrada
no encerramento.

% ============================================================
% ARQUIVO 3 — triagem_evidencias.txt
% ============================================================

### triagem\_evidencias.txt

tp2nota\small**Fundamentação documental:** 20, 23. Os procedimentos são apresentados com base nas fontes citadas e devem ser confrontados com os registros da execução.tp2nota

#### 1. Conceito de triagem forense

A triagem forense
consiste na identificação
e priorização
das fontes de evidência
que devem ser coletadas
durante uma investigação.

A3_02_triagemTriagem — prioridade de evidências (elaboração própria).A3_02_triagem

O processo considera
a volatilidade dos dados,
a relevância para o incidente,
o risco de perda
e o impacto operacional
da aquisição.

A priorização adequada
reduz o risco
de perda de informações
que podem desaparecer
durante as primeiras
etapas da resposta.

#### 2. Ordem de volatilidade

Determinadas informações
podem ser perdidas
quando um sistema
é desligado ou
um processo é encerrado.

A ordem de volatilidade
deve orientar
a estratégia de coleta,
considerando as condições
do ambiente.

Uma sequência
de referência compreende:

    
- Registros de CPU
    e informações transitórias.

    
- Memória RAM.

    
- Processos ativos.

    
- Conexões de rede.

    
- Sessões autenticadas.

    
- Arquivos temporários.

    
- Logs do sistema.

    
- Dados armazenados
    em discos.

    
- Backups e arquivos
    de longa retenção.

Essa sequência
não representa
uma regra absoluta.

Em determinados incidentes,
a preservação imediata
de logs remotos
ou evidências em nuvem
pode ser mais urgente
do que a aquisição
de outros dados.

#### 3. Priorização das evidências

A Tabela tab:dfir_triagem
apresenta uma matriz
de priorização.

table[H]
\centering
\scriptsize
Priorização de evidências em incidentes
tab:dfir_triagem

tabularx\textwidth|p2.7cm|p2cm|X|
\hline
**Evidência** &
**Prioridade** &
**Justificativa** 

\hline
Memória RAM &
Alta &
Pode conter informações
voláteis e processos ativos. 

\hline
Conexões de rede &
Alta &
Podem desaparecer
após o encerramento. 

\hline
Processos ativos &
Alta &
Auxiliam na identificação
de atividades em execução. 

\hline
Logs de segurança &
Alta &
Podem sofrer rotação
ou sobrescrita. 

\hline
Imagens de disco &
Alta &
Permitem análise estrutural
e recuperação de dados. 

\hline
Backups &
Média &
Auxiliam na comparação
e recuperação. 

\hline
Documentação &
Média &
Fornece contexto
sobre o ambiente. 

\hline
tabularx
table

#### 4. Triagem do caso DFIR-001

No cenário investigado,
o objetivo principal
consiste em identificar
arquivos removidos
e avaliar a possibilidade
de recuperação.

As imagens disponíveis
correspondem aos sistemas
FAT32, NTFS e ext4.

A triagem considera
as seguintes fontes:

    
- Estrutura de partições;
    
- Metadados dos arquivos;
    
- Entradas de diretório;
    
- Registros excluídos;
    
- Áreas não alocadas;
    
- Conteúdo recuperável;
    
- Hashes criptográficos.

As imagens de disco
não contêm necessariamente
evidências de memória RAM,
conexões de rede
ou autenticações.

Essas informações
somente poderão
ser analisadas
caso sejam disponibilizadas
fontes adicionais.

#### 5. Identificação das imagens

O procedimento inicial
consiste em identificar
os arquivos de evidência.

```bash
file fs.vfat
file fs.ntfs
file fs.ext4
```
Os tamanhos podem
ser consultados por:

```bash
stat -c '%n %s bytes' \
    fs.vfat fs.ntfs fs.ext4
```
Os hashes
são calculados por:

```bash
sha256sum \
    fs.vfat fs.ntfs fs.ext4
```
#### 6. Triagem de partições

A identificação
das partições
é realizada por:

```bash
mmls fs.vfat

mmls fs.ntfs

mmls fs.ext4
```
O procedimento
permite determinar
o início das partições
e os parâmetros
necessários
à análise posterior.

#### 7. Triagem de arquivos excluídos

A listagem
de arquivos excluídos
pode ser realizada por:

```bash
fls -r -d -p -o 2048 fs.vfat

fls -r -d -p -o 2048 fs.ntfs

fls -r -d -p -o 2048 fs.ext4
```
Os resultados
devem ser armazenados
em arquivos separados
para cada imagem.

```bash
fls -r -d -p -o 2048 fs.vfat \
  > fat_excluidos.txt

fls -r -d -p -o 2048 fs.ntfs \
  > ntfs_excluidos.txt

fls -r -d -p -o 2048 fs.ext4 \
  > ext4_excluidos.txt
```
#### 8. Critérios de relevância

A priorização
dos arquivos identificados
deve considerar:

    
- Relação com o incidente.

    
- Tipo de arquivo.

    
- Localização original.

    
- Timestamps.

    
- Estado de alocação.

    
- Possibilidade de recuperação.

    
- Potencial presença
    de dados pessoais.

    
- Relação com
    outros artefatos.

A classificação
de relevância
não deve ser baseada
exclusivamente
na extensão do arquivo.

A análise deve considerar
o conteúdo e o contexto
da evidência.

#### 9. Preservação dos resultados

Os resultados
da triagem devem
ser armazenados
em diretório específico.

```bash
 /tp2-forense/casos/DFIR-001/analises/
```
Cada arquivo
deve ser identificado
pelo sistema de arquivos
e pelo procedimento
executado.

A documentação
deve permitir
relacionar os resultados
às respectivas
imagens de origem.

% ============================================================
% ARQUIVO 4 — formulario_evidencia.txt
% ============================================================

### formulario\_evidencia.txt

tp2nota\small**Fundamentação documental:** 23, 24, 34. Os procedimentos são apresentados com base nas fontes citadas e devem ser confrontados com os registros da execução.tp2nota

#### 1. Finalidade do formulário

O formulário de evidência
tem como finalidade
registrar informações
necessárias à identificação,
preservação e rastreabilidade
dos materiais coletados.

O registro deve permitir
identificar a origem
da evidência,
o responsável pela coleta,
o momento da aquisição
e os mecanismos utilizados
para verificar sua integridade.

A documentação
deve acompanhar
a evidência durante
todo o ciclo
da investigação.

#### 2. Campos obrigatórios

O formulário contempla
os seguintes campos:

    
- Número da evidência;
    
- Identificador do caso;
    
- Descrição;
    
- Origem;
    
- Nome do arquivo;
    
- Tamanho;
    
- Hash SHA-256;
    
- Responsável;
    
- Data e horário;
    
- Local de armazenamento;
    
- Procedimento de aquisição;
    
- Observações;
    
- Histórico de custódia.

#### 3. Formulário de evidência

table[H]
\centering
\small
Formulário de identificação de evidência
tab:dfir_formulario

tabularx\textwidth|p4cm|X|
\hline
**Campo** & **Registro** 

\hline
Caso & DFIR-001 

\hline
Número da evidência & EV-001 

\hline
Descrição & Imagem de sistema de arquivos NTFS 

\hline
Origem &
Repositório forensics-samples 

\hline
Arquivo & fs.ntfs 

\hline
Formato & Imagem de disco 

\hline
Tamanho &
Valor obtido por stat 

\hline
Hash SHA-256 &
Valor obtido por sha256sum 

\hline
Responsável &
Analista responsável pelo caso 

\hline
Data e horário &
Registro da aquisição 

\hline
Local de armazenamento &
Diretório de evidências do caso 

\hline
Estado &
Preservada para análise 

\hline
tabularx
table

#### 4. Identificação das demais evidências

A Tabela tab:dfir_evidencias
apresenta a identificação
das três imagens
selecionadas.

table[H]
\centering
\small
Inventário das evidências do caso DFIR-001
tab:dfir_evidencias

tabularx\textwidth|p2cm|p3cm|X|
\hline
**ID** &
**Arquivo** &
**Descrição** 

\hline
EV-001 &
fs.ntfs &
Imagem de sistema
de arquivos NTFS. 

\hline
EV-002 &
fs.vfat &
Imagem de sistema
de arquivos FAT32. 

\hline
EV-003 &
fs.ext4 &
Imagem de sistema
de arquivos ext4. 

\hline
tabularx
table

#### 5. Registro da cadeia de custódia

A cadeia de custódia
deve documentar
cada transferência,
acesso ou intervenção
realizada sobre
a evidência.

O registro deve conter:

    
- Identificação da evidência.

    
- Data e horário.

    
- Responsável pela operação.

    
- Finalidade do acesso.

    
- Procedimento realizado.

    
- Local de armazenamento.

    
- Resultado da verificação
    de integridade.

#### 6. Histórico de movimentação

table[H]
\centering
\scriptsize
Modelo de histórico de custódia
tab:dfir_custodia

tabularx\textwidth|p1.7cm|p2.3cm|X|X|
\hline
**Evidência** &
**Data/hora** &
**Operação** &
**Responsável** 

\hline
EV-001 &
A registrar &
Aquisição da imagem NTFS. &
Analista responsável 

\hline
EV-001 &
A registrar &
Verificação SHA-256. &
Analista responsável 

\hline
EV-001 &
A registrar &
Criação de cópia de trabalho. &
Analista responsável 

\hline
EV-001 &
A registrar &
Análise de metadados. &
Analista responsável 

\hline
tabularx
table

Os registros devem
ser preenchidos
com os dados
correspondentes
às operações realizadas.

A documentação
deve preservar
a sequência cronológica
das movimentações.

#### 7. Verificação de integridade

A verificação
de integridade
pode ser realizada
utilizando SHA-256.

```bash
sha256sum fs.ntfs
```
O hash deve
ser calculado
no momento
da obtenção
da evidência
e novamente
após operações
relevantes.

A igualdade
dos valores
permite verificar
a ausência
de alterações
detectáveis
no conteúdo.

% ============================================================
% ARQUIVO 5 — dfir_lgpd.txt
% ============================================================

### dfir\_lgpd.txt

tp2nota\small**Fundamentação documental:** 33, 36, 37. Os procedimentos são apresentados com base nas fontes citadas e devem ser confrontados com os registros da execução.tp2nota

#### 1. Relação entre DFIR e LGPD

A Lei Geral de Proteção
de Dados Pessoais,
Lei nº 13.709/2018,
estabelece regras
para o tratamento
de dados pessoais
no Brasil.

A3_03_lgpdDFIR e LGPD — avaliação (elaboração própria).A3_03_lgpd

A ocorrência
de incidentes
de segurança
que envolvam
dados pessoais
pode gerar
obrigações específicas
para os agentes
de tratamento.

A investigação DFIR
contribui para
identificar a natureza
do incidente,
avaliar seus impactos
e produzir informações
necessárias
à tomada de decisão.

#### 2. Princípio da segurança

O artigo 6º,
inciso VII,
da LGPD
estabelece
o princípio
da segurança.

Esse princípio
está relacionado
à utilização
de medidas técnicas
e administrativas
aptas a proteger
os dados pessoais
contra acessos
não autorizados
e situações
acidentais ou ilícitas.

No contexto DFIR,
sua aplicação
envolve:

    
- Proteção das evidências;
    
- Controle de acesso;
    
- Registro das operações;
    
- Preservação de integridade;
    
- Restrição de divulgação;
    
- Tratamento proporcional dos dados.

#### 3. Princípio da prevenção

O artigo 6º,
inciso VIII,
estabelece
o princípio
da prevenção.

Esse princípio
está relacionado
à adoção de medidas
para prevenir
a ocorrência
de danos
em virtude
do tratamento
de dados pessoais.

A implementação
de processos DFIR
contribui para
a prevenção
ao permitir:

    
- Identificação de falhas;
    
- Análise de causas;
    
- Correção de vulnerabilidades;
    
- Aprimoramento de controles;
    
- Desenvolvimento de procedimentos;
    
- Redução da recorrência.

#### 4. Princípio da responsabilização

O artigo 6º,
inciso X,
estabelece
o princípio
da responsabilização
e prestação de contas.

A documentação
das atividades DFIR
contribui para
demonstrar a adoção
de medidas de segurança
e a existência
de procedimentos
de investigação.

Entre os registros
relevantes, destacam-se:

    
- Plano de resposta;
    
- Inventário de evidências;
    
- Cadeia de custódia;
    
- Logs de investigação;
    
- Relatórios técnicos;
    
- Registro das medidas corretivas.

#### 5. Artigo 46 da LGPD

O artigo 46
estabelece
que os agentes
de tratamento
devem adotar
medidas de segurança,
técnicas e administrativas,
aptas a proteger
os dados pessoais.

Essas medidas
devem considerar
os riscos associados
ao tratamento
e as características
dos dados envolvidos.

No contexto
da investigação,
a proteção
deve abranger
também os arquivos
e registros
produzidos
pela equipe DFIR.

#### 6. Artigo 48 da LGPD

O artigo 48
estabelece
obrigações relacionadas
à comunicação
de incidentes
de segurança
que possam acarretar
risco ou dano relevante
aos titulares.

A avaliação
deve considerar
a natureza
dos dados pessoais,
a extensão
do incidente
e seus possíveis impactos.

A comunicação
não decorre
automaticamente
de qualquer evento
de segurança.

É necessário
avaliar os critérios
legais e regulatórios
aplicáveis.

#### 7. Resolução CD/ANPD nº 15/2024

A Resolução
CD/ANPD nº 15/2024
estabelece
o Regulamento
de Comunicação
de Incidente
de Segurança.

Como regra geral,
a comunicação
à ANPD
e aos titulares
deve ocorrer
em até três dias úteis,
quando presentes
os requisitos
de comunicação
previstos na regulamentação.

O prazo
é contado
do conhecimento
do incidente
pelo controlador,
observadas
as disposições
regulatórias aplicáveis.

A investigação DFIR
deve produzir
informações suficientes
para subsidiar
a avaliação
do controlador.

#### 8. Informações relevantes à comunicação

Entre as informações
que podem ser necessárias
à avaliação
e comunicação
de incidentes,
destacam-se:

    
- Natureza do incidente;
    
- Categorias de dados afetados;
    
- Quantidade estimada de titulares;
    
- Medidas de segurança existentes;
    
- Riscos e impactos;
    
- Medidas de contenção;
    
- Medidas de mitigação;
    
- Informações de contato;
    
- Cronologia do incidente.

A equipe DFIR
deve fornecer
informações técnicas
verificáveis,
sem substituir
a responsabilidade
do controlador
pela avaliação jurídica
e regulatória.

#### 9. Aplicação ao caso DFIR-001

No cenário investigado,
a exclusão de arquivos
pode afetar
a disponibilidade
e a integridade
das informações.

Entretanto,
a existência
de arquivos excluídos
não comprova,
isoladamente,
a ocorrência
de incidente
com dados pessoais.

Para determinar
a aplicabilidade
das obrigações
de comunicação,
devem ser avaliados:

    
- Existência
    de dados pessoais.

    
- Natureza
    dos dados afetados.

    
- Possibilidade
    de acesso não autorizado.

    
- Possibilidade
    de divulgação indevida.

    
- Impacto
    aos titulares.

    
- Medidas
    de proteção existentes.

    
- Risco
    ou dano relevante.

A análise técnica
deve distinguir
entre exclusão,
perda de disponibilidade,
acesso não autorizado
e divulgação de dados.

Esses eventos
podem apresentar
consequências jurídicas
e operacionais distintas.

#### 10. Matriz DFIR e LGPD

table[H]
\centering
\scriptsize
Correlação entre DFIR e requisitos da LGPD
tab:dfir_lgpd

tabularx\textwidth|p2.4cm|X|X|
\hline
**Etapa DFIR** &
**Aplicação** &
**Relação com LGPD** 

\hline
Preparação &
Definição de controles
e procedimentos. &
Segurança e prevenção. 

\hline
Identificação &
Avaliação de eventos
e dados afetados. &
Identificação de riscos
aos titulares. 

\hline
Contenção &
Redução do impacto. &
Proteção dos dados pessoais. 

\hline
Erradicação &
Correção das causas. &
Adoção de medidas
de segurança. 

\hline
Recuperação &
Restabelecimento
dos serviços. &
Disponibilidade e integridade. 

\hline
Documentação &
Registro das ações
e evidências. &
Responsabilização
e prestação de contas. 

\hline
Comunicação &
Avaliação de requisitos
regulatórios. &
Artigo 48 e regulamentação
da ANPD. 

\hline
tabularx
table

#### 11. Minimização de dados

A investigação
deve observar
o princípio
da necessidade,
previsto
no artigo 6º,
inciso III,
da LGPD.

A coleta
de dados pessoais
deve ser limitada
ao necessário
para as finalidades
legítimas
da investigação.

A equipe DFIR
deve evitar
a exposição
desnecessária
de informações
pessoais
em relatórios,
capturas de tela
e arquivos
de trabalho.

Quando possível,
os dados devem
ser pseudonimizados
ou apresentados
de forma agregada,
sem comprometer
a utilidade
da evidência.

#### 12. Retenção das evidências

A retenção
de evidências
deve observar
as finalidades
da investigação,
as obrigações legais
e os prazos
aplicáveis.

A manutenção
de dados pessoais
por prazo indefinido
não deve ser presumida
como necessária.

Os procedimentos
de retenção
devem considerar:

    
- Finalidade da coleta;
    
- Base legal aplicável;
    
- Necessidade de preservação;
    
- Obrigações regulatórias;
    
- Controle de acesso;
    
- Eliminação segura;
    
- Registro das operações.

A cadeia de custódia
deve ser preservada
durante o período
de manutenção
das evidências.

% ============================================================
% ARQUIVO 6 — flag_atividade3.txt
% ============================================================

### flag\_atividade3.txt

tp2nota\small**Fundamentação documental:** 19. Os procedimentos são apresentados com base nas fontes citadas e devem ser confrontados com os registros da execução.tp2nota

O marcador de conclusão
da atividade corresponde
à seguinte frase exata:

center

minipage0.90\textwidth
\centering
**Framework DFIR aplicado e processo documentado**
minipage

center

A frase deve ser
preservada integralmente
no arquivo
flag\_atividade3.txt,
sem alterações
de grafia ou pontuação.

% ============================================================
% TP2 — ATIVIDADE 4
% AQUISIÇÃO FORENSE COM DD, DCFLDD E FTK IMAGER
%
% Repositório:
% https://github.com/eribertomota/forensics-samples
%
% Caso: DFIR-001
% Ferramentas: GNU dd, dcfldd, FTK Imager,
% sha256sum, md5sum, The Sleuth Kit
% ============================================================

## Aquisição Forense com dd, dcfldd e FTK Imager
\noindenttpTeal\small**Referências-chave:** 27, 28, 29\par

% ============================================================
% ARQUIVO 1 — aquisicao_dd.txt
% ============================================================

### aquisicao\_dd.txt

tp2nota\small**Fundamentação documental:** 27, 20, 23. Os procedimentos são apresentados com base nas fontes citadas e devem ser confrontados com os registros da execução.tp2nota

#### 1. Fundamentação da ferramenta

O GNU dd é um utilitário de linha de comando
destinado à cópia e conversão de dados.

A4_01_aquisicaoAquisição bit a bit — fluxo (elaboração própria).A4_01_aquisicao

Sua utilização em investigações forenses
permite produzir cópias de dispositivos
ou arquivos de imagem em nível de bytes.

Quando configurado adequadamente,
o programa realiza a leitura sequencial
da fonte e grava os dados no destino,
sem interpretar o sistema de arquivos.

Consequentemente, a aquisição pode preservar
estruturas que não seriam reproduzidas
por uma simples cópia lógica de arquivos.

Entretanto, o dd não constitui,
isoladamente, uma solução completa
de aquisição forense.

A confiabilidade do procedimento depende
da preservação da fonte, da identificação
correta dos dispositivos, do registro
dos parâmetros utilizados e da verificação
posterior de integridade.

#### 2. Preparação do ambiente

O ambiente de análise utiliza
o Kali Linux e o conjunto de imagens
obtido do repositório:

```bash
https://github.com/eribertomota/forensics-samples
```
A estrutura de trabalho mantém
o identificador DFIR-001.

```bash
mkdir -p \
 /tp2-forense/casos/DFIR-001/aquisicoes/dd

mkdir -p \
 /tp2-forense/casos/DFIR-001/aquisicoes/dcfldd

mkdir -p \
 /tp2-forense/casos/DFIR-001/aquisicoes/ftk

mkdir -p \
 /tp2-forense/casos/DFIR-001/hashes

mkdir -p \
 /tp2-forense/casos/DFIR-001/logs
```
Os diretórios de aquisição devem
ser mantidos separados dos arquivos
de referência.

Essa separação reduz o risco
de sobrescrita acidental
e facilita a identificação
das cópias produzidas.

#### 3. Identificação das fontes

As fontes selecionadas correspondem a:

```bash
fs.ntfs
fs.vfat
fs.ext4
```
A identificação inicial utiliza:

```bash
file fs.ntfs
file fs.vfat
file fs.ext4
```
O tamanho dos arquivos pode ser
consultado por:

```bash
stat -c '%n %s bytes' \
    fs.ntfs fs.vfat fs.ext4
```
O comando stat apresenta
o tamanho exato em bytes,
permitindo estabelecer um valor
de referência para a aquisição.

#### 4. Identificação da versão

A versão do GNU dd pode ser
consultada utilizando:

```bash
dd --version
```
A versão do pacote instalado
também pode ser registrada por:

```bash
dpkg-query -W coreutils
```
O registro da versão permite
identificar a implementação
utilizada no procedimento.

#### 5. Preservação da fonte

Antes da aquisição,
deve ser calculado
o hash SHA-256 da imagem original.

```bash
sha256sum fs.ntfs
```
O resultado deve ser preservado
em arquivo específico:

```bash
sha256sum fs.ntfs \
  > ../casos/DFIR-001/hashes/ntfs_origem.sha256
```
A imagem original deve permanecer
sem modificações durante
todo o procedimento.

Como a fonte corresponde
a um arquivo de imagem,
a operação não exige
acesso direto a um dispositivo
físico de armazenamento.

#### 6. Aquisição bit a bit com dd

A aquisição da imagem NTFS
pode ser realizada por:

```bash
dd \
  if=fs.ntfs \
  of=../casos/DFIR-001/aquisicoes/dd/ntfs_dd.raw \
  bs=4M \
  iflag=fullblock \
  status=progress
```
Os parâmetros utilizados
possuem as seguintes funções:

table[H]
\centering
\small
Parâmetros utilizados na aquisição com dd
tab:dd_parametros

tabularx\textwidth|p3.5cm|X|
\hline
**Parâmetro** & **Finalidade** 

\hline
if &
Define o arquivo de entrada. 

\hline
of &
Define o arquivo de saída. 

\hline
bs=4M &
Estabelece blocos de transferência de 4 MiB. 

\hline
iflag=fullblock &
Solicita o preenchimento dos blocos de entrada,
exceto no final da fonte. 

\hline
status=progress &
Apresenta informações de progresso. 

\hline
tabularx
table

A utilização de blocos de 4 MiB
reduz a quantidade de operações
de leitura e escrita em comparação
com blocos muito pequenos.

O tamanho do bloco não modifica
o conteúdo lógico da imagem,
desde que todos os bytes sejam
copiados corretamente.

#### 7. Registro da aquisição

Para preservar a saída operacional,
o procedimento pode utilizar
redirecionamento de erros
e mensagens de progresso.

```bash
dd \
  if=fs.ntfs \
  of=../casos/DFIR-001/aquisicoes/dd/ntfs_dd.raw \
  bs=4M \
  iflag=fullblock \
  status=progress \
  2> ../casos/DFIR-001/logs/dd_ntfs.log
```
O arquivo de log permite registrar
as mensagens emitidas pela ferramenta.

O código de saída do comando
também deve ser documentado.

A conclusão sem mensagens de erro
não substitui a verificação
criptográfica da cópia.

#### 8. Verificação do tamanho

Após a aquisição,
o tamanho da fonte e da cópia
deve ser comparado.

```bash
stat -c '%n %s bytes' \
    fs.ntfs \
    ../casos/DFIR-001/aquisicoes/dd/ntfs_dd.raw
```
O resultado esperado
para uma aquisição integral
é a igualdade entre
os tamanhos dos arquivos.

A relação pode ser expressa por:

\[
T_origem = T_copia
\]

Em que:

    
- $T_origem$:
    tamanho da fonte em bytes;

    
- $T_copia$:
    tamanho da imagem adquirida em bytes.

A igualdade de tamanho
constitui uma verificação inicial,
mas não comprova isoladamente
a igualdade do conteúdo.

#### 9. Verificação criptográfica

A validação utiliza SHA-256.

```bash
sha256sum fs.ntfs

sha256sum \
../casos/DFIR-001/aquisicoes/dd/ntfs_dd.raw
```
Para uma cópia integral correta:

\[
H_SHA256(O)
=
H_SHA256(C)
\]

Em que:

    
- $O$: imagem original;
    
- $C$: cópia adquirida;
    
- $H$: função de hash criptográfico.

A igualdade dos hashes
fornece evidência robusta
de integridade da cópia.

#### 10. Aquisição das demais imagens

O mesmo procedimento pode
ser aplicado às imagens FAT32 e ext4.

```bash
dd if=fs.vfat \
   of=../casos/DFIR-001/aquisicoes/dd/fat32_dd.raw \
   bs=4M iflag=fullblock status=progress
```
```bash
dd if=fs.ext4 \
   of=../casos/DFIR-001/aquisicoes/dd/ext4_dd.raw \
   bs=4M iflag=fullblock status=progress
```
As três aquisições
devem ser identificadas
separadamente no inventário
de evidências.

#### 11. Análise da imagem adquirida

A imagem produzida
pode ser examinada
com The Sleuth Kit.

```bash
mmls ntfs_dd.raw
```
A inspeção do sistema
de arquivos utiliza:

```bash
fsstat -o 2048 ntfs_dd.raw
```
A listagem de arquivos
pode ser realizada por:

```bash
fls -r -p -o 2048 ntfs_dd.raw
```
A preservação da estrutura
de partições e dos metadados
permite verificar a utilidade
forense da cópia produzida.

% ============================================================
% ARQUIVO 2 — aquisicao_dcfldd.txt
% ============================================================

### aquisicao\_dcfldd.txt

tp2nota\small**Fundamentação documental:** 28, 31. Os procedimentos são apresentados com base nas fontes citadas e devem ser confrontados com os registros da execução.tp2nota

#### 1. Fundamentação do dcfldd

O dcfldd é uma implementação
aprimorada do dd,
desenvolvida para incorporar
funcionalidades úteis
à aquisição forense.

Entre seus recursos,
destacam-se:

    
- Aquisição bit a bit;
    
- Cálculo de hashes durante a leitura;
    
- Registro de hashes;
    
- Geração de logs;
    
- Monitoramento de progresso;
    
- Suporte a múltiplas saídas;
    
- Verificação posterior de integridade.

A principal vantagem
em relação ao dd tradicional
consiste na possibilidade
de calcular hashes
durante o processamento
dos dados adquiridos.

Essa funcionalidade contribui
para a documentação
do procedimento.

#### 2. Instalação

No Kali Linux,
a instalação pode ser
realizada utilizando:

```bash
sudo apt update

sudo apt install -y dcfldd
```
A versão instalada
pode ser consultada por:

```bash
dcfldd --version
```
Também é possível
consultar o pacote:

```bash
dpkg-query -W dcfldd
```
#### 3. Identificação da fonte

A imagem NTFS
permanece como
fonte principal
de comparação.

```bash
fs.ntfs
```
A utilização
da mesma fonte
permite comparar
os resultados
das ferramentas
dd e dcfldd.

O hash original
deve ser consultado
antes do procedimento.

#### 4. Aquisição com hash automático

A aquisição pode
ser realizada por:

```bash
dcfldd \
  if=fs.ntfs \
  of=../casos/DFIR-001/aquisicoes/dcfldd/ntfs_dcfldd.raw \
  bs=4M \
  hash=sha256 \
  hashlog=../casos/DFIR-001/hashes/dcfldd_ntfs.sha256.log \
  status=on
```
O parâmetro
hash=sha256
solicita o cálculo
do hash durante
a leitura da fonte.

O parâmetro
hashlog
define o arquivo
que receberá
o registro do hash.

A saída produzida
corresponde
a uma imagem RAW.

#### 5. Parâmetros utilizados

table[H]
\centering
\small
Parâmetros utilizados no dcfldd
tab:dcfldd_parametros

tabularx\textwidth|p3.5cm|X|
\hline
**Parâmetro** & **Finalidade** 

\hline
if &
Define a fonte da aquisição. 

\hline
of &
Define o destino da imagem. 

\hline
bs=4M &
Define o tamanho dos blocos. 

\hline
hash=sha256 &
Calcula SHA-256 durante a leitura. 

\hline
hashlog &
Registra o resultado do hash. 

\hline
status=on &
Habilita mensagens de progresso. 

\hline
tabularx
table

#### 6. Aquisição com múltiplos hashes

O dcfldd também permite
calcular diferentes
algoritmos durante
uma mesma operação.

O procedimento pode
utilizar MD5 e SHA-256.

```bash
dcfldd \
  if=fs.ntfs \
  of=../casos/DFIR-001/aquisicoes/dcfldd/ntfs_dcfldd.raw \
  bs=4M \
  hash=md5,sha256 \
  md5log=../casos/DFIR-001/hashes/dcfldd_ntfs.md5.log \
  sha256log=../casos/DFIR-001/hashes/dcfldd_ntfs.sha256.log \
  status=on
```
O uso de SHA-256
deve ser priorizado
como mecanismo principal
de verificação.

O MD5 pode ser
mantido como
identificador complementar,
especialmente para
compatibilidade
com ferramentas legadas.

O MD5 não deve
ser utilizado isoladamente
para comprovação
de integridade
em cenários adversariais.

#### 7. Registro de erros

A ferramenta permite
registrar mensagens
de erro em arquivo.

```bash
dcfldd \
  if=fs.ntfs \
  of=../casos/DFIR-001/aquisicoes/dcfldd/ntfs_dcfldd.raw \
  bs=4M \
  hash=sha256 \
  hashlog=../casos/DFIR-001/hashes/dcfldd_ntfs.sha256.log \
  errlog=../casos/DFIR-001/logs/dcfldd_ntfs_erros.log
```
O registro de erros
permite identificar
problemas ocorridos
durante a leitura
ou gravação.

Em aquisições
de dispositivos físicos,
erros de leitura
devem ser documentados
de maneira específica.

#### 8. Verificação independente

O hash calculado
durante a aquisição
deve ser comparado
com um novo cálculo
sobre a imagem adquirida.

```bash
sha256sum \
../casos/DFIR-001/aquisicoes/dcfldd/ntfs_dcfldd.raw
```
O procedimento
permite verificar
a integridade
do arquivo de saída.

O hash registrado
durante a leitura
não substitui
a validação independente
do destino.

#### 9. Comparação entre dd e dcfldd

table[H]
\centering
\scriptsize
Comparação entre dd e dcfldd
tab:dd_dcfldd_comparacao

tabularx\textwidth|p3cm|X|X|
\hline
**Critério** &
**dd** &
**dcfldd** 

\hline
Aquisição RAW &
Suportada. &
Suportada. 

\hline
Hash durante a leitura &
Requer ferramenta adicional. &
Recurso integrado. 

\hline
Logs &
Saída operacional redirecionável. &
Recursos específicos de logging. 

\hline
Múltiplos destinos &
Requer mecanismos adicionais. &
Suporte integrado. 

\hline
Verificação posterior &
Necessária. &
Necessária. 

\hline
Interface &
Linha de comando. &
Linha de comando. 

\hline
tabularx
table

Ambas as ferramentas
podem produzir
cópias equivalentes
quando configuradas
corretamente.

A diferença principal
está nos recursos
de documentação
e verificação
disponíveis durante
a aquisição.

#### 10. Aquisição das imagens FAT32 e ext4

A metodologia
pode ser estendida
às demais fontes.

```bash
dcfldd \
  if=fs.vfat \
  of=../casos/DFIR-001/aquisicoes/dcfldd/fat32_dcfldd.raw \
  bs=4M \
  hash=sha256 \
  hashlog=../casos/DFIR-001/hashes/fat32_dcfldd.log
```
```bash
dcfldd \
  if=fs.ext4 \
  of=../casos/DFIR-001/aquisicoes/dcfldd/ext4_dcfldd.raw \
  bs=4M \
  hash=sha256 \
  hashlog=../casos/DFIR-001/hashes/ext4_dcfldd.log
```
Cada aquisição
deve receber
identificador
individual
e registro
de integridade.

% ============================================================
% ARQUIVO 3 — aquisicao_ftk.txt
% ============================================================

### aquisicao\_ftk.txt

tp2nota\small**Fundamentação documental:** 29, 30. Os procedimentos são apresentados com base nas fontes citadas e devem ser confrontados com os registros da execução.tp2nota

#### 1. Fundamentação do FTK Imager

O FTK Imager,
desenvolvido pela Exterro,
é uma ferramenta
de aquisição e inspeção
de evidências digitais.

A aplicação permite
examinar dispositivos
e imagens forenses,
visualizar estruturas
de armazenamento
e produzir novas
imagens de evidência.

Entre suas funcionalidades,
destacam-se:

    
- Aquisição de imagens;
    
- Visualização de sistemas de arquivos;
    
- Inspeção de arquivos;
    
- Exportação de evidências;
    
- Cálculo de hashes;
    
- Verificação de imagens;
    
- Registro de metadados do caso.

A ferramenta
é amplamente utilizada
em procedimentos
de aquisição
e análise preliminar.

#### 2. Ambiente de execução

A execução
do FTK Imager
pode ocorrer
em ambiente Windows
autorizado.

A utilização
nativa no Windows
é preferível
para procedimentos
que dependam
de acesso direto
a dispositivos
e interfaces
de armazenamento.

A execução via Wine
pode ser utilizada
para testes
de compatibilidade
e inspeção
de determinadas
imagens.

Entretanto,
a compatibilidade
de funções específicas
de aquisição
deve ser validada
antes de sua utilização
em procedimentos
que exijam
confiabilidade forense.

#### 3. Identificação da evidência

A imagem NTFS
permanece como
fonte principal
de comparação.

```bash
fs.ntfs
```
O objetivo consiste
em produzir
uma nova imagem
a partir da fonte
já preservada.

A operação
não exige
acesso ao dispositivo
físico originalmente
utilizado para
criar o arquivo.

#### 4. Carregamento da imagem

No FTK Imager,
a imagem pode
ser carregada
utilizando o menu:

```bash
File > Add Evidence Item
```
Na janela
de seleção,
deve ser escolhida
a opção correspondente
a arquivo de imagem.

```bash
Image File
```
Em seguida,
deve ser selecionado:

```bash
fs.ntfs
```
Após o carregamento,
a imagem passa
a integrar
a árvore
de evidências
da aplicação.

#### 5. Inspeção inicial

A inspeção
deve verificar
a identificação
da imagem
e a presença
das estruturas
esperadas.

Entre os elementos
de interesse,
destacam-se:

    
- Estrutura de partições;
    
- Sistema de arquivos NTFS;
    
- Diretórios;
    
- Arquivos;
    
- Metadados;
    
- Registros excluídos;
    
- Conteúdo hexadecimal.

A inspeção inicial
permite confirmar
que a ferramenta
consegue interpretar
a fonte selecionada.

#### 6. Criação de imagem forense

A criação
de uma nova imagem
pode ser iniciada
por meio do menu:

```bash
File > Create Disk Image
```
O tipo de fonte
deve corresponder
à imagem selecionada.

Quando disponível
na versão utilizada,
deve ser selecionada
a opção de arquivo
de imagem existente.

O procedimento
deve preservar
a totalidade
dos setores
da fonte.

#### 7. Seleção do formato

O FTK Imager
oferece diferentes
formatos de saída,
conforme a versão
e o tipo de aquisição.

Entre os formatos
utilizados em
investigações digitais,
destacam-se:

    
- RAW;
    
- E01;
    
- Outros formatos suportados
    pela versão instalada.

Para comparação
direta com dd
e dcfldd,
o formato RAW
é o mais adequado.

O formato RAW
preserva a sequência
de bytes
sem a estrutura
de contêiner
característica
de formatos como E01.

#### 8. Metadados do caso

Durante a criação
da imagem,
devem ser registrados
os metadados
da investigação.

table[H]
\centering
\small
Metadados da aquisição com FTK Imager
tab:ftk_metadados

tabularx\textwidth|p4cm|X|
\hline
**Campo** & **Registro** 

\hline
Case Number & DFIR-001 

\hline
Evidence Number & EV-001-FTK 

\hline
Unique Description &
Aquisição RAW da imagem NTFS 

\hline
Examiner &
Analista responsável pelo caso 

\hline
Notes &
Imagem proveniente do repositório
forensics-samples. 

\hline
tabularx
table

Os campos devem
ser preenchidos
de acordo com
as informações
efetivamente disponíveis.

#### 9. Configuração do destino

O destino
da aquisição
deve ser definido
em diretório separado.

```bash
DFIR-001/aquisicoes/ftk/
```
O nome
da imagem
pode seguir
o padrão:

```bash
ntfs_ftk.raw
```
Quando a ferramenta
utilizar extensão
automática,
deve ser preservada
a nomenclatura
efetivamente gerada.

A configuração
de fragmentação
deve ser documentada,
pois pode influenciar
a quantidade
de arquivos produzidos.

#### 10. Verificação da imagem

O FTK Imager
disponibiliza
mecanismos
de verificação
de imagens.

O procedimento
pode ser iniciado
por:

```bash
File > Verify Drive/Image
```
A verificação
permite calcular
hashes da evidência
e comparar valores
armazenados
quando o formato
oferece esse recurso.

A documentação
do FTK Imager
descreve o uso
de MD5 e SHA-1
na verificação
de unidades
e imagens.

Para complementar
a validação,
deve ser calculado
SHA-256
externamente.

#### 11. Validação externa

A imagem RAW
produzida
deve ser comparada
com a fonte
utilizando:

```bash
sha256sum fs.ntfs

sha256sum ntfs_ftk.raw
```
A igualdade
dos valores
é esperada
quando a aquisição
preserva integralmente
a sequência
de bytes da fonte.

Em aquisições
no formato E01,
a comparação
deve considerar
o conteúdo lógico
da imagem
e não o hash
do contêiner
comprimido.

#### 12. Limitações do FTK Imager via Wine

A execução
do FTK Imager
por meio do Wine
pode apresentar
limitações relacionadas
à compatibilidade
com APIs
e dispositivos Windows.

Entre os riscos
técnicos,
destacam-se:

    
- Falhas de acesso
    a dispositivos físicos;

    
- Incompatibilidade
    com determinadas
    interfaces de armazenamento;

    
- Problemas
    de permissões;

    
- Instabilidade
    em funções específicas;

    
- Diferenças
    no tratamento
    de erros;

    
- Necessidade
    de validação
    independente.

A ausência
de falhas visíveis
não comprova,
isoladamente,
a equivalência
entre execução
via Wine
e execução
nativa no Windows.

Para aquisições
forenses formais,
deve ser priorizado
um ambiente
cujo comportamento
tenha sido validado.

% ============================================================
% ARQUIVO 4 — hashes_validacao.txt
% ============================================================

### hashes\_validacao.txt

tp2nota\small**Fundamentação documental:** 31, 20. Os procedimentos são apresentados com base nas fontes citadas e devem ser confrontados com os registros da execução.tp2nota

#### 1. Conceito de integridade

A integridade
de uma evidência
digital está relacionada
à preservação
de seu conteúdo
durante as operações
de aquisição,
armazenamento,
transferência
e análise.

A4_02_hashesValidação de integridade (elaboração própria).A4_02_hashes

As funções
de hash criptográfico
permitem produzir
identificadores
derivados
do conteúdo
dos arquivos.

Uma alteração
nos bytes
da evidência
tende a produzir
um valor
de hash diferente.

Na investigação
forense,
os hashes
são utilizados
para verificar
a correspondência
entre fontes
e cópias adquiridas.

#### 2. Algoritmo MD5

O MD5 produz
um resumo
de 128 bits.

Sua representação
hexadecimal
possui 32 caracteres.

Embora ainda
seja encontrado
em ferramentas
forenses,
o MD5 apresenta
vulnerabilidades
conhecidas
a colisões.

Consequentemente,
não deve ser
utilizado
isoladamente
como mecanismo
de integridade
em contextos
adversariais.

#### 3. Algoritmo SHA-256

O SHA-256
produz um resumo
de 256 bits.

Sua representação
hexadecimal
possui 64 caracteres.

O algoritmo
é amplamente utilizado
para verificação
de integridade
e identificação
de evidências digitais.

Na presente atividade,
o SHA-256
é adotado
como mecanismo
principal
de comparação.

#### 4. Cálculo dos hashes originais

Os hashes
das imagens
de referência
podem ser
calculados por:

```bash
sha256sum fs.ntfs
sha256sum fs.vfat
sha256sum fs.ext4
```
O cálculo
de MD5
pode ser realizado por:

```bash
md5sum fs.ntfs
md5sum fs.vfat
md5sum fs.ext4
```
Os resultados
devem ser
registrados
em arquivos
específicos.

#### 5. Cálculo dos hashes adquiridos

Após a aquisição
com dd,
os hashes
podem ser
calculados por:

```bash
sha256sum ntfs_dd.raw

md5sum ntfs_dd.raw
```
Para a imagem
produzida
pelo dcfldd:

```bash
sha256sum ntfs_dcfldd.raw

md5sum ntfs_dcfldd.raw
```
Para a imagem RAW
produzida
pelo FTK Imager:

```bash
sha256sum ntfs_ftk.raw

md5sum ntfs_ftk.raw
```
#### 6. Critério de comparação

A integridade
das cópias
deve ser avaliada
comparando
os hashes
das fontes
com os hashes
dos destinos.

Para SHA-256:

\[
H_256(O) = H_256(C)
\]

Para MD5:

\[
H_MD5(O) = H_MD5(C)
\]

Em que:

    
- $O$: imagem original;
    
- $C$: imagem adquirida;
    
- $H$: função de hash.

A correspondência
entre os valores
indica que
não foram detectadas
alterações
no conteúdo.

A classificação
de uma aquisição
como íntegra
depende da igualdade
efetivamente verificada.

#### 8. Verificação binária adicional

Além dos hashes,
as imagens RAW
podem ser comparadas
utilizando o comando:

```bash
cmp fs.ntfs ntfs_dd.raw
```
A ausência
de diferenças
indica igualdade
byte a byte
entre os arquivos.

O código de saída
do comando
deve ser registrado.

O valor zero
indica que
não foram encontradas
diferenças.

A comparação
deve ser realizada
sobre arquivos
RAW equivalentes.

#### 9. Validação automatizada

O procedimento
de comparação
pode ser
automatizado
utilizando Bash.

```bash
#!/usr/bin/env bash

set -Eeuo pipefail
umask 077

ORIGEM="fs.ntfs"

COPIAS=(
  "ntfs_dd.raw"
  "ntfs_dcfldd.raw"
  "ntfs_ftk.raw"
)

HASH_ORIGEM=$(sha256sum "$ORIGEM" | awk 'print $1')

for COPIA in "$COPIAS[@]"; do

    HASH_COPIA=$(sha256sum "$COPIA" | awk 'print $1')

    if [[ "$HASH_ORIGEM" == "$HASH_COPIA" ]]; then
        echo "$COPIA: INTEGRA"
    else
        echo "$COPIA: DIVERGENCIA"
    fi

done
```
O procedimento
compara os hashes
das cópias
com o hash
da fonte.

A identificação
de divergências
exige investigação
antes da utilização
da cópia
como evidência.

#### 10. Interpretação dos resultados

Uma aquisição
pode ser considerada
tecnicamente consistente
quando:

    
- A fonte
    foi corretamente identificada.

    
- A leitura
    foi concluída
    sem erros não tratados.

    
- O tamanho
    da cópia
    corresponde ao da fonte.

    
- O SHA-256
    da cópia
    corresponde ao original.

    
- A operação
    foi documentada.

    
- A cadeia
    de custódia
    foi preservada.

A correspondência
dos hashes
não comprova
a autenticidade
da origem
nem a ausência
de adulterações
anteriores
à aquisição.

Essas questões
dependem
da procedência
da evidência
e dos registros
de custódia.

% ============================================================
% ARQUIVO 5 — cadeia_custodia_aquisicao.txt
% ============================================================

### cadeia\_custodia\_aquisicao.txt

tp2nota\small**Fundamentação documental:** 23, 34, 35. Os procedimentos são apresentados com base nas fontes citadas e devem ser confrontados com os registros da execução.tp2nota

#### 1. Fundamentação da cadeia de custódia

A cadeia de custódia
consiste no conjunto
de procedimentos
destinados
a documentar
a identificação,
coleta,
preservação,
armazenamento,
transferência
e análise
das evidências.

A4_03_custodiaCadeia de custódia — rastreabilidade (elaboração própria).A4_03_custodia

Seu objetivo
é permitir
a rastreabilidade
dos materiais
e das operações
realizadas
durante a investigação.

A documentação
deve identificar
os responsáveis,
os horários,
os locais
e as finalidades
de cada intervenção.

No contexto
brasileiro,
os artigos
158-A e seguintes
do Código
de Processo Penal
estabelecem
regras relacionadas
à cadeia de custódia
dos vestígios.

Em investigações
corporativas,
esses princípios
também podem
orientar
a documentação
e a preservação
das evidências,
observadas
as particularidades
do procedimento.

#### 2. Identificação do caso

O identificador
do caso permanece:

center
**DFIR-001**
center

A investigação
está relacionada
à análise
de arquivos
excluídos
em sistemas
de arquivos
FAT32,
NTFS e ext4.

As fontes
são provenientes
do repositório:

```bash
https://github.com/eribertomota/forensics-samples
```
#### 3. Inventário das fontes

table[H]
\centering
\small
Inventário das fontes de evidência
tab:custodia_fontes

tabularx\textwidth|p2cm|p3cm|X|
\hline
**ID** &
**Arquivo** &
**Descrição** 

\hline
EV-001 &
fs.ntfs &
Imagem de sistema de arquivos NTFS. 

\hline
EV-002 &
fs.vfat &
Imagem de sistema de arquivos FAT32. 

\hline
EV-003 &
fs.ext4 &
Imagem de sistema de arquivos ext4. 

\hline
tabularx
table

#### 4. Identificação das cópias adquiridas

Cada cópia
deve receber
um identificador
distinto.

table[H]
\centering
\scriptsize
Identificação das imagens adquiridas
tab:custodia_copias

tabularx\textwidth|p2.4cm|p2.2cm|X|
\hline
**ID** &
**Ferramenta** &
**Arquivo** 

\hline
EV-001-DD &
dd &
ntfs\_dd.raw 

\hline
EV-001-DCF &
dcfldd &
ntfs\_dcfldd.raw 

\hline
EV-001-FTK &
FTK Imager &
ntfs\_ftk.raw 

\hline
EV-002-DD &
dd &
fat32\_dd.raw 

\hline
EV-002-DCF &
dcfldd &
fat32\_dcfldd.raw 

\hline
EV-003-DD &
dd &
ext4\_dd.raw 

\hline
EV-003-DCF &
dcfldd &
ext4\_dcfldd.raw 

\hline
tabularx
table

#### 5. Registro da aquisição

Cada aquisição
deve possuir
um registro
individual.

O formulário
deve contemplar:

    
- Identificador da evidência;
    
- Identificador da fonte;
    
- Ferramenta utilizada;
    
- Versão da ferramenta;
    
- Comando ou procedimento;
    
- Data e horário de início;
    
- Data e horário de término;
    
- Responsável;
    
- Tamanho da fonte;
    
- Tamanho da cópia;
    
- Hash SHA-256;
    
- Hash MD5 complementar;
    
- Local de armazenamento;
    
- Ocorrências e erros.

#### 6. Formulário de aquisição

table[H]
\centering
\small
Formulário de aquisição forense
tab:custodia_formulario

tabularx\textwidth|p4cm|X|
\hline
**Campo** & **Registro** 

\hline
Caso & DFIR-001 

\hline
Evidência de origem & EV-001 

\hline
Evidência adquirida & EV-001-DD 

\hline
Fonte & fs.ntfs 

\hline
Ferramenta & GNU dd 

\hline
Formato de saída & RAW 

\hline
Arquivo de destino & ntfs\_dd.raw 

\hline
Responsável & Analista responsável 

\hline
Data de aquisição & 08/11/26 

\hline
Horário de início & 12:00h 

\hline
Horário de término & A 20:00h 

\hline
Tamanho da fonte & A 1.048.576 bytes 

\hline
Tamanho da cópia & 1.048.576 bytes 

\hline
SHA-256 & 4546bd277094da017e2f83c0c539a7fcfd5c09a4fb83031cf044aa93d1ab52a5 

\hline
MD5 & 3385bf41f27b3447810461424dbe3ce0 

\hline
Status de integridade & A verificar 

\hline
tabularx
table

#### 7. Registro de movimentações

A cadeia de custódia
deve registrar
as operações
realizadas
sobre cada evidência.

table[H]
\centering
\scriptsize
Histórico de custódia da evidência EV-001
tab:custodia_historico

tabularx\textwidth|p2cm|p2.3cm|X|X|
\hline
**Evidência** &
**Data/hora** &
**Operação** &
**Responsável** 

\hline
EV-001 &
A registrar &
Obtenção da imagem de referência. &
Analista 

\hline
EV-001 &
A registrar &
Cálculo de hash da origem. &
Analista 

\hline
EV-001-DD &
A registrar &
Aquisição com dd. &
Analista 

\hline
EV-001-DCF &
A registrar &
Aquisição com dcfldd. &
Analista 

\hline
EV-001-FTK &
A registrar &
Aquisição com FTK Imager. &
Analista 

\hline
EV-001 &
A registrar &
Validação das cópias. &
Analista 

\hline
tabularx
table

O histórico
deve ser
atualizado
sempre que
uma evidência
for acessada,
transferida
ou submetida
a procedimento
relevante.

#### 8. Controle de acesso

As evidências
devem ser
armazenadas
em diretórios
com permissões
restritas.

Em ambiente
GNU/Linux,
pode ser utilizada
a configuração:

```bash
chmod 700 \
 /tp2-forense/casos/DFIR-001
```
Os arquivos
de evidência
podem receber
permissões
de leitura
para o responsável.

```bash
chmod 400 fs.ntfs
chmod 400 fs.vfat
chmod 400 fs.ext4
```
Essas permissões
constituem
uma medida
de proteção
em nível
de sistema operacional.

Elas não substituem
controles de acesso
administrativos,
armazenamento seguro
ou mecanismos
de proteção
contra alterações
privilegiadas.

#### 9. Preservação dos hashes

Os hashes
devem ser
mantidos
em arquivos
separados
das imagens
adquiridas.

A estrutura
pode seguir
o padrão:

```bash
DFIR-001/
|
+-- evidencias/
|
+-- aquisicoes/
|   +-- dd/
|   +-- dcfldd/
|   +-- ftk/
|
+-- hashes/
|
+-- logs/
|
+-- analises/
|
+-- relatorios/
```
A organização
facilita
a rastreabilidade
dos procedimentos
e a localização
dos registros.

#### 10. Verificação após transferência

Sempre que
uma evidência
for transferida
para outro
local de armazenamento,
seu hash
deve ser
novamente calculado.

O procedimento
pode utilizar:

```bash
sha256sum ntfs_dd.raw
```
O valor
deve ser
comparado
com o registro
original
da aquisição.

A correspondência
dos hashes
permite verificar
a integridade
da evidência
após a transferência.

#### 11. Registro de ocorrências

Qualquer anormalidade
durante a aquisição
deve ser
documentada.

Entre as ocorrências
possíveis,
destacam-se:

    
- Erros de leitura;
    
- Interrupções;
    
- Falhas de gravação;
    
- Divergências de tamanho;
    
- Divergências de hash;
    
- Problemas de armazenamento;
    
- Incompatibilidades de software;
    
- Alterações de configuração.

A documentação
deve apresentar
a natureza
da ocorrência,
seu impacto
e as medidas
adotadas.

Falhas não devem
ser omitidas
do relatório
de aquisição.

#### 12. Critérios de preservação

A preservação
das evidências
deve observar:

    
- Identificação
    inequívoca da fonte.

    
- Registro
    da procedência.

    
- Proteção
    contra alterações.

    
- Aquisição
    documentada.

    
- Verificação
    de integridade.

    
- Controle
    de acesso.

    
- Registro
    de movimentações.

    
- Armazenamento
    seguro.

    
- Separação
    entre originais
    e cópias de trabalho.

    
- Retenção
    conforme os requisitos
    aplicáveis.

A observância
desses critérios
contribui
para a confiabilidade
da investigação
e para a rastreabilidade
dos procedimentos.

% ============================================================
% ARQUIVO 6 — flag_atividade4.txt
% ============================================================

### flag\_atividade4.txt

tp2nota\small**Fundamentação documental:** 20. Os procedimentos são apresentados com base nas fontes citadas e devem ser confrontados com os registros da execução.tp2nota

O marcador
de conclusão
da atividade
corresponde
à seguinte
frase exata:

center

minipage0.90\textwidth
\centering
**Aquisição forense bit a bit executada e validada**
minipage

center

A frase
deve ser
preservada
integralmente
no arquivo
flag\_atividade4.txt,
sem alterações
de grafia
ou pontuação.

## Conclusão
tp2nota\small**Síntese:** rastreabilidade, integridade, reprodutibilidade e limites de inferência são princípios transversais às quatro atividades. 8 20 23tp2nota

O desenvolvimento do Trabalho Prático 2 permitiu
estabelecer uma visão integrada dos principais
procedimentos utilizados na computação forense
e na resposta a incidentes de segurança da
informação, demonstrando que a confiabilidade
de uma investigação digital depende tanto
das ferramentas empregadas quanto da
metodologia utilizada em sua aplicação.

Ao longo das quatro atividades, foram abordados
os fundamentos necessários à preparação do
ambiente de investigação, à interpretação
de sistemas de arquivos, à organização de
processos DFIR e à aquisição e validação
de evidências digitais.

A utilização de uma base comum de artefatos,
proveniente do repositório público
forensics-samples, permitiu
estabelecer continuidade entre as etapas
e relacionar diferentes procedimentos
a um conjunto identificável de imagens
de armazenamento.

Essa abordagem demonstrou a importância
da procedência das evidências e da
documentação das condições em que
os materiais foram obtidos e analisados.

Na primeira atividade, o estudo do Wine
evidenciou as possibilidades e limitações
da execução de aplicações Windows
em ambientes GNU/Linux.

A análise demonstrou que a compatibilidade
de uma ferramenta não deve ser avaliada
exclusivamente pela capacidade de
inicializar sua interface gráfica.

Em procedimentos forenses, é necessário
considerar também a confiabilidade
das operações de leitura, o acesso
a dispositivos físicos, o comportamento
das APIs e a preservação dos dados.

Concluiu-se que o Wine pode representar
um recurso útil para determinadas
atividades de inspeção e análise,
mas sua utilização em operações críticas
de aquisição exige validação específica.

A segunda atividade aprofundou o
conhecimento das estruturas internas
dos sistemas de arquivos FAT32,
NTFS e ext4.

O estudo demonstrou que cada sistema
utiliza mecanismos próprios para
organização dos dados, armazenamento
de metadados, alocação de espaço
e gerenciamento de arquivos excluídos.

No FAT32, a interpretação das tabelas
de alocação e das entradas de diretório
é essencial para compreender a localização
e a recuperação de arquivos.

No NTFS, a Master File Table e os
atributos associados aos registros
fornecem informações relevantes
sobre a estrutura, o estado
e o histórico dos arquivos.

No ext4, os inodes, os extents
e os mecanismos de journaling
influenciam diretamente a análise
dos metadados e a recuperação
de informações removidas.

A comparação entre esses sistemas
evidenciou que a exclusão lógica
de um arquivo não implica,
necessariamente, a eliminação
imediata de seu conteúdo físico.

Entretanto, a recuperação depende
de fatores como sobrescrita,
reutilização de metadados,
estado de alocação e mecanismos
de gerenciamento do armazenamento.

A utilização do The Sleuth Kit
demonstrou a importância de
ferramentas capazes de interpretar
estruturas forenses sem depender
exclusivamente da montagem
convencional dos sistemas de arquivos.

Na terceira atividade, a aplicação
dos conceitos de Digital Forensics
and Incident Response demonstrou
que a investigação técnica deve
integrar um processo mais amplo
de resposta a incidentes.

A organização do caso DFIR-001
permitiu relacionar as evidências
disponíveis às etapas de identificação,
contenção, erradicação, recuperação
e documentação.

O estudo evidenciou que a existência
de arquivos excluídos, isoladamente,
não permite determinar a intenção
do responsável pela operação
nem comprovar uma atividade maliciosa.

A formulação de conclusões exige
a correlação entre diferentes
fontes de evidência, a análise
dos metadados disponíveis e a
consideração de hipóteses alternativas.

A triagem de evidências demonstrou
a importância de priorizar informações
conforme sua volatilidade, relevância
e risco de perda.

A elaboração de formulários
de identificação e registros
de cadeia de custódia reforçou
a necessidade de manter a
rastreabilidade das operações
realizadas durante a investigação.

A relação entre DFIR e LGPD
também evidenciou que a resposta
a incidentes deve considerar
não apenas os aspectos técnicos,
mas também os requisitos
de proteção de dados pessoais.

A identificação de informações
afetadas, a avaliação de riscos
aos titulares e a documentação
das medidas adotadas constituem
elementos relevantes para a
governança de segurança
da informação.

Na quarta atividade, o estudo
das ferramentas GNU dd,
dcfldd e FTK Imager permitiu
compreender os fundamentos
da aquisição forense bit a bit.

A análise demonstrou que
diferentes ferramentas podem
ser utilizadas para produzir
cópias de evidências digitais,
desde que seus parâmetros,
limitações e resultados
sejam adequadamente verificados.

O GNU dd apresentou uma
abordagem direta para
cópia de dados em nível
de bytes, enquanto o dcfldd
incorporou funcionalidades
adicionais de documentação
e cálculo de hashes.

O FTK Imager foi examinado
como alternativa gráfica
para aquisição, inspeção
e verificação de imagens.

A utilização de funções
de hash criptográfico
demonstrou a importância
de verificar a correspondência
entre fontes e cópias
adquiridas.

O SHA-256 foi priorizado
como mecanismo principal
de verificação de integridade,
enquanto o MD5 foi considerado
um identificador complementar,
em razão de suas limitações
criptográficas conhecidas.

Também se verificou que
a igualdade de hashes
não comprova, isoladamente,
a autenticidade da procedência
de uma evidência.

Para estabelecer a confiabilidade
de uma investigação, é necessário
considerar a identificação
da fonte, os registros
de aquisição, as condições
de armazenamento e a
cadeia de custódia.

A integração das quatro
atividades permite compreender
que a investigação forense
digital não deve ser tratada
como uma sequência de
comandos independentes.

Trata-se de um processo
estruturado, no qual
cada procedimento deve
possuir finalidade definida,
fundamentação técnica,
registro documental
e critérios de validação.

A preparação do ambiente
influencia a confiabilidade
das ferramentas utilizadas.

O conhecimento dos sistemas
de arquivos permite interpretar
corretamente os artefatos
identificados.

A metodologia DFIR estabelece
os critérios de priorização,
resposta e documentação.

Os procedimentos de aquisição
e validação contribuem para
preservar a integridade
das evidências analisadas.

Esses elementos são
interdependentes e devem
ser considerados conjuntamente
para produzir resultados
tecnicamente defensáveis.

Outro aspecto relevante
consiste na reprodutibilidade
dos procedimentos.

A utilização de ferramentas
documentadas, comandos
identificáveis e artefatos
provenientes de repositório
público permite que as
operações sejam reproduzidas
e avaliadas independentemente.

A documentação também deve
distinguir os resultados
obtidos por execução
dos procedimentos
das interpretações
e hipóteses formuladas
durante a análise.

Essa distinção contribui
para evitar conclusões
não sustentadas
pelas evidências
e para preservar
a transparência
metodológica do trabalho.

Como limitação, destaca-se
que o conjunto de imagens
selecionado permite estudar
estruturas de armazenamento
e procedimentos de recuperação,
mas não substitui a diversidade
de fontes normalmente presentes
em uma investigação real.

Em incidentes efetivos,
podem ser necessárias
evidências adicionais,
como memória RAM,
logs de autenticação,
registros de rede,
artefatos de sistemas
em nuvem e informações
de dispositivos externos.

A ausência dessas fontes
limita a capacidade
de reconstruir integralmente
a sequência de eventos
ou atribuir responsabilidade
por determinada ação.

Ainda assim, o conjunto
de procedimentos apresentado
estabelece uma base
metodológica aplicável
ao estudo e à execução
controlada de investigações
forenses digitais.

Conclui-se, portanto,
que o principal resultado
do TP2 consiste na
compreensão da relação
entre análise técnica,
preservação de evidências,
resposta a incidentes
e responsabilidade
sobre os dados tratados.

A finalidade do trabalho
não se restringe à
utilização individual
de ferramentas forenses,
mas à construção de
um processo de investigação
coerente, documentado,
reproduzível e orientado
à integridade das evidências.

A aplicação desses princípios
constitui um fundamento
essencial para a atuação
profissional em computação
forense, resposta a incidentes,
operações de segurança
e investigação de eventos
que possam comprometer
a confidencialidade,
a integridade ou a
disponibilidade
das informações.

 

 

## Resultados verificáveis do repositório e roteiro de reprodução

tp2nota
**Natureza dos resultados.** Os fatos desta seção são retirados da documentação pública do próprio conjunto de evidências forensics-samples e de seu procedimento de geração. Os valores calculados a partir dessa documentação são identificados como *derivados*. Não são apresentados hashes, identificadores de MFT ou saídas de ferramentas como se tivessem sido executados sobre as imagens quando não houve acesso aos seus bytes. 1
tp2nota

### Resultados documentados da preparação das imagens
O autor do repositório informa que cada imagem individual contém uma partição iniciada no **setor lógico 2048**, com setores de **512 bytes**. Portanto, o deslocamento para leitura do sistema de arquivos é **1.048.576 bytes**, equivalente a 0x00100000. Esse valor é um resultado *derivado* dos parâmetros publicados: \(2048\times512=1048576\). A confirmação independente deve ser realizada por mmls na versão efetivamente obtida. 1

table[H]\centering\small
Parâmetros conhecidos e verificáveis das imagens individuais
tabularx\textwidth|p3cm|p3cm|X|\hline
**Imagem** & **Sistema de arquivos** & **Deslocamento documentado**
\hline
fs.vfat & FAT32 & Setor 2048; 1.048.576 bytes 
\hline
fs.ntfs & NTFS & Setor 2048; 1.048.576 bytes 
\hline
fs.ext4 & ext4 & Setor 2048; 1.048.576 bytes 
\hline
tabularxtable

O procedimento publicado de criação da imagem ext4 utiliza dcfldd if=/dev/zero of=fs.ext4 bs=1M count=50, seguido de particionamento, associação de dispositivo loop no deslocamento informado, formatação ext4 e inserção dos arquivos. Assim, a *imagem ext4 gerada por esse procedimento* possui **50 MiB, ou 52.428.800 bytes**, antes da compressão; esse número é derivado do comando documentado, e não de uma medição da versão baixada. 1

### Resultado documentado: exclusão deliberada de diretórios
O repositório informa que os arquivos de original-files foram inseridos nos volumes e que, posteriormente, os diretórios cujos nomes terminam em 2 foram removidos. Esse procedimento estabelece um cenário controlado de exclusão para análise de metadados e recuperação. Não equivale a evidência de ação maliciosa em um incidente real. 1

table[H]\centering\small
Arquivos de referência documentados pelo autor para teste de recuperação
tabularx\textwidth|p3cm|X|\hline
**Diretório removido** & **Exemplos de arquivos originalmente presentes**
\hline
audio2/ & deleted.mp3, deleted.ogg, deleted.wav
\hline
movie2/ & movie-hello.avi, movie-hello.mp4, movie-hello.mpeg, movie-hello.ogg
\hline
pic2/ & d-debian.jpg, d-debian.png, d-debian.ppm, d-debian.xcf
\hline
text2/ & d-text.docx, d-text.odt, d-text.pdf, test.sh
\hline
tabularxtable

### Walkthrough reproduzível para obtenção de saídas efetivas
O roteiro abaixo deriva dos comandos de preparação publicados pelo autor e da documentação de análise do The Sleuth Kit. A execução deve ocorrer no Kali Linux, e não no compilador LaTeX do Overleaf. Os comandos geram registros locais e hashes autênticos para as imagens obtidas. 17

```bash
set -euo pipefail
mkdir -p "$HOME/tp2-forense/resultado-real"
cd "$HOME/tp2-forense/forensics-samples"
git rev-parse HEAD | tee \
  "$HOME/tp2-forense/resultado-real/commit.txt"
for nome in vfat ntfs ext4; do
    xz -dk "fs.$nome.xz" 2>/dev/null || test -f "fs.$nome"
    stat -c '%n %s bytes' "fs.$nome" | tee \
      "$HOME/tp2-forense/resultado-real/tamanho_$nome.txt"
    sha256sum "fs.$nome" | tee \
      "$HOME/tp2-forense/resultado-real/sha256_$nome.txt"
    md5sum "fs.$nome" | tee \
      "$HOME/tp2-forense/resultado-real/md5_$nome.txt"
    mmls "fs.$nome" | tee \
      "$HOME/tp2-forense/resultado-real/mmls_$nome.txt"
    fsstat -o 2048 "fs.$nome" > \
      "$HOME/tp2-forense/resultado-real/fsstat_$nome.txt"
    fls -r -p -o 2048 "fs.$nome" > \
      "$HOME/tp2-forense/resultado-real/fls_$nome.txt"
    fls -r -d -p -o 2048 "fs.$nome" > \
      "$HOME/tp2-forense/resultado-real/excluidos_$nome.txt"
done
```
### Verificação real da equivalência entre cópias RAW
A cópia integral de uma fonte regular, sem erros de leitura e sem modificação concorrente, deve apresentar o mesmo tamanho e o mesmo SHA-256. O procedimento a seguir gera os valores e o resultado de comparação no ambiente em que for executado; não pressupõe antecipadamente o resultado. 128

```bash
cd "$HOME/tp2-forense/forensics-samples"
mkdir -p "$HOME/tp2-forense/resultado-real/aquisicoes"
dd if=fs.ntfs \
  of="$HOME/tp2-forense/resultado-real/aquisicoes/ntfs_dd.raw" \
  bs=4M iflag=fullblock status=progress
sha256sum fs.ntfs \
  "$HOME/tp2-forense/resultado-real/aquisicoes/ntfs_dd.raw" \
  | tee "$HOME/tp2-forense/resultado-real/comparacao_dd.sha256"
cmp -s fs.ntfs \
  "$HOME/tp2-forense/resultado-real/aquisicoes/ntfs_dd.raw"
echo "codigo_de_saida_cmp=$?"
```
tp2nota
**Interpretação.** O valor codigo\_de\_saida\_cmp=0 indica equivalência byte a byte. Hashes diferentes ou código não nulo exigem investigação. Os arquivos do repositório são imagens didáticas, não evidências coletadas de um equipamento institucional real. 1
tp2nota

## Referências Bibliográficas

% ============================================================
% REPOSITÓRIO PRINCIPAL E ARTEFATOS
% ============================================================

- tpbib1MOTA FILHO, João Eriberto.
**Forensics Samples: amostras para estudos
de computação forense**.
GitHub. Disponível em:
<https://github.com/eribertomota/forensics-samples>.
Acesso em: 8 nov. 2026.

% ============================================================
% KALI LINUX E WINE
% ============================================================

- tpbib2OFFENSIVE SECURITY.
**Kali Linux Documentation**.
Documentação oficial do Kali Linux.
Disponível em:
<https://www.kali.org/docs/>.
Acesso em: 8 nov. 2026.

- tpbib3OFFENSIVE SECURITY.
**Kali Linux Tools**.
Catálogo oficial de ferramentas
disponíveis no Kali Linux.
Disponível em:
<https://www.kali.org/tools/>.
Acesso em: 8 nov. 2026.

- tpbib4WINEHQ.
**WineHQ: Run Windows Applications
on Linux, BSD, Solaris and macOS**.
Documentação oficial do Wine.
Disponível em:
<https://www.winehq.org/>.
Acesso em: 8 nov. 2026.

- tpbib5WINEHQ.
**Wine User's Guide**.
Documentação de utilização e configuração
do ambiente de compatibilidade Wine.
Disponível em:
<https://wiki.winehq.org/Wine_User%27s_Guide>.
Acesso em: 8 nov. 2026.

- tpbib6WINEHQ.
**Wine Developer's Guide**.
Documentação sobre arquitetura,
implementação e compatibilidade.
Disponível em:
<https://wiki.winehq.org/Developer%27s_Guide>.
Acesso em: 8 nov. 2026.

% ============================================================
% SISTEMAS DE ARQUIVOS E ANÁLISE FORENSE
% ============================================================

- tpbib7CARRIER, Brian.
**File System Forensic Analysis**.
Boston: Addison-Wesley Professional, 2005.

- tpbib8CASEY, Eoghan.
**Digital Evidence and Computer Crime:
Forensic Science, Computers, and the Internet**.
3. ed. Waltham: Academic Press, 2011.

- tpbib9THE SLEUTH KIT.
**The Sleuth Kit: Open Source Digital
Forensics Tools**.
Documentação oficial.
Disponível em:
<https://www.sleuthkit.org/sleuthkit/>.
Acesso em: 8 nov. 2026.

- tpbib10THE SLEUTH KIT.
**The Sleuth Kit Manual Pages**.
Documentação dos comandos mmls,
fsstat, fls, istat, icat e outros.
Disponível em:
<https://www.sleuthkit.org/sleuthkit/man/>.
Acesso em: 8 nov. 2026.

- tpbib11AUTOPSY.
**Autopsy Digital Forensics Platform**.
Plataforma de investigação forense digital.
Disponível em:
<https://www.autopsy.com/>.
Acesso em: 8 nov. 2026.

- tpbib12MICROSOFT.
**NTFS Technical Reference**.
Documentação técnica do sistema
de arquivos NTFS.
Microsoft Learn.
Disponível em:
<https://learn.microsoft.com/en-us/windows/win32/fileio/ntfs-technical-reference>.
Acesso em: 8 nov. 2026.

- tpbib13MICROSOFT.
**File Streams**.
Documentação sobre fluxos de dados
em sistemas de arquivos Windows.
Microsoft Learn.
Disponível em:
<https://learn.microsoft.com/en-us/windows/win32/fileio/file-streams>.
Acesso em: 8 nov. 2026.

- tpbib14LINUX KERNEL DOCUMENTATION.
**ext4 Data Structures and Algorithms**.
Documentação oficial do sistema
de arquivos ext4.
Disponível em:
<https://www.kernel.org/doc/html/latest/filesystems/ext4/index.html>.
Acesso em: 8 nov. 2026.

- tpbib15LINUX KERNEL DOCUMENTATION.
**ext4 Super Block**.
Documentação da estrutura
do superbloco ext4.
Disponível em:
<https://www.kernel.org/doc/html/latest/filesystems/ext4/super.html>.
Acesso em: 8 nov. 2026.

- tpbib16LINUX KERNEL DOCUMENTATION.
**ext4 Inodes**.
Documentação dos inodes
do sistema de arquivos ext4.
Disponível em:
<https://www.kernel.org/doc/html/latest/filesystems/ext4/inodes.html>.
Acesso em: 8 nov. 2026.

- tpbib17LINUX KERNEL DOCUMENTATION.
**ext4 Journal**.
Documentação dos mecanismos
de journaling do ext4.
Disponível em:
<https://www.kernel.org/doc/html/latest/filesystems/ext4/journal.html>.
Acesso em: 8 nov. 2026.

% ============================================================
% DFIR, RESPOSTA A INCIDENTES E INVESTIGAÇÃO
% ============================================================

- tpbib18NATIONAL INSTITUTE OF STANDARDS
AND TECHNOLOGY (NIST).
**Computer Security Incident Handling Guide**.
Special Publication 800-61, Revision 2.
Gaithersburg: NIST, 2012.
Disponível em:
<https://doi.org/10.6028/NIST.SP.800-61r2>.
Acesso em: 8 nov. 2026.

- tpbib19NATIONAL INSTITUTE OF STANDARDS
AND TECHNOLOGY (NIST).
**Incident Response Recommendations
and Considerations for Cybersecurity
Risk Management: A CSF 2.0 Community Profile**.
Special Publication 800-61, Revision 3.
Gaithersburg: NIST, 2025.
Disponível em:
<https://doi.org/10.6028/NIST.SP.800-61r3>.
Acesso em: 8 nov. 2026.

- tpbib20NATIONAL INSTITUTE OF STANDARDS
AND TECHNOLOGY (NIST).
**Guide to Integrating Forensic Techniques
into Incident Response**.
Special Publication 800-86.
Gaithersburg: NIST, 2006.
Disponível em:
<https://doi.org/10.6028/NIST.SP.800-86>.
Acesso em: 8 nov. 2026.

- tpbib21NATIONAL INSTITUTE OF STANDARDS
AND TECHNOLOGY (NIST).
**The NIST Cybersecurity Framework
(CSF) 2.0**.
NIST Cybersecurity White Paper 29.
Gaithersburg: NIST, 2024.
Disponível em:
<https://doi.org/10.6028/NIST.CSWP.29>.
Acesso em: 8 nov. 2026.

- tpbib22INTERNATIONAL ORGANIZATION
FOR STANDARDIZATION (ISO).
**ISO/IEC 27035-1:2023:
Information Security, Cybersecurity and
Privacy Protection -- Managing Information
Security Incidents -- Part 1: Principles
and Process**.
Geneva: ISO, 2023.
Disponível em:
<https://www.iso.org/standard/78973.html>.

- tpbib23INTERNATIONAL ORGANIZATION
FOR STANDARDIZATION (ISO).
**ISO/IEC 27037:2012:
Information Technology -- Security Techniques --
Guidelines for Identification, Collection,
Acquisition and Preservation of Digital Evidence**.
Geneva: ISO, 2012.

- tpbib24INTERNATIONAL ORGANIZATION
FOR STANDARDIZATION (ISO).
**ISO/IEC 27042:2015:
Information Technology -- Security Techniques --
Guidelines for the Analysis and Interpretation
of Digital Evidence**.
Geneva: ISO, 2015.

- tpbib25MITRE.
**MITRE ATT\&CK Framework**.
Base de conhecimento sobre táticas,
técnicas e procedimentos adversários.
Disponível em:
<https://attack.mitre.org/>.
Acesso em: 8 nov. 2026.

- tpbib26MANDIANT.
**Mandiant Incident Response**.
Materiais e recursos sobre investigação
e resposta a incidentes.
Disponível em:
<https://www.mandiant.com/>.
Acesso em: 8 nov. 2026.

% ============================================================
% AQUISIÇÃO FORENSE E VERIFICAÇÃO DE INTEGRIDADE
% ============================================================

- tpbib27FREE SOFTWARE FOUNDATION.
**GNU Coreutils Manual: dd Invocation**.
Documentação oficial do comando dd.
Disponível em:
<https://www.gnu.org/software/coreutils/manual/html_node/dd-invocation.html>.
Acesso em: 8 nov. 2026.

- tpbib28OFFENSIVE SECURITY.
**dcfldd**.
Documentação da ferramenta
de aquisição forense dcfldd
no Kali Linux.
Disponível em:
<https://www.kali.org/tools/dcfldd/>.
Acesso em: 8 nov. 2026.

- tpbib29EXTERRO.
**FTK Imager**.
Ferramenta de aquisição,
inspeção e verificação
de evidências digitais.
Disponível em:
<https://www.exterro.com/digital-forensics-software/ftk-imager>.
Acesso em: 8 nov. 2026.

- tpbib30MIT LIBRARIES.
**FTK Imager: Digital Forensics Workflow**.
Documentação de procedimentos
de aquisição e verificação
de imagens forenses.
Disponível em:
<https://wikis.mit.edu/confluence/display/ARCHIVESPROCESSING/FTKImager>.
Acesso em: 8 nov. 2026.

- tpbib31NATIONAL INSTITUTE OF STANDARDS
AND TECHNOLOGY (NIST).
**Secure Hash Standard (SHS)**.
Federal Information Processing
Standards Publication 180-4.
Gaithersburg: NIST, 2015.
Disponível em:
<https://doi.org/10.6028/NIST.FIPS.180-4>.
Acesso em: 8 nov. 2026.

- tpbib32NATIONAL INSTITUTE OF STANDARDS
AND TECHNOLOGY (NIST).
**Digital Forensics**.
Computer Forensics Tool Testing Program.
Disponível em:
<https://www.nist.gov/itl/ssd/software-quality-group/computer-forensics-tool-testing-program-cftt>.
Acesso em: 8 nov. 2026.

% ============================================================
% LGPD E LEGISLAÇÃO BRASILEIRA
% ============================================================

- tpbib33BRASIL.
**Lei nº 13.709, de 14 de agosto de 2018**.
Lei Geral de Proteção de Dados Pessoais (LGPD).
Diário Oficial da União, Brasília, DF, 2018.
Disponível em:
<https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm>.
Acesso em: 8 nov. 2026.

- tpbib34BRASIL.
**Decreto-Lei nº 3.689,
de 3 de outubro de 1941**.
Código de Processo Penal.
Artigos 158-A a 158-F:
cadeia de custódia.
Disponível em:
<https://www.planalto.gov.br/ccivil_03/decreto-lei/del3689.htm>.
Acesso em: 8 nov. 2026.

- tpbib35BRASIL.
**Lei nº 13.964,
de 24 de dezembro de 2019**.
Aperfeiçoa a legislação penal
e processual penal, incluindo
disposições sobre cadeia de custódia.
Disponível em:
<https://www.planalto.gov.br/ccivil_03/_ato2019-2022/2019/lei/l13964.htm>.
Acesso em: 8 nov. 2026.

- tpbib36AUTORIDADE NACIONAL
DE PROTEÇÃO DE DADOS (ANPD).
**Resolução CD/ANPD nº 15,
de 24 de abril de 2024**.
Aprova o Regulamento de Comunicação
de Incidente de Segurança.
Brasília: ANPD, 2024.
Disponível em:
<https://www.gov.br/anpd/pt-br>.
Acesso em: 8 nov. 2026.

- tpbib37AUTORIDADE NACIONAL
DE PROTEÇÃO DE DADOS (ANPD).
**Comunicação de Incidente de Segurança**.
Orientações institucionais
sobre comunicação de incidentes
envolvendo dados pessoais.
Disponível em:
<https://www.gov.br/anpd/pt-br>.
Acesso em: 8 nov. 2026.

## figuras/A4_03_custodia.pdf

Identificação EV-001
Origem e revisão Git
Aquisição e responsável
Hash, data e hora
Armazenamento e acessos
Transferências e revalidação


## figuras/A4_03_custodia.dot

digraph G {
graph [rankdir=TB,bgcolor="white",pad="0.25",nodesep="0.22",ranksep="0.30",fontname="DejaVu Sans"];
node [shape=box,style="rounded,filled",color="#365FA0",fillcolor="#F2F7FA",fontname="DejaVu Sans",fontsize=12,penwidth=1.4,margin="0.20,0.13"];
edge [color="#365FA0",penwidth=1.8,arrowsize=0.72];
n0 [label="Identificação EV-001",shape=box,fillcolor="#365FA0",fontcolor="white"];
n1 [label="Origem e revisão Git",shape=box,fillcolor="#F2F7FA",fontcolor="#233044"];
n0 -> n1;
n2 [label="Aquisição e responsável",shape=box,fillcolor="#F2F7FA",fontcolor="#233044"];
n1 -> n2;
n3 [label="Hash, data e hora",shape=box,fillcolor="#F2F7FA",fontcolor="#233044"];
n2 -> n3;
n4 [label="Armazenamento e acessos",shape=box,fillcolor="#F2F7FA",fontcolor="#233044"];
n3 -> n4;
n5 [label="Transferências e revalidação",shape=box,fillcolor="#365FA0",fontcolor="white"];
n4 -> n5;
}

## figuras/A4_02_hashes.pdf

SHA-256 da fonte
SHA-256 da cópia
Comparação dos valores
IGUAIS: integridade verificada
DIFERENTES: investigar falha
Preservar relatório de validação


## figuras/A4_02_hashes.dot

digraph G {
graph [rankdir=TB,bgcolor="white",pad="0.25",nodesep="0.22",ranksep="0.30",fontname="DejaVu Sans"];
node [shape=box,style="rounded,filled",color="#9A6435",fillcolor="#F2F7FA",fontname="DejaVu Sans",fontsize=12,penwidth=1.4,margin="0.20,0.13"];
edge [color="#9A6435",penwidth=1.8,arrowsize=0.72];
n0 [label="SHA-256 da fonte",shape=box,fillcolor="#9A6435",fontcolor="white"];
n1 [label="SHA-256 da cópia",shape=box,fillcolor="#F2F7FA",fontcolor="#233044"];
n0 -> n1;
n2 [label="Comparação dos valores",shape=diamond,fillcolor="#F2F7FA",fontcolor="#233044"];
n1 -> n2;
n3 [label="IGUAIS: integridade verificada",shape=box,fillcolor="#F2F7FA",fontcolor="#233044"];
n2 -> n3;
n4 [label="DIFERENTES: investigar falha",shape=box,fillcolor="#F2F7FA",fontcolor="#233044"];
n3 -> n4;
n5 [label="Preservar relatório de validação",shape=box,fillcolor="#9A6435",fontcolor="white"];
n4 -> n5;
}

## figuras/A4_01_aquisicao.pdf

Fonte pública preservada
Registrar versão e hash
dd / dcfldd / FTK Imager
Imagem RAW de trabalho
Verificar tamanho e SHA-256
Registrar cadeia de custódia


## figuras/A4_01_aquisicao.dot

digraph G {
graph [rankdir=TB,bgcolor="white",pad="0.25",nodesep="0.22",ranksep="0.30",fontname="DejaVu Sans"];
node [shape=box,style="rounded,filled",color="#365FA0",fillcolor="#F2F7FA",fontname="DejaVu Sans",fontsize=12,penwidth=1.4,margin="0.20,0.13"];
edge [color="#365FA0",penwidth=1.8,arrowsize=0.72];
n0 [label="Fonte pública preservada",shape=box,fillcolor="#365FA0",fontcolor="white"];
n1 [label="Registrar versão e hash",shape=box,fillcolor="#F2F7FA",fontcolor="#233044"];
n0 -> n1;
n2 [label="dd / dcfldd / FTK Imager",shape=box,fillcolor="#F2F7FA",fontcolor="#233044"];
n1 -> n2;
n3 [label="Imagem RAW de trabalho",shape=box,fillcolor="#F2F7FA",fontcolor="#233044"];
n2 -> n3;
n4 [label="Verificar tamanho e SHA-256",shape=box,fillcolor="#F2F7FA",fontcolor="#233044"];
n3 -> n4;
n5 [label="Registrar cadeia de custódia",shape=box,fillcolor="#365FA0",fontcolor="white"];
n4 -> n5;
}

## figuras/A3_03_lgpd.pdf

Identificar evento
Há dados pessoais envolvidos?
Avaliar risco ou dano relevante
Preservar evidências e conter
Controlador avalia comunicação
Registrar decisões e medidas


## figuras/A3_03_lgpd.dot

digraph G {
graph [rankdir=TB,bgcolor="white",pad="0.25",nodesep="0.22",ranksep="0.30",fontname="DejaVu Sans"];
node [shape=box,style="rounded,filled",color="#9A6435",fillcolor="#F2F7FA",fontname="DejaVu Sans",fontsize=12,penwidth=1.4,margin="0.20,0.13"];
edge [color="#9A6435",penwidth=1.8,arrowsize=0.72];
n0 [label="Identificar evento",shape=box,fillcolor="#9A6435",fontcolor="white"];
n1 [label="Há dados pessoais envolvidos?",shape=diamond,fillcolor="#F2F7FA",fontcolor="#233044"];
n0 -> n1;
n2 [label="Avaliar risco ou dano relevante",shape=box,fillcolor="#F2F7FA",fontcolor="#233044"];
n1 -> n2;
n3 [label="Preservar evidências e conter",shape=box,fillcolor="#F2F7FA",fontcolor="#233044"];
n2 -> n3;
n4 [label="Controlador avalia comunicação",shape=box,fillcolor="#F2F7FA",fontcolor="#233044"];
n3 -> n4;
n5 [label="Registrar decisões e medidas",shape=box,fillcolor="#9A6435",fontcolor="white"];
n4 -> n5;
}

## figuras/A3_02_triagem.pdf

Alerta / relato de incidente
Avaliar volatilidade
Memória, sessões e conexões
Logs e eventos
Imagens FAT32 / NTFS / ext4
Correlacionar e registrar


## figuras/A3_02_triagem.dot

digraph G {
graph [rankdir=TB,bgcolor="white",pad="0.25",nodesep="0.22",ranksep="0.30",fontname="DejaVu Sans"];
node [shape=box,style="rounded,filled",color="#197A6B",fillcolor="#F2F7FA",fontname="DejaVu Sans",fontsize=12,penwidth=1.4,margin="0.20,0.13"];
edge [color="#197A6B",penwidth=1.8,arrowsize=0.72];
n0 [label="Alerta / relato de incidente",shape=box,fillcolor="#197A6B",fontcolor="white"];
n1 [label="Avaliar volatilidade",shape=box,fillcolor="#F2F7FA",fontcolor="#233044"];
n0 -> n1;
n2 [label="Memória, sessões e conexões",shape=box,fillcolor="#F2F7FA",fontcolor="#233044"];
n1 -> n2;
n3 [label="Logs e eventos",shape=box,fillcolor="#F2F7FA",fontcolor="#233044"];
n2 -> n3;
n4 [label="Imagens FAT32 / NTFS / ext4",shape=box,fillcolor="#F2F7FA",fontcolor="#233044"];
n3 -> n4;
n5 [label="Correlacionar e registrar",shape=box,fillcolor="#197A6B",fontcolor="white"];
n4 -> n5;
}

## figuras/A3_01_ciclo_dfir.pdf

Preparação
Identificação e análise
Contenção
Erradicação
Recuperação
Lições aprendidas


## figuras/A3_01_ciclo_dfir.dot

digraph G {
graph [rankdir=TB,bgcolor="white",pad="0.25",nodesep="0.22",ranksep="0.30",fontname="DejaVu Sans"];
node [shape=box,style="rounded,filled",color="#197A6B",fillcolor="#F2F7FA",fontname="DejaVu Sans",fontsize=12,penwidth=1.4,margin="0.20,0.13"];
edge [color="#197A6B",penwidth=1.8,arrowsize=0.72];
n0 [label="Preparação",shape=box,fillcolor="#197A6B",fontcolor="white"];
n1 [label="Identificação e análise",shape=box,fillcolor="#F2F7FA",fontcolor="#233044"];
n0 -> n1;
n2 [label="Contenção",shape=box,fillcolor="#F2F7FA",fontcolor="#233044"];
n1 -> n2;
n3 [label="Erradicação",shape=box,fillcolor="#F2F7FA",fontcolor="#233044"];
n2 -> n3;
n4 [label="Recuperação",shape=box,fillcolor="#F2F7FA",fontcolor="#233044"];
n3 -> n4;
n5 [label="Lições aprendidas",shape=box,fillcolor="#197A6B",fontcolor="white"];
n4 -> n5;
}

## figuras/A2_03_ext4.pdf

Imagem fs.ext4
Superbloco
Grupos de blocos
Inodes e extents
Journal e estado de alocação
Possibilidade de recuperação


## figuras/A2_03_ext4.dot

digraph G {
graph [rankdir=TB,bgcolor="white",pad="0.25",nodesep="0.22",ranksep="0.30",fontname="DejaVu Sans"];
node [shape=box,style="rounded,filled",color="#6657A4",fillcolor="#F2F7FA",fontname="DejaVu Sans",fontsize=12,penwidth=1.4,margin="0.20,0.13"];
edge [color="#6657A4",penwidth=1.8,arrowsize=0.72];
n0 [label="Imagem fs.ext4",shape=box,fillcolor="#6657A4",fontcolor="white"];
n1 [label="Superbloco",shape=box,fillcolor="#F2F7FA",fontcolor="#233044"];
n0 -> n1;
n2 [label="Grupos de blocos",shape=box,fillcolor="#F2F7FA",fontcolor="#233044"];
n1 -> n2;
n3 [label="Inodes e extents",shape=box,fillcolor="#F2F7FA",fontcolor="#233044"];
n2 -> n3;
n4 [label="Journal e estado de alocação",shape=box,fillcolor="#F2F7FA",fontcolor="#233044"];
n3 -> n4;
n5 [label="Possibilidade de recuperação",shape=box,fillcolor="#6657A4",fontcolor="white"];
n4 -> n5;
}

## figuras/A2_02_ntfs.pdf

Imagem fs.ntfs
Partição NTFS
MFT: registro do arquivo
Atributos $STANDARD_INFORMATION / $FILE_NAME
$DATA e ADS
Metadados e recuperação


## figuras/A2_02_ntfs.dot

digraph G {
graph [rankdir=TB,bgcolor="white",pad="0.25",nodesep="0.22",ranksep="0.30",fontname="DejaVu Sans"];
node [shape=box,style="rounded,filled",color="#3156A0",fillcolor="#F2F7FA",fontname="DejaVu Sans",fontsize=12,penwidth=1.4,margin="0.20,0.13"];
edge [color="#3156A0",penwidth=1.8,arrowsize=0.72];
n0 [label="Imagem fs.ntfs",shape=box,fillcolor="#3156A0",fontcolor="white"];
n1 [label="Partição NTFS",shape=box,fillcolor="#F2F7FA",fontcolor="#233044"];
n0 -> n1;
n2 [label="MFT: registro do arquivo",shape=box,fillcolor="#F2F7FA",fontcolor="#233044"];
n1 -> n2;
n3 [label="Atributos $STANDARD_INFORMATION / $FILE_NAME",shape=box,fillcolor="#F2F7FA",fontcolor="#233044"];
n2 -> n3;
n4 [label="$DATA e ADS",shape=box,fillcolor="#F2F7FA",fontcolor="#233044"];
n3 -> n4;
n5 [label="Metadados e recuperação",shape=box,fillcolor="#3156A0",fontcolor="white"];
n4 -> n5;
}

## figuras/A2_01_fat32.pdf

Imagem fs.vfat
MBR e setor de boot
BPB e parâmetros do volume
Tabela FAT: cadeia de clusters
Entradas de diretório
Arquivo ou vestígio excluído


## figuras/A2_01_fat32.dot

digraph G {
graph [rankdir=TB,bgcolor="white",pad="0.25",nodesep="0.22",ranksep="0.30",fontname="DejaVu Sans"];
node [shape=box,style="rounded,filled",color="#177E89",fillcolor="#F2F7FA",fontname="DejaVu Sans",fontsize=12,penwidth=1.4,margin="0.20,0.13"];
edge [color="#177E89",penwidth=1.8,arrowsize=0.72];
n0 [label="Imagem fs.vfat",shape=box,fillcolor="#177E89",fontcolor="white"];
n1 [label="MBR e setor de boot",shape=box,fillcolor="#F2F7FA",fontcolor="#233044"];
n0 -> n1;
n2 [label="BPB e parâmetros do volume",shape=box,fillcolor="#F2F7FA",fontcolor="#233044"];
n1 -> n2;
n3 [label="Tabela FAT: cadeia de clusters",shape=box,fillcolor="#F2F7FA",fontcolor="#233044"];
n2 -> n3;
n4 [label="Entradas de diretório",shape=box,fillcolor="#F2F7FA",fontcolor="#233044"];
n3 -> n4;
n5 [label="Arquivo ou vestígio excluído",shape=box,fillcolor="#177E89",fontcolor="white"];
n4 -> n5;
}

## figuras/A1_03_confiabilidade.pdf

Ferramenta forense
Requer driver ou acesso físico?
SIM: Windows nativo validado
NÃO: testar Wine
Comparar resultados e hashes
Registrar limitações


## figuras/A1_03_confiabilidade.dot

digraph G {
graph [rankdir=TB,bgcolor="white",pad="0.25",nodesep="0.22",ranksep="0.30",fontname="DejaVu Sans"];
node [shape=box,style="rounded,filled",color="#9A6435",fillcolor="#F2F7FA",fontname="DejaVu Sans",fontsize=12,penwidth=1.4,margin="0.20,0.13"];
edge [color="#9A6435",penwidth=1.8,arrowsize=0.72];
n0 [label="Ferramenta forense",shape=box,fillcolor="#9A6435",fontcolor="white"];
n1 [label="Requer driver ou acesso físico?",shape=diamond,fillcolor="#F2F7FA",fontcolor="#233044"];
n0 -> n1;
n2 [label="SIM: Windows nativo validado",shape=box,fillcolor="#F2F7FA",fontcolor="#233044"];
n1 -> n2;
n3 [label="NÃO: testar Wine",shape=box,fillcolor="#F2F7FA",fontcolor="#233044"];
n2 -> n3;
n4 [label="Comparar resultados e hashes",shape=box,fillcolor="#F2F7FA",fontcolor="#233044"];
n3 -> n4;
n5 [label="Registrar limitações",shape=box,fillcolor="#9A6435",fontcolor="white"];
n4 -> n5;
}

## figuras/A1_02_fluxo_analise.pdf

Imagem NTFS pública
Registrar SHA-256
Cópia de trabalho
Ferramenta Windows no Wine
Inspecionar bytes e metadados
Conferir hash final


## figuras/A1_02_fluxo_analise.dot

digraph G {
graph [rankdir=TB,bgcolor="white",pad="0.25",nodesep="0.22",ranksep="0.30",fontname="DejaVu Sans"];
node [shape=box,style="rounded,filled",color="#117C83",fillcolor="#F2F7FA",fontname="DejaVu Sans",fontsize=12,penwidth=1.4,margin="0.20,0.13"];
edge [color="#117C83",penwidth=1.8,arrowsize=0.72];
n0 [label="Imagem NTFS pública",shape=box,fillcolor="#117C83",fontcolor="white"];
n1 [label="Registrar SHA-256",shape=box,fillcolor="#F2F7FA",fontcolor="#233044"];
n0 -> n1;
n2 [label="Cópia de trabalho",shape=box,fillcolor="#F2F7FA",fontcolor="#233044"];
n1 -> n2;
n3 [label="Ferramenta Windows no Wine",shape=box,fillcolor="#F2F7FA",fontcolor="#233044"];
n2 -> n3;
n4 [label="Inspecionar bytes e metadados",shape=box,fillcolor="#F2F7FA",fontcolor="#233044"];
n3 -> n4;
n5 [label="Conferir hash final",shape=box,fillcolor="#117C83",fontcolor="white"];
n4 -> n5;
}

## figuras/A1_01_ambiente_wine.pdf

Kali Linux
Verificar arquitetura
Instalar Wine + dependências
Criar prefixo isolado
Validar winecfg

## PDFs convertidos

- [[20 - Forense digital/Trabalhos acadêmicos/Forense computacional/TP2 - Materiais/PDF - TP2 - A1.01 - Ambiente Wine|A1_01_ambiente_wine]] — 1 páginas
- [[20 - Forense digital/Trabalhos acadêmicos/Forense computacional/TP2 - Materiais/PDF - TP2 - A1.02 - Fluxo de análise|A1_02_fluxo_analise]] — 1 páginas
- [[20 - Forense digital/Trabalhos acadêmicos/Forense computacional/TP2 - Materiais/PDF - TP2 - A1.03 - Confiabilidade|A1_03_confiabilidade]] — 1 páginas
- [[20 - Forense digital/Trabalhos acadêmicos/Forense computacional/TP2 - Materiais/PDF - TP2 - A2.01 - FAT32|A2_01_fat32]] — 1 páginas
- [[20 - Forense digital/Trabalhos acadêmicos/Forense computacional/TP2 - Materiais/PDF - TP2 - A2.02 - NTFS|A2_02_ntfs]] — 1 páginas
- [[20 - Forense digital/Trabalhos acadêmicos/Forense computacional/TP2 - Materiais/PDF - TP2 - A2.03 - ext4|A2_03_ext4]] — 1 páginas
- [[20 - Forense digital/Trabalhos acadêmicos/Forense computacional/TP2 - Materiais/PDF - TP2 - A3.01 - Ciclo DFIR|A3_01_ciclo_dfir]] — 1 páginas
- [[20 - Forense digital/Trabalhos acadêmicos/Forense computacional/TP2 - Materiais/PDF - TP2 - A3.02 - Triagem|A3_02_triagem]] — 1 páginas
- [[20 - Forense digital/Trabalhos acadêmicos/Forense computacional/TP2 - Materiais/PDF - TP2 - A3.03 - LGPD|A3_03_lgpd]] — 1 páginas
- [[20 - Forense digital/Trabalhos acadêmicos/Forense computacional/TP2 - Materiais/PDF - TP2 - A4.01 - Aquisição|A4_01_aquisicao]] — 1 páginas
- [[20 - Forense digital/Trabalhos acadêmicos/Forense computacional/TP2 - Materiais/PDF - TP2 - A4.02 - Hashes|A4_02_hashes]] — 1 páginas
- [[20 - Forense digital/Trabalhos acadêmicos/Forense computacional/TP2 - Materiais/PDF - TP2 - A4.03 - Cadeia de custódia|A4_03_custodia]] — 1 páginas
