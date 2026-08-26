import random

words = ["I", "eat", "rice"]

tags = {
    "I": ["PRON"],
    "eat": ["VERB", "NOUN"],
    "rice": ["NOUN"]
}

for word in words:
    print(word, "->", random.choice(tags[word]))
