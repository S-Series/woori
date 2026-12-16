from groq import Groq
import os
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

messages = [{"role": "system", "content": "너는 친절한 AI 도우미야. 짧게 답해."}]

while True:
    q = input("나: ")
    if q == "exit":
        break

    messages.append({"role": "user", "content": q})
    res = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=messages,
    )
    answer = res.choices[0].message.content
    print("AI:", answer)

    messages.append({"role": "assistant", "content": answer})