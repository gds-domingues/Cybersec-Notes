---
tipo: curso
notion_id: 1c3b843c69aa811784a1ecb54bf6167c
fonte_url: https://app.notion.com/p/1c3b843c69aa811784a1ecb54bf6167c
titulo_original: Overview of detection tools
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
- Google Cybersecurity Certificate
- 'Sound the Alarm: Detection and Response VI'
- Module I
tags_originais: []
ultima_edicao_origem: '2025-03-27T17:39:00.845Z'
tags:
- area/engenharia-de-deteccao-e-threat-hunting
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/resposta-a-incidentes
estado_importacao: integral
cobertura_conteudo: completa
responsavel: gds_area_16
estado_pendencia: sem_pendencias_identificadas
pendencias: []
papel_estudo: aula
curso: Google Cybersecurity Certificate
modulo: 06 - Detecção e resposta · Módulo I
---
# Overview of detection tools

[[16 - Engenharia de detecção e threat hunting/Cursos/Google Cybersecurity/00 - Curso - Google Cybersecurity Certificate#06 - Detecção e resposta · Módulo I|Google Cybersecurity Certificate]]

### Necessidade de Ferramentas de Detecção

As ferramentas de detecção atuam como sistemas de segurança cibernética, monitorando e protegendo redes e sistemas contra acessos indesejados. Elas alertam os profissionais de segurança sobre atividades suspeitas para que possam investigar e interromper potenciais intrusões.

### Ferramentas de Detecção

Como analista de segurança, você provavelmente trabalhará com IDS, IPS e EDR, então é essencial entender as diferenças entre elas. Aqui está uma comparação rápida:

<table>
<tr>
<td>
Capacidade
</td>
<td>
IDS
</td>
<td>
IPS
</td>
<td>
EDR
</td>
</tr>
<tr>
<td>
Detecta atividade maliciosa
</td>
<td>
✓
</td>
<td>
✓
</td>
<td>
✓
</td>
</tr>
<tr>
<td>
Previne intrusões
</td>
<td>
N/A
</td>
<td>
✓
</td>
<td>
✓
</td>
</tr>
<tr>
<td>
Registra atividade
</td>
<td>
✓
</td>
<td>
✓
</td>
<td>
✓
</td>
</tr>
<tr>
<td>
Gera alertas
</td>
<td>
✓
</td>
<td>
✓
</td>
<td>
✓
</td>
</tr>
<tr>
<td>
Realiza análise comportamental
</td>
<td>
N/A
</td>
<td>
N/A
</td>
<td>
✓
</td>
</tr>
</table>

### Visão Geral das Ferramentas IDS

Um <b>Sistema de Detecção de Intrusão (IDS)</b> monitora a atividade do sistema e alerta sobre possíveis intrusões. Ele fornece monitoramento contínuo, mas não bloqueia as ameaças, deixando a intervenção para o profissional de segurança. Exemplos de ferramentas IDS incluem Zeek, Suricata, Snort® e Sagan.

### Categorias de Detecção IDS

- <b>Verdadeiro Positivo</b>: Alerta correto para um ataque.
- <b>Verdadeiro Negativo</b>: Nenhuma atividade maliciosa detectada porque não há ameaças.
- <b>Falso Positivo</b>: Alerta incorreto para uma ameaça inexistente, gerando investigação desnecessária.
- <b>Falso Negativo</b>: Falha em detectar uma ameaça real, o que pode ser perigoso.

### Visão Geral das Ferramentas IPS

Um <b>Sistema de Prevenção de Intrusão (IPS)</b> monitora a atividade e toma ações para impedir ameaças. Assim como o IDS, o IPS detecta e alerta sobre intrusões, mas também impede ativamente as ações maliciosas. Muitas ferramentas IDS, como Suricata e Snort, podem operar como IPS.

### Visão Geral das Ferramentas EDR

<b>Endpoint Detection and Response (EDR)</b> monitora dispositivos conectados à rede (endpoints) em busca de atividades suspeitas. As ferramentas EDR instalam-se diretamente nos endpoints e analisam os dados coletados para detectar padrões de ameaças. Utilizando aprendizado de máquina e inteligência artificial, as EDRs analisam o comportamento dos sistemas e podem responder automaticamente a ameaças, sem intervenção humana. Exemplos de ferramentas EDR incluem Open EDR®, Bitdefender™ Endpoint Detection and Response e FortiEDR™.

<b>Nota</b>: Ferramentas de Gerenciamento de Informações e Eventos de Segurança (SIEM) também têm capacidades de detecção, que serão exploradas posteriormente.

### Principais Conclusões

Ferramentas de detecção, como IDS, IPS e EDR, são essenciais para que as organizações tenham visibilidade sobre o que acontece em seus ambientes. Elas oferecem valor ao detectar, registrar, alertar e, em alguns casos, bloquear atividades maliciosas.

[Original no Notion](https://app.notion.com/p/1c3b843c69aa811784a1ecb54bf6167c)
