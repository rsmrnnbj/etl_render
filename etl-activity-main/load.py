import pandas as pd
from database import engine

def load_presentation():
    print("--- ETL: Loading to Presentation (The BIG TABLE) ---")
    
    try:
        print("Fetching cleaned data from Render...")
        df_j = pd.read_sql('transformed_japan', engine)
        df_m = pd.read_sql('transformed_myanmar', engine)

        print("Consolidating Japan and Myanmar data into one table...")
        big_table = pd.concat([df_j, df_m], ignore_index=True)

        big_table = big_table.drop_duplicates()

        print("Uploading THE BIG TABLE to Render...")
        big_table.to_sql('presentation_final_sales', engine, if_exists='replace', index=False)

        print("-" * 30)
        print("✅ ETL PROCESS COMPLETE!")
        print(f"Total Rows in Final Master Table: {len(big_table)}")
        print("-" * 30)
        print("Your data is ready for Analytics.")

    except Exception as e:
        print(f"❌ Error during Load: {e}")

if __name__ == "__main__":
    load_presentation()