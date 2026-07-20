from nltk.stem import PorterStemmer

ps = PorterStemmer()

words = [
    "playing",
    "played",
    "relational",
    "studies",
    "happiness",
    "monitoring",
    "running"
]

for word in words:
    print(word, "->", ps.stem(word))
