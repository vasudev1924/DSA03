import nltk
nltk.download('punkt')

from nltk.tokenize import word_tokenize

text = "NLP is interesting. NLP is useful."

words = word_tokenize(text)

freq = {}

for word in words:
    if word.isalpha():
        word = word.lower()
        if word in freq:
            freq[word] += 1
        else:
            freq[word] = 1

print(freq)
