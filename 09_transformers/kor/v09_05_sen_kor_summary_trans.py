from transformers import pipeline
from deep_translator import MyMemoryTranslator

def trans_ko_to_en(text:str) -> str:
    translated = MyMemoryTranslator(source="ko-KR", target="en-US").translate(text=text)
    return translated

summarizer = pipeline("summarization", model="eenzeenee/t5-base-korean-summarization")

text = """
원스 어폰 어 타임은 2011년 10월 23일부터 2018년 5월 18일까지 ABC에서 일곱 시즌 동안 방영된 미국의 판타지 드라마 시리즈다. 이야기는 동화가 실제로 일어나는 환상의 세계와 메인주의 가상 해안 마을 스토리브룩을 오가며 펼쳐진다. 현실 세계 이야기는 엠마 스완과 그녀의 열 살 아들 헨리 밀스를 중심으로 전개되며, 헨리는 마을 사람들이 모두 동화 속 인물이라는 사실을 알게 된다. 시청자는 마을 사람들이 동화 속 인물이었던 시절의 과거 이야기를 현실 세계의 이야기와 함께 보게 된다. 마지막 일곱 번째 시즌에서는 워싱턴주 시애틀의 가상 동네 하이페리온 하이츠를 배경으로, 어른이 된 헨리와 그의 아내, 딸이 새 이야기를 이끈다.
이 작품은 로스트와 트론: 새로운 시작의 작가 에드워드 키치스와 애덤 호로위츠가 만들었다. 호로위츠는 세상에 어둠이 너무 많다고 느껴 낙관을 중심에 둔 작품을 만들고 싶었다고 말했다. 키치스는 삶의 온갖 시련 속에서도 버티며 어둠 속에서 빛을 찾을 수 있다는 것, 삶이 나아질 거라고 믿는 힘이 이 작품의 핵심이라고 설명했다. 주연 제니퍼 모리슨은 이 드라마가 희망과 긍정, 연결에 관한 이야기이며 사람들이 스스로를 믿고 원하는 삶을 꿈꾸도록 격려한다고 말했다.
스핀오프 시리즈인 원스 어폰 어 타임 인 원더랜드는 루이스 캐럴의 1865년 소설 이상한 나라의 앨리스 주인공을 다룬 13부작으로, 2013년 10월 10일 첫 방송을 시작해 2014년 4월 3일 막을 내렸다.
"""

summary = summarizer(
    "summarize: " + text,  # 이 모델은 앞에 "summarize: "를 붙여야 요약한다
    min_length=50,
    max_length=70,
    do_sample=False
)

sum_text = summary[0]['summary_text']
en_sum_text = trans_ko_to_en(sum_text)

print(sum_text)
print(en_sum_text)
