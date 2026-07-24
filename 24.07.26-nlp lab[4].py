import nltk
nltk.download('stopwords')
nltk.download('punkt')

from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize

text = "I love natural language processing"

words = word_tokenize(text)

stop = set(stopwords.words('english'))

result = []

for word in words:
    if word.lower() not in stop:
        result.append(word)

print(result)
