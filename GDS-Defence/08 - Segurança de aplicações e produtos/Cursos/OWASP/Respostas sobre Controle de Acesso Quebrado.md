---
tipo: curso
notion_id: 1c3b843c69aa818eab57d16bcff19b8f
fonte_url: https://app.notion.com/p/1c3b843c69aa818eab57d16bcff19b8f
titulo_original: Respostas sobre Controle de Acesso Quebrado
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
- OWASP
- Tópicos
- Broken Access Control
- Perguntas sobre Controle de Acesso Quebrado
tags_originais: []
ultima_edicao_origem: '2025-03-27T17:42:29.654Z'
tags:
- area/seguranca-de-aplicacoes-e-produtos
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/controle-de-acesso-quebrado
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/OWASP/Tópicos/Broken Access Control/Perguntas sobre Controle de Acesso Quebrado/Respostas sobre Controle de Acesso Quebrado 1c3b843c69aa818eab57d16bcff19b8f.md
cobertura_conteudo: completa
responsavel: gds_area_08
estado_pendencia: sem_pendencias_identificadas
pendencias: []
notion_ids_associados:
- 1c3b843c69aa817a88a8ef3f708af2a3
- 1c3b843c69aa81128f98fcd9f227f19e
fontes_associadas:
- https://app.notion.com/p/1c3b843c69aa817a88a8ef3f708af2a3
- https://app.notion.com/p/1c3b843c69aa81128f98fcd9f227f19e
caminhos_notion_associados:
- GDS Defence / Conteúdo / Cursos / Cursos / Uma Semana de CyberSec / Dias / Básico de Pentest Web / OWASP Top 10 / Broken Access Control / Perguntas sobre Controle de Acesso Quebrado
- GDS Defence / Cursos / 30 Dias de CyberSec / OWASP Top 10 / Broken Access Control / Perguntas sobre Controle de Acesso Quebrado
areas_de_origem:
- 06 - Identidade e acesso
cursos_associados:
- 30 Dias de CyberSec
- Uma Semana de CyberSec
papel_estudo: aula
curso: OWASP
modulo: Aulas e materiais
areas_relacionadas:
- area/identidade-e-acesso
---
# Respostas sobre Controle de Acesso Quebrado

