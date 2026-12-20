import requests

URL = "http://localhost:11434/api/chat"
MODEL = "llama3.2:1b"

messages = [
    {
        "role": "system",
        "content": (
            "You are a helpful assistant. "
            "Give simple, concise answers. "
            "Use facts from the conversation when relevant."
        ),
    }
]

print("Local AI Chatbot")
print("Type quit to exit or reset to clear the chat.")

while True:
    question = input("You: ").strip()

    if question.lower() == "quit":
        break

    if question.lower() == "reset":
        messages = messages[:1]
        print("Conversation cleared.")
        continue

    if not question:
        continue

    messages.append({
        "role": "user",
        "content": question,
    })

    try:
        response = requests.post(
            URL,
            json={
                "model": MODEL,
                "messages": messages,
                "stream": False,
                "options": {"temperature": 0.2},
            },
            timeout=120,
        )
        response.raise_for_status()
        answer = response.json()["message"]["content"]

    except (
        requests.RequestException, KeyError, ValueError
    ) as error:
        messages.pop()
        print("Could not get a reply:", error)
        continue

    messages.append({
        "role": "assistant",
        "content": answer,
    })

    print("Assistant:", answer)

print("Goodbye!")
