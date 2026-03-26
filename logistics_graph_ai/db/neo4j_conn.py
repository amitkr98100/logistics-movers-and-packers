from neo4j import GraphDatabase
import os
from dotenv import load_dotenv

load_dotenv()

class Neo4jConnection:
    def __init__(self):
        self.driver = GraphDatabase.driver(
            os.getenv("NEO4J_URI"),
            auth=(
                os.getenv("NEO4J_USER"),
                os.getenv("NEO4J_PASSWORD")   # ✅ FIXED
            )
        )

    def query(self, query, params=None):
        with self.driver.session() as session:
            return list(session.run(query, params or {}))

    def close(self):
        self.driver.close()


# ✅ ADD THIS (important)
def get_driver():
    return Neo4jConnection()