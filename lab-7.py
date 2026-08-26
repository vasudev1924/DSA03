import nltk

text = input("Enter text: ")

words = text.split()

print(nltk.pos_tag(words))
