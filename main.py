from etl_pipeline.extract import extract_data
from etl_pipeline.transform import transform_data
from etl_pipeline.load import load_data
from config.db_config import get_db_connection

def main():
    print(" Starting RetailMart ETL Pipeline...")
    
    data_path = 'data'
    sales, products, customers, stores = extract_data(data_path)
    print(" Extraction complete.")

    merged_df = transform_data(sales, products, customers, stores)
    print(" Transformation complete.")

    engine = get_db_connection()
    load_data(engine, merged_df)
    print(" ETL Pipeline Completed Successfully!")

if __name__ == "__main__":
    main()
