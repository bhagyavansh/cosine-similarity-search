import numpy as np

documents = [
    "Python is a popular programming language for AI and data science",
    "Machine learning models learn patterns from data",
    "Cats are independent animals that love to sleep",
    "Neural networks are inspired by the human brain",
    "Dogs are loyal animals and need daily exercise",
    "Deep learning is a subset of machine learning using neural networks",
    "Natural language processing helps computers understand human language",
    "Transformers use attention mechanisms to process sequences",
    "The stock market moves based on investor sentiment and news",
    "Cricket is one of the most popular sports in India",
    "Cloud computing allows scalable storage and computation on demand",
    "Elephants are the largest land animals and live in herds",
]

def cosine_similarity(vec1, vec2):
    dot_product = np.dot(vec1, vec2)
    norm1 = np.linalg.norm(vec1)
    norm2 = np.linalg.norm(vec2)
    return dot_product / (norm1 + norm2)

def build_vocabulary(docs):
    vocab = set()
    for doc in docs:
        words = doc.lower().split()
        vocab.update(words)
    return sorted(list(vocab))

def text_to_vector(text, vocab):
    words = text.lower().split()
    vector = [words.count(word) for word in vocab]
    return np.array(vector)

def search(query, documents):
    vocab = build_vocabulary(documents + [query])
    query_vector = text_to_vector(query, vocab)
    results = []
    for doc in documents:
        doc_vector = text_to_vector(doc, vocab)
        similarity = cosine_similarity(query_vector, doc_vector)
        results.append((doc, similarity))
    results.sort(key=lambda x: x[1], reverse=True)
    return results

query = input("Enter your search query: ")
results = search(query, documents)
print(f"\nQuery: '{query}'\n")
for doc, score in results:
    print(f"Score: {score:.3f} | {doc}")