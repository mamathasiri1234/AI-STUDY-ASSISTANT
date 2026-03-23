import ollama

def chat(messages, user_input):
    messages.append({"role": "user", "content": user_input})

    response = ollama.chat(
        model="llama3",
        messages=messages
    )

    reply = response['message']['content']
    messages.append({"role": "assistant", "content": reply})

    return reply, messages