# 06. 공공 API (ITS CCTV)

국가교통정보센터(ITS) 오픈 API로 고속도로 CCTV 주소를 받아와 YOLO를 붙여봄.

| 파일 | 내용 |
|---|---|
| v06_01 | `.env`에서 API 키 불러오기 |
| v06_02 | CCTV 목록 요청 → JSON → pandas 표로 변환, 주소 하나 꺼내기 |
| v06_03 | 위 과정을 `its_cctv(번호)` 함수로 묶음 |
| v06_04 | 받은 CCTV 주소에 YOLO 탐지 |

```bash
python 06_openapi/v06_04_openapi_yolo.py
```

## 키 설정

루트 `.env`에 넣음. 코드에 키를 직접 쓰지 않음.

```
ITS_API_KEY=발급받은_키
```

## 메모

- 요청 주소: `https://openapi.its.go.kr:9443/cctvInfo?apiKey=...&type=its&cctvType=1&minX=..&maxX=..&minY=..&maxY=..&getType=json`
- `minX~maxY`는 경도·위도 범위. 이 안에 있는 CCTV만 돌려줌
- 응답은 `json_object["response"]["data"]` 아래 리스트, `pd.json_normalize`로 바로 표가 됨
- `cctvurl` 칸이 m3u8 스트림 주소라 `cv2.VideoCapture`에 그대로 넣으면 됨
- 키는 [공공데이터 포털 / ITS](https://www.its.go.kr/opendata/)에서 발급
