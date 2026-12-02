from transform import transform_weather


def sample_api_response():
    return {
        "daily": {
            "time": ["2026-12-01", "2026-12-02"],
            "temperature_2m_max": [30.9, 30.8],
            "temperature_2m_min": [19.4, 17.7],
            "precipitation_sum": [0.0, 1.5],
        }
    }


def test_transform_returns_one_row_per_day():
    rows = transform_weather("Rajkot", sample_api_response())
    assert len(rows) == 2


def test_transform_maps_values_correctly():
    rows = transform_weather("Rajkot", sample_api_response())
    assert rows[0] == {
        "city": "Rajkot",
        "date": "2026-12-01",
        "max_temp": 30.9,
        "min_temp": 19.4,
        "precipitation": 0.0,
    }


def test_transform_adds_city_name():
    rows = transform_weather("Mumbai", sample_api_response())
    assert all(r["city"] == "Mumbai" for r in rows)