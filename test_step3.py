from core.loader import load_pdf
from core.chunker import chunk_pages
from core.vectorstore import build_index, search
from core.qa import answer

pages = load_pdf("sample.pdf")
chunks = chunk_pages(pages)
collection = build_index(chunks)

question = input("Sawal poochho: ")
contexts = search(collection, question)
contexts = search(collection, question)

print("\n===== RETRIEVED CHUNKS =====")
for c in contexts:
    print(f"[Page {c['page']}] {c['text'][:200]}")
    print("-----")

print("\nAnswer:\n")
print(answer(question, contexts))
print("\nAnswer:\n")
print(answer(question, contexts))