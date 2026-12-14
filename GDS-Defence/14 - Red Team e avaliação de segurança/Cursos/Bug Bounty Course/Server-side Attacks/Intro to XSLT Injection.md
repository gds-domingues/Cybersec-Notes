---
tipo: curso
notion_id: 1c3b843c69aa81fd9a0bc8f347a1fea6
fonte_url: https://app.notion.com/p/1c3b843c69aa81fd9a0bc8f347a1fea6
titulo_original: Intro to XSLT Injection
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
- Bug Bounty Course
- Bug Bounty Hunter Courses Notes
- Server-side Attacks
- Server-side Attack Notes
tags_originais:
- XSLT Injection
ultima_edicao_origem: '2025-03-27T17:43:37.470Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/seguranca-web
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/Server-side Attacks/Server-side Attack Notes/Intro to XSLT Injection 1c3b843c69aa81fd9a0bc8f347a1fea6.md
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
modulo: Server-side Attacks
areas_relacionadas:
- area/seguranca-de-aplicacoes-e-produtos
---
# Intro to XSLT Injection

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#Server-side Attacks|Bug Bounty Course]]  ·  [[08 - Segurança de aplicações e produtos/Mapa - Segurança de aplicações e produtos|Segurança de aplicações e produtos]]

Tags: XSLT Injection
Página: 16

### XSLT Injection

A Injeção de XSLT ocorre quando a entrada do usuário é inserida em dados XSL antes da geração de saída pelo processador XSLT. Isso permite que um atacante injetar elementos XSL adicionais nos dados XSL, que o processador XSLT executará durante a geração da saída.

### Exemplo de Documento XML e XSLT

A XSLT é uma linguagem que permite a transformação de documentos XML. Por exemplo, pode selecionar nós específicos de um documento XML e alterar a estrutura XML.

**Exemplo de Documento XML:**

```xml
<?xml version="1.0" encoding="UTF-8"?>
<fruits>
    <fruit>
        <name>Apple</name>
        <color>Red</color>
        <size>Medium</size>
    </fruit>
    <fruit>
        <name>Banana</name>
        <color>Yellow</color>
        <size>Medium</size>
    </fruit>
    <fruit>
        <name>Strawberry</name>
        <color>Red</color>
        <size>Small</size>
    </fruit>
</fruits>
```

**Exemplo de Documento XSLT:**

```
<?xml version="1.0"?>
<xsl:stylesheet version="1.0" xmlns:xsl="http://www.w3.org/1999/XSL/Transform">
    <xsl:template match="/fruits">
        Here are all the fruits:
        <xsl:for-each select="fruit">
            <xsl:value-of select="name"/> (<xsl:value-of select="color"/>)
        </xsl:for-each>
    </xsl:template>
</xsl:stylesheet>
```

Neste exemplo, o documento XSLT contém um único elemento `<xsl:template>` que é aplicado ao nó `<fruits>` do documento XML. O template inclui uma string estática "Here are all the fruits:" e um loop sobre todos os nós `<fruit>` do documento XML. Para cada um desses nós, os valores dos nós `<name>` e `<color>` são impressos usando o elemento `<xsl:value-of>`. Combinando o documento XML de exemplo com os dados XSLT acima resulta na seguinte saída:

```mathematica
Here are all the fruits:
    Apple (Red)
    Banana (Yellow)
    Strawberry (Red)
```

**Elementos XSL Adicionais:**

- **`<xsl:sort>`**: Especifica como ordenar os elementos em um loop `<xsl:for-each>`. Também é possível especificar uma ordem no argumento `order`.
- **`<xsl:if>`**: Pode ser usado para testar condições sobre um nó. A condição é especificada no argumento `test`.

Por exemplo, para criar uma lista de todas as frutas de tamanho médio ordenadas por cor em ordem decrescente, você pode usar:

```
<?xml version="1.0"?>
<xsl:stylesheet version="1.0" xmlns:xsl="http://www.w3.org/1999/XSL/Transform">
    <xsl:template match="/fruits">
        Here are all fruits of medium size ordered by their color:
        <xsl:for-each select="fruit">
            <xsl:sort select="color" order="descending" />
            <xsl:if test="size = 'Medium'">
                <xsl:value-of select="name"/> (<xsl:value-of select="color"/>)
            </xsl:if>
        </xsl:for-each>
    </xsl:template>
</xsl:stylesheet>
```

A saída seria:

```mathematica
Here are all fruits of medium size ordered by their color:
    Banana (Yellow)
    Apple (Red)
```

### Injeção XSLT

A injeção XSLT ocorre quando a entrada do usuário é inserida em dados XSL antes da geração da saída pelo processador XSLT. Isso pode permitir que um atacante injete elementos XSL adicionais nos dados XSL, que serão executados pelo processador XSLT durante a geração da saída.
