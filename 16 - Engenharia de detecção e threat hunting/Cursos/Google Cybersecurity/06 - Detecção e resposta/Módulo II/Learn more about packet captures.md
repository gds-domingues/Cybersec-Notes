---
tipo: curso
notion_id: 1c3b843c69aa81518bc8def9d59b201b
fonte_url: https://app.notion.com/p/1c3b843c69aa81518bc8def9d59b201b
titulo_original: Learn more about packet captures
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
- Google Cybersecurity Certificate
- 'Sound the Alarm: Detection and Response VI'
- Module II
tags_originais: []
ultima_edicao_origem: '2025-03-27T17:39:22.921Z'
tags:
- area/engenharia-de-deteccao-e-threat-hunting
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/analise-de-trafego
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Google Cybersecurity Certificate/Sound the Alarm Detection and Response VI/Module II/Learn more about packet captures 1c3b843c69aa81518bc8def9d59b201b.md
cobertura_conteudo: completa
responsavel: gds_area_16
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Validar tecnicamente a descrição de captura/análise de pacotes e os recursos citados; cotejar com a fonte original.
papel_estudo: aula
curso: Google Cybersecurity Certificate
modulo: 06 - Detecção e resposta · Módulo II
---
# Learn more about packet captures

[[16 - Engenharia de detecção e threat hunting/Cursos/Google Cybersecurity/00 - Curso - Google Cybersecurity Certificate#06 - Detecção e resposta · Módulo II|Google Cybersecurity Certificate]]

### O Papel dos Analistas de Segurança na Análise de Rede

O trabalho dos analistas de segurança envolve o monitoramento e análise dos fluxos de tráfego de rede. Uma maneira de fazer isso é gerando capturas de pacotes e analisando o tráfego capturado para identificar atividades incomuns em uma rede.

### Pacotes

Um **pacote de dados** é uma unidade básica de informação que viaja de um dispositivo para outro em uma rede. A detecção de intrusões começa no nível dos pacotes, pois eles formam a base do intercâmbio de informações em uma rede. Cada vez que realizamos uma atividade online, como visitar um site, pacotes são enviados e recebidos entre o computador e o servidor do site.

Os pacotes contêm três componentes principais:

- **Cabeçalho**: Inclui informações como endereços IP de origem e destino, comprimento do pacote e protocolo.
- **Carga Útil**: Contém os dados reais que estão sendo transmitidos, como uma imagem que foi carregada para um site.
- **Rodapé**: Localizado no final de um pacote, usado por alguns protocolos (como Ethernet) para verificação de erros. A maioria dos protocolos, como o IP, não utiliza rodapés.

### Analisadores de Protocolos de Rede

Analisadores de protocolos de rede, ou sniffers de pacotes, são ferramentas projetadas para capturar e analisar o tráfego de dados dentro de uma rede. Exemplos incluem **tcpdump**, **Wireshark** e **TShark**. Esses analisadores podem ser usados para:

- Monitorar redes e identificar atividades suspeitas.
- Coletar estatísticas de rede, como largura de banda e velocidade.
- Solucionar problemas de desempenho de rede.

Essas ferramentas podem ser utilizadas para fins maliciosos, como capturar pacotes contendo dados sensíveis.

### Como Funcionam os Analisadores de Protocolos de Rede

Esses analisadores utilizam recursos de hardware e software para capturar o tráfego de rede e apresentá-lo em um formato legível:

1. **Coleta de Pacotes**: A placa de interface de rede (NIC) coleta o tráfego. Para capturar todo o tráfego visível, a NIC deve ser colocada em **modo promíscuo** (para redes cabeadas) ou **modo de monitoramento** (para redes sem fio).
2. **Conversão para Formato Legível**: O tráfego é coletado em formato binário (0s e 1s) e, em seguida, convertido em um formato legível para análise pelos analistas.

### Captura de Pacotes

A captura de pacotes, ou **sniffing**, consiste em interceptar e inspecionar pacotes de dados na rede. Um arquivo de captura de pacotes (p-cap) contém dados interceptados, que podem ser analisados em ferramentas de análise de protocolos de rede. Formatos comuns de captura incluem:

- **Libpcap**: Usado em sistemas Unix, como Linux e macOS (formato padrão para tcpdump).
- **WinPcap**: Uma biblioteca antiga para sistemas Windows.
- **Npcap**: Biblioteca desenvolvida pelo Nmap para Windows.
- **PCAPng**: Formato moderno com capacidade para capturar pacotes e armazenar dados.

> Dica: Analisar a rede de sua casa pode ser uma ótima maneira de praticar o uso dessas ferramentas.
> 

### Principais Conclusões

Os analisadores de protocolos de rede são ferramentas investigativas essenciais que ajudam a entender a atividade na rede e a defender contra intrusões. Como analista, você utilizará essas ferramentas para visualizar e analisar arquivos de captura de pacotes e, assim, compreender melhor as comunicações de rede.

**Recursos Adicionais**

Para aprender mais sobre **packet crafting**, uma técnica usada para testar a estrutura da rede, consulte o artigo da Infosec sobre os riscos associados.
