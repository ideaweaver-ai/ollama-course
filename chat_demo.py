import requests

payload = {
    "model": "llama3.2:1b",
    "messages": [
        {"role": "user",
         "content": "Explain what a CPU does in one sentence."}
    ],
    "stream": False,
}

response = requests.post(
    "http://localhost:11434/api/chat",
    json=payload,
    timeout=120,
)
response.raise_for_status()
print(response.json()["message"]["content"])
