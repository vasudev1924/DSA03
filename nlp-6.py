from nltk.stem import PorterStemmer

stemmer = PorterStemmer()

words = input("Enter words separated by space: ").split()

print("\n----- WORD FORMATION ANALYSIS -----")
print("Word\t\tRoot Form\tType")

for word in words:
    root = stemmer.stem(word)

    if word.endswith(("ing", "ed", "s", "es")):
        word_type = "Inflectional"
    elif word.endswith(("ness", "ment", "tion", "ly", "ful")):
        word_type = "Derivational"
    else:
        word_type = "Base Word"

    print(word, "\t\t", root, "\t\t", word_type)
