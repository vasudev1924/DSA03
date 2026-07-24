from nltk.stem import PorterStemmer

ps = PorterStemmer()

words = ["university", "universe", "organization", "organ", "running"]

print("Word\tStem")

for word in words:
    print(word, "\t", ps.stem(word))
