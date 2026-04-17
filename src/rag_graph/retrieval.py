from langchain.vectorstores import FAISS
from langchain.embeddings.openai import OpenAIEmbeddings
from langchain.schema import Document
from typing import List
import os
from .config import OPENAI_API_KEY, PERSIST_DIRECTORY


embeddings = OpenAIEmbeddings(openai_api_key=OPENAI_API_KEY)


def build_vector_store(docs: List[Document], persist_directory: str = PERSIST_DIRECTORY):
    texts = [d.page_content for d in docs]
    metadatas = [d.metadata for d in docs]
    store = FAISS.from_texts(texts, embeddings, metadatas=metadatas)
    store.save_local(persist_directory)
    return store


def load_vector_store(persist_directory: str = PERSIST_DIRECTORY):
    return FAISS.load_local(persist_directory, embeddings)
