import pytesseract
from PIL import Image

pytesseract.pytesseract.tesseract_cmd = "C:/Program Files/Tesseract-OCR/tesseract.exe"

image = Image.open("10_ocr/ocr.png")

results = pytesseract.image_to_string(
    image=image,
    lang="eng"
)

print(results)
