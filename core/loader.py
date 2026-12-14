from pypdf import PdfReader


def load_pdf(file) -> list[dict]:
    """Return a list of {'page': n, 'text': ...} for each page."""
    reader = PdfReader(file)
    pages = []
    for i, page in enumerate(reader.pages, start=1):
        text = page.extract_text() or ""
        if text.strip():
            pages.append({"page": i, "text": text})
    return pages