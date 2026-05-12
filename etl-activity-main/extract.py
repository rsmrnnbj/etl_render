import pandas as pd
import os
from database import engine

def load_csv():
    base_path = os.path.dirname(__file__) 
    
    japan_csv = os.path.join(base_path, 'data', 'source', 'japan_store', 'sales_data.csv')
    
    myanmar_csv = os.path.join(base_path, 'data', 'source', 'myanmar_store', 'sales_data.csv')

    print(f"--- ETL: Extracting Data ---")
    
    if not os.path.exists(japan_csv):
        print(f"❌ Error: Japan sales_data.csv NOT found at: {japan_csv}")
        return
    
    if not os.path.exists(myanmar_csv):
        print(f"❌ Error: Myanmar sales_data.csv NOT found at: {myanmar_csv}")
        return

    try:
        print("Reading CSV files...")
        df_j = pd.read_csv(japan_csv)
        df_m = pd.read_csv(myanmar_csv)

        print("Uploading raw data to Render...")
        df_j.to_sql('staging_japan', engine, if_exists='replace', index=False)
        df_m.to_sql('staging_myanmar', engine, if_exists='replace', index=False)

        print("-" * 30)
        print("✅ EXTRACTION SUCCESSFUL!")
        print(f"Uploaded {len(df_j)} rows for Japan and {len(df_m)} rows for Myanmar.")
        print("-" * 30)

    except Exception as e:
        print(f"❌ An error occurred: {e}")

if __name__ == "__main__":
    load_csv()