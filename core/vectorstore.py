import chromadb
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")
client = chromadb.Client()  # in-memory, app band hone par data hat jaata hai


def build_index(chunks, name="documind"):
    try:
        client.delete_collection(name)
    except Exception:
        pass
    collection = client.create_collection(name)

    texts = [c["text"] for c in chunks]
    embeddings = model.encode(texts).tolist()

    collection.add(
        ids=[str(i) for i in range(len(chunks))],
        documents=texts,
        embeddings=embeddings,
        metadatas=[{"page": c["page"]} for c in chunks],
    )
    return collection


def search(collection, question, k=4):
    q_emb = model.encode([question]).tolist()
    res = collection.query(query_embeddings=q_emb, n_results=k)
    return [
        {"text": doc, "page": meta["page"]}
        for doc, meta in zip(res["documents"][0], res["metadatas"][0])
    ]