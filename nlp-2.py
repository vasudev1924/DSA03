from nltk.stem import PorterStemmer

stemmer = PorterStemmer()

print("PRODUCT SEARCH WORD NORMALIZER")

query = input("Enter product search query: ")

words = query.split()

print("\nOriginal Word\tStemmed Word")

for word in words:
    stem = stemmer.stem(word.lower())
    print(word, "\t\t", stem)
