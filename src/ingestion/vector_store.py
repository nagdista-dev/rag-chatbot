from langchain_chroma import Chroma
from src.ingestion.embeddings import embeddings
from src.ingestion.splitter import chunks


# !START
vector_store = Chroma.from_documents(
    documents=chunks,
    embedding=embeddings,
    persist_directory='data/chroma_db'
)
