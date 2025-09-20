from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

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

