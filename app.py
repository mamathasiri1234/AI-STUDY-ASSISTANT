import streamlit as st
from pdf_module.pdf_loader import load_pdf
from pdf_module.vector_store import create_vector_store
from pdf_module.pdf_qa import ask_pdf
from chatbot_module.chatbot import chat

st.set_page_config(page_title="AI Study Assistant")

st.title("🚀 AI Study Assistant")

option = st.sidebar.selectbox("Choose Feature", ["PDF Q&A", "Chatbot"])

# ---------------- PDF Q&A ----------------
if option == "PDF Q&A":
    uploaded_file = st.file_uploader("Upload PDF", type="pdf")

    if uploaded_file:
        with open("temp.pdf", "wb") as f:
            f.write(uploaded_file.read())

        st.success("PDF Uploaded ✅")

        docs = load_pdf("temp.pdf")

        if docs:
            db = create_vector_store(docs)

            q = st.text_input("Ask question from PDF")

            if q:
                answer = ask_pdf(db, q)
                st.write("📘 Answer:")
                st.write(answer)
        else:
            st.error("❌ PDF has no readable text")

# ---------------- Chatbot ----------------
if option == "Chatbot":
    if "messages" not in st.session_state:
        st.session_state.messages = []

    user_input = st.text_input("You:")

    if st.button("Send"):
        reply, st.session_state.messages = chat(
            st.session_state.messages,
            user_input
        )
        st.write("🤖:", reply)