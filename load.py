import logging
from sqlalchemy import text


def load(df, engine):

    # SQL query to create the table if it does not exist
    create_table_query = """
        CREATE TABLE IF NOT EXISTS weather_data (
            id BIGSERIAL PRIMARY KEY,
            date DATE NOT NULL,
            city VARCHAR(150) NOT NULL,
            country VARCHAR(150),
            latitude DOUBLE PRECISION NOT NULL,
            longitude DOUBLE PRECISION NOT NULL,
            max_temperature DOUBLE PRECISION,
            min_temperature DOUBLE PRECISION,
            avg_temperature DOUBLE PRECISION,
            precipitation DOUBLE PRECISION,
            max_wind_speed DOUBLE PRECISION,
            temperature_range DOUBLE PRECISION,
            updated_at TIMESTAMPTZ DEFAULT CURRENT_TIMESTAMP,
            UNIQUE (latitude, longitude, date)
        );
    """

    # Insert new records or update existing records
    upsert_query = """
        INSERT INTO weather_data (
            date,
            city,
            country,
            latitude,
            longitude,
            max_temperature,
            min_temperature,
            avg_temperature,
            precipitation,
            max_wind_speed,
            temperature_range
        )
        VALUES (
            :date,
            :city,
            :country,
            :latitude,
            :longitude,
            :max_temperature,
            :min_temperature,
            :avg_temperature,
            :precipitation,
            :max_wind_speed,
            :temperature_range
        )
        ON CONFLICT (latitude, longitude, date)
        DO UPDATE SET
            city = EXCLUDED.city,
            country = EXCLUDED.country,
            max_temperature = EXCLUDED.max_temperature,
            min_temperature = EXCLUDED.min_temperature,
            avg_temperature = EXCLUDED.avg_temperature,
            precipitation = EXCLUDED.precipitation,
            max_wind_speed = EXCLUDED.max_wind_speed,
            temperature_range = EXCLUDED.temperature_range,
            updated_at = CURRENT_TIMESTAMP;
    """

    # Convert DataFrame rows into dictionaries
    records = df.to_dict(orient="records")

    # Open a database transaction
    with engine.begin() as connection:

        # Create the destination table
        connection.execute(text(create_table_query))

        # Insert or update weather records
        connection.execute(text(upsert_query), records)

    # Log the number of processed records
    logging.info(f"Successfully loaded {len(records)} records")