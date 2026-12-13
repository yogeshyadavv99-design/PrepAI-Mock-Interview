import ollama

print("Connecting to Qwen AI...")

response = ollama.chat(
    model="qwen2.5:3b",
    messages=[
        {
            "role": "user",
            "content": "Generate 5 Python developer interview questions for beginners."
        }
    ]
)

print("\nAI Generated Questions:\n")
print(response["message"]["content"])