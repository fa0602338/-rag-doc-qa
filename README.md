# 📄 Document Q&A — A RAG App

Upload PDFs, ask questions in plain English, and get answers grounded in
the actual document text — every answer shows exactly which page it came
from, so you can verify it instead of trusting a black box.

**[🔗 Live Demo](#)** &nbsp;·&nbsp; Built by [FAHAAHMED](https://linkedin.com/in/your-profile)

![screenshot placeholder](docs/screenshot.png)

## Why I built this

Reading through long PDFs (research papers, contracts, reports) to find one
fact is slow. This app lets you ask a question directly and get an answer
with a citation back to the source page — instead of skimming or trusting
an LLM's memory (which can hallucinate).

## How it works

1. **Ingest** — PDFs are loaded and split into overlapping text chunks
   (so context isn't lost at chunk boundaries).
2. **Embed** — each chunk is converted into a vector using OpenAI's
   embedding model and stored in a local Chroma vector database.
3. **Retrieve** — when you ask a question, the app finds the most
   semantically similar chunks to your question.
4. **Generate** — those chunks (not the model's general knowledge) are
   passed to the LLM, which is instructed to answer *only* from that
   context and to say so if the answer isn't there.
5. **Cite** — the exact source chunks and page numbers are shown alongside
   the answer.

This is the standard **RAG (Retrieval-Augmented Generation)** pattern used
in production AI applications — the same approach behind tools like
ChatPDF, and the retrieval layer inside most enterprise AI assistants.

## Tech Stack

- **Frontend:** Streamlit
- **Orchestration:** LangChain
- **Vector store:** Chroma (local, no external service needed)
- **Embeddings + LLM:** OpenAI (`text-embedding-3-small`, `gpt-4o-mini`)
- **PDF parsing:** pypdf

## Running Locally

```bash
git clone https://github.com/[your-username]/rag-doc-qa.git
cd rag-doc-qa
pip install -r requirements.txt
streamlit run app.py
```

Enter your OpenAI API key in the sidebar when the app opens (or set it via
a `.env` file — see `.env.example`).

## Deploying (free)

**Option A — Streamlit Community Cloud (easiest)**
1. Push this repo to GitHub
2. Go to [share.streamlit.io](https://share.streamlit.io), connect your
   GitHub, and select this repo
3. Set `app.py` as the entry point and deploy

**Option B — Hugging Face Spaces**
1. Create a new Space, select the Streamlit SDK
2. Push this repo's files to the Space's git remote

Either way you get a free public URL to put in your LinkedIn/portfolio.

## What I'd improve with more time

- Support more file types (docx, txt, web pages)
- Add conversation memory (follow-up questions)
- Swap Chroma for a hosted vector DB (Pinecone) for larger document sets
- Add re-ranking of retrieved chunks for better accuracy on tricky questions
- Add evaluation (a small test set of Q&A pairs to measure retrieval quality)

## License

MIT
