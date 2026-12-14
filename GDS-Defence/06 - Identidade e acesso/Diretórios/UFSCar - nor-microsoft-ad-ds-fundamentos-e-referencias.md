---
tipo: referencia-importada
titulo_original: Microsoft AD DS — fundamentos e referências
origem_vault: Base_Conhecimento_Suporte_Ufscar
origem_arquivo: 03-Recursos/Politicas-e-Normas/NOR - Microsoft AD DS - Fundamentos e referencias.md
status_origem: rascunho
revisao_sensibilidade: higienizada
data_importacao: '2026-12-10'
tags:
- area/identidade-e-acesso
- tipo/referencia-importada
- origem/ufscar
- higienizacao/revisada
- tema/active-directory
- tema/diretorios
cobertura_conteudo: a_revisar
responsavel: gds_area_06
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Resumo higienizado com referências removidas/localizadas; validar cobertura e fontes públicas sem reintroduzir dados sensíveis.
---
# Microsoft AD DS — fundamentos e referências

> Cópia higienizada para a base de Segurança da Informação. Foram removidos metadados pessoais, referências locais não copiadas e identificadores operacionais; o vault UFSCar de origem permanece inalterado. Status de origem: rascunho. Não tratar proposta ou rascunho como política validada.

# Microsoft AD DS — fundamentos e referências

## Conceitos de navegação

| Conceito | Papel e cuidado |
|---|---|
| Floresta / domínio | Esquema e limites administrativos/de autenticação; inventariar antes de concluir abrangência |
| OU | Agrupa objetos para delegação e escopo; não concede acesso por conter usuários |
| Grupo de segurança | Reúne principais para atribuir direitos; não recebe vínculo GPO diretamente |
| CN=Users / CN=Computers | Contêineres padrão não são OUs; não presumir que aceitam vínculo direto de GPO |
| Site / subnet | Relaciona redes ao serviço de diretório; não é equivalente a OU de campus |
| GPC / GPT | Metadados da GPO no AD / arquivos no SYSVOL; as partes precisam permanecer consistentes |
| DN / GUID / SID | Caminho que muda ao mover / identidade do objeto / identidade de segurança; nome não é chave suficiente |
| RSoP | Resultado para computador e usuário específicos; lista de links não o substitui |

## Processo de GPO

A avaliação percorre local, site, domínio e cadeia de OUs do pai ao filho. Precedência considera ordem de links; ordem 1 é a de maior precedência no mesmo escopo. Enforced, bloqueio de herança, filtros de segurança, WMI, partes habilitadas e extensões modificam o resultado. Esses mecanismos não devem ser usados para resolver um conflito sem identificar sua origem. [Processamento](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/group-policy/group-policy-processing).

Aplicação requer leitura e Apply Group Policy pelo alvo. Para GPO de usuário, o computador também precisa conseguir ler a política; remover Authenticated Users indiscriminadamente pode romper a avaliação. Preservar leitura necessária sem conceder edição ampla. [Escopo](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/group-policy/group-policy-scope) e [leitura pelo computador](https://learn.microsoft.com/en-us/troubleshoot/windows-server/group-policy/cannot-apply-user-gpo-when-computer-objects-dont-have-read-permissions).

Loopback muda como configurações de usuário são obtidas a partir do computador: merge ou replace precisam de teste e finalidade explícita, especialmente em laboratórios. Não foi verificado se o ambiente o utiliza. [Referência](https://learn.microsoft.com/en-us/troubleshoot/windows-server/group-policy/loopback-processing-of-group-policy).

## Desenho e fontes oficiais

Fontes consultadas em 17/11/2026; síntese autoral, sem promessa de compatibilidade de todos os cmdlets com a plataforma dos DCs locais.

- [Desenho de OUs](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/plan/creating-an-organizational-unit-design) e [delegação](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/plan/delegating-administration-by-using-ou-objects): organizar por necessidade de administração, sem replicar organograma por hábito.
- [New-ADOrganizationalUnit](https://learn.microsoft.com/en-us/powershell/module/activedirectory/new-adorganizationalunit?view=windowsserver2025-ps): criação, DN pai explícito e proteção contra exclusão.
- [New-GPO](https://learn.microsoft.com/en-us/powershell/module/grouppolicy/new-gpo?view=windowsserver2025-ps) e [New-GPLink](https://learn.microsoft.com/en-us/powershell/module/grouppolicy/new-gplink?view=windowsserver2025-ps): objeto e vínculo são etapas diferentes.
- [Backup-GPO](https://learn.microsoft.com/en-us/powershell/module/grouppolicy/backup-gpo?view=windowsserver2025-ps), [Get-GPOReport](https://learn.microsoft.com/en-us/powershell/module/grouppolicy/get-gporeport?view=windowsserver2022-ps) e [Get-GPInheritance](https://learn.microsoft.com/en-us/powershell/module/grouppolicy/get-gpinheritance?view=windowsserver2025-ps): conteúdo, evidência e herança.
- [Grupos](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/understand-security-groups): grupos globais, locais de domínio e universais têm escopos diferentes; validar associação aninhada e privilégios.
- [Central Store ADMX/ADML](https://learn.microsoft.com/en-us/troubleshoot/windows-client/group-policy/create-and-manage-central-store): verificar versões e idiomas antes de atualizar templates; existência não foi comprovada nesta coleta.
- [Falhas de replicação](https://learn.microsoft.com/en-us/troubleshoot/windows-server/active-directory/diagnose-replication-failures) e [diagnóstico de aplicação](https://learn.microsoft.com/en-us/troubleshoot/windows-server/group-policy/applying-group-policy-troubleshooting-guidance): observar DC, cliente, horário e evento.

## Aplicação local

MAN - Microsoft - Active Directory - Estrutura instituição descreve o observado; GOV - AD - Auditoria e prioridades - 2026-11-17 separa achados e lacunas; CMP-04 - AUX-07 - Planejar e criar OU no AD e CMP-04 - AUX-08 - Planejar e criar GPO no AD descrevem mudanças futuras. A referência Microsoft não comprova plataforma Windows em todos os DCs da instituição.


## Navegação

- [[06 - Identidade e acesso/Mapa - Identidade e acesso|Mapa da área]]
- [[90 - Manutenção/Fontes UFSCar de segurança higienizadas]]
