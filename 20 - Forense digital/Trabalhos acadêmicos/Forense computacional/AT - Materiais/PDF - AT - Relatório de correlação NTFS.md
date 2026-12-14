---
tipo: pdf-convertido
titulo_original: AT-NTFS-01 | Relatório de correlação
arquivo_origem: 99 - Anexos/Extraídos/Gabriel_Domingues_Silva_DR4_AT/Parte_2/relatorio_autopsy4.pdf
sha256_pdf: 98e6c7c72bea9ee89610452057194c5e75d5c1bea81efbf909408a1b6bea8d3d
paginas: 1
texto_extraido_caracteres: 2195
areas_relacionadas:
- area/redes-e-telecomunicacoes
- area/resposta-a-incidentes
tags:
- area/forense-digital
- tipo/pdf-convertido
- origem/anexo
- tecnologia/wireshark
- tecnologia/windows
- tecnologia/ntfs
- estudo/pdf
- tema/forense
- tema/sistemas-de-arquivos
ocr: não necessário para texto digital
zip_origem: 99 - Anexos/Gabriel_Domingues_Silva_DR4_AT.zip
trabalho_relacionado: 20 - Forense digital/Trabalhos acadêmicos/Forense computacional/AT - Investigação integrada de disco, rede e voz.md
cobertura_conteudo: a_revisar
responsavel: gds_area_20
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Conferir número de páginas e extração contra o PDF original; o texto convertido cobre apenas uma página, sem confirmação de que o PDF tenha uma página.
papel_estudo: pdf
disciplina: Forense computacional
etapa: AT
pratica_relacionada: gds-20-6aee7a05f0
temas_anteriores:
- tema/dfir
- tema/cadeia-de-custodia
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
# PDF - AT - Relatório de correlação NTFS

[[00 - Início e mapas/Faculdade/Disciplina - Forense computacional|Forense computacional]]  ·  [[20 - Forense digital/Trabalhos acadêmicos/Forense computacional/AT - Investigação integrada de disco, rede e voz|Trabalho]]

**PDF original:** [[99 - Anexos/Extraídos/Gabriel_Domingues_Silva_DR4_AT/Parte_2/relatorio_autopsy4.pdf]]  
**Páginas:** 1 · **SHA-256:** `98e6c7c72bea9ee89610452057194c5e75d5c1bea81efbf909408a1b6bea8d3d`  
**Área principal:** [[20 - Forense digital/Mapa - Forense digital|Forense digital]]
**Trabalho relacionado:** [[20 - Forense digital/Trabalhos acadêmicos/Forense computacional/AT - Investigação integrada de disco, rede e voz|Gabriel Domingues Silva DR4 — Avaliação (AT)]]  
**Mapa do trabalho:** [[20 - Forense digital/Trabalhos acadêmicos/Forense computacional/AT - Materiais/Mapa mental - AT - Investigação integrada de disco, rede e voz|Mapa mental do trabalho]]

## Conteúdo convertido

### Página 1

INSTITUTO INFNET / GABRIEL DOMINGUES SILVA AT-NTFS-01
Correlação entre disco e sessão HTTP

01 Sumário do exame
O discente confrontou /text1/a-text.pdf (MFT 100, objeto 79) com corpo.pdf (175), extraído de
resposta.http (178) após o primeiro CRLF duplo. Ambos têm 18.505 bytes. O SHA-256 calculado pelo
Autopsy coincide. A transferência local foi deliberada. A igualdade identifica conteúdo e não prova
exfiltração histórica.

02 Fontes e artefatos marcados

AT-NTFS-01 | Autopsy 4.23.1 | Windows | Java 21 | UTC
Caso local de usuário único. D1 (ID 1) é fs_ntfs.img, disco completo de treinamento de Eriberto Mota. Origem e
revisão em repositorios_parte2.txt. SHA-256:
9c5b6fa95b6abe76e6df6898b6d929ecd92bc301fb650baeac48947a8249a8a9
R1 (ID 173) é um conjunto lógico com duas mensagens HTTP, sessao.json, http_pdu.pcap e corpo.pdf. A
exportação preserva PDUs, sem segmentos TCP.

Objeto 79 a-text.pdf / 18505 bytes
f8fedcd36b43ffa7b7b6d5d66bd3992c9bdab89f8e1025db41f77a9e3a7c629c
Objeto 175 corpo.pdf / 18505 bytes
f8fedcd36b43ffa7b7b6d5d66bd3992c9bdab89f8e1025db41f77a9e3a7c629c
Objeto 176 http_pdu.pcap / 18686 bytes
f28e4958e09b3c1cb0c7ec6a96de45a065406dfaf692c2030a23fe25274f1199
Objeto 178 resposta.http / 18578 bytes
847e61793126c3274ebeac69a4f89907a5bae021471bed245e526a34ce76fe29

03 Linha do tempo

Filtro de revisão no banco da linha do tempo: objeto 79, descrição 38. Eventos em UTC, com precisão de
segundos.
27/10/2020 04:01:00 | 152 | Modificação do conteúdo
27/10/2020 04:28:15 | 150 | Acesso
27/10/2020 05:31:58 | 149 e 151 | Criação e alteração do registro
05/12/2026 16:18:42.465090 | sessao.json | Troca HTTP local, horário externo à MFT.
A modificação anterior à criação é compatível com preservação de horários durante cópia. A sequência não
demonstra adulteração.

04 Cobertura e procedência

Quatro tarefas concluídas, 21 módulos por fonte. O Tika reportou erros nos PDFs 71 e 73. O Cyber Triage
Malware Scanner ficou desativado para manter a análise local. A conclusão da tarefa não garante cobertura de
todos os arquivos.
Versão em PDF da seleção AT-HTTP do módulo HTML do Autopsy, com interpretação e eventos do banco do
caso. O original está em Reports/AT1report.html.
