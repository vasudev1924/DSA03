import re
from nltk.stem import PorterStemmer

stemmer = PorterStemmer()

text = input("Enter text: ")

print("\n----- STAGE 1: ORIGINAL TEXT -----")
print(text)

# Stage 2: Regular Expression Pattern Identification
print("\n----- STAGE 2: IDENTIFIED PATTERNS -----")

emails = re.findall(r'\b[\w.-]+@[\w.-]+\.\w+\b', text)
numbers = re.findall(r'\b\d+\b', text)

print("Emails:", emails if emails else "Not Available")
print("Numbers:", numbers if numbers else "Not Available")

# Extract words
words = re.findall(r'\b[a-zA-Z]+\b', text)

# Stage 3: Morphological Analysis
print("\n----- STAGE 3: MORPHOLOGICAL ANALYSIS -----")

for word in words:
    if word.endswith("ing"):
        print(word, "-> Root:", word[:-3], "(Inflectional)")
    elif word.endswith("ed"):
        print(word, "-> Root:", word[:-2], "(Inflectional)")
    elif word.endswith("ness"):
        print(word, "-> Root:", word[:-4], "(Derivational)")
    else:
        print(word, "-> Base Word")

# Stage 4: Porter Stemming
print("\n----- STAGE 4: PORTER STEMMING -----")

for word in words:
    print(word, "->", stemmer.stem(word.lower()))
