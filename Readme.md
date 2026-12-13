# Weather Data ELT Pipeline

A Python and PostgreSQL data engineering project that ingests weather data from the [Open-Meteo API](https://open-meteo.com/), stores raw JSON responses, transforms them into structured relational data, and produces analytical outputs using SQL.

The project follows the **Bronze → Silver → Gold** architecture to demonstrate the fundamentals of an ELT pipeline.

## Architecture

```text
             Open-Meteo API
                    |
                    v
            Python Ingestion
                    |
                    v
             PostgreSQL
                    |
              BRONZE LAYER
           Raw JSON responses
                    |
                    v
             SILVER LAYER
       Structured hourly observations
        Type conversion and validation
                    |
                    v
              GOLD LAYER
          SQL analytical views
                    |
                    v
             Weather Analytics
```

## Tech Stack

- **Python** – API ingestion and pipeline execution.
- **PostgreSQL** – Data storage and transformation.
- **Psycopg 3** – Python/PostgreSQL connectivity.
- **Open-Meteo API** – Weather data source.
- **SQL** – JSON extraction, transformations, aggregations and views.
- **Git** – Version control.

## Data Pipeline

### 1. Bronze Layer – Raw Ingestion

- Retrieve weather data from the Open-Meteo API.
- Store API responses as JSONB in PostgreSQL.
- Preserve the original response for downstream transformations.

### 2. Silver Layer – Data Transformation

Transform raw JSON responses into structured hourly weather observations.

Operations include:
- Extracting JSON fields using PostgreSQL JSONB operators.
- Flattening hourly arrays into individual relational rows.
- Using `CROSS JOIN LATERAL` and `generate_series()` to align parallel arrays.
- Converting extracted values into appropriate SQL data types.
- Applying database constraints for basic data validation.

### 3. Gold Layer – Analytics

Create analytical SQL views on top of the Silver layer.

Examples:
- Maximum and minimum temperature.
- Average temperature.
- Aggregations over weather observations.

## Project Structure

```text
weather_etl/
│
├── db/
│   └── db_url.py
│
├── ingestion/
│   └── ...
│
├── bronze/
│   └── ...
│
├── silver/
│   └── ...
│
├── gold/
│   └── ...
│
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

*The structure above is a suggested organization; adjust it to match the actual repository.*

## Setup

### 1. Clone the repository

```bash
git clone <repository-url>
cd weather_etl
```

### 2. Create a virtual environment

```bash
python -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file containing your PostgreSQL connection URL:

```env
DATABASE_URL=your_postgresql_connection_string
```

Never commit credentials or `.env` files to Git.

### 5. Run the pipeline

```bash
python main.py
```

*Adjust the execution command to match your actual entry point.*

## Future Improvements

The project will be extended to explore more advanced data engineering practices:

- [ ] Refactor SQL transformations using **dbt**.
- [ ] Add incremental data loading and idempotency.
- [ ] Improve data quality testing.
- [ ] Add structured logging and error handling.
- [ ] Containerize the application using **Docker**.
- [ ] Explore distributed data processing using **Apache Spark**.
- [ ] Introduce workflow orchestration using **Apache Airflow**.

## Learning Objectives

This project focuses on developing practical data engineering skills:

- Working with external APIs and JSON data.
- Designing relational database schemas.
- Understanding Bronze, Silver and Gold data layers.
- Writing advanced PostgreSQL queries.
- Building Python-based ETL/ELT workflows.
- Transforming semi-structured data into analytical datasets.
 
