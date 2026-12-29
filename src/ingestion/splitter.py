from src.ingestion.ingest import documents;
from langchain_text_splitters import RecursiveCharacterTextSplitter

# !SPLIT DOCUMENTS INTO CHUNKS
text_splitters = RecursiveCharacterTextSplitter(chunk_size=500,chunk_overlap=50)

chunks = text_splitters.split_documents(documents)
