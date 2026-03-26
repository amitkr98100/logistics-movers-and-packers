from db.neo4j_conn import Neo4jConnection

class GraphQueries:
    def __init__(self):
        self.db = Neo4jConnection()

    def get_loaders(self):
        return self.db.query("""
        MATCH (l:Loader)
        RETURN l.name AS name, l.id AS id
        """)

    def get_packers(self):
        return self.db.query("""
        MATCH (p:Packer)
        RETURN p.name AS name, p.id AS id
        """)

    def get_shipments(self):
        return self.db.query("""
        MATCH (s:Shipment)
        RETURN s.id AS id, s.item AS item
        """)