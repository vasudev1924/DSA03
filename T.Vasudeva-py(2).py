from nltk.stem import PorterStemmer

ps = PorterStemmer()

text = input("Enter the text: ")

words = text.split()

print("Original Words:", words)

print("Stemmed Words:")
for word in words:
    print(ps.stem(word), end=" ")
