import os

GROQ_MODEL = os.getenv("GROQ_MODEL", "llama-3.3-70b-versatile")
OLLAMA_MODEL = "llama3.2"


def build_prompt(question, contexts):
    context_text = "\n\n".join(
        f"[Page {c['page']}]\n{c['text']}" for c in contexts
    )
    return f"""You are a helpful assistant. Answer the question using ONLY the context below.
If the answer is not in the context, say "I could not find this in the document."
Mention the page number(s) you used.

Context:
{context_text}

Question: {question}

Answer:"""


def answer(question, contexts):
    prompt = build_prompt(question, contexts)
    messages = [{"role": "user", "content": prompt}]

    if os.getenv("GROQ_API_KEY"):
        from groq import Groq
        client = Groq()  # reads GROQ_API_KEY automatically
        res = client.chat.completions.create(model=GROQ_MODEL, messages=messages)
        return res.choices[0].message.content

    import ollama
    res = ollama.chat(model=OLLAMA_MODEL, messages=messages)
    return res["message"]["content"]