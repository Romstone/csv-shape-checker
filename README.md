# CSV Shape Checker

Simple Pytest setup to validate that `.csv` files have equal rows and columns (or not).  
Includes parameterized tests, fixture-based CSV loading, and clean type annotations.

## Requirements
- Python 3.9+
- Pytest 8.0+

## Project Structure
```text
csv_shape_checker/
├── config/ # CSV files used for testing
│ ├── equal_rows_columns.csv
│ ├── more_columns.csv
│ └── more_rows.csv
├── tests/ # Pytest test suite
│ ├── conftest.py
│ └── test_csv.py
├── utils/ # Utility functions
│ └── csv_reader.py
├── .gitignore
└── README.md
```