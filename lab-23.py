import nltk
from nltk import sent_tokenize, word_tokenize

nltk.download('punkt', quiet=True)
nltk.download('punkt_tab', quiet=True)

text = input("Enter text: ")

sentences = sent_tokenize(text)

score = 0

for i in range(len(sentences) - 1):

    words1 = set(word_tokenize(sentences[i].lower()))
    words2 = set(word_tokenize(sentences[i + 1].lower()))

    common = words1.intersection(words2)

    if common:
        score += 1

print("Coherence Score:", score)

if score == len(sentences) - 1:
    print("Text is highly coherent")
elif score > 0:
    print("Text is partially coherent")
else:
    print("Text has low coherence")
