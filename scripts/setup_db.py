import pandas as pd
from sqlalchemy import create_engine
import os

# Define paths
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "data")
DB_PATH = os.path.join(DATA_DIR, "test.db")
CSV_PATH = os.path.join(DATA_DIR, "sales.csv")

def setup_db():
    print(f"Setting up database at {DB_PATH}...")
    
    # Create SQLite engine
    db_url = f"sqlite:///{DB_PATH}"
    engine = create_engine(db_url)
    
    # Read CSV
    print(f"Reading CSV from {CSV_PATH}...")
    df = pd.read_csv(CSV_PATH)
    
    # Write to SQL
    print("Writing to table 'sales'...")
    df.to_sql("sales", engine, if_exists="replace", index=False)
    
    print("Database setup complete!")
    print(f"Loaded {len(df)} rows into 'sales' table.")

if __name__ == "__main__":
    setup_db()
