import os
from dotenv import load_dotenv

load_dotenv()  # .env 의 ITS_API_KEY 불러오기

key = os.getenv("ITS_API_KEY")
