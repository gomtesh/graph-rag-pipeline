from langchain_community import LLMGraphTransformer
from langchain.graphs.neo4j_graph import Neo4jGraph
from .config import NEO4J_URI, NEO4J_USER, NEO4J_PASSWORD
from langchain.schema import Document
from typing import List


def build_graph_from_documents(docs: List[Document]):
    transformer = LLMGraphTransformer()
    # generate nodes and edges from docs
    graph = transformer.generate_graph_from_documents(docs)

    # persist to Neo4j
    neo4j_graph = Neo4jGraph(neo4j_uri=NEO4J_URI, neo4j_username=NEO4J_USER, neo4j_password=NEO4J_PASSWORD)
    neo4j_graph.persist(graph)
    return neo4j_graph
