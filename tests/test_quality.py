import pytest

from quality import check_rows


def good_row():
    return {
        "city": "Rajkot",
        "date": "2026-12-01",
        "max_temp": 30.0,
        "min_temp": 18.0,
        "precipitation": 0.0,
    }


def test_good_data_passes():
    check_rows("Rajkot", [good_row()])


def test_empty_rows_fail():
    with pytest.raises(ValueError):
        check_rows("Rajkot", [])


def test_missing_temperature_fails():
    row = good_row()
    row["max_temp"] = None
    with pytest.raises(ValueError):
        check_rows("Rajkot", [row])


def test_impossible_temperature_fails():
    row = good_row()
    row["max_temp"] = 99.0
    with pytest.raises(ValueError):
        check_rows("Rajkot", [row])


def test_min_higher_than_max_fails():
    row = good_row()
    row["min_temp"] = 35.0
    with pytest.raises(ValueError):
        check_rows("Rajkot", [row])