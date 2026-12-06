import os
from dotenv import load_dotenv
from typing import List
from langchain_core.documents import Document
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_chroma import Chroma

load_dotenv()

def get_embedding_model():
    embeddings = GoogleGenerativeAIEmbeddings(
        model="models/gemini-embedding-001"
    )
    return embeddings

def get_or_create_vector_store(chunks: List[Document], persist_directory: str = "chroma_db") -> Chroma:

    embeddings = get_embedding_model()
    if os.path.exists(persist_directory) and os.listdir(persist_directory):
        print(f"Loading existing vector database from: '{persist_directory}'...")
        vector_store = Chroma(
            persist_directory=persist_directory,
            embedding_function=embeddings
        )
    else:
        print(f"Creating new vector database at: '{persist_directory}'...")
        vector_store = Chroma.from_documents(
            documents=chunks,
            embedding=embeddings,
            persist_directory=persist_directory
        )
        print("Vector Database created and saved to disk successfully")

    return vector_store

if __name__ == "__main__":
    from document_processor import load_documents_from_folder, split_documents_into_chunks

    basedir = os.path.dirname(os.path.abspath(__file__))
    datadir = os.path.join(basedir, "data")
    db_dir = os.path.join(basedir, "chroma_db")

    print("---Testing Vector database creation---")
    raw_docs = load_documents_from_folder(datadir)
    chunks = split_documents_into_chunks(raw_docs)

    v_store = get_or_create_vector_store(chunks, persist_directory=db_dir)

    test_query = "database management"
    results = v_store.similarity_search(test_query, k=2)

    print(f"\nSimilarity search test for : '{test_query}'...")
    for idx, doc in enumerate(results):
        print(f"\nResult {idx + 1}:")
        print(f"Source File: {doc.metadata.get('source')}")
        print(f"Page Number: {doc.metadata.get('page')}")
        print(f"Text Preview:\n{doc.page_content[:150]}...")