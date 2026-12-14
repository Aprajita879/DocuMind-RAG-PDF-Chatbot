from core.loader import load_pdf
from core.chunker import chunk_pages
from core.vectorstore import build_index, search

pages = load_pdf("sample.pdf")
chunks = chunk_pages(pages)
collection = build_index(chunks)

question = input("Sawal poochho: ")
for r in search(collection, question):
    print(f"\n--- Page {r['page']} ---")
    print(r["text"][:300])