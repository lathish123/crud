import pandas as pd
from pathlib import Path

try:
    csv_path = Path(__file__).parent / "crud.csv"
    df = pd.read_csv(csv_path)
    products = df.to_dict(orient="records")
    products_dict = {product["id"]: product for product in products}
except (FileNotFoundError, PermissionError, pd.errors.ParserError) as e:
    products = []
    products_dict = {}

def get_all_products():
    return products

def get_product_by_id(product_id: int):
    return products_dict.get(product_id)
