# 10. OCR (Tesseract)

이미지 속 글자를 `pytesseract`로 읽어봄.

| 파일 | 내용 | 이미지 |
|---|---|---|
| v10_02 | 영어 글자 인식 | `ocr.png` |
| v10_03 | 영어 + 한국어 같이 인식 | `ocr_multy.jpg` |

```bash
python 10_ocr/v10_03_ocr_kor.py
```

## 설치

1. Tesseract 프로그램 설치 ([UB-Mannheim 설치 파일](https://github.com/UB-Mannheim/tesseract/wiki)). 설치할 때 Korean 언어 데이터 체크
2. `pip install pytesseract pillow`
3. 코드에서 설치 경로 지정

```python
pytesseract.pytesseract.tesseract_cmd = "C:/Program Files/Tesseract-OCR/tesseract.exe"
```

## 메모

- `lang="eng+kor"`처럼 `+`로 여러 언어 같이 씀
- 글자가 작거나 배경이 복잡하면 잘 못 읽음. 흑백·확대하면 나아짐
