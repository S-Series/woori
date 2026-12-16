import streamlit as st
from ultralytics import YOLO
import cv2

st.set_page_config(layout="wide")
st.title("실시간 탐지")

frame_placeholder = st.empty()
cap = cv2.VideoCapture("https://strm2.spatic.go.kr/live/201.stream/playlist.m3u8")

model = YOLO("yolo11n.pt")

while cap.isOpened():  
    success, frame = cap.read()
    if not success:
        break

    results = model(frame)
    annotated_frame = results[0].plot()
    frame_placeholder.image(annotated_frame, channels="BGR")

cap.release()