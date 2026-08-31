from nltk.stem import PorterStemmer
import re

stemmer = PorterStemmer()

text = input("Enter news headline or article text: ")

# Extract words
words = re.findall(r'\b[a-zA-Z]+\b', text.lower())

print("\n----- ORIGINAL TO STEM MAPPING -----")

stems = []

for word in words:
    stem = stemmer.stem(word)
    stems.append(stem)
    print(word, "->", stem)

# Unique normalized vocabulary
unique_stems = sorted(set(stems))

print("\n----- UNIQUE NORMALIZED VOCABULARY -----")
print(unique_stems)
