from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_postgres import PGVector
import getpass
import os
from dotenv import load_dotenv
import time

file_path = "pdf/20240301_these_yoann_julliard.pdf"
loader = PyPDFLoader(file_path)

docs = loader.load()

# checks number of pages (257)
# print(len(docs))

text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000, chunk_overlap=200, add_start_index=True
)
all_splits = text_splitter.split_documents(docs)

# checks number of chunks (624 chunks)
# print(len(all_splits))

load_dotenv()

if not os.environ.get("GOOGLE_API_KEY"):
  os.environ["GOOGLE_API_KEY"] = getpass.getpass("Enter API key for Google Gemini: ")

embeddings = GoogleGenerativeAIEmbeddings(model="models/gemini-embedding-001")

user = os.getenv("POSTGRES_USER", "postgres")
password = os.getenv("POSTGRES_PASSWORD")
host = os.getenv("POSTGRES_HOST", "localhost")
port = os.getenv("POSTGRES_PORT", "5432")
database = os.getenv("POSTGRES_DB", "vectordb")

connection_uri = f"postgresql+psycopg://{user}:{password}@{host}:{port}/{database}"

vector_store = PGVector(
    embeddings=embeddings,
    collection_name="vector_chunks",
    connection=connection_uri,
)

ids = []
batch_size = 100  # Number of documents before pausing
pause_time = 61   # Pause duration in seconds (1 minute)

for i in range(0, len(all_splits), batch_size):
    batch = all_splits[i:i + batch_size]
    # Add documents in batches
    batch_ids = vector_store.add_documents(documents=batch)
    ids.extend(batch_ids)
    if i + batch_size < len(all_splits):
        print(f"Processed {i + batch_size} documents, pausing for {pause_time} seconds to respect API limits...")
        time.sleep(pause_time)