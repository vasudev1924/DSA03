import nltk
nltk.download('punkt')

from nltk.tokenize import word_tokenize

text = "I love NLP. NLP is interesting."

words = word_tokenize(text)

print("Total Words:", len(words))
