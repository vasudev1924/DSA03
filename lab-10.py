words = input("Enter words: ").split()

tags = []

for word in words:
    if word.endswith("ing"):
        tags.append("VBG")
    else:
        tags.append("NN")

print(list(zip(words, tags)))
