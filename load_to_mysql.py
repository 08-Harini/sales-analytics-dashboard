from pathlib import Path
import pandas as pd
import mysql.connector

BASE_DIR = Path(__file__).resolve().parent
CSV_FILE = BASE_DIR / "outputs" / "cleaned_sales_data.csv"

DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "", 
    "database": "sales_dashboard"
}


def load_data():
    if not CSV_FILE.exists():
        raise FileNotFoundError("cleaned_sales_data.csv not found. Run python prepare_dashboard_data.py first.")

    df = pd.read_csv(CSV_FILE)
    conn = mysql.connector.connect(**DB_CONFIG)
    cursor = conn.cursor()

    cursor.execute("TRUNCATE TABLE sales_data")

    query = """
    INSERT INTO sales_data
    (salesperson, product, region, customer, sale_date, item_cost, no_items, total_cost,
     selling_price, revenue, profit, profit_margin, year, month)
    VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
    """

    for _, row in df.iterrows():
        cursor.execute(query, (
            row.get("Salesperson"), row.get("Product"), row.get("Region"), row.get("Customer"),
            str(row.get("Date"))[:10], float(row.get("Item_Cost", 0)), int(row.get("No_Items", 0)),
            float(row.get("Total_Cost", 0)), float(row.get("Selling_Price", 0)), float(row.get("revenue", 0)),
            float(row.get("Profit", 0)), float(row.get("Profit_Margin", 0)), int(row.get("Year", 0)), row.get("Month")
        ))

    conn.commit()
    cursor.close()
    conn.close()
    print(f"Inserted {len(df)} rows into MySQL table sales_data.")


if __name__ == "__main__":
    load_data()
