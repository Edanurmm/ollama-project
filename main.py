import os
from dotenv import load_dotenv
import ollama

load_dotenv()

client = ollama.Client(host=os.getenv("OLLAMA_BASE_URL"))

response = client.chat(
    model=os.getenv("OLLAMA_MODEL"),
    messages=[
        {"role": "user", "content": "Selam, çalışıyor musun?"}
    ]
)

print(response["message"]["content"])