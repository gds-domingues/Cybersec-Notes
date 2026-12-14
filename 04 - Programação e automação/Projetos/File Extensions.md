---
tipo: projeto
notion_id: 1c3b843c69aa812aa4dbd461e05cce98
fonte_url: https://app.notion.com/p/1c3b843c69aa812aa4dbd461e05cce98
titulo_original: File Extensions
caminho_original:
- GDS Defence
- Conteúdo
- Projetos
- Projetos
- Exercises Harvard CS50P
- Exercises Harvard CS50P
tags_originais:
- Conditionals
ultima_edicao_origem: '2025-03-27T17:39:22.978Z'
tags:
- area/programacao-e-automacao
- tipo/projeto
- origem/github
- github/codigo
- origem/gds-defence
- tecnologia/python
estado_importacao: integral
cobertura_conteudo: completa
responsavel: gds_area_04
estado_pendencia: sem_pendencias_identificadas
pendencias: []
codigo_github_projeto: CS50P-Solutions
codigo_github_arquivos:
- pset1/extensions/extensions.py
codigo_github_estado: integral
codigo_github_revisao: 242fba96774a197a81a024ab85bdfc992dc92de3
codigo_github_data: '2026-12-13'
---
# File Extensions

<!-- gds-git:fontes -->
## Código do GitHub

[[04 - Programação e automação/Python/Exercises Harvard CS50P|CS50P-Solutions]] · [[90 - Manutenção/Sincronização GitHub e Obsidian|Histórico de importação]]

### extensions.py

