import pandas as pd
import os
from database import engine

def transform_data():
    print("--- ETL: Transforming Data ---")
    base_path = os.path.dirname(__file__)

    try:
        print("Reading item prices from CSVs...")
        j_items = pd.read_csv(os.path.join(base_path, 'data', 'source', 'japan_store', 'japan_items.csv'))
        m_items = pd.read_csv(os.path.join(base_path, 'data', 'source', 'myanmar_store', 'myanmar_items.csv'))

        print("Fetching staging data from Render...")
        df_j = pd.read_sql('staging_japan', engine)
        df_m = pd.read_sql('staging_myanmar', engine)

        df_j.columns = df_j.columns.str.replace("'", "").str.strip()
        df_m.columns = df_m.columns.str.replace("'", "").str.strip()

        print("Merging prices into sales data...")
        df_j = df_j.merge(j_items[['id', 'price']], left_on='product_id', right_on='id')
        df_m = df_m.merge(m_items[['id', 'price']], left_on='product_id', right_on='id')

        df_j['price_usd'] = df_j['price'] * 0.0064
        df_m['price_usd'] = df_m['price'] 

        df_j['store_location'] = 'Japan'
        df_m['store_location'] = 'Myanmar'

        print("Uploading transformed data to Render...")
        df_j.to_sql('transformed_japan', engine, if_exists='replace', index=False)
        df_m.to_sql('transformed_myanmar', engine, if_exists='replace', index=False)

        print("-" * 30)
        print("✅ TRANSFORMATION SUCCESSFUL!")
        print("Prices merged, quotes cleaned, and currency converted!")
        print("-" * 30)

    except Exception as e:
        print(f"❌ Error during transform: {e}")

if __name__ == "__main__":
    transform_data()