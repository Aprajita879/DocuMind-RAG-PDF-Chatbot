import streamlit as st
from core.loader import load_pdf
from core.chunker import chunk_pages
from core.vectorstore import build_index, search
from core.qa import answer, rewrite_question

st.set_page_config(page_title="DocuMind", page_icon="📄")
st.title("📄 DocuMind")
st.caption("Upload a PDF and ask questions about it.")

uploaded = st.file_uploader("Upload a PDF", type="pdf")

if uploaded:
    # Index only once per uploaded file
    if st.session_state.get("file_name") != uploaded.name:
        with st.spinner("Reading and indexing the document..."):
            pages = load_pdf(uploaded)
            chunks = chunk_pages(pages)
            st.session_state.collection = build_index(chunks)
            st.session_state.file_name = uploaded.name
            st.session_state.messages = []
        st.success(f"Indexed {len(pages)} page(s), {len(chunks)} chunks.")

    # Show chat history
    for m in st.session_state.get("messages", []):
        with st.chat_message(m["role"]):
            st.write(m["content"])

    question = st.chat_input("Ask a question about your document")
    if question:
            history = list(st.session_state.messages)  # नया सवाल जुड़ने से पहले की history
            st.session_state.messages.append({"role": "user", "content": question})
            with st.chat_message("user"):
                st.write(question)
    
            with st.chat_message("assistant"):
                with st.spinner("Thinking..."):
                    standalone = rewrite_question(question, history)
                    contexts = search(st.session_state.collection, standalone, k=10)
                    reply = answer(standalone, contexts)
                st.write(reply)
else:
    st.info("Please upload a PDF to get started.")
    question = st.chat_input("Ask a question about your document")
    