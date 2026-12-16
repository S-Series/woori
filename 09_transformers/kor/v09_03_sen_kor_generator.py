from transformers import pipeline

generator = pipeline("text-generation", model="skt/kogpt2-base-v2")

answer = input("생성 문장을 입력해주세요 : ")

result = generator(
    answer,
    max_new_tokens=50,
    num_return_sequences=1,
    truncation=True,
    repetition_penalty=1.5
)

print(result[0]["generated_text"])