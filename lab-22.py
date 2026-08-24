import nltk
from nltk import word_tokenize, pos_tag

nltk.download('punkt', quiet=True)
nltk.download('punkt_tab', quiet=True)
nltk.download('averaged_perceptron_tagger_eng', quiet=True)

text = input("Enter text: ")

words = word_tokenize(text)
tags = pos_tag(words)

last_noun = ""

for word, tag in tags:

    if tag.startswith("NN"):
        last_noun = word

    elif word.lower() in ["he", "she", "it", "they"]:
        print(word, "refers to", last_noun)
