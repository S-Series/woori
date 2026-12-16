import urllib.request
import json
import pandas as pd

import os
from dotenv import load_dotenv

load_dotenv()  # .env 의 ITS_API_KEY 불러오기

key = os.getenv("ITS_API_KEY")

road_type = "its"

minX, maxX = 120.95, 127.02
minY, maxY = 30.55, 37.69
getType = "json"

url_cctv = (
    f"https://openapi.its.go.kr:9443/cctvInfo"
    f"?apiKey={key}&type={road_type}&cctvType=1"
    f"&minX={minX}&maxX={maxX}"
    f"&minY={minY}&maxY={maxY}"
    f"&getType={getType}"
)

response = urllib.request.urlopen(url_cctv)

json_str = response.read().decode("utf-8")
json_object = json.loads(json_str)

cctv_play = pd.json_normalize(
    json_object["response"]["data"]
)

test_url = cctv_play["cctvurl"][77]
print(test_url)
