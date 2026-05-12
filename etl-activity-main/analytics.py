import pandas as pd
import os
from database import engine

def get_insights():
    print("--- ETL: Final Validated Insights ---")
    base_path = os.path.dirname(__file__)
    
    df = pd.read_sql('presentation_final_sales', engine)
    df.columns = df.columns.str.replace("'", "").str.strip().str.lower()

    pay_names = pd.read_csv(os.path.join(base_path, 'data', 'source', 'japan_store', 'japan_payment.csv'))
    
    df = df.merge(pay_names, left_on='payment', right_on='id', suffixes=('', '_name'))

    df['total_rev'] = df['price_usd'] * df['quantity']
    revenue = df.groupby('store_location')['total_rev'].sum()
    rating = df.groupby('store_location')['rating'].mean()
    
    top_payment_word = df['name'].value_counts().idxmax()
    
    total_items = df['quantity'].sum()

    print(f"1. Total Revenue: \n{revenue.map('${:,.2f}'.format).to_string()}")
    print(f"\n2. Avg Ratings: \n{rating.to_string()}")
    print(f"\n3. Top Payment Method: {top_payment_word}") 
    print(f"4. Total Items Sold: {total_items:,}")
    print("-" * 30)

if __name__ == "__main__":
    get_insights()