import csv
import json
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent.parent / "data"


def read_login_csv(case=None):
    file_path = DATA_DIR / "login.csv"
    with open(file_path, mode="r", encoding="utf-8", newline="") as file:
        rows = list(csv.DictReader(file))
    if case is not None:
        return [row for row in rows if row["case"] == case]
    return rows


def read_products_json():
    file_path = DATA_DIR / "products.json"
    with open(file_path, mode="r", encoding="utf-8") as file:
        return json.load(file)
