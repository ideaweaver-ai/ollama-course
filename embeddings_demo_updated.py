import requests
import math

sentences = [
    "My laptop battery runs out quickly.",
    "My notebook loses its charge very fast.",
    "I like cooking pasta.",
]

response = requests.post(
    "http://localhost:11434/api/embed",
    json={
        "model": "nomic-embed-text",
        "input": sentences,
    },
    timeout=120,
)
response.raise_for_status()
vectors = response.json()["embeddings"]

print("Number of vectors:", len(vectors))
print("Numbers in first vector:", len(vectors[0]))
print("First five numbers:", vectors[0][:5])


def cosine_similarity(a, b):
    dot = sum(x * y for x, y in zip(a, b))
    length_a = math.sqrt(sum(x * x for x in a))
    length_b = math.sqrt(sum(y * y for y in b))
    return dot / (length_a * length_b)


print("Battery vs charge:",
      round(cosine_similarity(vectors[0], vectors[1]), 3))

print("Battery vs pasta:",
      round(cosine_similarity(vectors[0], vectors[2]), 3))
