import yaml
from loader.data_loader import DataLoader

def bulk_insert(driver, file_path):
    loader = DataLoader()

    data = loader.load_yaml(file_path)

    loader.insert_data(data)

    print("Bulk data inserted successfully!")