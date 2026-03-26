from loader.bulk_loader import bulk_insert
from db.neo4j_conn import get_driver

def main():
    driver = get_driver()

    file_path = "data/data.yaml"

    bulk_insert(driver, file_path)

    print("Data inserted successfully!")

if __name__ == "__main__":
    main()