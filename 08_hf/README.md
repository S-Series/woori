# 08. Hugging Face Inference

`huggingface_hub`의 `InferenceClient`로 모델을 내 PC에 받지 않고 서버에서 돌려봄.

| 파일 | 내용 | 모델 |
|---|---|---|
| v08_02 | 질문 → LLM 답변 | `deepseek-ai/DeepSeek-V3.2` |
| v08_03 | 글 → 이미지 생성, `tti_results.jpg`로 저장 | `black-forest-labs/FLUX.1-dev` (fal-ai) |

```bash
python 08_hf/v08_02_llm.py
```

## 토큰 설정

[huggingface.co/settings/tokens](https://huggingface.co/settings/tokens)에서 토큰 발급 후 루트 `.env`에 넣음.

```
HF_TOKEN=hf_...
```

## 메모

- `provider`는 실제로 모델을 돌려주는 업체. `"auto"`면 알아서 고름
- 모델 이름 뒤 `:novita` 같은 건 업체 지정인데, 업체가 지원을 끊으면 에러남. 그때는 빼고 `auto`로
- v08_03은 `load_dotenv()`가 없어서 `.env`를 안 읽음. 터미널에서 `$env:HF_TOKEN`을 직접 넣거나 `load_dotenv()` 추가
- 이미지 생성은 무료 크레딧을 빨리 씀
