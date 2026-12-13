from dotenv import load_dotenv
import os

load_dotenv()
import pandas as pd
import mysql.connector
from pathlib import Path

# ==========================================
# 1. PROJECT PATHS
# ==========================================

BASE_DIR = Path(__file__).resolve().parent.parent
CSV_PATH = BASE_DIR / "dataset" / "cleaned_superstore.csv"

# ==========================================
# 2. LOAD CLEANED DATASET
# ==========================================

df = pd.read_csv(CSV_PATH)

df["order_date"] = pd.to_datetime(df["order_date"]).dt.date
df["ship_date"] = pd.to_datetime(df["ship_date"]).dt.date

df = df.astype(object).where(pd.notna(df), None)

print("\nDataset Loaded Successfully!")
print("Total CSV Records:", len(df))

# ==========================================
# 3. MYSQL CONNECTION
# ==========================================

connection = mysql.connector.connect(
    host=os.getenv("DB_HOST"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    database=os.getenv("DB_NAME")
)

cursor = connection.cursor()

print("\nMySQL Connected Successfully!")

# ==========================================
# 4. INSERT DATA INTO MYSQL
# ==========================================

columns = [
    "order_id", "order_date", "ship_date", "ship_mode",
    "customer_id", "customer_name", "segment", "country",
    "city", "state", "postal_code", "region", "product_id",
    "category", "sub_category", "product_name",
    "sales", "quantity", "discount", "profit"
]

column_names = ", ".join(columns)
placeholders = ", ".join(["%s"] * len(columns))

insert_query = f"""
INSERT INTO sales ({column_names})
VALUES ({placeholders})
"""

try:
    # Clear incomplete previous import
    cursor.execute("DELETE FROM sales")

    records = list(df[columns].itertuples(index=False, name=None))

    batch_size = 1000

    for start in range(0, len(records), batch_size):
        batch = records[start:start + batch_size]

        cursor.executemany(insert_query, batch)

        print(
            f"Imported {min(start + batch_size, len(records))}"
            f" / {len(records)} records"
        )

    connection.commit()

    # ======================================
    # 5. VERIFY IMPORT
    # ======================================

    cursor.execute("SELECT COUNT(*) FROM sales")
    total_records = cursor.fetchone()[0]

    print("\n========== IMPORT COMPLETED ==========")
    print("CSV Records:", len(df))
    print("MySQL Records:", total_records)

except Exception as error:
    connection.rollback()
    print("\nImport Failed:", error)

finally:
    cursor.close()
    connection.close()

    print("\nMySQL Connection Closed.")
