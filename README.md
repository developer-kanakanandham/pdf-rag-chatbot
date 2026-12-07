# PDF RAG Chatbot

An AI-powered document question-answering application built using **Retrieval-Augmented Generation (RAG)**. It allows users to ask questions about their documents and receive context-based answers generated using Google Gemini.

## Features

- **Multiple Document Formats:** Supports PDF, DOCX and TXT documents.
- **Document Processing:** Extracts text from documents and splits it into smaller chunks.
- **Text Embeddings:** Converts document chunks into vector embeddings using Google Gemini.
- **Vector Database:** Uses ChromaDB for persistent storage of document embeddings.
- **Semantic Search:** Retrieves relevant document chunks based on the meaning of user queries.
- **Context-Based Answer Generation:** Uses retrieved document content to generate answers through Google Gemini.
- **Source References:** Includes document names and page numbers in generated answers.
- **Interactive Chat Interface:** Provides a conversational interface using Streamlit.

## Tech Stack

- **Programming Language:** Python
- **Frontend:** Streamlit
- **LLM:** Google Gemini
- **Embedding Model:** Gemini Embedding 001
- **Framework:** LangChain
- **Vector Database:** ChromaDB

## Project Structure

```text
pdf-rag-chatbot/
│
├── data/                       # Input documents
│   └── .gitkeep
│
├── chroma_db/                  # Generated vector database
│
├── app.py                      # Streamlit application
├── document_processor.py       # Document loading and text splitting
├── rag_chain.py                # Retrieval and answer generation
├── vector_store.py             # Embedding generation and vector storage
│
├── requirements.txt            # Python dependencies
├── .env.example                # Example environment configuration
├── .gitignore                  # Ignored files and directories
└── README.md
```

## How It Works

The application follows the Retrieval-Augmented Generation workflow:

1. **Document Loading:** Loads PDF, DOCX and TXT documents from the `data` directory.
2. **Text Splitting:** Divides extracted text into smaller chunks using RecursiveCharacterTextSplitter.
3. **Embedding Generation:** Converts text chunks into numerical vector representations using Gemini Embedding 001.
4. **Vector Storage:** Stores the generated embeddings in ChromaDB.
5. **Query Processing:** Accepts user questions through the Streamlit chat interface.
6. **Semantic Retrieval:** Retrieves the most relevant document chunks using similarity search.
7. **Answer Generation:** Passes the retrieved context and user question to Google Gemini to generate an answer grounded in the provided documents.

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/pdf-rag-chatbot.git
```

### 2. Navigate to the Project Directory

```bash
cd pdf-rag-chatbot
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

Activate the environment:

**Windows:**
```bash
venv\Scripts\activate
```

**Linux / macOS:**
```bash
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Google Gemini API Key

Create a `.env` file in the project root directory.

Add your Google Gemini API key:

```env
GOOGLE_API_KEY=your_google_api_key
```

You can use `.env.example` as a reference.

### 6. Add Your Documents

Place your PDF, DOCX or TXT documents inside the `data/` directory.

### 7. Create the Vector Database

Run:

```bash
python vector_store.py
```

This loads the documents, splits their contents, generates embeddings and stores them in ChromaDB.

### 8. Run the Application

```bash
streamlit run app.py
```

The application will open in your browser.

## Environment Variables

| Variable | Description |
|---|---|
| `GOOGLE_API_KEY` | Google Gemini API key |

## Important Notes

- PDF, DOCX and TXT documents are not included in the repository.
- The `chroma_db` directory is generated locally when processing documents.
- The `.env` file is excluded from GitHub to protect API credentials.
- Users must provide their own documents and Google Gemini API key.

## Project Objective

The objective of this project is to understand and implement Retrieval-Augmented Generation by integrating document processing, text embeddings, semantic search, vector databases and Large Language Models into an interactive document question-answering application.
This project was developed using Python, LangChain, and ChromaDB.
I am learning Git and GitHub through practical exercises.
## Author

**Kanakanandham**
