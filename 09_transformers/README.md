# 09. Transformers (문장 처리)

`transformers`의 `pipeline`, `sentence_transformers`로 모델을 내 PC에 받아서 돌려봄.
같은 실습을 영어 모델(`eng/`)과 한국어 모델(`kor/`)로 나눠서 해봄.

| 번호 | 내용 | eng 모델 | kor 모델 |
|---|---|---|---|
| 01 | 두 문장 유사도 (코사인) | `all-MiniLM-L6-v2` | `jhgan/ko-sroberta-multitask` |
| 02 | 감정 분석 | 기본 모델 (POSITIVE/NEGATIVE) | `tabularisai/multilingual-sentiment-analysis` (5단계) |
| 03 | 이어 쓰기 (문장 생성) | `gpt2` | `skt/kogpt2-base-v2` |
| 04 | 요약 | `t5-small` | `eenzeenee/t5-base-korean-summarization` |
| 05 | 요약 + 번역 | 영어 요약 → 한국어 | 한국어 요약 → 영어 |

```bash
python 09_transformers/kor/v09_04_sen_kor_summary.py
```

처음 실행할 때 모델을 받아서 오래 걸림(수백 MB ~ 1GB). 그다음부터는 캐시 사용.

## 메모

- 유사도는 1에 가까울수록 비슷한 문장
- 감정 분석 다국어 모델은 Very Negative ~ Very Positive 5단계로 나옴
- kogpt2는 같은 말을 반복하기 쉬워서 `repetition_penalty=1.5`로 억제
- 한국어 요약 모델은 원문 앞에 `"summarize: "`를 붙여야 함
- 번역은 `deep_translator`의 `MyMemoryTranslator` (무료, 한 번에 500자 정도까지)
