def chunk_pages(pages, chunk_size=800, overlap=150):
    """Split page text into overlapping chunks, keeping the page number."""
    chunks = []
    for p in pages:
        text = p["text"]
        start = 0
        while start < len(text):
            piece = text[start:start + chunk_size]
            chunks.append({"text": piece, "page": p["page"]})
            start += chunk_size - overlap
    return chunks