[`pset1/extensions/extensions.py`](https://github.com/gds-domingues/CS50P-Solutions/blob/242fba96774a197a81a024ab85bdfc992dc92de3/pset1/extensions/extensions.py) · `880b3fdcdc67`

```python
# Get user input, convert to lowercase, and remove leading/trailing whitespaces
x = input("File Name: ").lower().strip()

# Define file extensions
a, b, c, d, e, f, g = ".gif", ".jpg", ".jpeg", ".png", ".pdf", ".txt", ".zip"

# Check if each file extension is present in the user input
if a in x:
    # If true, print the corresponding MIME type
    print("image/gif")
elif b in x:
    print("image/jpeg")
elif c in x:
    print("image/jpeg")
elif d in x:
    print("image/png")
elif e in x:
    print("application/pdf")
elif f in x:
    print("text/plain")
elif g in x:
    print("application/zip")
# If none of the specified file extensions are found
else:
    # Print a default MIME type
    print("application/octet-stream")
"""
This code takes a file name as input and checks for specific file extensions. 
Depending on the extension, it prints the corresponding MIME type. 
If none of the specified file extensions are found, it prints a default MIME type
"""
```

^gh-558d5598f74681

### Material anterior da nota
<!-- fim-gds-git:fontes -->

Even though Windows and macOS sometimes hide them, most files have [file extensions](https://en.wikipedia.org/wiki/Filename_extension), a suffix that starts with a period (<code>.</code>) at the end of their name. For instance, file names for [GIFs](https://en.wikipedia.org/wiki/GIF) end with <code>.gif</code>, and file names for [JPEGs](https://en.wikipedia.org/wiki/JPEG) end with <code>.jpg</code> or <code>.jpeg</code>. When you double-click on a file to open it, your computer uses its file extension to determine which program to launch.

Web browsers, by contrast, rely on [media types](https://en.wikipedia.org/wiki/Media_type), formerly known as MIME types, to determine how to display files that live on the web. When you download a file from a web server, that server sends an [HTTP header](https://en.wikipedia.org/wiki/List_of_HTTP_header_fields), along with the file itself, indicating the file’s media type. For instance, the media type for a GIF is <code>image/gif</code>, and the media type for a JPEG is <code>image/jpeg</code>. To determine the media type for a file, a web server typically looks at the file’s extension, mapping one to the other.

See [developer.mozilla.org/en-US/docs/Web/HTTP/Basics\_of\_HTTP/MIME\_types/Common\_types](https://developer.mozilla.org/en-US/docs/Web/HTTP/Basics_of_HTTP/MIME_types/Common_types) for common types.

In a file called <code>extensions.py</code>, implement a program that prompts the user for the name of a file and then outputs that file’s media type if the file’s name ends, case-insensitively, in any of these suffixes:

- <code>.gif</code>
- <code>.jpg</code>
- <code>.jpeg</code>
- <code>.png</code>
- <code>.pdf</code>
- <code>.txt</code>
- <code>.zip</code>

If the file’s name ends with some other suffix or has no suffix at all, output <code>application/octet-stream</code> instead, which is a common default.

Recall that a <code>str</code> comes with quite a few methods, per [docs.python.org/3/library/stdtypes.html#string-methods](https://docs.python.org/3/library/stdtypes.html#string-methods).

Solved code below:

```py
# Gabriel Domingues Silva
# gabriel.domingues.silva@usp.br
# github.com/gds-domingues

x = input("File Name: ").lower().strip()

a, b, c, d, e, f, g = ".gif", ".jpg", ".jpeg", ".png", ".pdf", ".txt", ".zip"

if a in x:
    print("image/gif")
elif b in x:
    print("image/jpeg")
elif c in x:
     print("image/jpeg")
elif d in x:
     print("image/png")
elif e in x:
     print("application/pdf")
elif f in x:
     print("text/plain")
elif g in x:
     print("application/zip")
else:
     print("application/octet-stream")

```

Explanation:

Absolutely! This code segment receives a filename from the user and attempts to determine the file type based on the provided filename's extension. Let's break it down:

```py
x = input("File Name: ").lower().strip()

```

- <code>input("File Name: ")</code>: Prompts the user to input a filename.
- <code>.lower().strip()</code>: Methods chained to the input:
  - <code>.lower()</code>: Converts the input string to lowercase. This ensures that the comparison of file extensions is case-insensitive.
  - <code>.strip()</code>: Removes leading and trailing whitespace from the input string.

The following lines declare variables <code>a</code> through <code>g</code>, each holding a different file extension:

```py
a, b, c, d, e, f, g = ".gif", ".jpg", ".jpeg", ".png", ".pdf", ".txt", ".zip"

```

Now comes the conditional checks to identify the file type based on the filename's extension:

```py
if a in x:
    print("image/gif")
elif b in x:
    print("image/jpeg")
elif c in x:
    print("image/jpeg")
elif d in x:
    print("image/png")
elif e in x:
    print("application/pdf")
elif f in x:
    print("text/plain")
elif g in x:
    print("application/zip")
else:
    print("application/octet-stream")

```

- <code>if a in x:</code> checks if the string ".gif" is in the filename <code>x</code>. If found, it prints "image/gif".
- <code>elif b in x:</code> checks if the string ".jpg" is in the filename <code>x</code>. If found, it prints "image/jpeg".
- <code>elif c in x:</code> checks if the string ".jpeg" is in the filename <code>x</code>. If found, it also prints "image/jpeg".
- The pattern continues for <code>.png</code>, <code>.pdf</code>, <code>.txt</code>, and <code>.zip</code> extensions.
- <code>else:</code> If none of the specified extensions are found in the filename, it prints "application/octet-stream".

In summary, this code aims to identify the type of file based on the filename's extension by checking for specific extensions within the provided filename. If it matches any known extensions, it prints the corresponding file type. If not, it defaults to a generic file type called "application/octet-stream".

## Propriedades no Notion

- **.py/file** — ["notion-file-block://1c3b843c-69aa-812a-a4db-d461e05cce98/b1de5f1f-ec67-4827-8501-35abf7eaa19c?space_id=027a468d-21f6-409a-8d5a-7c010e8bd2ce&name=extensions.py"]
- **Bloqueado por** — ["https://app.notion.com/p/1c3b843c69aa815ea962f080eead054d"]
- **Bloqueando** — ["https://app.notion.com/p/1c3b843c69aa811fbeb7d0d47efca8ba"]
- **Exercise Number** — 3
- **Problem Set** — 1
- **Status** — Done
- **Tags** — ["Conditionals"]
- **date:Deadline:is_datetime** — 0
- **date:Deadline:start** — 2023-11-08
- **userDefined:URL** — https://cs50.harvard.edu/python/2022/psets/1/extensions/

Área: [[Mapa - Programação e automação]]. [Original no Notion](https://app.notion.com/p/1c3b843c69aa812aa4dbd461e05cce98)
