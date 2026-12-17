# Weather Data ETL Pipeline

## Project Overview

An end-to-end ETL pipeline designed to extract historical 
weather data from the Open-Meteo API, transform and validate 
raw data using Python and Pandas, and load structured 
records into a PostgreSQL database.

The project demonstrates practical Data Engineering skills, 
REST API integration, data quality management, and 
relational database operations.

## Tech Stack

- Python
- Pandas
- PostgreSQL
- SQLAlchemy
- REST APIs & JSON
- Git & GitHub
- Python-dotenv

## ETL Architecture

```mermaid
flowchart LR
    A[Open-Meteo API] --> B[Extract]
    B --> C[Transform]
    C --> D[Load]
    D --> E[(PostgreSQL)]
```

## Key Features

- Dynamic city selection and historical date ranges
- Geocoding and historical weather API integration
- Data cleaning, transformation and validation
- Missing value handling and duplicate removal
- Feature engineering: daily temperature range
- Automatic database table creation
- PostgreSQL UPSERT operations for duplicate prevention
- Transaction management
- Secure credential management through environment variables
- Logging and exception handling
- Modular Python architecture

## Project Structure

| File | Description |
|------|-------------|
| main.py | Pipeline orchestration |
| extract.py | API integration and data extraction |
| transform.py | Data cleaning and transformation |
| load.py | PostgreSQL integration and data loading |
| requirements.txt | Project dependencies |
| .env.example | Environment configuration template |

## Installation & Usage

1. Clone the repository.
2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Create a PostgreSQL database named `weather_db`.
4. Create a `.env` file based on `.env.example`.
5. Configure your database credentials.
6. Execute the pipeline:

```bash
python main.py
```

On Windows, you can also use `py main.py`.

7. Enter a city and a historical date range.

## Testing & Results

The pipeline was successfully tested using historical 
weather data for Athens, Greece (January 2025).

| Metric | Result |
|--------|--------|
| Extracted records | 31 |
| Valid records | 31 |
| Rejected records | 0 |
| Stored records | 31 |
| Duplicate records after rerun | 0 |

Repeated execution confirmed that the UPSERT mechanism 
prevents duplicate records.

## Future Enhancements

- Automated pipeline scheduling
- Docker containerization
- Apache Airflow orchestration
- Automated testing

## Data Source

[Open-Meteo Historical Weather API](https://open-meteo.com/)
