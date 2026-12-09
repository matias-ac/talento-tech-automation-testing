import csv
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent.parent / "data"


def read_login_csv():
    file_path = DATA_DIR / "login.csv"
    with open(file_path, mode="r", encoding="utf-8", newline="") as file:
        return list(csv.DictReader(file))

data = read_login_csv()
print(data)
