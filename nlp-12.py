from nltk.stem import PorterStemmer

stemmer = PorterStemmer()

words = input("Enter words separated by space: ").split()

print("\n----- DICTIONARY WORD STRUCTURE ANALYZER -----")

for word in words:
    root = stemmer.stem(word.lower())

    if word.lower().endswith(("ing", "ed", "s", "es")):
        process = "Inflectional"
    elif word.lower().endswith(("ness", "ment", "tion", "ly", "ful")):
        process = "Derivational"
    else:
        process = "Base Word"

    print("\nWord:", word)
    print("Root/Stem:", root)
    print("Morphological Process:", process)
