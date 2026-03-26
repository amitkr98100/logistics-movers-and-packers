from sentence_transformers import SentenceTransformer, util

model = SentenceTransformer('all-MiniLM-L6-v2')

def find_similar(query, items):
    embeddings = model.encode(items, convert_to_tensor=True)
    query_emb = model.encode(query, convert_to_tensor=True)

    scores = util.cos_sim(query_emb, embeddings)
    best = scores.argmax()

    return items[best]