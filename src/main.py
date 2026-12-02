import logging

from extract import extract_weather
from transform import transform_weather
from quality import check_rows
from load import get_connection, load_raw, load_daily

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
)
logger = logging.getLogger(__name__)

CITIES = {
    "Rajkot": (22.30, 70.78),
    "Mumbai": (19.07, 72.88),
    "Delhi": (28.61, 77.21),
    "Bangalore": (12.97, 77.59),
}


def main():
    logger.info("Pipeline started")
    conn = get_connection()
    try:
        total = 0
        for city, (lat, lon) in CITIES.items():
            logger.info("Extracting %s", city)
            raw = extract_weather(lat, lon)

            rows = transform_weather(city, raw)
            check_rows(city, rows)
            logger.info("%s: %d rows passed quality checks", city, len(rows))

            load_raw(conn, city, raw)
            load_daily(conn, rows)
            total += len(rows)

        conn.commit()
        logger.info("Pipeline finished: %d rows loaded", total)
    except Exception:
        conn.rollback()
        logger.exception("Pipeline failed, changes rolled back")
        raise
    finally:
        conn.close()


if __name__ == "__main__":
    main()