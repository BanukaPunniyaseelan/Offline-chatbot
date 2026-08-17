import ollama

conversation = [
    {
        "role": "system",
        "content": "You are a helpful assistant."
    }
]

print("Local AI Chatbot is ready!")
print("Type quit to stop.")
print("---")

while True:
    user_input = input("You: ")

    if user_input.lower() == "quit":
        print("Goodbye!")
        break
    conversation.append({
        "role": "user",
        "content": user_input
    })

    try:
        response = ollama.chat(
            model="llama3.2",
            messages=conversation
        )

        reply = response["message"]["content"]

        conversation.append({
            "role": "assistant",
            "content": reply
        })

        print("Bot:", reply)
        print("---")

    except Exception as e:
        print("Error:", e)
        print("---")