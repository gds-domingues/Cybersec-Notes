---
tipo: curso
notion_id: 1c3b843c69aa813a8386c984564599cb
fonte_url: https://app.notion.com/p/1c3b843c69aa813a8386c984564599cb
titulo_original: Cryptographic Failures
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
- OWASP
- Tópicos
tags_originais: []
ultima_edicao_origem: '2025-03-27T17:39:22.931Z'
tags:
- area/seguranca-de-aplicacoes-e-produtos
- tipo/curso
- origem/gds-defence
- tema/criptografia
- estudo/aula
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/OWASP/Tópicos/Cryptographic Failures 1c3b843c69aa813a8386c984564599cb.md
cobertura_conteudo: completa
responsavel: gds_area_08
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
notion_ids_associados:
- 1c3b843c69aa8165b62fe3bbe44378fc
- 1c3b843c69aa8171aff3f4f414549433
fontes_associadas:
- https://app.notion.com/p/1c3b843c69aa8165b62fe3bbe44378fc
- https://app.notion.com/p/1c3b843c69aa8171aff3f4f414549433
caminhos_notion_associados:
- GDS Defence / Cursos / 30 Dias de CyberSec / OWASP Top 10
- GDS Defence / Conteúdo / Cursos / Cursos / Uma Semana de CyberSec / Dias / Básico de Pentest Web / OWASP Top 10
areas_de_origem:
- 07 - Criptografia e confiança digital
cursos_associados:
- 30 Dias de CyberSec
- Uma Semana de CyberSec
papel_estudo: aula
curso: OWASP
modulo: Aulas e materiais
areas_relacionadas:
- area/criptografia-e-confianca-digital
---
# Cryptographic Failures

[[08 - Segurança de aplicações e produtos/Cursos/OWASP/00 - Curso - OWASP#Aulas e materiais|OWASP]]  ·  [[07 - Criptografia e confiança digital/Mapa - Criptografia e confiança digital|Criptografia e confiança digital]]

Também em [[01 - Fundamentos de segurança/Cursos/30 Dias de CyberSec/00 - Curso - 30 Dias de CyberSec|30 Dias de CyberSec]] · [[01 - Fundamentos de segurança/Cursos/Uma Semana de CyberSec/00 - Curso - Uma Semana de CyberSec|Uma Semana de CyberSec]]

Assunto: Cryptographic Failures
Aula: 3
Status: Done
Tipo: Teórico

Falhas Criptográficas

**Definição:**

Uma falha criptográfica refere-se a qualquer vulnerabilidade resultante do uso incorreto ou da falta de uso de algoritmos criptográficos para proteger informações sensíveis. Web apps precisam de criptografia para garantir a confidencialidade dos usuários em vários níveis.

---

### Exemplos Práticos

### 1. **Criptografia de Dados em Trânsito**

- **Situação:** Ao acessar sua conta de e-mail pelo navegador, as comunicações entre o cliente (você) e o servidor precisam ser criptografadas.
- **Objetivo:** Evitar que interceptadores ("eavesdroppers") captem os pacotes de rede e revelem o conteúdo dos e-mails.
- **Termo Técnico:** Criptografia de dados em trânsito — protege o tráfego de rede entre o cliente e o servidor.

### 2. **Criptografia de Dados em Repouso**

- **Situação:** Seus e-mails estão armazenados em um servidor do provedor de e-mail.
- **Objetivo:** O provedor de e-mail também não deve conseguir ler os e-mails dos usuários.
- **Termo Técnico:** Criptografia de dados em repouso — protege os dados armazenados no servidor.

---

### Impactos de Falhas Criptográficas

- **Divulgação Acidental de Dados Sensíveis:**
    - Dados de clientes como nomes, datas de nascimento e informações financeiras podem ser expostos.
    - Informações técnicas, como nomes de usuário e senhas, também podem ser divulgadas.
- **Exemplos Comuns de Exploração:**
    - **Man-in-the-Middle (MitM) Attacks:**
        - O atacante redireciona as conexões do usuário para um dispositivo controlado por ele.
        - Caso a criptografia seja fraca ou inexistente, o atacante pode capturar e acessar dados transmitidos.
        - **Nota:** Nem todos os ataques criptográficos requerem conhecimento avançado de redes.
- **Vulnerabilidades Simples:**
    - Em alguns casos, dados sensíveis podem ser acessados diretamente no servidor web, sem que seja necessário um ataque sofisticado.

---

### O que vem a seguir?

O aplicativo web que você está explorando contém uma dessas vulnerabilidades de falhas criptográficas. Leia o material de apoio nas próximas tarefas para entender mais detalhes sobre como essas falhas podem ser exploradas.

## Responda às perguntas abaixo

### Leia a introdução sobre Falhas Criptográficas

- [ ]  Marcar como lido

## Questões Extra

[[08 - Segurança de aplicações e produtos/Cursos/OWASP/Perguntas sobre Falhas Criptográficas|Perguntas sobre Falhas Criptográficas]]
