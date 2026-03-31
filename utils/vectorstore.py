from langchain_openai import OpenAIEmbeddings
from langchain_chroma import Chroma

PERSIST_DIRECTORY = "chroma_db_openai"
COLLECTION_NAME = "mini_rag_docs_openai"

def create_vectorstore(chunks):
    embeddings = OpenAIEmbeddings(model="text-embedding-3-small")

    vectorstore = Chroma(
        collection_name=COLLECTION_NAME,
        embedding_function=embeddings,
        persist_directory=PERSIST_DIRECTORY,
    )

    try:
        existing = vectorstore.get()
        ids = existing.get("ids", [])
        if ids:
            vectorstore.delete(ids=ids)
    except Exception:
        pass

    vectorstore.add_texts(chunks)

    stored = vectorstore.get()
    print("Stored docs count:", len(stored.get("ids", [])))

    return vectorstore