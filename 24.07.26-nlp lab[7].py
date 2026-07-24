import nltk
nltk.download('punkt')

from nltk.tokenize import sent_tokenize

text = "I love NLP. It is interesting. I learn it every day."

sentences = sent_tokenize(text)

print(sentences)
