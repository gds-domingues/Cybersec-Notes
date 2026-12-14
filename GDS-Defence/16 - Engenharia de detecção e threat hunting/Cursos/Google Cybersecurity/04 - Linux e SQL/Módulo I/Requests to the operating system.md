---
tipo: curso
notion_id: 1c3b843c69aa815db6f2e6c08fd2f04f
fonte_url: https://app.notion.com/p/1c3b843c69aa815db6f2e6c08fd2f04f
titulo_original: Requests to the operating system
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
- Google Cybersecurity Certificate
- 'Tools of the Trade: Linux and SQL IV'
- Module I
tags_originais: []
ultima_edicao_origem: '2025-03-27T17:39:22.922Z'
tags:
- area/engenharia-de-deteccao-e-threat-hunting
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/sistemas-operacionais
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Google Cybersecurity Certificate/Tools of the Trade Linux and SQL IV/Module I/Requests to the operating system 1c3b843c69aa815db6f2e6c08fd2f04f.md
cobertura_conteudo: completa
responsavel: gds_area_16
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
areas_de_origem:
- 04 - Programação e automação
papel_estudo: aula
curso: Google Cybersecurity Certificate
modulo: 04 - Linux e SQL · Módulo I
areas_relacionadas:
- area/programacao-e-automacao
---
# Requests to the operating system

[[16 - Engenharia de detecção e threat hunting/Cursos/Google Cybersecurity/00 - Curso - Google Cybersecurity Certificate#04 - Linux e SQL · Módulo I|Google Cybersecurity Certificate]]  ·  [[04 - Programação e automação/Mapa - Programação e automação|Programação e automação]]

Sistemas operacionais são componentes críticos de um computador. Eles estabelecem conexões entre aplicativos e hardware para permitir que os usuários realizem tarefas. Nesta leitura, você explorará esse processo complexo mais a fundo, considerando-o por meio de uma nova analogia e um novo exemplo.

Iniciando o computador
Quando você inicializa, ou liga, seu computador, um microchip de BIOS ou UEFI é ativado. O Basic Input/Output System (BIOS) é um microchip que contém instruções de inicialização para o computador e é prevalente em sistemas mais antigos. O Unified Extensible Firmware Interface (UEFI) é um microchip que contém instruções de inicialização para o computador e substitui o BIOS em sistemas mais modernos.

Os chips de BIOS e UEFI desempenham a mesma função na inicialização do computador. O BIOS foi o chip padrão até 2007, quando os chips UEFI aumentaram em uso. Agora, a maioria dos novos computadores inclui um chip UEFI. O UEFI fornece recursos aprimorados de segurança.

Os microchips de BIOS ou UEFI contêm uma variedade de instruções de inicialização para o computador seguir. Por exemplo, uma das instruções de inicialização é verificar a integridade do hardware do computador.

A última instrução do BIOS ou UEFI ativa o carregador de inicialização. O carregador de inicialização é um programa de software que inicializa o sistema operacional. Uma vez que o sistema operacional tenha terminado de inicializar, seu computador está pronto para uso.

Completando uma tarefa
Como discutido anteriormente, os sistemas operacionais nos ajudam a usar computadores de maneira mais eficiente. Uma vez que um computador passou pelo processo de inicialização, completar uma tarefa em um computador é um processo de quatro partes.

![[99 - Anexos/GDS Defence/attachments/74371b3f-a5ab-4a6b-ad65-0c6bc9f6f12f/Untitled.png]]

Mostra um processo que vai do usuário para o aplicativo, para o sistema operacional e, finalmente, para o hardware.
Usuário
A primeira parte do processo é o usuário. O usuário inicia o processo ao ter algo que deseja realizar no computador. Neste momento, você é um usuário! Você iniciou o processo de acessar esta leitura.

Aplicativo
O aplicativo é o programa de software com o qual os usuários interagem para concluir uma tarefa. Por exemplo, se você deseja calcular algo, usaria o aplicativo de calculadora. Se quiser escrever um relatório, usaria um aplicativo de processamento de texto. Esta é a segunda parte do processo.

Sistema operacional
O sistema operacional recebe a solicitação do usuário do aplicativo. É responsabilidade do sistema operacional interpretar a solicitação e direcionar seu fluxo. Para concluir a tarefa, o sistema operacional a envia para os componentes aplicáveis do hardware.

Hardware
O hardware é onde todo o processamento é feito para concluir as tarefas iniciadas pelo usuário. Por exemplo, quando um usuário deseja calcular um número, a CPU calcula a resposta. Como outro exemplo, quando um usuário deseja salvar um arquivo, outro componente do hardware, o disco rígido, lida com essa tarefa.

Após o trabalho ser realizado pelo hardware, ele envia a saída de volta pelo sistema operacional para o aplicativo, para que possa exibir os resultados ao usuário.

O SO trabalhando nos bastidores
Considere mais uma vez como um computador é semelhante a um carro. Existem processos que alguém não observa diretamente ao operar um carro, mas sente o movimento quando pressiona o pedal do acelerador. É o mesmo com um computador. Um trabalho importante acontece dentro de um computador que você não experimenta diretamente. Esse trabalho envolve o sistema operacional.

Você pode explorar isso por meio de outra analogia. O processo de usar um sistema operacional também é semelhante a fazer um pedido em um restaurante. Em um restaurante, você faz um pedido e recebe sua comida, mas não vê o que está acontecendo na cozinha quando os cozinheiros preparam a comida.

Fazer um pedido de comida é semelhante a usar um aplicativo em um computador. Ao fazer seu pedido, você faz uma solicitação específica como "uma sopa pequena, bem quente". Ao usar um aplicativo, você também faz solicitações específicas como "imprimir três cópias frente e verso deste documento".

Você pode comparar a comida que recebe ao que acontece quando o hardware envia a saída. Você recebe a comida que pediu. Você recebe o documento que queria imprimir.

Finalmente, a cozinha é como o SO. Você não sabe o que acontece na cozinha, mas é crítico para interpretar o pedido e garantir que você receba o que pediu. Da mesma forma, embora o trabalho do SO não seja diretamente transparente para você, é crucial para concluir suas tarefas.

Um exemplo: Baixando um arquivo de um navegador de internet
Anteriormente, você explorou como sistemas operacionais, aplicativos e hardware trabalham juntos, examinando uma tarefa envolvendo um cálculo. Você pode expandir esse entendimento explorando como o SO conclui outra tarefa, baixando um arquivo de um navegador de internet:

Primeiro, o usuário decide que deseja baixar um arquivo que encontrou online, então clica em um botão de download próximo ao arquivo no aplicativo do navegador de internet.

Em seguida, o navegador de internet comunica essa ação ao SO.

O SO envia a solicitação de baixar o arquivo para o hardware apropriado para processamento.

O hardware começa a baixar o arquivo, e o SO envia essa informação de volta ao aplicativo do navegador de internet. O navegador de internet então informa ao usuário quando o arquivo foi baixado.

Principais conclusões
Embora opere em segundo plano, o sistema operacional é uma parte essencial do processo de usar um computador. O sistema operacional conecta aplicativos e hardware para permitir que os usuários concluam uma tarefa.
