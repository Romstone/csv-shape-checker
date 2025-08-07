import pytest

from utils.csv_reader import get_csv, EQUAL_FILE, MORE_COLUMNS_FILE, MORE_ROWS_FILE, CsvData

@pytest.fixture
def equal_csv() -> CsvData:
    return get_csv(EQUAL_FILE)

@pytest.fixture
def more_columns_csv() -> CsvData:
    return get_csv(MORE_COLUMNS_FILE)

@pytest.fixture
def more_rows_csv() -> CsvData:
    return get_csv(MORE_ROWS_FILE)

@pytest.fixture
def csv_data(request) -> CsvData:
    return request.getfixturevalue(request.param)