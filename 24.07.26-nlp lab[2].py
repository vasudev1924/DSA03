import nltk
nltk.download('punkt')

from nltk.tokenize import word_tokenize

text = "I love NLP."

words = word_tokenize(text)

print(words)
