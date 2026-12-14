Input = input("Input: ")
string = []
for c in Input:
    if c != 'a' and c != 'e' and c != 'i' and c != 'o' and c != 'u' and c != 'A' and c != 'E' and c != 'I' and c != 'O' and c != 'U':
        string.append(c)
final = "".join(string)
print("Output", final)
