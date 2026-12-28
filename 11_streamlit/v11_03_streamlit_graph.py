import streamlit as st
from ultralytics import YOLO
import cv2
import pandas as pd

frame_box = st.empty()
chart_box = st.empty()

@st.cache_resource
def load_model() -> YOLO:
    return YOLO("yolo11n.pt")

model = load_model()

cap = cv2.VideoCapture("https://strm2.spatic.go.kr/live/201.stream/playlist.m3u8")

while cap.isOpened():
    success,frame = cap.read()
    if not success:
        break

    results = model(frame)[0]

    labels = [model.names[int(c)] for c in results.boxes.cls]

    frame_box.image(results.plot(), channels="BGR")

    label_series = pd.Series(labels, dtype=str)

    counts = label_series.value_counts()

    chart_box.bar_chart(counts)

cap.release()
