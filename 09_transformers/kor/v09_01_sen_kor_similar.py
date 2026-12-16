from sentence_transformers import SentenceTransformer, util

model = SentenceTransformer("jhgan/ko-sroberta-multitask")

sen1 = "너무 졸리다"
sen2 = "이번 주말에 마이마이 하러 갈 거야"

emb1 = model.encode(sen1, convert_to_tensor=True)
emb2 = model.encode(sen2, convert_to_tensor=True)

print(emb1)
print(emb2)

cos_sim = util.pytorch_cos_sim(emb1, emb2)
print(cos_sim)