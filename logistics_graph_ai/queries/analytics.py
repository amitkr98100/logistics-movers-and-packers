from db.neo4j_conn import Neo4jConnection

class Analytics:
    def __init__(self):
        self.db = Neo4jConnection()

    def top_loader(self):
        query = """
        MATCH (l:Loader)-[:ASSIGNED_TO]->(s:Shipment)
        RETURN l.name AS loader, COUNT(s) AS total
        ORDER BY total DESC
        """
        return self.db.query(query)