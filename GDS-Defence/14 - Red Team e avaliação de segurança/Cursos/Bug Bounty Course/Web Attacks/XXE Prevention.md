---
tipo: curso
notion_id: 1c3b843c69aa819cbb22f372e9dd2216
fonte_url: https://app.notion.com/p/1c3b843c69aa819cbb22f372e9dd2216
titulo_original: XXE Prevention
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
- Bug Bounty Course
- Bug Bounty Hunter Courses Notes
- Web Attacks
- Web Attacks Notes
tags_originais:
- XML External Entity (XXE) Injection
ultima_edicao_origem: '2025-03-27T17:41:10.475Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- tema/seguranca-web
- estudo/aula
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/Web Attacks/Web Attacks Notes/XXE Prevention 1c3b843c69aa819cbb22f372e9dd2216.md
cobertura_conteudo: completa
responsavel: gds_area_14
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
areas_de_origem:
- 08 - Segurança de aplicações e produtos
papel_estudo: aula
curso: Bug Bounty Course
modulo: Web Attacks
areas_relacionadas:
- area/seguranca-de-aplicacoes-e-produtos
---
# XXE Prevention

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#Web Attacks|Bug Bounty Course]]  ·  [[08 - Segurança de aplicações e produtos/Mapa - Segurança de aplicações e produtos|Segurança de aplicações e produtos]]

Tags: XML External Entity (XXE) Injection
Página: 17

### Prevenção de Vulnerabilidades XXE

As vulnerabilidades XXE geralmente ocorrem quando uma entrada XML insegura referencia uma entidade externa, que pode ser explorada para ler arquivos sensíveis e realizar outras ações. A prevenção dessas vulnerabilidades é relativamente mais fácil do que para outras falhas de segurança web, principalmente porque elas são causadas por bibliotecas XML desatualizadas.

### Evitando Componentes Desatualizados

Enquanto outras vulnerabilidades de validação de entrada na web (como XSS, IDOR, SQLi, e injeções de sistema operacional) são geralmente prevenidas através de práticas seguras de codificação, isso não é inteiramente necessário para prevenir vulnerabilidades XXE. Isso ocorre porque a entrada XML geralmente não é manipulada manualmente pelos desenvolvedores web, mas sim pelas bibliotecas XML incorporadas.

**Exemplo de Problema com Bibliotecas Desatualizadas:**

A função `libxml_disable_entity_loader` do PHP foi descontinuada desde a versão PHP 8.0.0 porque permite que um desenvolvedor ative entidades externas de maneira insegura, o que leva a vulnerabilidades XXE. A documentação do PHP para esta função inclui o seguinte aviso:

> Aviso
> 
> 
> Esta função foi DESCONTINUADA a partir do PHP 8.0.0. Confiar nesta função é altamente desencorajado.
> 

Além disso, editores de código comuns (como o VSCode) destacarão que esta função está obsoleta e alertarão contra seu uso:

![[99 - Anexos/GDS Defence/attachments/32c3f916-7d19-44dc-98f7-aef71bef9690/Untitled.png]]

**Nota:** Um relatório detalhado de todas as bibliotecas XML vulneráveis, com recomendações sobre como atualizá-las e usar funções seguras, pode ser encontrado na XXE Prevention Cheat Sheet da OWASP.

Além de atualizar as bibliotecas XML, devemos também atualizar quaisquer componentes que parseiam entrada XML, como bibliotecas de API como SOAP. Além disso, processadores de documentos ou arquivos que podem realizar parsing de XML, como processadores de imagens SVG ou processadores de documentos PDF, também podem ser vulneráveis a XXE, e devem ser atualizados também.

Esses problemas não são exclusivos das bibliotecas XML; o mesmo se aplica a todos os outros componentes web (como módulos Node desatualizados). Além dos gerenciadores de pacotes comuns (como npm), editores de código comuns notificarão os desenvolvedores web sobre o uso de componentes desatualizados e sugerirão alternativas. Usar as bibliotecas XML e componentes de desenvolvimento web mais recentes pode ajudar a reduzir várias vulnerabilidades web, incluindo XXE.

### Usando Configurações XML Seguras

Além de usar as bibliotecas XML mais recentes, algumas configurações XML para aplicações web podem ajudar a reduzir a possibilidade de exploração de XXE. Essas configurações incluem:

1. **Desativar Referências a Definições de Tipo de Documento (DTDs) Personalizadas**
    
    Evite permitir que a aplicação web faça referência a DTDs externas.
    
2. **Desativar Referências a Entidades XML Externas**
    
    Não permita que o XML faça referência a entidades externas.
    
3. **Desativar o Processamento de Entidades de Parâmetro**
    
    Desative o processamento de entidades de parâmetro para evitar que elas sejam usadas de forma insegura.
    
4. **Desativar Suporte para XInclude**
    
    XInclude é uma especificação que permite a inclusão de XML de documentos externos. Desative seu suporte se não for necessário.
    
5. **Prevenir Loops de Referência de Entidade**
    
    Configure o parser XML para prevenir loops de referência de entidade que podem causar problemas.
    

Além disso, é importante ter um tratamento de exceções apropriado em suas aplicações web e desativar a exibição de erros de tempo de execução nos servidores web para evitar exploração baseada em erros.

Essas configurações devem ser uma camada adicional de proteção caso a atualização de algumas bibliotecas XML seja negligenciada e devem ajudar a prevenir a exploração de XXE. No entanto, ainda poderemos estar usando bibliotecas vulneráveis e aplicando soluções alternativas contra a exploração, o que não é ideal.

### Alternativas ao XML

Dado os vários problemas e vulnerabilidades introduzidos pelos dados XML, muitos recomendam o uso de outros formatos, como JSON ou YAML. Isso inclui evitar padrões de API que dependem de XML (como SOAP) e usar APIs baseadas em JSON (como REST).

### Firewalls de Aplicação Web (WAFs)

Finalmente, usar Firewalls de Aplicação Web (WAFs) é outra camada de proteção contra exploração de XXE. No entanto, nunca devemos depender inteiramente dos WAFs e deixar o backend vulnerável, pois os WAFs podem sempre ser contornados.

4o mini
