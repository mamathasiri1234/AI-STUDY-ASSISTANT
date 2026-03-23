import ollama

def ask_pdf(db, query):
    docs = db.similarity_search(query)

    if not docs:
        return "No relevant content found."

    context = "\n".join([doc.page_content for doc in docs])

    prompt = f"""
    Answer the question based on the context:

    {context}

    Question: {query}
    """

    response = ollama.chat(
        model="llama3",
        messages=[{"role": "user", "content": prompt}]
    )

    return response['message']['content']