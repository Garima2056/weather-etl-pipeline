def check_rows(city, rows):
    """Raise an error if the transformed data looks wrong."""
    if len(rows) == 0:
        raise ValueError(f"{city}: no rows returned")

    for r in rows:
        if r["date"] is None:
            raise ValueError(f"{city}: found a row with no date")

        if r["max_temp"] is None or r["min_temp"] is None:
            raise ValueError(f"{city} {r['date']}: missing temperature")

        if not -60 <= r["max_temp"] <= 60:
            raise ValueError(f"{city} {r['date']}: max_temp {r['max_temp']} out of range")

        if r["min_temp"] > r["max_temp"]:
            raise ValueError(f"{city} {r['date']}: min_temp is higher than max_temp")