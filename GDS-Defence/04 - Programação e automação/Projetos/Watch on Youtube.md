---
tipo: projeto
notion_id: 1c3b843c69aa81b2820ef2906d957f45
fonte_url: https://app.notion.com/p/1c3b843c69aa81b2820ef2906d957f45
titulo_original: Watch on Youtube
caminho_original:
- GDS Defence
- Conteúdo
- Projetos
- Projetos
- Exercises Harvard CS50P
- Exercises Harvard CS50P
tags_originais:
- Regular Expressions
ultima_edicao_origem: '2025-03-27T17:39:22.971Z'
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
- pset7/watch/watch.py
codigo_github_estado: integral
codigo_github_revisao: 242fba96774a197a81a024ab85bdfc992dc92de3
codigo_github_data: '2026-12-13'
---
# Watch on Youtube

<!-- gds-git:fontes -->
## Código do GitHub

[[04 - Programação e automação/Python/Exercises Harvard CS50P|CS50P-Solutions]] · [[90 - Manutenção/Sincronização GitHub e Obsidian|Histórico de importação]]

### watch.py

[`pset7/watch/watch.py`](https://github.com/gds-domingues/CS50P-Solutions/blob/242fba96774a197a81a024ab85bdfc992dc92de3/pset7/watch/watch.py) · `a63d92e25a4f`

```python
import re

def main():
    # Prompt the user for HTML input and print the parsed YouTube video URL
    html = input("HTML: ").strip()
    print(parse(html))

def parse(s):
    try:
        # Use regular expression to find the YouTube video ID from the HTML string
        url: re.Match[str] = re.search('(?<=embed\/).*?(?=")', s)

        # Construct and return the YouTube video URL
        return f"https://youtu.be/{url.group(0)}"
    except Exception:
        # Return None if the video ID extraction fails
        return None

# Execute the main function if the script is run directly
if __name__ == "__main__":
    main()

"""
This script allows users to input HTML containing an embedded YouTube video, and it attempts to extract the video ID using a regular expression. 
If successful, it constructs the corresponding YouTube video URL and prints it. If the extraction fails or encounters an exception, the script returns None. 
The use of exception handling ensures robustness when dealing with potential errors during the extraction process.
"""
```

^gh-e849314e7f8541

### Material anterior da nota
<!-- fim-gds-git:fontes -->

It turns out that (most) YouTube videos can be embedded in other websites, just like the above. For instance, if you visit [https://youtu.be/xvFZjo5PgG0](https://youtu.be/xvFZjo5PgG0) on a laptop or desktop, click <b>Share</b>, and then click <b>Embed</b>, you’ll see [HTML](https://en.wikipedia.org/wiki/HTML) (the language in which web pages are written) like the below, which you could then copy into your own website’s source code, wherein [<code>iframe</code>](https://developer.mozilla.org/en-US/docs/Web/HTML/Element/iframe) is an HTML “element,” and <code>src</code> is one of several HTML “attributes” therein, the value of which, between quotes, is <code>https://www.youtube.com/embed/xvFZjo5PgG0</code>.

```py
<iframe width="560" height="315" src="https://www.youtube.com/embed/xvFZjo5PgG0" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>
```

Because some HTML attributes are optional, you could instead minimally embed just the below.

```py
<iframe src="https://www.youtube.com/embed/xvFZjo5PgG0"></iframe>
```

Suppose that you’d like to extract the URLs of YouTube videos that are embedded in pages (e.g., <code>https://www.youtube.com/embed/xvFZjo5PgG0</code>), converting them back to shorter, shareable <code>youtu.be</code> URLs (e.g., <code>https://youtu.be/xvFZjo5PgG0</code>) where they can be watched on YouTube itself.

In a file called <code>watch.py</code>, implement a function called <code>parse</code> that expects a <code>str</code> of HTML as input, extracts any YouTube URL that’s the value of a <code>src</code> attribute of an <code>iframe</code> element therein, and returns its shorter, shareable <code>youtu.be</code> equivalent as a <code>str</code>. Expect that any such URL will be in one of the formats below. Assume that the value of <code>src</code> will be surrounded by double quotes. And assume that the input will contain no more than one such URL. If the input does not contain any such URL at all, return <code>None</code>.

- <code>http://youtube.com/embed/xvFZjo5PgG0</code>
- <code>https://youtube.com/embed/xvFZjo5PgG0</code>
- <code>https://www.youtube.com/embed/xvFZjo5PgG0</code>

Structure <code>watch.py</code> as follows, wherein you’re welcome to modify <code>main</code> and/or implement other functions as you see fit, but you may not import any other libraries. You’re welcome, but not required, to use <code>re</code> and/or <code>sys</code>.

```py
import re
import sys

def main():
    print(parse(input("HTML: ")))

def parse(s):
    ...

...

if __name__ == "__main__":
    main()
```

- Recall that the <code>re</code> module comes with quite a few functions, per [docs.python.org/3/library/re.html](https://docs.python.org/3/library/re.html), including <code>search</code>.
- Recall that regular expressions support quite a few special characters, per [docs.python.org/3/library/re.html#regular-expression-syntax](https://docs.python.org/3/library/re.html#regular-expression-syntax).
- Because backslashes in regular expressions could be mistaken for escape sequences (like <code>\n</code>), best to use [Python’s raw string notation for regular expression patterns](https://docs.python.org/3/library/re.html#module-re). Just as format strings are prefixed with <code>f</code>, so are raw strings prefixed with <code>r</code>. For instance, instead of <code>"harvard\.edu"</code>, use <code>r"harvard\.edu"</code>.
- Note that <code>re.search</code>, if passed a pattern with “capturing groups” (i.e., parentheses), returns a “match object,” per [docs.python.org/3/library/re.html#match-objects](https://docs.python.org/3/library/re.html#match-objects), wherein matches are 1-indexed, which you can access individually with <code>group</code>, per [docs.python.org/3/library/re.html#re.Match.group](https://docs.python.org/3/library/re.html#re.Match.group), or collectively with <code>groups</code>, per [docs.python.org/3/library/re.html#re.Match.groups](https://docs.python.org/3/library/re.html#re.Match.groups).
- Note that  and <code>+</code> are “greedy,” insofar as “they match as much text as possible,” per [docs.python.org/3/library/re.html#regular-expression-syntax](https://docs.python.org/3/library/re.html#regular-expression-syntax). Adding <code>?</code> immediately after either, a la <code>?</code> or <code>+?</code>, “makes it perform the match in non-greedy or minimal fashion; as few characters as possible will be matched.”

Solved code below:

```javascript
import re

def main():
    html = input("HTML: ").strip()
    print(parse(html))

def parse(s):
    try:

        url: re.Match[s] = re.search('(?<=embed\/).*?(?=")', s)

        return f"https://youtu.be/{url.group(0)}"
    except Exception:
        return None

if __name__ == "__main__":
    main()
```

This Python code is a simple script for parsing a YouTube video URL from an HTML input. It uses the <b><code>re</code></b> module for regular expressions. Let's break down the code:

### <b>1. Importing the </b><b><code>re</code></b><b> Module:</b>import re

```py

```

This line imports the <b><code>re</code></b> module, which provides support for regular expressions.

### <b>2. </b><b><code>main</code></b><b> Function:</b>

```py
def main():
    html = input("HTML: ").strip()
    print(parse(html))
```

The <b><code>main</code></b> function is the entry point of the script. It takes user input for HTML content, strips any leading or trailing whitespaces, and then calls the <b><code>parse</code></b> function with the provided HTML.

### <b>3. </b><b><code>parse</code></b><b> Function:</b>

```py
def parse(s):
    try:
        url: re.Match[s] = re.search('(?<=embed\/).*?(?=")', s)
        return f"https://youtu.be/{url.group(0)}"
    except Exception:
        return None
```

The <b><code>parse</code></b> function attempts to extract a YouTube video ID from the provided string (<b><code>s</code></b>). Here's the breakdown:

- <b><code>url: re.Match[s] = re.search('(?<=embed\/).*?(?=")', s)</code></b>: This line uses the <b><code>re.search</code></b> function to find a match in the input string <b><code>s</code></b> based on the regular expression <b><code>'(?<=embed\/).*?(?=")'</code></b>. Let's break down the regular expression:
  - <b><code>(?<=embed\/)</code></b>: Positive lookbehind for the substring "embed/".
  - <b><code>.*?</code></b>: Non-greedy match for any characters (the video ID).
  - <b><code>(?=")</code></b>: Positive lookahead for the double-quote character, indicating the end of the match.
- <b><code>return f"https://youtu.be/{url.group(0)}"</code></b>: If a match is found, the function returns a formatted YouTube video URL using the extracted video ID.
- <b><code>except Exception: return None</code></b>: If an exception occurs during the extraction process (for example, if there is no match), the function returns <b><code>None</code></b>.

### <b>4. Executing the Program:</b>

```py
if __name__ == "__main__":
    main()
```

This block checks whether the script is being run as the main module and, if so, executes the <b><code>main</code></b> function.

In summary, the script prompts the user to input HTML content, searches for a YouTube video ID in the provided HTML using a regular expression, and if found, constructs and prints a YouTube video URL. The exception handling in the <b><code>parse</code></b> function ensures that if any issues occur during the parsing process, the script returns <b><code>None</code></b>.

## Propriedades no Notion

- **.py/file** — ["notion-file-block://1c3b843c-69aa-81b2-820e-f2906d957f45/0c8b90c7-8f23-4326-8cae-e18ff83e67b3?space_id=027a468d-21f6-409a-8d5a-7c010e8bd2ce&name=watch.py"]
- **Bloqueado por** — ["https://app.notion.com/p/1c3b843c69aa8108a940e606aa51ecdc"]
- **Bloqueando** — ["https://app.notion.com/p/1c3b843c69aa812db8dcdeec2fc1426c"]
- **Exercise Number** — 2
- **Problem Set** — 7
- **Status** — Done
- **Tags** — ["Regular Expressions"]
- **date:Deadline:is_datetime** — 0
- **userDefined:URL** — https://cs50.harvard.edu/python/2022/psets/7/watch/

Área: [[Mapa - Programação e automação]]. [Original no Notion](https://app.notion.com/p/1c3b843c69aa81b2820ef2906d957f45)
