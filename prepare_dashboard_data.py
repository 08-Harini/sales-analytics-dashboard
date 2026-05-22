import json
from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent
EXCEL_FILE = BASE_DIR / "data" / "sales_analysis.xlsx"
OUTPUT_CSV = BASE_DIR / "outputs" / "cleaned_sales_data.csv"
OUTPUT_JSON = BASE_DIR / "static" / "js" / "dashboard-data.json"


def clean_data():
    df = pd.read_excel(EXCEL_FILE, sheet_name="Sheet1")
    df = df.rename(columns={
        "aa": "Salesperson",
        "No.Items": "No_Items",
        "Item Cost": "Item_Cost",
        "Total Cost": "Total_Cost",
        "selling price": "Selling_Price",
        "selling price2": "Selling_Price2"
    })

    if pd.api.types.is_numeric_dtype(df["Date"]):
        df["Date"] = pd.to_datetime(df["Date"], unit="D", origin="1899-12-30")
    else:
        df["Date"] = pd.to_datetime(df["Date"], errors="coerce")

    numeric_cols = ["Item_Cost", "No_Items", "Total_Cost", "sp", "revenue", "Selling_Price", "rev", "Selling_Price2", "rev3"]
    for col in numeric_cols:
        df[col] = pd.to_numeric(df[col], errors="coerce").fillna(0)

    text_cols = ["Salesperson", "Product", "Region", "Customer"]
    for col in text_cols:
        df[col] = df[col].fillna("Unknown").astype(str).str.strip()

    df = df.drop_duplicates()
    df["Year"] = df["Date"].dt.year.fillna(0).astype(int)
    df["Month"] = df["Date"].dt.strftime("%b")
    df["Profit"] = df["revenue"] - df["Total_Cost"]
    df["Profit_Margin"] = df.apply(lambda r: (r["Profit"] / r["revenue"] * 100) if r["revenue"] else 0, axis=1)
    return df


def top_group(df, col, n=10):
    g = df.groupby(col, dropna=False).agg(
        revenue=("revenue", "sum"),
        orders=(col, "count"),
        units=("No_Items", "sum"),
        profit=("Profit", "sum")
    ).reset_index()
    return g.sort_values("revenue", ascending=False).head(n).round(2).to_dict("records")


def build_dashboard_json(df):
    yearly = df.groupby("Year").agg(
        revenue=("revenue", "sum"),
        cost=("Total_Cost", "sum"),
        profit=("Profit", "sum"),
        units=("No_Items", "sum")
    ).reset_index().sort_values("Year")

    monthly = df.groupby(df["Date"].dt.to_period("M").astype(str)).agg(
        revenue=("revenue", "sum"),
        profit=("Profit", "sum")
    ).reset_index().rename(columns={"Date": "month"}).tail(12)

    top_orders = df.sort_values("revenue", ascending=False).head(30).copy()
    top_orders["Date"] = top_orders["Date"].dt.strftime("%Y-%m-%d")
    keep = ["Salesperson", "Product", "Region", "Customer", "Date", "No_Items", "Total_Cost", "revenue", "Profit", "Profit_Margin"]

    total_revenue = df["revenue"].sum()
    total_profit = df["Profit"].sum()

    return {
        "kpis": {
            "total_revenue": round(float(total_revenue), 2),
            "total_cost": round(float(df["Total_Cost"].sum()), 2),
            "total_profit": round(float(total_profit), 2),
            "profit_margin": round(float(total_profit / total_revenue * 100), 2) if total_revenue else 0,
            "total_orders": int(len(df)),
            "total_units": int(df["No_Items"].sum()),
            "avg_order_value": round(float(df["revenue"].mean()), 2),
            "top_product": str(df.groupby("Product")["revenue"].sum().idxmax()),
            "top_region": str(df.groupby("Region")["revenue"].sum().idxmax())
        },
        "product": top_group(df, "Product", 10),
        "region": top_group(df, "Region", 10),
        "customer": top_group(df, "Customer", 10),
        "salesperson": top_group(df, "Salesperson", 12),
        "yearly": yearly.round(2).to_dict("records"),
        "monthly": monthly.round(2).to_dict("records"),
        "top_orders": top_orders[keep].round(2).to_dict("records")
    }


if __name__ == "__main__":
    df = clean_data()
    OUTPUT_CSV.parent.mkdir(exist_ok=True)
    OUTPUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(OUTPUT_CSV, index=False)
    with open(OUTPUT_JSON, "w", encoding="utf-8") as f:
        json.dump(build_dashboard_json(df), f, indent=2)
    print("Dashboard data generated successfully.")
    print(f"CSV: {OUTPUT_CSV}")
    print(f"JSON: {OUTPUT_JSON}")
