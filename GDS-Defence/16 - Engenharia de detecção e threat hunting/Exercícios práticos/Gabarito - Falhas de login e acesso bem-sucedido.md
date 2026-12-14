---
tipo: gabarito
trilha: investigacao-de-alertas
responsavel: gds_area_16
estado_pendencia: aberta
revisao_tecnica: pendente
revisado_em: null
cobertura_conteudo: completa
pendencias:
- Revisar tecnicamente o gabarito e alinhar a pontuação com os critérios do exercício.
tags:
- area/engenharia-de-deteccao-e-threat-hunting
- tipo/gabarito
- tema/autenticacao
- tema/analise-de-logs
- origem/dado-ficticio
areas_relacionadas:
- area/blue-team-e-operacoes-de-seguranca
---
# Gabarito — Falhas de login seguidas de acesso bem-sucedido

Este gabarito apresenta uma resposta defensável, não uma conclusão única. Os registros são fictícios. A sequência justifica investigação prioritária, mas sozinha não comprova invasão.

## Resumo esperado

A conta `ana.souza` teve cinco falhas de autenticação na VPN entre 08:14:02 e 08:18:49, seguidas de login aceito às 08:19:04 a partir do mesmo endereço `198.51.100.23` e com dispositivo desconhecido. A sessão `S-55201` foi criada às 08:19:19, recebeu um token e acessou um compartilhamento financeiro para leitura. O intervalo entre a primeira falha e o login aceito foi de **5 minutos e 2 segundos**. O acesso ao arquivo ocorreu **2 minutos e 39 segundos** depois do login aceito.

## Fatos e interpretação

- Há cinco falhas para a mesma conta e origem, com intervalo de aproximadamente um minuto.
- O login aceito vem da mesma origem e continua com `device_id=unknown`.
- Os eventos de VPN, identidade e servidor de arquivos compartilham `session_id=S-55201`, o que sustenta a correlação.
- O servidor registra leitura de um caminho financeiro. Não há evidência de gravação, cópia ou exfiltração nos dados fornecidos.
- Os logs não mostram MFA, geolocalização, agente do dispositivo, histórico do usuário ou atividade anterior da conta.

## Hipóteses plausíveis

1. **Uso legítimo após erros de senha.** A usuária pode ter digitado a senha incorretamente. O endereço e o dispositivo podem pertencer a uma rede ou dispositivo não reconhecido pelos dados atuais.
2. **Credencial obtida por terceiro.** As falhas podem anteceder uma tentativa bem-sucedida com senha conhecida. O acesso a um compartilhamento financeiro aumenta o interesse do caso, mas não comprova intenção maliciosa.
3. **Automação ou configuração incorreta.** Um cliente ou processo pode estar repetindo credenciais antigas e, em seguida, estabelecer uma sessão válida. Os registros disponíveis não identificam esse processo.

## Prioridade inicial

**Média, com triagem imediata.** Existe uma sequência coerente de falhas e êxito, dispositivo desconhecido e acesso a dados financeiros. A falta de contexto impede concluir comprometimento ou estimar o impacto completo. A prioridade sobe se houver MFA negado ou ausente quando obrigatório, origem incompatível com o histórico, novos acessos sensíveis, alterações de conta ou atividade de gravação.

## Próximos passos

1. Preservar os eventos originais e ampliar a janela de busca antes e depois da sessão `S-55201`.
2. Consultar o provedor de identidade para estado e resultado do MFA, método de autenticação, dispositivo, agente e alterações recentes na conta.
3. Comparar origem, horário, VPN e dispositivo com o histórico autorizado da usuária. Confirmar com ela por um canal conhecido, sem usar os dados de contato presentes no evento suspeito.
4. Procurar sessões paralelas, falhas para outras contas a partir do mesmo endereço, acessos a outros recursos, downloads, gravações e mudanças de privilégio.
5. Preservar a trilha de auditoria do compartilhamento e identificar quais arquivos foram lidos e se houve volume ou padrão atípico.
6. Escalonar para resposta a incidentes se a titular negar o acesso, se os controles de autenticação tiverem sido contornados ou se aparecer atividade adicional incompatível.

A contenção pode incluir revogação da sessão e redefinição de credenciais depois da confirmação ou quando o risco justificar a interrupção preventiva. Registre quem autorizou a medida, horário, evidências e impacto para a usuária. A ação deve seguir o processo institucional de resposta.

## Critérios de avaliação

Uma resposta completa distingue fatos de hipóteses, usa o identificador da sessão para correlacionar fontes, reconhece a leitura do compartilhamento sem afirmar exfiltração, identifica lacunas e define condições observáveis para elevar prioridade ou conter a sessão.

Volte ao [[Caso prático - Falhas de login e acesso bem-sucedido]] e compare sua análise. Relacione as etapas a [[19 - Resposta a incidentes/Mapa - Resposta a incidentes]] e ao trabalho [[19 - Resposta a incidentes/Trabalhos acadêmicos/Resposta a incidentes com SOAR/TP2 - Resposta a incidentes com apoio de SOAR|Resposta a Incidentes SOAR TP2]].
