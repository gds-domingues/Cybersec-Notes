import emoji

def emojize(emo):
    test = emoji.emojize(emo, language='alias')
    return test

emoticon = input("Input: ")

print(emojize(emoticon))
