def transform_weather(city, data):
    """Turn the API's column-style JSON into a list of row dictionaries."""
    daily = data["daily"]
    rows = []
    for date, t_max, t_min, rain in zip(
        daily["time"],
        daily["temperature_2m_max"],
        daily["temperature_2m_min"],
        daily["precipitation_sum"],
    ):
        rows.append({
            "city": city,
            "date": date,
            "max_temp": t_max,
            "min_temp": t_min,
            "precipitation": rain,
        })
    return rows