from langchain_openai import OpenAIEmbeddings
from langchain_community.document_loaders import PyMuPDFLoader
from state import AgentState
from config import Config
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_community.retrievers import BM25Retriever
from langchain_classic.retrievers import EnsembleRetriever

def build_retriever():
    # Load the PDF document
    loader = PyMuPDFLoader("Amazon Services Business Solutions Agreement.pdf")
    documents = loader.load()

    # Split the document into smaller chunks
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
    chunks = text_splitter.split_documents(documents)

    # Create embeddings for the document chunks
    embeddings = OpenAIEmbeddings(model="text-embedding-3-small")

    faiss_store=FAISS.from_documents(chunks,
                               embeddings,
    )
    faiss_store.save_local("faiss_index")

    vector_store=FAISS.load_local("faiss_index",embeddings,allow_dangerous_deserialization=True)
    retriever=vector_store.as_retriever(search_kwargs={"k":3})

    

    bm25_retriever = BM25Retriever.from_documents(documents=chunks)

    ensemble_retriever = EnsembleRetriever(
        retrievers=[retriever, bm25_retriever,],
        weights=[0.5, 0.6]
    )

    return ensemble_retriever

    