from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_postgres import PGVector
from langchain_chroma import Chroma
import os
import getpass
from dotenv import load_dotenv

load_dotenv()

if not os.environ.get("GOOGLE_API_KEY"):
  os.environ["GOOGLE_API_KEY"] = getpass.getpass("Enter API key for Google Gemini: ")

embeddings = GoogleGenerativeAIEmbeddings(model="models/gemini-embedding-001")

vector_store = Chroma(
    collection_name="vector_chunks",
    embedding_function=embeddings,
    persist_directory="./chroma_langchain_db",  # Where to save data locally, remove if not necessary
)

retriever = vector_store.as_retriever(
    search_type="similarity",
    search_kwargs={"k": 5},
)

# retriever.batch(
#     [
#         "Qu'est-ce que la valence ?",
#     ],
# )

def search(question: str):
    """
    Retrieve relevant documents for a given question.

    Returns:
        List of tuples: (page_content, page_number)
    """
    docs = retriever.get_relevant_documents(question)
    results = []
    for doc in docs:
        content = doc.page_content
        metadata = doc.metadata
        page_number = metadata.get("page", "N/A")  # default if not set
        results.append((content, page_number))
    return results