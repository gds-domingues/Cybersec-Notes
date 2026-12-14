---
tipo: índice
notion_id: 1c3b843c69aa81869c87e1c729b2adc2
fonte_url: https://app.notion.com/p/1c3b843c69aa81869c87e1c729b2adc2
titulo_original: Buffer Overflow
caminho_original:
- GDS Defence
- Cursos
tags_originais:
- Red Team
ultima_edicao_origem: '2025-03-27T17:38:26.270Z'
tags:
- area/seguranca-de-aplicacoes-e-produtos
- tipo/indice
- origem/gds-defence
- tema/seguranca-de-memoria
- tema/avaliacoes-e-escopo
- estudo/indice-curso
- grafo/entrada
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Buffer Overflow 1c3b843c69aa81869c87e1c729b2adc2.md
cobertura_conteudo: completa
responsavel: gds_area_08
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
papel_estudo: indice-curso
curso: Buffer Overflow
visao_grafo: entrada
tipo_anterior: curso
---
# Buffer Overflow

[[00 - Início e mapas/Cursos|Cursos]]  ·  [[08 - Segurança de aplicações e produtos/Mapa - Segurança de aplicações e produtos|Segurança de aplicações e produtos]]

## Aulas e materiais

- [[08 - Segurança de aplicações e produtos/Cursos/Buffer Overflow/Overflow 1|Overflow 1]]
- [[08 - Segurança de aplicações e produtos/Cursos/Buffer Overflow/Overflow 2|Overflow 2]]
- [[08 - Segurança de aplicações e produtos/Cursos/Buffer Overflow/Overflow 3|Overflow 3]]
- [[08 - Segurança de aplicações e produtos/Cursos/Buffer Overflow/Overflow 4|Overflow 4]]
- [[08 - Segurança de aplicações e produtos/Cursos/Buffer Overflow/Overflow 5|Overflow 5]]
- [[08 - Segurança de aplicações e produtos/Cursos/Buffer Overflow/Overflow 6|Overflow 6]]
- [[08 - Segurança de aplicações e produtos/Cursos/Buffer Overflow/Overflow 7|Overflow 7]]
- [[08 - Segurança de aplicações e produtos/Cursos/Buffer Overflow/Overflow 8|Overflow 8]]
- [[08 - Segurança de aplicações e produtos/Cursos/Buffer Overflow/Overflow 9|Overflow 9]]
- [[08 - Segurança de aplicações e produtos/Cursos/Buffer Overflow/Overflow 10|Overflow 10]]

## Material de origem

Criado em: March 27, 2025 2:38 PM
Tags: Red Team

Buffer overflow é uma vulnerabilidade crítica de segurança que ocorre quando um programa tenta gravar mais dados em um buffer do que ele pode suportar, permitindo que atacantes corrompam a memória adjacente e assumam o controle do fluxo de execução do programa. Nesta série de exercícios (OVERFLOW1 a OVERFLOW10), abordamos as etapas fundamentais para explorar vulnerabilidades de buffer overflow de maneira prática, evoluindo gradualmente em complexidade. Aqui está um breve resumo do que foi explorado em cada etapa:

1. **OVERFLOW1**: Introdução básica ao buffer overflow, focando no processo de fuzzing para identificar o ponto de falha. Foi estabelecida a técnica de encontrar o deslocamento (offset) do registrador EIP para ganhar controle sobre ele.
2. **OVERFLOW2**: Evolução para identificação de caracteres inválidos (bad chars), demonstrando como a memória corrompida pode ser analisada com ferramentas como o Immunity Debugger e o Mona.
3. **OVERFLOW3**: Introdução ao conceito de salto para `jmp esp`, onde utilizamos o retorno controlado para executar um payload arbitrário.
4. **OVERFLOW4**: Refinamento do uso de técnicas de exploração, com mais foco em ajustes de bad chars e na construção de payloads utilizando o `msfvenom`.
5. **OVERFLOW5**: Desafios adicionais relacionados à análise detalhada da pilha e a manipulação de instruções de salto em endereços de memória específica.
6. **OVERFLOW6**: Expansão para buffers maiores, explorando um espaço de memória mais complexo e introduzindo mais caracteres inválidos no processo.
7. **OVERFLOW7**: Integração de payloads com codificadores avançados, superando restrições impostas por bad chars mais complexos.
8. **OVERFLOW8**: Uso avançado de ferramentas para identificar rapidamente as vulnerabilidades e ajustar os exploits para lidar com ambientes de memória mais dinâmicos.
9. **OVERFLOW9**: Exploração de cenários com proteção adicional, utilizando técnicas para contornar obstáculos como SafeSEH e ASLR desabilitados.
10. **OVERFLOW10**: Consolidação dos conceitos anteriores, abordando um fluxo completo desde o fuzzing, controle do EIP, identificação de bad chars e execução bem-sucedida de uma shell reversa.

Ao longo dessas etapas, práticas fundamentais como fuzzing, ajuste de payloads e análise de memória foram exploradas com ferramentas como Mona, Immunity Debugger e msfvenom. Este material fornece uma base sólida para compreender e executar exploits de buffer overflow, sendo um ponto de partida essencial para desenvolvedores e analistas de segurança interessados em vulnerabilidades de software.

Esta aula é baseada no curso do TryHackmMe “Buffer Overflows Prep” em especial para OSCP

[[99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Buffer Overflow/Métodos de Buffer Overflow 1c3b843c69aa817c99a1ea9aa7015895_all.csv|Métodos de Buffer Overflow]]
