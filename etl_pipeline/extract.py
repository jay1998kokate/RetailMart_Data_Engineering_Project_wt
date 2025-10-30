import pandas as pd
import os

def extract_data(data_path):
    sales = pd.read_csv(os.path.join(data_path, "sales.csv"))
    products = pd.read_csv(os.path.join(data_path, "products.csv"))
    customers = pd.read_csv(os.path.join(data_path, "customers.csv"))
    stores = pd.read_csv(os.path.join(data_path, "stores.csv"))
    return sales, products, customers, stores
