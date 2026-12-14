# CS50 P-Shirt

Tags: File I/O
.py/file: ../../../../../../attachments/8269e022-e7f1-4503-9d9f-8faabad1477e/shirt.py
Exercise Number: 4
Problem Set: 6
Status: Done
URL: https://cs50.harvard.edu/python/2022/psets/6/shirt/

After finishing CS50 itself, students on campus at Harvard traditionally receive their very own [I took CS50](https://cs50.harvardshop.com/collections/print/products/i-took-cs50-unisex-t-shirt) t-shirt. No need to buy one online, but like to try one on virtually?

In a file called `shirt.py`, implement a program that expects exactly two command-line arguments:

- in `sys.argv[1]`, the name (or path) of a JPEG or PNG to read (i.e., open) as input
- in `sys.argv[2]`, the name (or path) of a JPEG or PNG to write (i.e., save) as output

The program should then overlay [shirt.png](https://cs50.harvard.edu/python/2022/psets/6/shirt/shirt.png) (which has a transparent background) on the input after resizing and cropping the input to be the same size, saving the result as its output.

Open the input with `Image.open`, per [pillow.readthedocs.io/en/stable/reference/Image.html#PIL.Image.open](https://pillow.readthedocs.io/en/stable/reference/Image.html#PIL.Image.open), resize and crop the input with `ImageOps.fit`, per [pillow.readthedocs.io/en/stable/reference/ImageOps.html#PIL.ImageOps.fit](https://pillow.readthedocs.io/en/stable/reference/ImageOps.html#PIL.ImageOps.fit), using default values for `method`, `bleed`, and `centering`, overlay the shirt with `Image.paste`, per [pillow.readthedocs.io/en/stable/reference/Image.html#PIL.Image.Image.paste](https://pillow.readthedocs.io/en/stable/reference/Image.html#PIL.Image.Image.paste), and save the result with `Image.save`, per [pillow.readthedocs.io/en/stable/reference/Image.html#PIL.Image.Image.save](https://pillow.readthedocs.io/en/stable/reference/Image.html#PIL.Image.Image.save).

The program should instead exit via `sys.exit`:

- if the user does not specify exactly two command-line arguments,
- if the input’s and output’s names do not end in `.jpg`, `.jpeg`, or `.png`, case-insensitively,
- if the input’s name does not have the same extension as the output’s name, or
- if the specified input does not exist.

Assume that the input will be a photo of someone posing in just the right way, like [these demos](https://cs50.harvard.edu/python/2022/psets/6/shirt/#demos), so that, when they’re resized and cropped, the shirt appears to fit perfectly.

If you’d like to run your program on a photo of yourself, first drag the photo over to VS Code’s file explorer, into the same folder as `shirt.py`. No need to submit any photos with your code. But, if you would like, you’re welcome (but not expected) to share a photo of yourself wearing your virtual shirt in any of [CS50’s communities](https://cs50.harvard.edu/python/communities)!

- Note that you can determine a file’s extension with `os.path.splitext`, per [docs.python.org/3/library/os.path.html#os.path.splitext](https://docs.python.org/3/library/os.path.html#os.path.splitext).
- Note that `open` can `raise` a `FileNotFoundError`, per [docs.python.org/3/library/exceptions.html#FileNotFoundError](https://docs.python.org/3/library/exceptions.html#FileNotFoundError).
- Note that the `Pillow` package comes with quite a few classes and methods, per [pypi.org/project/Pillow](https://pypi.org/project/Pillow/). You might find its [handbook](https://pillow.readthedocs.io/en/stable/handbook/) and [reference](https://pillow.readthedocs.io/en/stable/reference/) helpful to skim. You can install the package with:
- You can open an image (e.g., `shirt.png`) with code like:

```python
shirt **=** Image.**open**("shirt.png")
```

You can get the width and height, respectively, of that image as a `tuple` with code like:

```python
size **=** shirt.size
```

And you can overlay that image on top of another (e.g., `photo`) with code like

```python
photo.**paste**(shirt, shirt)
```

wherein the first `shirt` represents the image to overlay and the second `shirt` represents a “mask” indicating which pixels in `photo` to update.

- Note that you can open an image (e.g., `shirt.png`) in VS Code by running

```python
code shirt.png
```

or by double-clicking its icon in VS Code’s file explorer.

Solved code below:

```python
def main():
    arguments_check()
    extention_check()
    shirt_resize()

def arguments_check():
    if len(sys.argv) > 3:
        sys.exit('Too many arguments')
    elif len(sys.argv) < 3:
        sys.exit('Too few arguments')
    elif not os.path.isfile(sys.argv[1]):
        sys.exit("Invalid Path")

def shirt_resize():
    try:
        shirt = Image.open('shirt.png')
        image = Image.open(sys.argv[1])

        image = ImageOps.fit(image, shirt.size)
        image.paste(shirt,shirt)

        image.save(sys.argv[2])

    except FileNotFoundError:
        sys.exit('File not found')

def extention_check():
    a, b = os.path.splitext(sys.argv[1])
    c, d = os.path.splitext(sys.argv[2])
    if b != d:
        sys.exit('Files must have same extention')
        
if __name__ == "__main__":
    main()
```

Explanation:

This Python script performs certain checks and manipulations related to image files. Let's break down the code:

1. **`main()`** function: This is the main entry point for the script. It calls three functions - **`arguments_check()`**, **`extention_check()`**, and **`shirt_resize()`** - in a sequence.
2. **`arguments_check()`** function: This function checks the command line arguments passed to the script using **`sys.argv`**. It exits the script with an error message in case of the following conditions:
    - If there are more than 3 arguments, it exits with a message indicating too many arguments.
    - If there are fewer than 3 arguments, it exits with a message indicating too few arguments.
    - If the first argument (assumed to be a file path) does not correspond to an existing file, it exits with a message indicating an invalid path.
3. **`shirt_resize()`** function: This function attempts to open two image files - 'shirt.png' and the first command line argument (assumed to be an image file). It then resizes the second image to the size of the 'shirt.png' image using **`ImageOps.fit`**. After that, it pastes the 'shirt.png' image onto the resized image. Finally, it saves the resulting image to the path specified in the second command line argument.
4. **`extention_check()`** function: This function checks whether the file extensions of the first and second command line arguments match. If they do not match, it exits with a message indicating that the files must have the same extension.
5. **`if __name__ == "__main__":`** block: This block ensures that the **`main()`** function is only called when the script is run directly (not imported as a module). This is a common Python idiom to separate the script's code from code that may be used if the script is imported as a module.

In summary, the script is designed to take two command line arguments (file paths), resize the first image to the size of a 'shirt.png' image, paste the 'shirt.png' image onto the resized image, and save the resulting image to a specified path. It performs checks to ensure the correct number of arguments, valid file paths, and matching file extensions. If any of these conditions are not met, the script exits with an appropriate error message.