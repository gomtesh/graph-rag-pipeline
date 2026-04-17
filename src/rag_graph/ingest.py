from langchain.document_loaders import WikipediaLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.schema import Document
from typing import List


def load_wikipedia_articles(titles: List[str]) -> List[Document]:
    docs: List[Document] = []
    for t in titles:
        loader = WikipediaLoader(page=t)
        docs.extend(loader.load())
    return docs


def split_documents(docs: List[Document], chunk_size: int = 1000, chunk_overlap: int = 200) -> List[Document]:
    splitter = RecursiveCharacterTextSplitter(chunk_size=chunk_size, chunk_overlap=chunk_overlap)
    return splitter.split_documents(docs)
