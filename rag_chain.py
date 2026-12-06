import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate

load_dotenv()

def get_llm():
    llm = ChatGoogleGenerativeAI(
        model="gemini-3.1-flash-lite",
        temperature=0.0
    )
    return llm

def get_prompt_template() -> PromptTemplate:
    template = """You are an AI assistant answering questions using strictly the provided content.
    
    Context:
    {context}
    
    Question:
    {question}
    
    Instructions:
    1. Answer the question using ONLY the provided Context above.
    2. If the answer cannot be found in the context, explicitly state: "I cannot answer the question based on the provided documents."
    3. Provide your complete answer clearly first. 
    3. At the end of your answer, list your sources on a single line using commas (e.g., "Sources: OOSE-UNIT 2.pdf, Page: 0 | OOSE-UNIT 2.pdf, Page: 1"). Do not insert inline citations after every sentence.
    
    Answer:"""

    return PromptTemplate(
        template=template,
        input_variables=["context", "question"]
    )


def format_docs(docs) -> str:
    formatted_chunks = []
    for doc in docs:
        raw_source = doc.metadata.get("source", "Unknown Source")
        source = os.path.basename(raw_source)
        page = doc.metadata.get("page", "Unknown Page")
        content = doc.page_content.strip()

        chunk_str = f"[Source: {source} | Page: {page}]\n{content}"
        formatted_chunks.append(chunk_str)
    return "\n\n---\n\n".join(formatted_chunks)


def generate_answer(query: str, vector_store, k: int = 3) -> str:

    retrieved_docs = vector_store.similarity_search(query, k=k)

    context_text = format_docs(retrieved_docs)

    prompt_template = get_prompt_template()
    formatted_prompt = prompt_template.format(context=context_text, question=query)

    llm = get_llm()
    response = llm.invoke(formatted_prompt)

    content = response.content

    if isinstance(content, list):
        text_parts = [item.get("text", "") for item in content if isinstance(item, dict) and "text" in item]
        if text_parts:
            return "\n".join(text_parts)
    return str(content)


if __name__ == "__main__":
    from vector_store import get_or_create_vector_store

    basedir = os.path.dirname(os.path.abspath(__file__))
    db_dir = os.path.join(basedir, "chroma_db")

    v_store = get_or_create_vector_store(chunks=[], persist_directory=db_dir)

    test_question = "Explain advantages of database management system?"
    print(f"\n--- Question: {test_question} ---")

    answer = generate_answer(test_question, v_store)
    print(f"\n--- Answer from Gemini: ---")

    print(answer)













