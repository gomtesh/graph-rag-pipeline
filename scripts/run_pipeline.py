"""Run the full pipeline: ingest -> split -> build vector store -> build graph"""
from src.rag_graph.ingest import load_wikipedia_articles, split_documents
from src.rag_graph.retrieval import build_vector_store
from src.rag_graph.graph_builder import build_graph_from_documents
from src.rag_graph.config import OPENAI_API_KEY


def main():
    titles = ["OpenAI", "Neo4j"]
    docs = load_wikipedia_articles(titles)
    chunks = split_documents(docs)
    build_vector_store(chunks)
    build_graph_from_documents(chunks)


if __name__ == "__main__":
    main()
