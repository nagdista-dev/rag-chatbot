from langchain_chroma import Chroma
from src.ingestion.embeddings import embeddings
from src.ingestion.splitter import chunks

PERSIST_DIRECTORY = 'data/chroma_db'

vector_store = Chroma(
    persist_directory=PERSIST_DIRECTORY,
    embedding_function=embeddings,
)

# Build the database only the first time. Re-embedding on every run wastes
# API quota (Google free tier allows 100 embed requests/minute).
if not vector_store.get()["ids"]:
    vector_store.add_documents(chunks)
