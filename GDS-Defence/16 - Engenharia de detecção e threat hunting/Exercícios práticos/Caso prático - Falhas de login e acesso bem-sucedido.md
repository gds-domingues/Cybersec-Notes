---
tipo: exercicio
trilha: investigacao-de-alertas
responsavel: gds_area_16
estado_pendencia: aberta
revisao_tecnica: pendente
revisado_em: null
cobertura_conteudo: completa
pendencias:
- Revisar tecnicamente os critérios e validar se cada lacuna de evidência está explícita.
tags:
- area/engenharia-de-deteccao-e-threat-hunting
- tipo/exercicio
- tema/autenticacao
- tema/analise-de-logs
- origem/dado-ficticio
areas_relacionadas:
- area/blue-team-e-operacoes-de-seguranca
---
# Caso prático — Falhas de login seguidas de acesso bem-sucedido

## Objetivo

Investigar uma sequência de autenticações, montar uma linha do tempo e recomendar uma resposta com base nas evidências disponíveis. Todos os nomes, endereços e eventos abaixo são fictícios e servem apenas para estudo.

## Cenário

O SIEM gerou um alerta para a conta `ana.souza`. Em cinco minutos houve várias tentativas malsucedidas e depois um acesso aceito. O endereço `198.51.100.23` pertence a uma faixa reservada para documentação. O endereço `10.20.4.17` representa um ativo interno fictício.

### Logs de autenticação

```text
2026-11-03T08:14:02-03:00 auth-gw-01 event=login_failed user=ana.souza src_ip=198.51.100.23 src_port=51422 app=vpn reason=invalid_password device_id=unknown request_id=R-8101
2026-11-03T08:15:11-03:00 auth-gw-01 event=login_failed user=ana.souza src_ip=198.51.100.23 src_port=51439 app=vpn reason=invalid_password device_id=unknown request_id=R-8108
2026-11-03T08:16:27-03:00 auth-gw-01 event=login_failed user=ana.souza src_ip=198.51.100.23 src_port=51467 app=vpn reason=invalid_password device_id=unknown request_id=R-8115
2026-11-03T08:17:36-03:00 auth-gw-01 event=login_failed user=ana.souza src_ip=198.51.100.23 src_port=51481 app=vpn reason=invalid_password device_id=unknown request_id=R-8122
2026-11-03T08:18:49-03:00 auth-gw-01 event=login_failed user=ana.souza src_ip=198.51.100.23 src_port=51503 app=vpn reason=invalid_password device_id=unknown request_id=R-8130
2026-11-03T08:19:04-03:00 auth-gw-01 event=login_success user=ana.souza src_ip=198.51.100.23 src_port=51507 app=vpn device_id=unknown session_id=S-55201 request_id=R-8134
```

### Eventos correlacionados

```text
2026-11-03T08:19:19-03:00 vpn-gw-02 event=session_created user=ana.souza src_ip=198.51.100.23 assigned_ip=10.20.4.17 session_id=S-55201
2026-11-03T08:20:02-03:00 idp-01 event=token_issued user=ana.souza app=vpn client=unknown session_id=S-55201
2026-11-03T08:21:43-03:00 file-srv-04 event=access user=ana.souza src_ip=10.20.4.17 resource="\\\\shared\finance\Q4" action=read result=success session_id=S-55201
```

O conjunto não informa localização geográfica, histórico de viagens, estado do MFA, reputação do endereço, agente do dispositivo ou confirmação da titular da conta. Não presuma que o último acesso foi autorizado ou que houve comprometimento.

## Tarefas

1. Resuma a sequência e calcule o intervalo entre a primeira falha e o acesso aceito.
2. Separe fatos observados de hipóteses. Escreva pelo menos duas explicações plausíveis.
3. Aponte os dados adicionais que ajudariam a distinguir as hipóteses.
4. Classifique a prioridade inicial e justifique com impacto, alcance e incerteza.
5. Indique ações imediatas de investigação e critérios para contenção ou escalonamento.

## Critérios de conclusão

A resposta será considerada completa quando cumprir todos os itens abaixo. Use 0 = ausente/incorreto, 1 = parcial e 2 = correto e justificado. Pontuação máxima de 12 pontos.

| Critério | Evidência esperada |
|---|---|
| Linha do tempo | Registra as falhas, o login aceito e os eventos correlacionados em ordem, com fuso horário. |
| Correlação | Usa `session_id=S-55201` para vincular VPN, IdP e servidor de arquivos. |
| Separação entre fato e hipótese | Distingue cinco falhas e um êxito observados de qualquer explicação sobre autoria ou intenção. |
| Hipóteses | Apresenta pelo menos duas explicações plausíveis e evidências que as sustentam ou enfraquecem. |
| Lacunas e próximas consultas | Solicita MFA, contexto de dispositivo e histórico da conta, explicando como cada dado mudaria a análise. |
| Decisão e escalonamento | Recomenda ações proporcionais e define uma condição observável para conter ou escalar. |

Considere o exercício aprovado com pelo menos 9 pontos e sem zero em Correlação, Separação entre fato e hipótese ou Decisão e escalonamento. A conclusão não pode afirmar exfiltração ou comprometimento sem evidência adicional.

## Modelo de resposta

```markdown
### Resumo
[O que aconteceu, com conta, sistema e janela de tempo.]

### Linha do tempo
- [Horário] — [evento e fonte de log]

### Evidências observadas
- [Fato, identificador de evento e relevância]

### Hipóteses
1. [Hipótese] — evidências a favor: [...]; evidências contra: [...].
2. [Hipótese] — evidências a favor: [...]; evidências contra: [...].

### Dados a coletar
- [Fonte, campo ou pessoa a consultar e por quê]

### Avaliação inicial
- Prioridade: [baixa/média/alta]
- Confiança: [baixa/média/alta]
- Justificativa: [...]

### Ações recomendadas
- [Ação investigativa ou contenção, responsável e condição de execução]

### Critério de escalonamento
[Que nova evidência mudaria a prioridade ou confirmaria um incidente?]
```

Faça o exercício antes de abrir [[Gabarito - Falhas de login e acesso bem-sucedido]]. Para relacionar os eventos com os conceitos da trilha, consulte [[16 - Engenharia de detecção e threat hunting/Telemetria e logs/Log Analysis]], [[16 - Engenharia de detecção e threat hunting/Cursos/Google Cybersecurity/06 - Detecção e resposta/Módulo III/Indicators of compromise|Indicators of compromise]] e [[16 - Engenharia de detecção e threat hunting/Cursos/Google Cybersecurity/06 - Detecção e resposta/Módulo IV/Search methods with SIEM tools|Search methods with SIEM tools]].
