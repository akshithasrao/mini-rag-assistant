import os
import streamlit as st
from dotenv import load_dotenv

from utils.loaders import load_document
from utils.chunking import chunk_text
from utils.vectorstore import create_vectorstore
from utils.rag_chain import retrieve_chunks, generate_answer
from utils.scoring import calculate_confidence
from utils.highlight import highlight_text

load_dotenv()


# Session state for multi-turn chat
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

if "docs_processed" not in st.session_state:
    st.session_state.docs_processed = False

st.set_page_config(page_title="Mini RAG Assistant", layout="wide")

st.title("Mini RAG Assistant")
st.write("Upload PDF or TXT files, process them, and ask questions from them.")

uploaded_files = st.file_uploader(
    "Upload PDF or TXT files",
    type=["pdf", "txt"],
    accept_multiple_files=True
)
if st.button("Process Documents"):
    if not uploaded_files:
        st.warning("Please upload at least one file.")
        st.session_state.docs_processed = False
    else:
        all_chunks = []
        os.makedirs("data", exist_ok=True)

        for uploaded_file in uploaded_files:
            file_path = os.path.join("data", uploaded_file.name)

            with open(file_path, "wb") as f:
                f.write(uploaded_file.getbuffer())

            text = load_document(file_path)
            chunks = chunk_text(text)
            all_chunks.extend(chunks)

        create_vectorstore(all_chunks)
        st.session_state.docs_processed = True
        st.success(f"Processed {len(uploaded_files)} file(s) into {len(all_chunks)} chunks.")

st.divider()

question = st.text_input("Ask a question about your documents")

if st.button("Get Answer"):
    if not st.session_state.docs_processed:
        st.warning("Please process documents first.")
    elif not question:
        st.warning("Please enter a question.")
    else:
        try:
            retrieved_docs = retrieve_chunks(question, k=3)

            if not retrieved_docs:
                st.warning("No relevant chunks found.")
            else:
                answer = generate_answer(
                    question,
                    retrieved_docs,
                    st.session_state.chat_history
                )
                avg_score, confidence_label = calculate_confidence(retrieved_docs)

                if confidence_label == "Low":
                    answer = "I could not find enough reliable information in the uploaded documents."

                # Save turn in session history
                st.session_state.chat_history.append({
                    "question": question,
                    "answer": answer
                })

                st.subheader("Answer")
                st.write(answer)

                st.subheader("Confidence")
                st.write(f"{confidence_label} confidence (distance score: {avg_score:.2f})")

                st.subheader("Retrieved Sources")
                for i, (doc, score) in enumerate(retrieved_docs, start=1):
                    st.markdown(f"**Source {i}** — Relevance Score: `{score:.2f}`")
                    highlighted_source = highlight_text(doc.page_content[:700], question)
                    st.markdown(
                        f"<div style='padding:10px;border:1px solid #ddd;border-radius:8px;background:#fafafa;'>{highlighted_source}</div>",
                        unsafe_allow_html=True
                    )
                    st.markdown("---")

        except Exception as e:
            st.error(f"Error: {str(e)}")

# Show conversation history
if st.session_state.chat_history:
    st.subheader("Conversation History")
    for idx, item in enumerate(st.session_state.chat_history, start=1):
        st.markdown(f"**Q{idx}:** {item['question']}")
        st.markdown(f"**A{idx}:** {item['answer']}")
        st.markdown("---")

# Optional clear button
if st.button("Clear Conversation"):
    st.session_state.chat_history = []
    st.success("Conversation history cleared.")