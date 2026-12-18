
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pathlib import Path
import pandas as pd

app = FastAPI(title="AI Sales Analysis Workbench")

BASE_DIR = Path(__file__).parent
DATA_FILE = BASE_DIR / "sales_data.csv"
STATIC_DIR = BASE_DIR / "static"

app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")


@app.get("/")
def home():
    return FileResponse(STATIC_DIR / "index.html")


def get_sales_data():
    return pd.read_csv(DATA_FILE)


@app.get("/sales/summary")
def sales_summary():
    df = get_sales_data()
    shipped = df[df["Order_Status"] == "Shipped"]

    return {
        "total_orders": int(len(df)),
        "total_sales": round(float(df["Sales_Amount"].sum()), 2),
        "product_performance": shipped.groupby(
            "Product"
        )["Sales_Amount"].sum().round(2).to_dict(),
        "order_status": df["Order_Status"].value_counts().to_dict()
    }


@app.get("/sales/insights")
def sales_insights():
    df = get_sales_data()

    total_sales = float(df["Sales_Amount"].sum())

    shipped = df[df["Order_Status"] == "Shipped"].copy()
    shipped_sales = float(shipped["Sales_Amount"].sum())

    product_sales = shipped.groupby("Product")["Sales_Amount"].sum()
    region_sales = shipped.groupby("Region")["Sales_Amount"].sum()

    status_counts = df["Order_Status"].value_counts().to_dict()

    shipped["Order_Date"] = pd.to_datetime(shipped["Order_Date"])

    monthly_trend = (
        shipped.groupby(
            shipped["Order_Date"].dt.strftime("%Y-%m")
        )["Sales_Amount"].sum().round(2).to_dict()
    )

    pending_count = int(status_counts.get("Pending", 0))
    cancelled_count = int(status_counts.get("Cancelled", 0))

    recommendations = [
        f"Focus marketing on {product_sales.idxmax()}, the highest shipped-sales product.",
        f"Strengthen sales activities in {region_sales.idxmax()}, the top shipped-sales region.",
        f"Follow up on {pending_count} pending orders.",
        f"Review the reasons for {cancelled_count} cancelled orders."
    ]

    return {
        "total_sales": round(total_sales, 2),
        "shipped_sales": round(shipped_sales, 2),
        "total_orders": int(len(df)),
        "best_product": str(product_sales.idxmax()),
        "best_product_sales": round(float(product_sales.max()), 2),
        "best_region": str(region_sales.idxmax()),
        "best_region_sales": round(float(region_sales.max()), 2),
        "order_status": status_counts,
        "monthly_shipped_sales": monthly_trend,
        "recommendations": recommendations
    }
