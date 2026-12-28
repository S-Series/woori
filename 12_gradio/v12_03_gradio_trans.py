import gradio as gr
from deep_translator import MyMemoryTranslator

def trans_en_to_ko(sentence:str) -> str:
    translated_sen = MyMemoryTranslator(source="en-US", target="ko-KR").translate(sentence)
    return translated_sen

gr.Interface(
    fn=trans_en_to_ko,
    inputs="text",
    outputs="text",
    title="간단한 번역 웹 사이트",
    description="영어를 넣으면 한국어로 반환"
).launch()