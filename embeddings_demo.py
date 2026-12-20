import requests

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
