import numpy as np
from numpy. linalg import norm
from sentence_transformers import SentenceTransformer
import matplotlib.pyplot as plt
from sklearn.decomposition import PCA

model = SentenceTransformer('all-MiniLM-L6-v2')

# print(model)

sentence_groups = {
    "Animals": [
        "The quick brown fox jumps over the lazy dog.",
        "A fast, dark-colored fox leaps above a sleepy canine.",
        "A sly fox swiftly moves past a tired hound.",
        "Dogs are loyal companions and love to play fetch.",
        "Foxes and dogs are both members of the canine family.",
    ],
    "Technology/AI": [
        "Artificial intelligence is transforming the world.",
        "Machine learning algorithms are advancing rapidly.",
        "Deep learning is a powerful branch of artificial intelligence.",
        "Robots powered by AI are becoming more common in industry.",
        "Natural language processing helps computers understand text.",
    ],
    "Food": [
        "Pizza is my favorite food to eat on weekends.",
        "Sushi is a popular Japanese dish made with rice and fish.",
        "I love making fresh noodles with fresh ingredients.",
        "I enjoy baking cakes and cookies from scratch.",
        "Many people enjoy ice cream as a dessert in the summer.",
    ],
}

sentences = [sentence for group in sentence_groups.values() for sentence in group]
embeddings = model.encode(sentences)

# # Reduce dimensions for visualization
# pca = PCA(n_components=2)
# reduced_embeddings = pca.fit_transform(embeddings)
# # Plot the embeddings
# plt.figure(figsize= (20,8))
# for i, label in enumerate(sentences):
#     x, y = reduced_embeddings[i]
#     plt.scatter(x, y)
#     plt.annotate(label, (x, y))
# plt.title('PCA Projection of Sentence Embeddings')
# plt.xlabel("Principal Component 1")
# plt.ylabel("Principal Component 2")
# plt.grid(True)
# plt. show()


def cosine_similarity(a, b):
    return np.dot(a, b) / (norm(a) * norm(b))

def euclidean_distance(a, b):
    return norm(a - b)

def dot_product(a, b):
    return np.dot(a, b)

# Select pairs of sentences to compare
pairs = [
    (0, 1),  # Similar sentences (Animals)
    (0, 2),  # Similar sentences (Animals)
    (3, 4),  # Similar sentences (Animals)
    (5, 6),  # Similar sentences (Technology/AI)
    (5, 7),  # Similar sentences (Technology/AI)
    (10, 11),  # Similar sentences (Food)
    (10, 12),  # Similar sentences (Food)
    (0, 5),  # Dissimilar sentences (Animals vs Technology/AI)
    (0, 10),  # Dissimilar sentences (Animals vs Food)
    (5, 10),  # Dissimilar sentences (Technology/AI vs Food)
]
# Compute and display similarity metrics
for idx1, idx2 in pairs:
    emb1 = embeddings[idx1]
    emb2 = embeddings[idx2]
    print (f"\nComparing: \n{sentences [idx1]} \n{sentences [idx2]} \n\n")
    print(f"Cosine Similarity: {cosine_similarity(emb1, emb2): .4f}")
    print(f'Euclidean Distance: {euclidean_distance(emb1, emb2) : .4f}')
    print (f'Dot Product: {dot_product(emb1, emb2): .4f}')
    print("-" * 50)


def semantic_search(query, corpus, corpus_embeddings, top_k=5):
    # Generate embedding for the query
    query_embedding = model.encode([query])[0]
    # Compute similarities
    similarities = [dot_product(query_embedding, doc_embedding) for doc_embedding in corpus_embeddings]
    # Get top_k results
    top_k_indices = np.argsort(similarities)[-top_k:][::-1]
    print (f"\nQuery: {query} \nTop {top_k} results:")
    for idx in top_k_indices:
        print(f'Score: {similarities[idx]:.4f} | Document: {corpus[idx]}')

# Example query
query = "what to eat tonight"
# Perform semantic search
semantic_search(query, sentences, embeddings, top_k=5)

# Example query
query = "what is latest in AI"
# Perform semantic search
semantic_search(query, sentences, embeddings, top_k=3)

# Example query
query = "what is my favourite animal"
# Perform semantic search
semantic_search(query, sentences, embeddings, top_k=3)