from google import genai

client = genai.Client()

response = client.models.generate_content_stream(
    model="gemini-4-hydrogen",
    contents="こんにちは",
)

for chunk in response:
    print(chunk.text, end="", flush=True)