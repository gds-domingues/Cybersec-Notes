---
tipo: referência
notion_id: 1c3b843c69aa8164bff2e790c1142010
fonte_url: https://app.notion.com/p/1c3b843c69aa8164bff2e790c1142010
titulo_original: Parte 3
caminho_original:
- GDS Defence
- Conteúdo
- 'Biblioteca '
- Biblioteca
- Nmap para Iniciantes
- Exercícios Extra
tags_originais: []
ultima_edicao_origem: '2025-03-27T17:39:22.986Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/referencia
- origem/gds-defence
- estudo/exercicio-livro
- tema/redes
- tecnologia/nmap
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Biblioteca/Biblioteca/Nmap para Iniciantes/Exercícios Extra/Parte 3 1c3b843c69aa8164bff2e790c1142010.md
cobertura_conteudo: completa
responsavel: gds_area_14
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Validar tecnicamente conteúdo, exemplos e gabaritos com a fonte original; rever destino temático quando o conteúdo não for específico de hardware/firmware.
areas_de_origem:
- 25 - Hardware, firmware e sistemas embarcados
papel_estudo: exercicio-livro
obra: Nmap para Iniciantes
capitulo: 3
areas_relacionadas:
- area/hardware-firmware-e-sistemas-embarcados
ordem_leitura: 7
---
# 03 - Exercícios extras da parte 3

[[14 - Red Team e avaliação de segurança/Livros/Nmap para Iniciantes/00 - Índice - Nmap para Iniciantes|Nmap para Iniciantes]]  ·  [[14 - Red Team e avaliação de segurança/Livros/Nmap para Iniciantes/03 - Entendendo a Linha de Comando|Leitura]]  ·  [[14 - Red Team e avaliação de segurança/Livros/Nmap para Iniciantes/02 - Exercícios extras da parte 2|← Anterior]]  ·  [[14 - Red Team e avaliação de segurança/Livros/Nmap para Iniciantes/04 - Exercícios extras da parte 4|Próximo →]]

### **Parte 3: Otimização e Personalização**

### **Capítulo 7: Otimização de Performance**

1. Configure um escaneamento com `-min-parallelism` e `-max-parallelism` para otimizar a velocidade em uma rede grande.
2. Teste diferentes perfis de timing (`T0` a `T5`) e analise como eles afetam o desempenho.
3. Realize um escaneamento em uma sub-rede inteira e meça o tempo total de execução.

### **Capítulo 8: Scripts Nmap Scripting Engine (NSE)**

1. Use o script `smb-enum-shares` para listar compartilhamentos SMB disponíveis em um dispositivo local.
2. Crie um script NSE simples que verifica se um dispositivo responde a conexões HTTP na porta 80.
3. Execute o script `vuln` para detectar vulnerabilidades conhecidas em um alvo.

### **Capítulo 9: Formatos de Saída**

1. Salve os resultados de um escaneamento em texto simples (`oN`) e XML (`oX`). Compare os dois formatos.
2. Use a opção `oA` para salvar em todos os formatos disponíveis e analise os arquivos gerados.
3. Importe os resultados XML para uma ferramenta como Metasploit ou Splunk.
