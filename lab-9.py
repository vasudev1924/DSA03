import nltk

patterns = [
    (r".*ing$", "VBG"),
    (r".*ed$", "VBD"),
    (r".*ly$", "RB"),
    (r".*s$", "NNS"),
    (r".*", "NN")
]

tagger = nltk.RegexpTagger(patterns)

words = input("Enter words: ").split()

print(tagger.tag(words))
