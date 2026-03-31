from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from langchain_chroma import Chroma

PERSIST_DIRECTORY = "chroma_db_openai"
COLLECTION_NAME = "mini_rag_docs_openai"

def get_vectorstore():
    embeddings = OpenAIEmbeddings(model="text-embedding-3-small")
    vectorstore = Chroma(
        collection_name=COLLECTION_NAME,
        embedding_function=embeddings,
        persist_directory=PERSIST_DIRECTORY,
    )
    return vectorstore

def retrieve_chunks(question, k=3):
    vectorstore = get_vectorstore()

    stored = vectorstore.get()
    print("Collection docs during retrieval:", len(stored.get("ids", [])))

    results = vectorstore.similarity_search_with_score(question, k=k)
    print("Retrieved results count:", len(results))
    return results

def generate_answer(question, retrieved_docs, chat_history=None):
    context = "\n\n".join([doc.page_content for doc, score in retrieved_docs])

    history_text = ""
    if chat_history:
        recent_history = chat_history[-3:]
        history_text = "\n\n".join(
            [f"User: {item['question']}\nAssistant: {item['answer']}" for item in recent_history]
        )

    prompt = f"""
You are a helpful assistant answering questions only from the provided context.

Previous conversation:
{history_text}

Retrieved context:
{context}

Current question:
{question}

Rules:
- Use only the retrieved context to answer.
- Use previous conversation only to understand follow-up questions.
- If the answer is not in the retrieved context, say:
  "I could not find enough reliable information in the uploaded documents."
- Do not make up facts.

Answer clearly and briefly.
"""

    llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)
    response = llm.invoke(prompt)
    return response.content