# Intro to XSLT Injection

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