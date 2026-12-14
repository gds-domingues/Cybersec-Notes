---
tipo: curso
notion_id: 1c3b843c69aa8167a793c3e46d821dd3
fonte_url: https://app.notion.com/p/1c3b843c69aa8167a793c3e46d821dd3
titulo_original: Controle de Conta de Usuário
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
- Uma Semana de CyberSec
- Dias
- Fundamentos de Windows
- Fundamentos
tags_originais: []
ultima_edicao_origem: '2025-03-27T17:42:53.903Z'
tags:
- area/fundamentos-de-seguranca
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/sistemas-operacionais
estado_importacao: integral
cobertura_conteudo: completa
responsavel: gds_area_01
estado_pendencia: sem_pendencias_identificadas
pendencias: []
areas_de_origem:
- 03 - Sistemas e endpoints
papel_estudo: aula
curso: Uma Semana de CyberSec
modulo: Aulas e materiais
areas_relacionadas:
- area/sistemas-e-endpoints
---
# Controle de Conta de Usuário

[[01 - Fundamentos de segurança/Cursos/Uma Semana de CyberSec/00 - Curso - Uma Semana de CyberSec#Aulas e materiais|Uma Semana de CyberSec]]  ·  [[03 - Sistemas e endpoints/Mapa - Sistemas e endpoints|Sistemas e endpoints]]

A grande maioria dos usuários domésticos acessa seus sistemas Windows como <b>administradores locais</b>. Como visto anteriormente, qualquer usuário com esse tipo de conta pode realizar alterações no sistema.

No entanto, para tarefas como navegar na Internet ou editar documentos no Word, não é necessário utilizar privilégios elevados. Executar o sistema com esses privilégios aumenta o risco de comprometimento, pois facilita a infecção por malware. Como a conta do usuário pode modificar o sistema, o malware também herda essas permissões, permitindo alterações prejudiciais.

---

### <b>Introdução ao UAC</b>

Para proteger usuários locais com privilégios administrativos, a Microsoft introduziu o <b>Controle de Conta de Usuário (User Account Control - UAC)</b> no Windows Vista. Apesar da curta vida útil do Vista, o UAC continuou a ser implementado nas versões subsequentes do Windows.

> Observação: O UAC, por padrão, não se aplica à conta de administrador local integrada.

---

### <b>Como o UAC Funciona?</b>

- Quando um usuário administrador faz login no sistema, a sessão não é iniciada com permissões elevadas.
- Sempre que uma operação exige privilégios mais altos, o UAC solicita a confirmação do usuário antes de executá-la.

---

### <b>Exemplo Prático</b>

1. Faça login em uma conta de administrador integrada.
2. Clique com o botão direito em um programa e selecione <b>Propriedades</b>.
3. Na aba <b>Segurança</b>, observe os usuários/grupos e suas permissões para o arquivo. Note que o usuário padrão não está listado.

### <b>Testando com um Usuário Padrão</b>

1. Faça login como usuário padrão (utilizando o <b>lusrmgr.msc</b> para encontrar as credenciais).
2. Antes de instalar o programa, observe o ícone:
   - O <b>ícone com o escudo</b> indica que o UAC será acionado para solicitar privilégios elevados.
3. Dê um duplo clique no programa. O UAC aparecerá solicitando a senha da conta de administrador.

---

### <b>Comportamento do UAC</b>

- Se a senha não for inserida após algum tempo, o UAC fecha automaticamente e o programa não é instalado.

---

### <b>Conclusão</b>

O <b>UAC</b> é uma ferramenta essencial para proteger sistemas Windows contra alterações não autorizadas, reduzindo os riscos de infecção por malware, especialmente quando contas administrativas são utilizadas. Ele oferece uma camada adicional de segurança, garantindo que operações críticas só sejam executadas com a permissão explícita do usuário.

[Original no Notion](https://app.notion.com/p/1c3b843c69aa8167a793c3e46d821dd3)
