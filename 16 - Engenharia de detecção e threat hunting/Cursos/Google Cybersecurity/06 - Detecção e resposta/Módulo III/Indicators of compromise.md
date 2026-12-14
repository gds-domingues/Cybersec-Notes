---
tipo: curso
notion_id: 1c3b843c69aa81579143f7853c5e115c
fonte_url: https://app.notion.com/p/1c3b843c69aa81579143f7853c5e115c
titulo_original: Indicators of compromise
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
- Google Cybersecurity Certificate
- 'Sound the Alarm: Detection and Response VI'
- Module III
tags_originais: []
ultima_edicao_origem: '2025-03-27T17:39:00.832Z'
tags:
- area/engenharia-de-deteccao-e-threat-hunting
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/resposta-a-incidentes
estado_importacao: integral
trilha: investigacao-de-alertas
cobertura_conteudo: completa
responsavel: gds_area_16
revisao_tecnica: pendente
revisado_em: null
pendencias:
- Revisar a precisão técnica e reforçar que indicador isolado não comprova incidente.
estado_pendencia: em_revisao
papel_estudo: aula
curso: Google Cybersecurity Certificate
modulo: 06 - Detecção e resposta · Módulo III
---
# Indicators of compromise

[[16 - Engenharia de detecção e threat hunting/Cursos/Google Cybersecurity/00 - Curso - Google Cybersecurity Certificate#06 - Detecção e resposta · Módulo III|Google Cybersecurity Certificate]]

### Introdução ao Conceito da Pirâmide da Dor e Indicadores de Comprometimento

Os <b>indicadores de comprometimento</b> (IoCs) são evidências observáveis que sugerem sinais de um possível incidente de segurança. Eles representam informações específicas relacionadas a um ataque, como um nome de arquivo associado a um tipo de malware. Pensa-se em um IoC como uma evidência de algo que já ocorreu, semelhante a notar que um objeto de valor foi roubado de um carro.

Já os <b>indicadores de ataque</b> (IoAs) são eventos observados em tempo real que indicam um incidente em andamento, focando em identificar o comportamento, métodos e intenções do invasor.

Em resumo:

- <b>IoCs</b>: Identificam o "quem" e "o que" de um ataque depois que ele ocorreu.
- <b>IoAs</b>: Focam no "porquê" e "como" de um ataque em andamento ou desconhecido.

> Nota: IoCs nem sempre confirmam um incidente de segurança, podendo resultar de erros humanos, falhas de sistema ou outros motivos não relacionados à segurança.

### Pirâmide da Dor

Nem todos os indicadores de comprometimento têm o mesmo valor para as equipes de segurança. David J. Bianco criou o conceito da <b>Pirâmide da Dor</b> para melhorar como os IoCs são usados na detecção de incidentes. A pirâmide relaciona os tipos de IoCs com o nível de dificuldade que os atacantes enfrentam ao serem bloqueados. Cada tipo de IoC é separado em níveis de dificuldade, representando o "sofrimento" que o invasor enfrenta.

### Tipos de Indicadores na Pirâmide da Dor

- <b>Hash Values</b>: Hashes de arquivos maliciosos conhecidos, que fornecem uma referência única a amostras de malware.
- <b>IP Addresses</b>: Endereços IP, como <i>192.168.1.1</i>.
- <b>Domain Names</b>: Endereços de sites, como [<i>www.google.com</i>](http://www.google.com/).
- <b>Network Artifacts</b>: Evidências observáveis em redes, como as strings User-Agent em protocolos de rede.
- <b>Host Artifacts</b>: Evidências em dispositivos específicos, como o nome de um arquivo criado por malware.
- <b>Tools</b>: Ferramentas usadas por invasores, como John the Ripper para ataques de quebra de senha.
- <b>TTPs (Táticas, Técnicas e Procedimentos)</b>: Comportamentos detalhados dos invasores. Táticas são uma visão geral de alto nível, técnicas descrevem o comportamento em detalhes, e procedimentos detalham as técnicas. <b>TTPs são os mais difíceis de detectar</b>.

### Conclusões Principais

Os IoCs e IoAs são fontes valiosas de informação para profissionais de segurança, ajudando na detecção de incidentes. A <b>Pirâmide da Dor</b> ajuda a entender os tipos de IoCs e o valor que cada um tem na detecção e bloqueio de atividades maliciosas.

[Original no Notion](https://app.notion.com/p/1c3b843c69aa81579143f7853c5e115c)

## Conexões com a trilha de investigação de alertas

- [[16 - Engenharia de detecção e threat hunting/Cursos/Google Cybersecurity/06 - Detecção e resposta/Módulo III/Cybersecurity incident detection methods|Contexto de detecção]]
