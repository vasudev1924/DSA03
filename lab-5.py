from nltk.stem import PorterStemmer

stemmer = PorterStemmer()

words = ["playing", "played", "studies", "running"]

for word in words:
    print(word, "->", stemmer.stem(word))
