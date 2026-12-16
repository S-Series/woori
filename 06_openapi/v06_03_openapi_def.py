import urllib.request, json
import pandas as pd

import os
from dotenv import load_dotenv

load_dotenv()  # .env 의 ITS_API_KEY 불러오기

key = os.getenv("ITS_API_KEY")

def its_cctv(cctv_index: int = 77) -> str:
    road_type = "its",
    getType = "json"

    minX, maxX = 120.95, 127.02
    minY, maxY = 30.55, 37.69

    url_cctv = (
        f"https://openapi.its.go.kr:9443/cctvInfo"
        f"?apiKey={key}&type={road_type}&cctvType=1"
        f"&minX={minX}&maxX={maxX}"
        f"&minY={minY}&maxY={maxY}&getType={getType}"
    )

    response = urllib.request.urlopen(url_cctv)
    json_object = json.loads(response.read().decode("utf-8"))
    cctv_play = pd.json_normalize(
        json_object["response"]["data"]
    )

    test_url = cctv_play["cctvurl"][cctv_index]
    print(f"선택된 CCTV URL : {test_url},  CCTV 번호 : {cctv_index}")
    return test_url