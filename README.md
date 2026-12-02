# Weather ETL Pipeline

A batch data pipeline that pulls daily weather forecasts for four Indian cities from the Open-Meteo API, cleans them, validates them, and loads them into PostgreSQL. It is safe to re-run: loads are idempotent, so repeated runs update existing rows instead of creating duplicates.

## Architecture

```mermaid
flowchart LR
    A[Open-Meteo API] --> B[extract.py]
    B --> C[transform.py]
    C --> D[quality.py<br/>validation checks]
    D --> E[load.py]
    E --> F[(raw_weather<br/>original JSON)]
    E --> G[(weather_daily<br/>clean rows)]
```

## What it does

1. **Extract:** calls the Open-Meteo forecast API for Rajkot, Mumbai, Delhi and Bangalore, with a timeout and error handling.
2. **Transform:** reshapes the API's column-style JSON into one row per city per day.
3. **Validate:** stops the run if data is empty, has missing values, has impossible temperatures, or has min temperature above max.
4. **Load:** saves the original JSON to `raw_weather` and the clean rows to `weather_daily`, inside one transaction that rolls back on any failure.

## Design decisions

- **Idempotent load:** `weather_daily` uses a primary key on `(city, date)` with `INSERT ... ON CONFLICT DO UPDATE`. The source is a forecast, so values change between runs, and re-running updates rows instead of duplicating them.
- **Raw layer:** the untouched API response is kept in `raw_weather`, so transform logic can be fixed and reprocessed without calling the API again.
- **Fail fast:** quality checks run before loading, so bad data never reaches the database.
- **Transactions:** a failure rolls back everything, so there are no partial loads.

## Tech stack

Python 3.11, PostgreSQL 16, Docker Compose, psycopg2, requests, pytest

## Project structure

```
src/
  extract.py     # API call
  transform.py   # JSON to rows
  quality.py     # data validation
  load.py        # database writes
  main.py        # runs the pipeline
sql/
  create_tables.sql
tests/
  test_transform.py
  test_quality.py
docker-compose.yml
```

## How to run

```bash
# 1. Create and activate a virtual environment
python -m venv .venv
.venv\Scripts\activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Start PostgreSQL (Docker Desktop must be running)
docker compose up -d

# 4. Create the tables
Get-Content sql/create_tables.sql | docker exec -i weather_postgres psql -U de_user -d weather_db

# 5. Run the pipeline
python src/main.py

# 6. Run the tests
pytest
```

## Example output

```
2026-12-02 15:20:05,467 | INFO | Pipeline started
2026-12-02 15:20:05,558 | INFO | Extracting Rajkot
2026-12-02 15:20:08,710 | INFO | Rajkot: 7 rows passed quality checks
2026-12-02 15:20:08,723 | INFO | Extracting Mumbai
2026-12-02 15:20:09,849 | INFO | Mumbai: 7 rows passed quality checks
2026-12-02 15:20:09,853 | INFO | Extracting Delhi
2026-12-02 15:20:10,974 | INFO | Delhi: 7 rows passed quality checks
2026-12-02 15:20:10,977 | INFO | Extracting Bangalore
2026-12-02 15:20:13,018 | INFO | Bangalore: 7 rows passed quality checks
2026-12-02 15:20:13,022 | INFO | Pipeline finished: 28 rows loaded
```

## Example queries

```sql
-- Rows per city
SELECT city, COUNT(*) FROM weather_daily GROUP BY city;

-- Average max temperature per city
SELECT city, ROUND(AVG(max_temp), 1) FROM weather_daily GROUP BY city;
```

## What I learned

- Designing an idempotent load with upserts
- Separating extract, transform, validate and load into testable modules
- Using transactions and rollbacks to keep the database consistent
- Testing the quality checks by deliberately feeding the pipeline bad thresholds

## Future improvements

- Schedule the pipeline with Airflow
- Add dbt models on top of `weather_daily`
- Mock the API and test the load against a temporary database
- Move credentials into a `.env` file
- Add the historical weather API to compare forecasts against actuals
