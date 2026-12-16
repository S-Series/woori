from dotenv import load_dotenv
import os
from huggingface_hub import InferenceClient

load_dotenv()  # .env 의 HF_TOKEN 불러오기

client = InferenceClient(provider="auto", api_key=os.getenv("HF_TOKEN"))

answer = input("질문을 입력해주세요. : ")

completion = client.chat.completions.create(
    model="deepseek-ai/DeepSeek-V3.2:novita",
    messages=[
        {
            "role": "user",
            "content": answer
        }
    ],
)

print(completion.choices[0].message.content)