---
tipo: referencia-importada
titulo_original: CMP-02 - AUX-01 - Encaminhar computador com suspeita de comprometimento
origem_vault: Base_Conhecimento_Suporte_Ufscar
origem_arquivo: 02-Areas/Computadores/Procedimentos/Auxiliares/CMP-02 - AUX-01 - Encaminhar computador com suspeita de comprometimento.md
status_origem: rascunho
revisao_sensibilidade: higienizada
data_importacao: '2026-12-10'
tags:
- area/resposta-a-incidentes
- tipo/referencia-importada
- origem/ufscar
- higienizacao/revisada
- tema/resposta-a-incidentes
cobertura_conteudo: a_revisar
responsavel: gds_area_19
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Confirmar a origem e validar o fluxo com suporte e segurança locais antes de adotar o encaminhamento proposto.
---
# CMP-02 - AUX-01 - Encaminhar computador com suspeita de comprometimento

> Cópia higienizada para a base de Segurança da Informação. Foram removidos metadados pessoais, referências locais não copiadas e identificadores operacionais; o vault UFSCar de origem permanece inalterado. Status de origem: rascunho. Não tratar proposta ou rascunho como política validada.

# CMP-02 - AUX-01 - Encaminhar computador com suspeita de comprometimento

## Objetivo e limites
Interromper o diagnóstico de inicialização do CMP-02 quando aparecer suspeita de comprometimento e preparar encaminhamento. Não é procedimento geral de desinfecção nem substitui resposta a incidentes. Para computador que inicia normalmente, consultar diretamente o fluxo transversal, conservando o código aplicável.

## Sintomas e triagem
Falha de inicialização acompanhada de nota de extorsão, alerta de proteção ou alteração de arquivos relatada antes da falha. Perguntar horário, último funcionamento, ações anteriores, dados afetados, conexão e possíveis outros dispositivos. Tela de recuperação de criptografia ou erro de disco isolado não prova ransomware.

## Pré-requisitos
- Permissões: apenas observação e registro atribuídos ao suporte.
- Destino e contenção: {{PREENCHER: canal de incidente, autoridade e método aprovado}}.
- Segurança: não conectar backup, mídia de usuário ou disco em outra estação.
- Autorização: coleta, reparo, isolamento ou desligamento dependem do plano e da atribuição.
- Recuperação: retomada do diagnóstico normal somente após orientação responsável.

## Diagnóstico — árvore de decisão
1. Existe perigo físico/elétrico?
   - Sim: seguir o fluxo competente para proteger pessoas.
   - Não: seguir para 2.
2. Existe indício de comprometimento além da falha de boot?
   - Não: retornar ao principal, mantendo observação de novos sinais.
   - Sim ou dúvida relevante: interromper testes que alterem disco e seguir para 3.
3. Existe risco de propagação ou dano em andamento?
   - Sim: acionar imediatamente a autoridade de contenção; aplicar somente medida prevista e autorizada.
   - Não ou desconhecido: registrar estado e aguardar orientação sem iniciar reparo.
4. Há equipe responsável acessível?
   - Sim: entregar relato, horários, ativo, ações e localização de evidências.
   - Não: acionar canal alternativo e função de decisão do escalonamento; registrar pendência.
Windows/Linux: não executar reparo de boot, verificação corretiva de disco, limpeza ou reinstalação antes da avaliação quando houver suspeita. Estado de energia e rede deve ser informado, sem regra universal de desligar/manter ligado.

## Solução ou encaminhamento
Confirmar recebimento pela equipe competente e próximo responsável. Contenção específica segue [[15 - Blue Team e operações de segurança/Operações de SOC/UFSCar - gov-seguranca-malware-e-ransomware]]. A triagem não confirma causa nem autoriza apagar evidência.

## Validação com o usuário
Informar que o atendimento foi encaminhado e qual é o próximo passo conhecido. Não prometer recuperação de dados ou prazo não confirmado. Retorno ao uso exige liberação técnica definida e depois teste funcional.

## Quando escalar
Toda suspeita relevante no contexto deste auxiliar; imediato ao reconhecer dano em andamento. Destino: {{PREENCHER: função de resposta a incidentes e alternativa}}. Seguir [[19 - Resposta a incidentes/Resposta a incidentes/UFSCar - gov-escalonamento]].

## O que registrar no chamado
Relato, observação, horário/fuso, estado de energia/rede, ações já realizadas, ativo e impacto conhecidos, autorização de contenção, destino e acompanhamento.

## Casos relacionados
Nenhum caso real utilizado nesta versão.

## Notas relacionadas
- [[19 - Resposta a incidentes/Mapa - Resposta a incidentes|Mapa da área]]
- CMP-02 - Computador nao liga ou nao inicia o sistema operacional
- [[19 - Resposta a incidentes/Resposta a incidentes/UFSCar - gov-seguranca-triagem-de-incidentes]]
- [[20 - Forense digital/Conceitos/UFSCar - gov-seguranca-dados-e-evidencias]]
- [[19 - Resposta a incidentes/Resposta a incidentes/UFSCar - gov-escalonamento]]
- Erros: nenhum específico documentado.
- Ferramentas/scripts: nenhuma ferramenta adicional obrigatória; não executar amostras ou scripts de análise.

## Evidência da revisão
Fontes: [NIST SP 800-61 Rev. 3](https://csrc.nist.gov/pubs/sp/800/61/r3/final) e [CISA — checklist de ransomware](https://www.cisa.gov/sites/default/files/publications/CISA_MS-ISAC_Ransomware%20Guide_S508C.pdf), consulta em 2026-11-16. Nenhum teste em computador comprometido foi executado. Revisor e exercício de mesa: {{PREENCHER: responsáveis e ambiente}}. Manter rascunho.


## Navegação

- [[19 - Resposta a incidentes/Mapa - Resposta a incidentes|Mapa da área]]
- [[90 - Manutenção/Fontes UFSCar de segurança higienizadas]]
