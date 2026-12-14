---
tipo: mapa-mental
representa: 20 - Forense digital/Trabalhos acadêmicos/Forense computacional/TP2 - Sistemas de arquivos e aquisição forense.md
origem_mapa: manual
tipo_mapa: trabalho
tags:
- area/forense-digital
- tipo/mapa-mental
- estudo/mapa-trabalho
- tema/forense
- tema/sistemas-de-arquivos
cobertura_conteudo: a_revisar
responsavel: gds_area_20
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Confirmar se esta nota deve ser um mapa conceitual ou um índice do trabalho; os títulos listados ainda precisam de relações entre conceitos e propósito pedagógico.
papel_estudo: mapa-trabalho
disciplina: Forense computacional
etapa: TP2
pratica_relacionada: gds-20-2192d34248
areas_relacionadas:
- area/sistemas-e-endpoints
areas_importadas:
- area/resposta-a-incidentes
areas_de_origem:
- 03 - Sistemas e endpoints
area_principal: 20 - Forense digital
ordem_etapa: 20
---
# Mapa mental - TP2 - Sistemas de arquivos e aquisição forense

[[00 - Início e mapas/Faculdade/Disciplina - Forense computacional|Forense computacional]]  ·  [[20 - Forense digital/Trabalhos acadêmicos/Forense computacional/TP2 - Sistemas de arquivos e aquisição forense|Trabalho completo]]

