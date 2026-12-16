from sentence_transformers import SentenceTransformer, util

model = SentenceTransformer("all-MiniLM-L6-v2")

sen1 = "It's too sleepy"
sen2 = "I'll gonna play maimai this weekend"

emb1 = model.encode(sen1, convert_to_tensor=True)
emb2 = model.encode(sen2, convert_to_tensor=True)

print(emb1)
print(emb2)

cos_sim = util.pytorch_cos_sim(emb1, emb2)
print(cos_sim)