print("skriv en mening med åäö")
sentence = input()

new_sentence = ""

for letter in sentence:
    if letter == "ö":
        new_sentence += "o"
    elif letter == "å" or letter == "ä":
        new_sentence += "a"
    else:
        new_sentence += letter

print(new_sentence)