## Nota completa
- [[20 - Forense digital/Trabalhos acadêmicos/Forense computacional/TP2 - Sistemas de arquivos e aquisição forense|Abrir trabalho]]
## Pasta principal
- [[Mapa - Forense digital]]
## Mapas relacionados
## Arquivos
## figuras/A1_01_ambiente_wine.dot
## main.tex
## Introdução
## Organização metodológica do trabalho
## Finalidade e integração das atividades
## Wine no Kali Linux
## wine\_instalacao.txt
## 1. Identificação do ambiente
## 2. Atualização do gerenciador de pacotes
## 3. Habilitação de suporte multiarch
## 4. Instalação do Wine
## 5. Verificação da instalação
## 6. Criação de um prefix forense
## 7. Configuração de segurança
## 8. Seleção do repositório forense
## 9. Obtenção do repositório
## 10. Identificação das evidências
## 11. Preparação das imagens
## 12. Registro de integridade
## 13. Identificação das partições
## 14. Registro consolidado
## wine\_ferramenta\_forense.txt
## 1. Ferramenta selecionada
## 2. Preparação dos diretórios
## 3. Seleção da evidência
## 4. Preparação da cópia de trabalho
## 5. Restrição de escrita
## 6. Execução da ferramenta via Wine
## 7. Análise da estrutura MBR
## 8. Localização do setor NTFS
## 9. Identificação da assinatura NTFS
## 10. Exame do BIOS Parameter Block
## 11. Validação com The Sleuth Kit
## 12. Análise complementar de arquivo gráfico
## 13. Registro dos procedimentos
## 14. Verificação final da integridade
## wine\_limitacoes.txt
## 1. Avaliação das limitações
## 2. Acesso a dispositivos físicos
## 3. Compatibilidade de APIs
## 4. Representação dos sistemas de arquivos
## 5. Riscos de alteração de evidências
## 6. Limitações de interpretação
## 7. Matriz de riscos
## 8. Limitações específicas do procedimento
## wine\_vs\_windows\_nativo.txt
## 1. Critérios de comparação
## 2. Execução nativa no Windows
## 3. Execução pelo Wine
## 4. Comparação técnica
## 5. Validação cruzada com ferramentas nativas
## 6. Procedimento de comparação
## 7. Confiabilidade da inspeção hexadecimal
## 8. Recomendação técnica
## flag\_atividade1.txt
## Análise de Sistemas de Arquivos
## fat\_analise.txt
## 1. Fundamentação do FAT32
## 2. Identificação da imagem FAT32
## 3. Registro de integridade
## 4. Identificação das partições
## 5. Análise do setor de inicialização
## 6. Organização das regiões FAT32
## 7. Análise com fsstat
## 8. Análise das entradas de diretório
## 9. Identificação de arquivos excluídos
## 10. Interpretação forense
## ntfs\_mft\_analise.txt
## 1. Fundamentação do NTFS
## 2. Preparação da imagem NTFS
## 3. Identificação da partição
## 4. Estrutura da Master File Table
## 5. Atributos da MFT
## 6. Identificação dos metadados NTFS
## 7. Listagem de arquivos e diretórios
## 8. Análise de registros da MFT
## 9. Análise de timestamps
## 10. Alternate Data Streams
## 11. Identificação de fluxos NTFS
## 12. Análise de arquivos excluídos
## 13. Recuperação por identificador
## ext4\_inodes\_analise.txt
## 1. Fundamentação do ext4
## 2. Preparação da imagem ext4
## 3. Identificação da partição
## 4. Estrutura do superbloco
## 5. Validação do superbloco
## 6. Organização dos grupos de blocos
## 7. Estrutura dos inodes
## 8. Identificação dos inodes
## 9. Interpretação dos timestamps
## 10. Estruturas de extensão
## 11. Análise do journal
## 12. Identificação do journal
## 13. Identificação de arquivos excluídos
## 14. Recuperação de conteúdo
## exclusao\_dados\_recuperacao.txt
## 1. Conceito de exclusão lógica
## 2. Exclusão no FAT32
## 3. Exclusão no NTFS
## 4. Exclusão no ext4
## 5. Comparativo dos mecanismos
## 6. Influência da sobrescrita
## 7. Influência do TRIM
## 8. Estratégias de recuperação
## 9. File carving
## 10. Aplicação ao repositório
## analise\_filesystem\_ferramenta.txt
## 1. Ferramenta selecionada
## 2. Instalação
## 3. Metodologia de análise
## 4. Identificação das partições
## 5. Identificação dos sistemas de arquivos
## 6. Listagem de arquivos
## 7. Identificação de arquivos excluídos
## 8. Análise de metadados
## 9. Extração de arquivos
## 10. Verificação do arquivo recuperado
## 11. Análise de espaço não alocado
## 12. Construção de linha do tempo
## 13. Registro automatizado das análises
## 14. Critérios de validação
## flag\_atividade2.txt
## Frameworks DFIR e Resposta a Incidentes
## dfir\_fases.txt
## 1. Fundamentação do framework DFIR
## 2. Preparação
## 3. Identificação
## 4. Contenção
## 5. Erradicação
## 6. Recuperação
## 7. Lições aprendidas
## 8. Matriz das fases DFIR
## plano\_resposta\_incidente.txt
## 1. Identificação do incidente
## 2. Descrição do cenário
## 3. Classificação inicial
## 4. Objetivos da investigação
## 5. Identificação das evidências
## 6. Preservação das evidências
## 7. Identificação de partições
## 8. Identificação de arquivos excluídos
## 9. Análise dos metadados
## 10. Recuperação de arquivos
## 11. Plano de ações
## 12. Critérios de encerramento
## triagem\_evidencias.txt
## 1. Conceito de triagem forense
## 2. Ordem de volatilidade
## 3. Priorização das evidências
## 4. Triagem do caso DFIR-001
## 5. Identificação das imagens
## 6. Triagem de partições
## 7. Triagem de arquivos excluídos
## 8. Critérios de relevância
## 9. Preservação dos resultados
## formulario\_evidencia.txt
## 1. Finalidade do formulário
## 2. Campos obrigatórios
## 3. Formulário de evidência
## 4. Identificação das demais evidências
## 5. Registro da cadeia de custódia
## 6. Histórico de movimentação
## 7. Verificação de integridade
## dfir\_lgpd.txt
## 1. Relação entre DFIR e LGPD
## 2. Princípio da segurança
## 3. Princípio da prevenção
## 4. Princípio da responsabilização
## 5. Artigo 46 da LGPD
## 6. Artigo 48 da LGPD
## 7. Resolução CD/ANPD nº 15/2024
## 8. Informações relevantes à comunicação
## 9. Aplicação ao caso DFIR-001
## 10. Matriz DFIR e LGPD
## 11. Minimização de dados
## 12. Retenção das evidências
## flag\_atividade3.txt
## Aquisição Forense com dd, dcfldd e FTK Imager
## aquisicao\_dd.txt
## 1. Fundamentação da ferramenta
## 2. Preparação do ambiente
## 3. Identificação das fontes
## 4. Identificação da versão
## 5. Preservação da fonte
## 6. Aquisição bit a bit com dd
## 7. Registro da aquisição
## 8. Verificação do tamanho
## 9. Verificação criptográfica
## 10. Aquisição das demais imagens
## 11. Análise da imagem adquirida
## aquisicao\_dcfldd.txt
## 1. Fundamentação do dcfldd
## 2. Instalação
## 3. Identificação da fonte
## 4. Aquisição com hash automático
## 5. Parâmetros utilizados
## 6. Aquisição com múltiplos hashes
## 7. Registro de erros
## 8. Verificação independente
## 9. Comparação entre dd e dcfldd
## 10. Aquisição das imagens FAT32 e ext4
## aquisicao\_ftk.txt
## 1. Fundamentação do FTK Imager
## 2. Ambiente de execução
## 3. Identificação da evidência
## 4. Carregamento da imagem
## 5. Inspeção inicial
## 6. Criação de imagem forense
## 7. Seleção do formato
## 8. Metadados do caso
## 9. Configuração do destino
## 10. Verificação da imagem
## 11. Validação externa
## 12. Limitações do FTK Imager via Wine
## hashes\_validacao.txt
## 1. Conceito de integridade
## 2. Algoritmo MD5
## 3. Algoritmo SHA-256
## 4. Cálculo dos hashes originais
## 5. Cálculo dos hashes adquiridos
## 6. Critério de comparação
## 8. Verificação binária adicional
## 9. Validação automatizada
## 10. Interpretação dos resultados
## cadeia\_custodia\_aquisicao.txt
## 1. Fundamentação da cadeia de custódia
## 2. Identificação do caso
## 3. Inventário das fontes
## 4. Identificação das cópias adquiridas
## 5. Registro da aquisição
## 6. Formulário de aquisição
## 7. Registro de movimentações
## 8. Controle de acesso
## 9. Preservação dos hashes
## 10. Verificação após transferência
## 11. Registro de ocorrências
## 12. Critérios de preservação
## flag\_atividade4.txt
## Conclusão
## Resultados verificáveis do repositório e roteiro de reprodução
## Resultados documentados da preparação das imagens
## Resultado documentado: exclusão deliberada de diretórios
## Walkthrough reproduzível para obtenção de saídas efetivas
## Verificação real da equivalência entre cópias RAW
## Referências Bibliográficas
## figuras/A4_03_custodia.pdf
## figuras/A4_03_custodia.dot
## figuras/A4_02_hashes.pdf
## figuras/A4_02_hashes.dot
## figuras/A4_01_aquisicao.pdf
## figuras/A4_01_aquisicao.dot
## figuras/A3_03_lgpd.pdf
## figuras/A3_03_lgpd.dot
## figuras/A3_02_triagem.pdf
## figuras/A3_02_triagem.dot
## figuras/A3_01_ciclo_dfir.pdf
## figuras/A3_01_ciclo_dfir.dot
## figuras/A2_03_ext4.pdf
## figuras/A2_03_ext4.dot
## figuras/A2_02_ntfs.pdf
## figuras/A2_02_ntfs.dot
## figuras/A2_01_fat32.pdf
## figuras/A2_01_fat32.dot
## figuras/A1_03_confiabilidade.pdf
## figuras/A1_03_confiabilidade.dot
## figuras/A1_02_fluxo_analise.pdf
## figuras/A1_02_fluxo_analise.dot
## figuras/A1_01_ambiente_wine.pdf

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
