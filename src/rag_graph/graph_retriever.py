from neo4j import GraphDatabase
from typing import List, Dict
from .config import NEO4J_URI, NEO4J_USER, NEO4J_PASSWORD


class GraphRetriever:
    def __init__(self, uri: str = NEO4J_URI, user: str = NEO4J_USER, password: str = NEO4J_PASSWORD):
        self.driver = GraphDatabase.driver(uri, auth=(user, password))

    def run_cypher(self, query: str, parameters: Dict = None) -> List[Dict]:
        with self.driver.session() as session:
            result = session.run(query, parameters or {})
            return [dict(record) for record in result]

    def close(self):
        self.driver.close()
