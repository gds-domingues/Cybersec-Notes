# Response Validation

Tags: Regular Expressions
.py/file: ../../../../../../attachments/1b186b02-530b-4d55-9f39-3b239f72fd60/response.py
Exercise Number: 5
Problem Set: 7
Status: Done
URL: https://cs50.harvard.edu/python/2022/psets/7/response/

When creating a [Google Form](https://www.google.com/forms/about/) that prompts users for a short answer (or paragraph), it’s possible to enable [response validation](https://support.google.com/docs/answer/3378864) and require that the user’s input match a [regular expression](https://support.google.com/a/answer/1371415). For instance, you could require that a user input an email address with a regex like [this one](https://html.spec.whatwg.org/multipage/input.html#valid-e-mail-address):

```python
^[a-zA-Z0-9.!#$%&'*+\/=?^_`{|}~-]+@[a-zA-Z0-9](?:[a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?(?:\.[a-zA-Z0-9](?:[a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?)*$
```

Or you could more easily use Google’s built-in support for validating an email address, per the screenshot below, much like you could use a library in your own code:

![Untitled](../../../../../../attachments/05b70c2b-7078-4e28-8c74-f27da1ffb69c/Untitled.png)

In a file called `response.py`, using either [validator-collection](https://pypi.org/project/validator-collection/) or [validators](https://github.com/kvesteri/validators) from PyPI, implement a program that prompts the user for an email address via `input` and then prints `Valid` or `Invalid`, respectively, if the input is a syntatically valid email address. You may not use `re`. And do not validate whether the email address’s domain name actually exists.

- Note that you can install validator-collection with:
    
    `pip install validator-collection`
    
    Click **Homepage** to find your way to the library’s documentation.
    
- Note that you can install validators with:
    
    `pip install validators`
    
    Click **Homepage** to find your way to the library’s documentation.
    
    Solved code below:
    
    ```python
    import validators
    
    def main():
        print(validate(input("Enter your email ").strip()))
    
    def validate(address: str):
        return "Valid" if validators.email(address) else "Invalid"
    
    if __name__ == "__main__":
        main()
    ```
    
    Explanation:
    
    This Python code uses the **`validators`** library to check if a given email address is valid. Let's break down the code:
    
    ### **1. Importing the `validators` Module:**
    
    ```python
    import validators
    ```
    
    This line imports the **`validators`** module, which is an external library providing various validation functions, including email validation.
    
    ### **2. `main` Function:**
    
    ```python
    def main():
        print(validate(input("Enter your email ").strip()))
    ```
    
    The **`main`** function is the entry point of the script. It prompts the user to enter an email address, strips any leading or trailing whitespaces, calls the **`validate`** function with the provided email address, and then prints the result.
    
    ### **3. `validate` Function:**
    
    ```python
    def validate(address: str):
        return "Valid" if validators.email(address) else "Invalid"
    ```
    
    The **`validate`** function takes an email address as a parameter and uses the **`validators.email`** function to check if the given email address is valid. The **`validators.email`** function returns **`True`** if the email address is valid and **`False`** otherwise. The function then returns a string indicating whether the email is "Valid" or "Invalid."
    
    ### **4. Executing the Program:**
    
    ```python
    if __name__ == "__main__":
        main()
    ```
    
    This block checks whether the script is being run as the main module and, if so, executes the **`main`** function.
    
    In summary, the script prompts the user to input an email address, validates it using the **`validators.email`** function from the **`validators`** library, and prints whether the email address is valid or invalid. The use of the **`validators`** library simplifies the email validation process by providing a pre-built function for this specific task.