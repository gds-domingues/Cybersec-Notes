---
tipo: curso
notion_id: 1c3b843c69aa8149a67ec7bad87679eb
fonte_url: https://app.notion.com/p/1c3b843c69aa8149a67ec7bad87679eb
titulo_original: Post-Engagement
caminho_original:
- GDS Defence
- Cursos
- Penetration Tester Course (HTB)
- Nova base de dados
- Penetration Testing Process
- Tópicos
tags_originais: []
ultima_edicao_origem: '2025-03-27T17:48:04.935Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/avaliacoes-e-escopo
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Penetration Tester Course (HTB)/Untitled/Penetration Testing Process/Tópicos/Post-Engagement 1c3b843c69aa8149a67ec7bad87679eb.md
cobertura_conteudo: completa
responsavel: gds_area_14
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
papel_estudo: aula
curso: Penetration Tester Course (HTB)
modulo: Penetration Testing Process
---
# Post-Engagement

[[14 - Red Team e avaliação de segurança/Cursos/HTB - Penetration Tester/00 - Curso - Penetration Tester Course (HTB)#Penetration Testing Process|Penetration Tester Course (HTB)]]

Categoria: Project Closeout
Perguntas: Sim

**Atividades Finais do Engajamento**

Após a fase de testes, exploração, movimentação lateral e pós-exploração, algumas atividades devem ser realizadas para encerrar um engajamento de forma completa e profissional. Essas atividades variam conforme o contrato e a necessidade de cada cliente, mas normalmente seguem um processo padrão.

![[99 - Anexos/GDS Defence/attachments/ff3758b4-3424-492b-a4f8-55762be41ece/image.png]]

### 1. **Limpeza**

Ao finalizar os testes, é essencial realizar uma limpeza completa, excluindo ferramentas ou scripts enviados aos sistemas-alvo e revertendo quaisquer alterações menores feitas, como criação de contas de administrador local. Notas detalhadas são essenciais para garantir uma limpeza eficiente. Caso não possamos acessar um sistema para remover um artefato, o cliente deve ser notificado, e o problema deve ser registrado nos apêndices do relatório. Mesmo que todas as alterações tenham sido revertidas, elas devem ser documentadas, possibilitando que o cliente rastreie qualquer alerta que possa surgir.

### 2. **Documentação e Relatório**

Antes de desconectar da rede do cliente e encerrar as atividades, é crucial documentar todos os achados que serão incluídos no relatório. Isso inclui saídas de comandos, capturas de tela, listagem de hosts afetados e qualquer outro dado específico. Devemos reunir todos os logs e resultados de varreduras, especialmente se a empresa hospedou uma máquina virtual para testes internos. Dados sensíveis, como Informações Pessoais Identificáveis (PII), não devem ser mantidos.

O relatório deve incluir:

- **Cadeia de ataque**, descrevendo etapas para comprometer o ambiente.
- **Resumo executivo** compreensível para públicos não técnicos.
- **Detalhamento dos achados** com avaliações de risco, impacto, recomendações de correção e referências externas de qualidade.
- **Instruções de reprodução** para a equipe responsável pela correção.
- **Recomendações específicas** de curto, médio e longo prazo.
- **Apêndices**, incluindo escopo do alvo, dados de OSINT, análise de quebra de senha (quando relevante), portas/serviços descobertos, hosts e contas comprometidas, alterações no sistema, análise de segurança do Active Directory e demais informações complementares.

### 3. **Reunião de Revisão do Relatório**

Após o envio do relatório preliminar, realizamos uma reunião de revisão para discutir os resultados. Esse encontro permite ao cliente fazer perguntas sobre os achados, solicitar esclarecimentos ou correções. A reunião normalmente foca nas dúvidas específicas do cliente, com um resumo breve de cada descoberta.

### 4. **Aceitação da Entrega**

A aceitação das entregas deve estar claramente definida no Escopo de Trabalho. Após o feedback do cliente e quaisquer alterações necessárias, emitimos uma versão final do relatório. Certas auditorias podem exigir um relatório marcado como "FINAL" em vez de "RASCUNHO".

### 5. **Teste de Pós-Remediação**

Para confirmar as correções, o teste de pós-remediação verifica se as vulnerabilidades relatadas foram de fato corrigidas. Em seguida, emitimos um relatório mostrando o estado antes e depois da remediação. Abaixo está um exemplo de tabela para este fim:

| # | Gravidade do Achado | Título do Achado | Status |
| --- | --- | --- | --- |
| 1 | Alto | SQL Injection | Remediado |
| 2 | Alto | Broken Authentication | Remediado |
| 3 | Alto | Upload de Arquivo Não Restrito | Remediado |
| 4 | Alto | Filtragem Web e de Saída Inadequada | Não Remediado |
| 5 | Médio | Assinatura SMB Desativada | Não Remediado |
| 6 | Baixo | Listagem de Diretório Ativada | Não Remediado |

### 6. **Papel do Pentester na Remediação**

Como o teste de penetração é uma auditoria, o pentester deve se manter imparcial e evitar implementar mudanças diretamente. Em vez disso, oferecemos conselhos gerais sobre remediação, sem detalhar mudanças exatas de configuração ou correção de código.

### 7. **Retenção de Dados**

Devemos reter evidências por um tempo após o teste, para o caso de surgirem dúvidas sobre algum achado ou para auxiliar na verificação de achados "fechados" durante a remediação. Após a conclusão do engajamento, todos os dados retidos devem ser armazenados em local seguro e criptografado, e os dados nos sistemas dos pentesters devem ser apagados.

### 8. **Encerramento**

Depois de entregar o relatório final, responder às dúvidas do cliente sobre a remediação e realizar os testes de pós-remediação, podemos encerrar o projeto. Essa fase inclui assegurar que todos os sistemas de conexão e processamento de dados foram apagados ou destruídos e que os artefatos do engajamento foram armazenados conforme as políticas da empresa e do contrato. O faturamento e a coleta de pagamento também devem ocorrer nessa fase, além de um acompanhamento com o cliente para avaliar sua satisfação.

### 9. **Reflexão e Melhoria Contínua**

Finalmente, ao concluir o engajamento, devemos refletir sobre nossas interações e identificar áreas de melhoria, tanto em habilidades técnicas quanto em habilidades interpessoais.

Perguntas

What designation do we typically give a report when it is first delivered to a client for a chance to review and comment? (One word)

- R:
    
    draft
