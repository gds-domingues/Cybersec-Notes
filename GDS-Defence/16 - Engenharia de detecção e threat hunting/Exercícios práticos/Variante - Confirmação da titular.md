---
tipo: exercicio
trilha: investigacao-de-alertas
cobertura_conteudo: completa
revisao_tecnica: pendente
revisado_em: null
responsavel: gds_area_16
estado_pendencia: aberta
pendencias:
- Revisar tecnicamente os dois desfechos e confirmar a coerência da mudança de prioridade.
tags:
- area/engenharia-de-deteccao-e-threat-hunting
- tipo/exercicio
- tema/autenticacao
- tema/investigacao-de-alertas
areas_relacionadas:
- area/blue-team-e-operacoes-de-seguranca
---
# Variante — Confirmação da titular

Use os logs e o cenário de [[Caso prático - Falhas de login e acesso bem-sucedido]]. Esta variante acrescenta uma entrevista de validação em canal previamente cadastrado. Faça primeiro a análise dos registros. Depois leia apenas um dos desfechos.

## Tarefa comum

1. Registre os fatos dos logs e a linha do tempo.
2. Formule duas hipóteses antes de consultar a titular.
3. Anote o nível inicial de prioridade e confiança.
4. Leia o desfecho indicado pelo instrutor ou escolhido para a tentativa.
5. Atualize hipóteses, prioridade, ações e critério de encerramento ou escalonamento.
6. Compare o raciocínio com o [[16 - Engenharia de detecção e threat hunting/Exercícios práticos/Gabarito - Variante confirmação da titular|gabarito da variante]].

## Desfecho A — A titular confirma

A titular confirma, por canal conhecido e previamente cadastrado, que iniciou a sessão VPN às 08:19. Diz que errou a senha algumas vezes, reconhece o dispositivo depois de identificá-lo com a equipe e confirma que abriu o compartilhamento financeiro para consultar um arquivo. A telemetria de MFA registra aprovação no mesmo fluxo. Não aparecem outras sessões, gravações ou leituras fora do padrão conhecido.

**Decisão a justificar:** quais verificações ainda faltam para encerrar o alerta? O que precisa ser registrado para que a conclusão seja auditável?

## Desfecho B — A titular nega

A titular nega, por canal conhecido e previamente cadastrado, ter iniciado a sessão ou acessado o compartilhamento. A telemetria disponível não mostra uma aprovação de MFA associada à sessão. A sessão S-55201 continua ativa no momento da triagem.

**Decisão a justificar:** quais medidas imediatas são proporcionais? Quem deve autorizar a contenção? Que evidências devem ser preservadas antes e depois da revogação da sessão?

## Critérios de conclusão

Use a mesma rubrica de 12 pontos do [[Caso prático - Falhas de login e acesso bem-sucedido]]. A resposta precisa mostrar explicitamente como a confirmação ou a negativa altera a avaliação, sem apagar as evidências originais dos logs. Na negativa, defina contenção e escalonamento. Na confirmação, documente as verificações que sustentam o encerramento e quaisquer ressalvas.
