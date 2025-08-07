import pytest

from utils.csv_reader import CsvData

@pytest.mark.parametrize(
    "csv_data, expected_relation",
    [
        ("equal_csv", "equal"),
        ("more_columns_csv", "more_columns"),
        ("more_rows_csv", "more_rows"),
    ],
    indirect=["csv_data"]
)
def test_csv(csv_data: CsvData, expected_relation: str) -> None:
    row_count = len(csv_data)
    columns_count = len(csv_data[0]) if csv_data else 0

    if expected_relation == "equal":
        assert row_count == columns_count, f"Expected equal rows and columns, got {row_count}x{columns_count}"
    elif expected_relation == "more_columns":
        assert row_count < columns_count, f"Expected more columns, got {row_count}x{columns_count}"
    elif expected_relation == "more_rows":
        assert row_count > columns_count, f"Expected more rows, got {row_count}x{columns_count}"