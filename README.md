# RAG Chatbot

A simple RAG (Retrieval-Augmented Generation) chatbot — my first Python/AI project.
It answers questions about a car dealership (**Nile Auto**) using only the text files
in `data/` as its knowledge base, instead of relying on the model's own memory.

Built while learning LangChain: documents are loaded, split into chunks, embedded,
stored in ChromaDB, and the most relevant chunks are passed to an LLM as context
along with the user's question.

## How it works

1. **Ingestion** (`src/ingestion/`) — loads every `.txt` file in `data/`,
   splits it into chunks (chunk size 500, overlap 50), embeds the chunks
   with Google's `gemini-embedding-2`, and stores them in ChromaDB
   (`data/chroma_db/`).
2. **Retrieval** (`src/retrievel/retriever.py`) — asks for the user's question
   in the terminal, then retrieves the 3 most similar chunks.
3. **Answering** (`src/prompts/main_prompts.py`, `src/llms/groq.py`) — the
   retrieved chunks and the question are inserted into a prompt template
   (the model is told to say "I don't know" if the answer isn't in the context)
   and sent to Groq's `qwen/qwen3.8-27b` model.

## Tech stack

- Python 3.14, managed with [uv](https://docs.astral.sh/uv/)
- [LangChain](https://www.langchain.com/) (`langchain-core`, `langchain-community`)
- Google Generative AI embeddings (`langchain-google-genai`)
- [ChromaDB](https://www.trychroma.com/) (`langchain-chroma`) as the vector store
- Groq (`langchain-groq`) for chat completions

## Project structure

```
rag-chatbot/
├── data/                  # Knowledge base (.txt files) + generated chroma_db/
├── src/
│   ├── ingestion/         # Load, split, embed, and store documents
│   │   ├── ingest.py      #   DirectoryLoader over data/**/*.txt
│   │   ├── splitter.py    #   RecursiveCharacterTextSplitter
│   │   ├── embeddings.py  #   GoogleGenerativeAIEmbeddings
│   │   └── vector_store.py#   Chroma.from_documents(...)
│   ├── retrievel/         # Ask the question, retrieve top-3 chunks
│   ├── prompts/           # ChatPromptTemplate ("say I don't know...")
│   └── llms/              # ChatGroq model setup
├── main.py                # Entry point: retrieve → prompt → answer
├── .env.example           # Template for required API keys
└── pyproject.toml         # Project metadata and dependencies (uv)
```

## Setup

You need API keys from [Groq](https://console.groq.com/) and
[Google AI Studio](https://aistudio.google.com/).

```bash
# 1. Clone the repo
git clone https://github.com/nagdista-dev/rag-chatbot.git
cd rag-chatbot

# 2. Install dependencies (uv creates .venv and reads uv.lock)
uv sync

# 3. Add your API keys
cp .env.example .env
# then edit .env and fill in:
#   GROQ_API_KEY=...
#   GOOGLE_API_KEY=...

# 4. Run it
uv run python main.py
# Enter your question : ...
```

> `.env` is listed in `.gitignore`, so your keys are never committed.
> `data/chroma_db/` is also generated at runtime and git-ignored — it is
> built once from the `.txt` files in `data/` and then reused on later runs
> (re-embedding every run would quickly exceed Google's free-tier quota).
> Delete that folder if you change the files in `data/` or the chunk settings.

## Example questions

- "What services does Nile Auto provide?"
- "Where are your branches?"
- "What is the warranty policy?"

## What I learned / next steps

- How a RAG pipeline differs from a plain LLM call (retrieve first, then answer)
- Chunking trade-offs (small chunks = precise retrieval, less surrounding context)
- Vector stores and embeddings with ChromaDB + LangChain

Ideas to improve it next: a proper chat loop instead of a single question,
streaming answers, a web UI, and packaging the `src/` modules into an
installable package.

## License

MIT — see [LICENSE](LICENSE).
