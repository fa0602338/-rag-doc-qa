"""
Document Q&A — a RAG (Retrieval-Augmented Generation) app.

Upload one or more PDFs, ask questions about them, and get answers
grounded in the actual document text — with page-level citations so
you can verify every answer.

Run locally:
    streamlit run app.py

Author: [YOUR NAME]
"""

import os
import tempfile

import streamlit as st
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import Chroma
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain.chains import RetrievalQA
from langchain.prompts import PromptTemplate

# ---------------------------------------------------------------------------
# Page setup
# ---------------------------------------------------------------------------
st.set_page_config(page_title="Document Q&A (RAG)", page_icon="📄", layout="wide")
st.title("📄 Chat With Your Documents")
st.caption(
    "Upload PDFs, ask questions, and get answers grounded in the actual "
    "text — every answer shows exactly which page it came from."
)

# ---------------------------------------------------------------------------
# API key handling
# ---------------------------------------------------------------------------
api_key = st.sidebar.text_input(
    "OpenAI API Key",
    type="password",
    value=os.environ.get("OPENAI_API_KEY", ""),
    help="Get one at platform.openai.com. Never shared or stored.",
)

if not api_key:
    st.info("👈 Enter your OpenAI API key in the sidebar to get started.")
    st.stop()

os.environ["OPENAI_API_KEY"] = api_key

# ---------------------------------------------------------------------------
# Sidebar settings
# ---------------------------------------------------------------------------
st.sidebar.divider()
st.sidebar.subheader("Settings")
chunk_size = st.sidebar.slider("Chunk size", 300, 2000, 1000, step=100)
chunk_overlap = st.sidebar.slider("Chunk overlap", 0, 400, 150, step=50)
k_results = st.sidebar.slider("Chunks retrieved per question", 1, 8, 4)

# ---------------------------------------------------------------------------
# File upload + indexing
# ---------------------------------------------------------------------------
uploaded_files = st.file_uploader(
    "Upload PDF documents", type=["pdf"], accept_multiple_files=True
)

if "vectorstore" not in st.session_state:
    st.session_state.vectorstore = None
if "processed_files" not in st.session_state:
    st.session_state.processed_files = []


def build_vectorstore(files, chunk_size, chunk_overlap):
    """Load PDFs, split into chunks, embed, and store in Chroma."""
    all_docs = []
    for f in files:
        with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
            tmp.write(f.read())
            tmp_path = tmp.name

        loader = PyPDFLoader(tmp_path)
        pages = loader.load()
        for page in pages:
            page.metadata["source_file"] = f.name
        all_docs.extend(pages)
        os.unlink(tmp_path)

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
    )
    chunks = splitter.split_documents(all_docs)

    embeddings = OpenAIEmbeddings()
    vectorstore = Chroma.from_documents(chunks, embeddings)
    return vectorstore, len(chunks)


if uploaded_files:
    current_names = [f.name for f in uploaded_files]
    if current_names != st.session_state.processed_files:
        with st.spinner("Reading and indexing documents..."):
            vectorstore, n_chunks = build_vectorstore(
                uploaded_files, chunk_size, chunk_overlap
            )
            st.session_state.vectorstore = vectorstore
            st.session_state.processed_files = current_names
        st.success(f"Indexed {len(uploaded_files)} file(s) into {n_chunks} chunks.")

# ---------------------------------------------------------------------------
# Q&A
# ---------------------------------------------------------------------------
PROMPT_TEMPLATE = """Answer the question using ONLY the context below.
If the answer is not contained in the context, say clearly that you
don't have enough information to answer — do not guess.

Context:
{context}

Question: {question}

Answer:"""

if st.session_state.vectorstore:
    st.divider()
    question = st.text_input("Ask a question about your documents")

    if question:
        with st.spinner("Thinking..."):
            retriever = st.session_state.vectorstore.as_retriever(
                search_kwargs={"k": k_results}
            )
            llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)
            prompt = PromptTemplate(
                template=PROMPT_TEMPLATE, input_variables=["context", "question"]
            )
            qa_chain = RetrievalQA.from_chain_type(
                llm=llm,
                retriever=retriever,
                chain_type="stuff",
                chain_type_kwargs={"prompt": prompt},
                return_source_documents=True,
            )
            result = qa_chain.invoke({"query": question})

        st.markdown("### Answer")
        st.write(result["result"])

        st.markdown("### Sources")
        for i, doc in enumerate(result["source_documents"], start=1):
            source = doc.metadata.get("source_file", "unknown")
            page = doc.metadata.get("page", "?")
            with st.expander(f"Source {i}: {source} — page {page}"):
                st.write(doc.page_content)
else:
    st.info("Upload at least one PDF above to start asking questions.")
