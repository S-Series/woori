# woori

AI 비전 · 생성형 AI 수업 실습 정리.

| 폴더 | 내용 |
|---|---|
| [01_vscode](01_vscode/README.md) | VS Code 세팅 |
| [02_anaconda](02_anaconda/README.md) | 가상환경 |
| [03_python](03_python/README.md) | 파이썬 기초 문법 |
| [04_data](04_data/README.md) | 웹캠 수집, 증강, Roboflow 라벨링 |
| [05_yolo/01_basic](05_yolo/01_basic/README.md) | YOLO 추론, 옵션, CCTV 스트림, 분류 모델 학습 |
| [05_yolo/02_expert](05_yolo/02_expert/README.md) | 추적, 히트맵, 알림, 블러, 거리, 영역·출입 카운트, 속도, SAHI, SAM |
| [06_openapi](06_openapi/README.md) | ITS 공공 API로 CCTV 주소 받아 YOLO 적용 |
| [07_groq](07_groq/README.md) | Groq LLM 호출, 대화 기억하는 챗봇 |
| [08_hf](08_hf/README.md) | Hugging Face Inference로 LLM, 이미지 생성 |
| [09_transformers](09_transformers/README.md) | 유사도, 감정 분석, 문장 생성, 요약·번역 (영어/한국어 모델) |
| [10_ocr](10_ocr/README.md) | Tesseract로 이미지 속 글자 인식 |

- [DATA.md](DATA.md): 만들고 싶은 서비스(FitMeal) 기획과 필요한 데이터

## 실행

터미널 위치를 이 폴더(루트)로 두고 실행해야 코드 안 경로가 맞음.

```bash
python 05_yolo/01_basic/v05b_03_det.py
```

새 모델 가중치(`*.pt`)랑 `runs/` 결과는 용량이 커서 올리지 않음. 가중치는 처음 실행할 때 자동으로 받아짐.
