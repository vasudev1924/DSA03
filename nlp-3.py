from collections import defaultdict, Counter
import re

print("SMART TEXT PREDICTION SYSTEM")

corpus = input("Enter training corpus: ")

words = re.findall(r'\b\w+\b', corpus.lower())

bigrams = []

for i in range(len(words) - 1):
    bigrams.append((words[i], words[i + 1]))

bigram_freq = Counter(bigrams)

print("\nBIGRAM TABLE")
print("-------------------------")

for bigram, count in bigram_freq.items():
    print(bigram, ":", count)

start = input("\nEnter starting word: ").lower()

next_words = []

for word1, word2 in bigrams:
    if word1 == start:
        next_words.append(word2)

if next_words:
    print("\nPossible next words:", list(set(next_words)))

    sequence = [start]
    current = start

    for i in range(5):
        possible = [w2 for w1, w2 in bigrams if w1 == current]

        if not possible:
            break

        next_word = possible[0]
        sequence.append(next_word)
        current = next_word

    print("Generated sequence:", " ".join(sequence))

else:
    print("No prediction available for this word.")
