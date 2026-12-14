# File Extensions

Tags: Conditionals
.py/file: ../../../../../../attachments/b1de5f1f-ec67-4827-8501-35abf7eaa19c/extensions.py
Deadline: November 8, 2023
Exercise Number: 3
Problem Set: 1
Status: Done
URL: https://cs50.harvard.edu/python/2022/psets/1/extensions/

Even though Windows and macOS sometimes hide them, most files have [file extensions](https://en.wikipedia.org/wiki/Filename_extension), a suffix that starts with a period (`.`) at the end of their name. For instance, file names for [GIFs](https://en.wikipedia.org/wiki/GIF) end with `.gif`, and file names for [JPEGs](https://en.wikipedia.org/wiki/JPEG) end with `.jpg` or `.jpeg`. When you double-click on a file to open it, your computer uses its file extension to determine which program to launch.

Web browsers, by contrast, rely on [media types](https://en.wikipedia.org/wiki/Media_type), formerly known as MIME types, to determine how to display files that live on the web. When you download a file from a web server, that server sends an [HTTP header](https://en.wikipedia.org/wiki/List_of_HTTP_header_fields), along with the file itself, indicating the file’s media type. For instance, the media type for a GIF is `image/gif`, and the media type for a JPEG is `image/jpeg`. To determine the media type for a file, a web server typically looks at the file’s extension, mapping one to the other.

See [developer.mozilla.org/en-US/docs/Web/HTTP/Basics_of_HTTP/MIME_types/Common_types](https://developer.mozilla.org/en-US/docs/Web/HTTP/Basics_of_HTTP/MIME_types/Common_types) for common types.

In a file called `extensions.py`, implement a program that prompts the user for the name of a file and then outputs that file’s media type if the file’s name ends, case-insensitively, in any of these suffixes:

- `.gif`
- `.jpg`
- `.jpeg`
- `.png`
- `.pdf`
- `.txt`
- `.zip`

If the file’s name ends with some other suffix or has no suffix at all, output `application/octet-stream` instead, which is a common default.

Recall that a `str` comes with quite a few methods, per [docs.python.org/3/library/stdtypes.html#string-methods](https://docs.python.org/3/library/stdtypes.html#string-methods).

Solved code below:

```python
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

```python
x = input("File Name: ").lower().strip()

```

- `input("File Name: ")`: Prompts the user to input a filename.
- `.lower().strip()`: Methods chained to the input:
    - `.lower()`: Converts the input string to lowercase. This ensures that the comparison of file extensions is case-insensitive.
    - `.strip()`: Removes leading and trailing whitespace from the input string.

The following lines declare variables `a` through `g`, each holding a different file extension:

```python
a, b, c, d, e, f, g = ".gif", ".jpg", ".jpeg", ".png", ".pdf", ".txt", ".zip"

```

Now comes the conditional checks to identify the file type based on the filename's extension:

```python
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

- `if a in x:` checks if the string ".gif" is in the filename `x`. If found, it prints "image/gif".
- `elif b in x:` checks if the string ".jpg" is in the filename `x`. If found, it prints "image/jpeg".
- `elif c in x:` checks if the string ".jpeg" is in the filename `x`. If found, it also prints "image/jpeg".
- The pattern continues for `.png`, `.pdf`, `.txt`, and `.zip` extensions.
- `else:` If none of the specified extensions are found in the filename, it prints "application/octet-stream".

In summary, this code aims to identify the type of file based on the filename's extension by checking for specific extensions within the provided filename. If it matches any known extensions, it prints the corresponding file type. If not, it defaults to a generic file type called "application/octet-stream".