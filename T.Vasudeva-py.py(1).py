from nltk.stem import PorterStemmer

ps = PorterStemmer()

words = ["playing", "studies", "relational", "running", "happiness"]

for word in words:
    print(word, "->", ps.stem(word))
