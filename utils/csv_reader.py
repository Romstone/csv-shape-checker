import csv
from pathlib import Path
from typing import List, Tuple

BASE_DIR = Path(__file__).resolve().parent.parent
CONFIG_DIR = BASE_DIR / "config"

EQUAL_FILE = CONFIG_DIR / "equal_rows_columns.csv"
MORE_COLUMNS_FILE = CONFIG_DIR / "more_columns.csv"
MORE_ROWS_FILE = CONFIG_DIR / "more_rows.csv"

CsvData = List[Tuple[str, ...]]

def get_csv(name: Path) -> CsvData:
    with open(name, 'r') as csvfile:
        reader = csv.reader(csvfile)
        next(reader)
        return [tuple(row) for row in reader]