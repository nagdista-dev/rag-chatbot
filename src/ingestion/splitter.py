from src.ingestion.ingest import documents;
from langchain_text_splitters import RecursiveCharacterTextSplitter

# !SPLIT DOCUMENTS INTO CHUNKS
text_splitters = RecursiveCharacterTextSplitter(chunk_size=25,chunk_overlap=10)

chunks = text_splitters.split_documents(documents)
