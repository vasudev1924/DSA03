from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

documents = [
    "Python is a programming language",
    "Java is used for software development",
    "Python is used for machine learning"
]

query = input("Enter search query: ")

vectorizer = TfidfVectorizer()

doc_vectors = vectorizer.fit_transform(documents)
query_vector = vectorizer.transform([query])

scores = cosine_similarity(query_vector, doc_vectors)

for i in range(len(documents)):
    print("Document", i + 1, "Score:", round(scores[0][i], 2))
