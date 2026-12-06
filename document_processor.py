import os
from typing import List
from langchain_community.document_loaders import PyPDFLoader, TextLoader, Docx2txtLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document

def load_documents_from_folder(folder_path: str) -> List[Document]:
    documents = []
    if not os.path.exists(folder_path):
        raise FileNotFoundError(f"The path {folder_path} deos not exist.")
    for file in os.listdir(folder_path):
        file_path = os.path.join(folder_path, file)

        if os.path.isdir(file_path):
            continue
        ext = os.path.splitext(file)[-1].lower()
        try:
            if ext == ".pdf":
                loader = PyPDFLoader(file_path)
                documents.extend(loader.load())
            elif ext == ".docx":
                loader = Docx2txtLoader(file_path)
                docs = loader.load()
                for d in docs:
                    d.metadata["page"] = 1
                documents.extend(docs)
            elif ext == ".txt":
                loader = TextLoader(file_path, encoding="utf-8")
                docs = loader.load()
                for d in docs:
                    d.metadata["page"] = 1
                documents.extend(docs)
        except Exception as e:
            print(f"Error loading the file{file}: {e}")
    return documents

def split_documents_into_chunks(documents: List[Document]) -> List[Document]:
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200,
        separators=["\n\n", "\n", " ", ""]
    )
    chunks = splitter.split_documents(documents)
    return chunks


if __name__ == "__main__":
    import sys

    # Path targeting the data subfolder
    current_dir = os.path.dirname(os.path.abspath(__file__))
    data_dir = os.path.join(current_dir, "data")

    print(f"Scanning folder: {data_dir}")

    try:
        raw_docs = load_documents_from_folder(data_dir)
        print(f"Loaded {len(raw_docs)} document pages/files.")

        chunks = split_documents_into_chunks(raw_docs)
        print(f"Created {len(chunks)} total chunks.")

        if chunks:
            print("\n--- First Chunk Preview ---")
            print(f"Source: {chunks[0].metadata.get('source')}")
            print(f"Page: {chunks[0].metadata.get('page')}")
            print(f"Text Preview:\n{chunks[0].page_content[:200]}...")
    except Exception as e:
        print(f"Execution test failed: {e}")