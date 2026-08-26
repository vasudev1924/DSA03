import random

text = "i like python and python is easy"

words = text.split()
bigrams = {}

for i in range(len(words) - 1):
    if words[i] not in bigrams:
        bigrams[words[i]] = []
    bigrams[words[i]].append(words[i + 1])

word = "python"
sentence = [word]

for i in range(4):
    if word in bigrams:
        word = random.choice(bigrams[word])
        sentence.append(word)
    else:
        break

print("Generated text:", " ".join(sentence))
