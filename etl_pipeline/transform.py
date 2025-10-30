# import pandas as pd

# def transform_data(sales, products, customers, stores):
#     # Convert date to datetime
#     sales['date'] = pd.to_datetime(sales['date'], format='%d-%m-%Y', errors='coerce')

#     # Merge datasets
#     merged_df = sales.merge(products, on='product_id', how='left') \
#                      .merge(customers, on='customer_id', how='left') \
#                      .merge(stores, on='store_id', how='left')

#     # Calculate metrics
#     merged_df['revenue'] = merged_df['quantity'] * merged_df['selling_price']
#     merged_df['profit'] = (merged_df['selling_price'] - merged_df['cost_price']) * merged_df['quantity']

#     # Drop duplicates & nulls
#     merged_df.drop_duplicates(inplace=True)
#     merged_df.dropna(inplace=True)

#     return merged_df

import pandas as pd

def transform_data(sales, products, customers, stores):
    print("Starting data transformation...")

    # Step 1: Merge all datasets together
    merged_df = (
        sales.merge(products, on="product_id", how="left")
             .merge(customers, on="customer_id", how="left")
             .merge(stores, on="store_id", how="left")
    )

    print(f"Data merged successfully! Total rows before cleaning: {len(merged_df)}")

    # Step 2: Calculate revenue and profit
    merged_df["revenue"] = merged_df["quantity"] * merged_df["selling_price"]
    merged_df["profit"] = (merged_df["selling_price"] - merged_df["cost_price"]) * merged_df["quantity"]

    # Step 3: Handle duplicates and nulls
    before_cleaning = len(merged_df)
    merged_df.drop_duplicates(inplace=True)
    merged_df.dropna(inplace=True)
    after_cleaning = len(merged_df)

    print(f"Cleaned data: removed {before_cleaning - after_cleaning} rows with nulls/duplicates.")
    print(f"Remaining rows after cleaning: {after_cleaning}")

    # 🗂️ Step 4: Ensure correct data types
    merged_df["date"] = pd.to_datetime(merged_df["date"], errors="coerce")
    merged_df["quantity"] = merged_df["quantity"].astype(int)
    merged_df["selling_price"] = merged_df["selling_price"].astype(float)
    merged_df["cost_price"] = merged_df["cost_price"].astype(float)

    # 🏁 Step 5: Return transformed dataset
    print("Data transformation completed successfully!")
    return merged_df
