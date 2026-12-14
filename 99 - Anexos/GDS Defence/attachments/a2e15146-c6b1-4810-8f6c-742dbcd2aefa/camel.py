camel_case_input = input("Enter a variable name in camel case: ")

snake_case_output = ''
for char in camel_case_input:

    if char.isupper():
        snake_case_output += '_' + char.lower()
    else:
        snake_case_output += char

print(f"The snake case version is: {snake_case_output}")
