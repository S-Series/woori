from transformers import pipeline

classifier = pipeline("sentiment-analysis")

text = "I'm feeling really great today"
results = classifier(text)

print(f"감정 분석 결과 : {results[0]['label']}")
print(f"감정 분석 점수 : {results[0]['score']:.4f}")