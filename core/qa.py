import os

GROQ_MODEL = os.getenv("GROQ_MODEL", "openai/gpt-oss-20b")
OLLAMA_MODEL = "llama3.2"


def _chat(messages):
    if os.getenv("GROQ_API_KEY"):
        from groq import Groq
        client = Groq()
        res = client.chat.completions.create(model=GROQ_MODEL, messages=messages)
        return res.choices[0].message.content
    import ollama
    res = ollama.chat(model=OLLAMA_MODEL, messages=messages)
    return res["message"]["content"]


def rewrite_question(question, history):
    """Turn a follow-up into a standalone question using recent chat history."""
    if not history:
        return question
    convo = "\n".join(f"{m['role']}: {m['content']}" for m in history[-4:])
    prompt = f"""Given the conversation and a follow-up question, rewrite the follow-up as one standalone question that makes sense without the conversation. Return ONLY the rewritten question.

Conversation:
{convo}

Follow-up question: {question}

Standalone question:"""
    return _chat([{"role": "user", "content": prompt}]).strip()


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
    return _chat([{"role": "user", "content": build_prompt(question, contexts)}])