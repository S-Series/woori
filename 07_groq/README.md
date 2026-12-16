# 07. Groq LLM 챗봇

Groq API로 LLM(`openai/gpt-oss-20b`)을 호출하고 대화형 챗봇을 만들어봄.

| 파일 | 내용 |
|---|---|
| v07_02 | 한 번 질문하고 응답 전체 출력 |
| v07_03_chatbot_1 | `while` 반복 대화, 이전 대화를 `messages`에 쌓아서 기억 |
| v07_03_chatbot_2 | system 메시지로 말투 지정 ("짧게 답해") |
| v07_04 | 챗봇 실습 (작성 중) |

```bash
python 07_groq/v07_03_chatbot_2.py
```

`exit` 입력하면 종료.

## 키 설정

루트에 `.env` 파일을 만들고 키를 넣음. `.env`는 git에 안 올라가게 `.gitignore`에 들어 있음.

```
GROQ_API_KEY=gsk_...
```

## 메모

- 응답 글만 필요하면 `res.choices[0].message.content`
- LLM은 대화를 기억하지 않음. 이전 질문·답을 `messages`에 계속 붙여서 보내야 이어서 대답함
- role은 `system`(역할 지시), `user`(나), `assistant`(AI 답)