[[08 - Segurança de aplicações e produtos/Cursos/OWASP/00 - Curso - OWASP#Aulas e materiais|OWASP]]  ·  [[06 - Identidade e acesso/Mapa - Identidade e acesso|Identidade e acesso]]

Também em [[01 - Fundamentos de segurança/Cursos/30 Dias de CyberSec/00 - Curso - 30 Dias de CyberSec|30 Dias de CyberSec]] · [[01 - Fundamentos de segurança/Cursos/Uma Semana de CyberSec/00 - Curso - Uma Semana de CyberSec|Uma Semana de CyberSec]]

## 1. O que é controle de acesso quebrado em segurança da informação?

Controle de acesso quebrado refere-se a uma falha de segurança onde os mecanismos que controlam quem pode acessar determinados recursos ou funcionalidades em um sistema não funcionam corretamente. Isso permite que usuários não autorizados acessem informações ou realizem ações que deveriam ser restritas.

## 2. Qual é um exemplo de página que normalmente deveria ser protegida de visitantes comuns em um site?

Um exemplo típico é a página de administração de um site. Esta página geralmente contém ferramentas e opções para gerenciar o conteúdo, usuários e configurações do site, e deve ser acessível apenas para administradores autorizados.

## 3. Quais são as duas principais consequências de um visitante comum acessar páginas protegidas?

As duas principais consequências são:

1. Visualização de informações sensíveis: O visitante pode ter acesso a dados confidenciais que não deveriam ser públicos.
2. Realização de ações não autorizadas: O visitante pode ser capaz de executar funções administrativas ou manipular dados do sistema.

## 4. Como o controle de acesso quebrado afeta a autorização em um sistema?

O controle de acesso quebrado compromete o processo de autorização, permitindo que usuários realizem ações ou acessem recursos além de suas permissões designadas. Isso efetivamente anula as regras de segurança estabelecidas, expondo o sistema a riscos significativos.

## 5. Descreva a vulnerabilidade encontrada no YouTube em 2019 relacionada ao controle de acesso quebrado.

Em 2019, descobriu-se que era possível obter frames individuais de vídeos privados no YouTube. Um pesquisador demonstrou que podia solicitar vários frames de um vídeo marcado como privado e, potencialmente, reconstruir o conteúdo do vídeo.

## 6. Por que a vulnerabilidade do YouTube foi classificada como um problema de controle de acesso quebrado?

A vulnerabilidade foi classificada como controle de acesso quebrado porque permitia o acesso a conteúdo (frames de vídeos privados) que deveria estar restrito apenas aos usuários autorizados pelo proprietário do vídeo.

## 7. Qual é a expectativa de um usuário ao marcar um vídeo como privado no YouTube?

Ao marcar um vídeo como privado, o usuário espera que o conteúdo seja acessível apenas para ele e para as pessoas específicas com quem ele decidir compartilhar. A expectativa é de total controle sobre quem pode ver o vídeo.

## 8. Como o pesquisador demonstrou a vulnerabilidade no sistema do YouTube?

O pesquisador demonstrou a vulnerabilidade solicitando múltiplos frames individuais de um vídeo marcado como privado. Ao conseguir acessar esses frames, ele mostrou que era possível, teoricamente, reconstruir partes significativas ou até mesmo o vídeo inteiro.

## 9. Que tipo de informações sensíveis podem ser expostas devido ao controle de acesso quebrado?

Informações sensíveis que podem ser expostas incluem:

- Dados pessoais de usuários
- Informações financeiras
- Documentos confidenciais
- Configurações do sistema
- Logs de atividade
- Senhas e credenciais de acesso

## 10. Além de visualizar dados sensíveis, o que mais um atacante pode fazer ao explorar controles de acesso quebrados?

Um atacante pode:

- Modificar ou deletar dados
- Executar funções administrativas
- Criar ou modificar contas de usuário
- Alterar configurações do sistema
- Instalar software malicioso
- Usar o sistema como ponto de partida para outros ataques

## 11. Por que o controle de acesso é importante em sistemas de informação?

O controle de acesso é crucial porque:

- Protege informações sensíveis
- Mantém a integridade dos dados
- Previne uso não autorizado de recursos
- Ajuda a cumprir regulamentações de privacidade e segurança
- Permite a separação de responsabilidades em uma organização
- Reduz o risco de violações de dados e ataques cibernéticos

## 12. Como o controle de acesso quebrado pode afetar a confidencialidade dos dados dos usuários?

O controle de acesso quebrado pode comprometer severamente a confidencialidade dos dados dos usuários ao permitir que pessoas não autorizadas acessem informações privadas. Isso pode resultar em violações de privacidade, roubo de identidade, e perda de confiança dos usuários no sistema.

## 13. Quais são os riscos potenciais para uma empresa se seus sistemas tiverem controles de acesso quebrados?

Os riscos potenciais incluem:

- Perda financeira devido a fraudes ou roubo de informações
- Danos à reputação e perda de confiança dos clientes
- Violações de regulamentações de privacidade e possíveis multas
- Espionagem industrial e perda de vantagem competitiva
- Interrupção de operações devido a sabotagem ou danos aos sistemas
- Custos associados à resposta a incidentes e recuperação de dados

## 14. Como o exemplo do YouTube ilustra a importância da segurança em plataformas de compartilhamento de conteúdo?

O exemplo do YouTube demonstra que mesmo grandes plataformas podem ter vulnerabilidades. Ele ressalta a importância de:

- Implementar controles de acesso robustos
- Realizar testes de segurança regulares
- Considerar cenários não convencionais de acesso a dados
- Proteger não apenas o conteúdo completo, mas também partes dele
- Manter a confiança dos usuários através de práticas de segurança sólidas

## 15. Que medidas as organizações podem tomar para prevenir problemas de controle de acesso quebrado?

As organizações podem:

- Implementar o princípio do menor privilégio
- Usar autenticação de múltiplos fatores
- Realizar auditorias de segurança regulares
- Implementar logging e monitoramento de atividades
- Treinar funcionários em práticas de segurança
- Manter sistemas e software atualizados
- Usar ferramentas de gerenciamento de identidade e acesso
- Realizar testes de penetração regularmente
- Implementar políticas de segurança robustas e garantir sua aplicação
