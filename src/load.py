import json

import psycopg2
from psycopg2.extras import execute_values

DB_CONFIG = {
    "host": "localhost",
    "port": 5432,
    "dbname": "weather_db",
    "user": "de_user",
    "password": "de_password",
}


def get_connection():
    return psycopg2.connect(**DB_CONFIG)


def load_raw(conn, city, payload):
    """Store the untouched API response."""
    with conn.cursor() as cur:
        cur.execute(
            "INSERT INTO raw_weather (city, payload) VALUES (%s, %s)",
            (city, json.dumps(payload)),
        )


def load_daily(conn, rows):
    """Insert clean rows. If (city, date) already exists, update it instead."""
    sql = """
        INSERT INTO weather_daily (city, date, max_temp, min_temp, precipitation)
        VALUES %s
        ON CONFLICT (city, date) DO UPDATE SET
            max_temp = EXCLUDED.max_temp,
            min_temp = EXCLUDED.min_temp,
            precipitation = EXCLUDED.precipitation,
            loaded_at = NOW()
    """
    values = [
        (r["city"], r["date"], r["max_temp"], r["min_temp"], r["precipitation"])
        for r in rows
    ]
    with conn.cursor() as cur:
        execute_values(cur, sql, values)