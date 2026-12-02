-- Raw layer: the untouched API response, kept for debugging and reprocessing
CREATE TABLE IF NOT EXISTS raw_weather (
    id          SERIAL PRIMARY KEY,
    city        TEXT        NOT NULL,
    payload     JSONB       NOT NULL,
    fetched_at  TIMESTAMP   NOT NULL DEFAULT NOW()
);

-- Clean layer: one row per city per day
CREATE TABLE IF NOT EXISTS weather_daily (
    city           TEXT        NOT NULL,
    date           DATE        NOT NULL,
    max_temp       NUMERIC(5,2),
    min_temp       NUMERIC(5,2),
    precipitation  NUMERIC(6,2),
    loaded_at      TIMESTAMP   NOT NULL DEFAULT NOW(),
    PRIMARY KEY (city, date)
);