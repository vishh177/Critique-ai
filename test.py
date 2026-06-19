from groq import Groq

client = Groq(api_key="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")

response = client.chat.completions.create(
    model="llama-3.3-70b-versatile",
    messages=[{"role": "user", "content": "Fix this bug: print(1/0)"}]
)

print(response.choices[0].message.content)