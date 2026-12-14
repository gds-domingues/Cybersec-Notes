# Watch on Youtube

Tags: Regular Expressions
.py/file: ../../../../../../attachments/0c8b90c7-8f23-4326-8cae-e18ff83e67b3/watch.py
Exercise Number: 2
Problem Set: 7
Status: Done
URL: https://cs50.harvard.edu/python/2022/psets/7/watch/

It turns out that (most) YouTube videos can be embedded in other websites, just like the above. For instance, if you visit [https://youtu.be/xvFZjo5PgG0](https://youtu.be/xvFZjo5PgG0) on a laptop or desktop, click **Share**, and then click **Embed**, you’ll see [HTML](https://en.wikipedia.org/wiki/HTML) (the language in which web pages are written) like the below, which you could then copy into your own website’s source code, wherein [`iframe`](https://developer.mozilla.org/en-US/docs/Web/HTML/Element/iframe) is an HTML “element,” and `src` is one of several HTML “attributes” therein, the value of which, between quotes, is `https://www.youtube.com/embed/xvFZjo5PgG0`.

```python
<iframe width="560" height="315" src="https://www.youtube.com/embed/xvFZjo5PgG0" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>
```

Because some HTML attributes are optional, you could instead minimally embed just the below.

```python
<iframe src="https://www.youtube.com/embed/xvFZjo5PgG0"></iframe>
```

Suppose that you’d like to extract the URLs of YouTube videos that are embedded in pages (e.g., `https://www.youtube.com/embed/xvFZjo5PgG0`), converting them back to shorter, shareable `youtu.be` URLs (e.g., `https://youtu.be/xvFZjo5PgG0`) where they can be watched on YouTube itself.

In a file called `watch.py`, implement a function called `parse` that expects a `str` of HTML as input, extracts any YouTube URL that’s the value of a `src` attribute of an `iframe` element therein, and returns its shorter, shareable `youtu.be` equivalent as a `str`. Expect that any such URL will be in one of the formats below. Assume that the value of `src` will be surrounded by double quotes. And assume that the input will contain no more than one such URL. If the input does not contain any such URL at all, return `None`.

- `http://youtube.com/embed/xvFZjo5PgG0`
- `https://youtube.com/embed/xvFZjo5PgG0`
- `https://www.youtube.com/embed/xvFZjo5PgG0`

Structure `watch.py` as follows, wherein you’re welcome to modify `main` and/or implement other functions as you see fit, but you may not import any other libraries. You’re welcome, but not required, to use `re` and/or `sys`.

```python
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

- Recall that the `re` module comes with quite a few functions, per [docs.python.org/3/library/re.html](https://docs.python.org/3/library/re.html), including `search`.
- Recall that regular expressions support quite a few special characters, per [docs.python.org/3/library/re.html#regular-expression-syntax](https://docs.python.org/3/library/re.html#regular-expression-syntax).
- Because backslashes in regular expressions could be mistaken for escape sequences (like `\n`), best to use [Python’s raw string notation for regular expression patterns](https://docs.python.org/3/library/re.html#module-re). Just as format strings are prefixed with `f`, so are raw strings prefixed with `r`. For instance, instead of `"harvard\.edu"`, use `r"harvard\.edu"`.
- Note that `re.search`, if passed a pattern with “capturing groups” (i.e., parentheses), returns a “match object,” per [docs.python.org/3/library/re.html#match-objects](https://docs.python.org/3/library/re.html#match-objects), wherein matches are 1-indexed, which you can access individually with `group`, per [docs.python.org/3/library/re.html#re.Match.group](https://docs.python.org/3/library/re.html#re.Match.group), or collectively with `groups`, per [docs.python.org/3/library/re.html#re.Match.groups](https://docs.python.org/3/library/re.html#re.Match.groups).
- Note that  and `+` are “greedy,” insofar as “they match as much text as possible,” per [docs.python.org/3/library/re.html#regular-expression-syntax](https://docs.python.org/3/library/re.html#regular-expression-syntax). Adding `?` immediately after either, a la `?` or `+?`, “makes it perform the match in non-greedy or minimal fashion; as few characters as possible will be matched.”

Solved code below:

```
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

This Python code is a simple script for parsing a YouTube video URL from an HTML input. It uses the **`re`** module for regular expressions. Let's break down the code:

### **1. Importing the `re` Module:**import re

```python

```

This line imports the **`re`** module, which provides support for regular expressions.

### **2. `main` Function:**

```python
def main():
    html = input("HTML: ").strip()
    print(parse(html))
```

The **`main`** function is the entry point of the script. It takes user input for HTML content, strips any leading or trailing whitespaces, and then calls the **`parse`** function with the provided HTML.

### **3. `parse` Function:**

```python
def parse(s):
    try:
        url: re.Match[s] = re.search('(?<=embed\/).*?(?=")', s)
        return f"https://youtu.be/{url.group(0)}"
    except Exception:
        return None
```

The **`parse`** function attempts to extract a YouTube video ID from the provided string (**`s`**). Here's the breakdown:

- **`url: re.Match[s] = re.search('(?<=embed\/).*?(?=")', s)`**: This line uses the **`re.search`** function to find a match in the input string **`s`** based on the regular expression **`'(?<=embed\/).*?(?=")'`**. Let's break down the regular expression:
    - **`(?<=embed\/)`**: Positive lookbehind for the substring "embed/".
    - **`.*?`**: Non-greedy match for any characters (the video ID).
    - **`(?=")`**: Positive lookahead for the double-quote character, indicating the end of the match.
- **`return f"https://youtu.be/{url.group(0)}"`**: If a match is found, the function returns a formatted YouTube video URL using the extracted video ID.
- **`except Exception: return None`**: If an exception occurs during the extraction process (for example, if there is no match), the function returns **`None`**.

### **4. Executing the Program:**

```python
if __name__ == "__main__":
    main()
```

This block checks whether the script is being run as the main module and, if so, executes the **`main`** function.

In summary, the script prompts the user to input HTML content, searches for a YouTube video ID in the provided HTML using a regular expression, and if found, constructs and prints a YouTube video URL. The exception handling in the **`parse`** function ensures that if any issues occur during the parsing process, the script returns **`None`**.