from openai import OpenAI

# yaha apni API key lagao
client = OpenAI(api_key="")

response = client.chat.completions.create(
    model="gpt-3.5-turbo",   # ya "gpt-4"
    messages=[
        {"role": "system", "content": "You are Jarvis, a helpful assistant."},
        {"role": "user", "content": "Hello Jarvis, how are you?"}
    ]
)

print(response.choices[0].message.content)
