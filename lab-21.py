import nltk
from nltk import word_tokenize, pos_tag

nltk.download('punkt', quiet=True)
nltk.download('punkt_tab', quiet=True)
nltk.download('averaged_perceptron_tagger_eng', quiet=True)

sentence = input("Enter a sentence: ")

words = word_tokenize(sentence)
tags = pos_tag(words)

print("Nouns:")

for word, tag in tags:
    if tag.startswith("NN"):
        print(word, "-> Entity")
