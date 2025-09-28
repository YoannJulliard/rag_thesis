# Chat with my thesis – LLM RAG Demo Project

This project is a **demo application** showcasing how to build a simple **Retrieval-Augmented Generation (RAG) pipeline** using LangChain, Chroma, and Google’s Gemini models to setup a **thesis-dedicated chatbot**.

The goal is to make an academic thesis **interactive**, by allowing users to query it in natural language and receive context-based answers powered by a Large Language Model (LLM).  

It is not intended as production-ready software, but rather as a demonstration of how RAG works end-to-end.

---

### Key Technologies
- **LangChain** for document processing, embeddings, retrieval, and LLM inference.
- **ChromaDB** as the local vector store.
- **Google Gemini APIs** for both text embeddings and chat completions.
- **FastAPI** for serving a backend API.
- **HTML/Vanilla JS frontend** for user interaction.
- **uv** for Python environment management and reproducible installations.

---

## Project Structure

### `extractions.py`
Handles **document ingestion and preprocessing**:
- Loads the thesis PDF (257 pages) using `PyPDFLoader`.
- Splits it into smaller overlapping chunks (624 total) with `RecursiveCharacterTextSplitter`.
- Generates embeddings with `GoogleGenerativeAIEmbeddings`.
- Stores chunks in a **Chroma vector database** (`./chroma_langchain_db`).
- Inserts chunks in batches to avoid hitting Google API limits (pauses between uploads).

This script is run once to prepare the searchable database.

---

### `search.py`
Implements **semantic retrieval**:
- Connects to the local Chroma vector store.
- Uses Gemini embeddings for similarity search.
- Provides a function `search(question: str)` that returns relevant passages with their page numbers.

Essentially, this is how a user’s query is mapped to relevant sections of the thesis.

---

### `llm.py`
Responsible for **RAG orchestration**:
- Retrieves context from `search.py`.
- Builds a prompt in French instructing Gemini to answer *only* from the extracted passages.
- Queries **Gemini 2.5 Flash** via LangChain’s chat interface.
- Returns a concise, context-aware answer.

Contains an example call in the `__main__` block for local testing.

---

### `main.py`
The **FastAPI backend**:
- Exposes an `/ask` endpoint where users can submit their question.
- Calls `answer_question` from `llm.py` and returns JSON with the generated answer.
- Serves the frontend `index.html` at `/`.

---

### `index.html`
The **frontend chat interface**:
- Simple webpage where users can type questions.
- Sends user queries to the FastAPI `/ask` endpoint via JavaScript.
- Displays responses in a chat-like interface with Markdown rendering.
- Styling includes animated heading and formatted answer blocks for readability.

---

## Running the Project

### 1. Clone and Setup
git clone <your-repo-url>
cd <your-repo>
uv sync


### 2. Environment Variables
Create a `.env` file with your **Google Gemini API key**:

GOOGLE_API_KEY=your_api_key_here

If the key is not set, the scripts will prompt you to enter it manually.

### 3. Prepare the Thesis Database
Run the extraction script to ingest the thesis PDF and build the Chroma database:

uv run python extractions.py

This creates a local **Chroma vector store** at `./chroma_langchain_db`.

### 4. Launch the App
Start the FastAPI server:

uv run uvicorn main:app --reload

Then open `http://127.0.0.1:8000` to access the frontend.

---

## How It Works
1. The thesis PDF is split into chunks and embedded with Gemini.
2. Chunks are stored in Chroma, acting as a fast similarity search engine.
3. A user submits a question via the frontend.
4. FastAPI sends it to the RAG pipeline:
   - Search finds the most relevant thesis sections.
   - The context is composed into a structured prompt.
   - Gemini generates a concise natural-language answer.
5. The frontend displays the response in a chat format.

---

## Notes
- This is a **demo project** for experimentation with RAG, not for deployment in production.
- Currently optimized for use with a single thesis PDF.
- Chroma is used for **local persistence** (no external database needed).
- API rate limits are respected via batching in document ingestion.
- The frontend was fully generated using LLMs and the first version of this README.md as well.