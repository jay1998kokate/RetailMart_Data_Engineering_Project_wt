def load_data(engine, merged_df):
    # Dimension tables
    dim_customer = merged_df[['customer_id', 'name', 'gender', 'city', 'age']].drop_duplicates()
    dim_product = merged_df[['product_id', 'category', 'brand', 'cost_price', 'selling_price']].drop_duplicates()
    dim_store = merged_df[['store_id', 'location', 'region']].drop_duplicates()

    # Fact table
    fact_sales = merged_df[['order_id', 'date', 'store_id', 'product_id', 'customer_id', 'quantity', 'revenue', 'profit']]

    # Load to database
    dim_customer.to_sql('dim_customer', engine, if_exists='replace', index=False)
    dim_product.to_sql('dim_product', engine, if_exists='replace', index=False)
    dim_store.to_sql('dim_store', engine, if_exists='replace', index=False)
    fact_sales.to_sql('fact_sales', engine, if_exists='replace', index=False)

    print("Data successfully loaded into PostgreSQL!")
