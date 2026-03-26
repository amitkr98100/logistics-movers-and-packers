import yaml
from db.neo4j_conn import Neo4jConnection

class DataLoader:
    def __init__(self):
        self.db = Neo4jConnection()

    def load_yaml(self, path):
        with open(path) as f:
            return yaml.safe_load(f)

    def insert_data(self, data):
        for l in data.get('loaders', []):
            self.db.query("""
            MERGE (lo:Loader {id:$id, name:$name})
            MERGE (v:Vehicle {name:$vehicle})
            MERGE (lo)-[:USES]->(v)
            """, l)

        for p in data.get('packers', []):
            self.db.query("""
            MERGE (pa:Packer {id:$id, name:$name})
            """, p)

        for s in data.get('shipments', []):
            self.db.query("""
            MERGE (sh:Shipment {id:$id, item:$item})
            MERGE (loc:Location {name:$destination})

            WITH sh, loc
            MATCH (lo:Loader {id:$loader})
            MATCH (pa:Packer {id:$packer})

            MERGE (lo)-[:ASSIGNED_TO]->(sh)
            MERGE (pa)-[:PACKS]->(sh)
            MERGE (sh)-[:DELIVERED_TO]->(loc)
            """, s)

            print("Loaded YAML:", data)