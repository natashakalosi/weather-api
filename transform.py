import pandas as pd
import logging


def transform(location, daily):

    # Convert raw JSON data into a DataFrame
    df = pd.DataFrame(daily)

    # Rename columns for better readability
    df = df.rename(columns={
        "time": "date",
        "temperature_2m_max": "max_temperature",
        "temperature_2m_min": "min_temperature",
        "temperature_2m_mean": "avg_temperature",
        "precipitation_sum": "precipitation",
        "wind_speed_10m_max": "max_wind_speed"
    })

    # Add location information
    df["city"] = location["name"]
    df["country"] = location.get("country", "Unknown")
    df["latitude"] = location["latitude"]
    df["longitude"] = location["longitude"]

    # Convert date column to date format
    df["date"] = pd.to_datetime(
        df["date"], errors="coerce"
    ).dt.date

    # Define numeric columns
    numeric_columns = [
        "max_temperature",
        "min_temperature",
        "avg_temperature",
        "precipitation",
        "max_wind_speed"
    ]

    # Convert weather measurements to numeric values
    for column in numeric_columns:
        df[column] = pd.to_numeric(
            df[column], errors="coerce"
        )

    # Record the initial number of rows
    initial_rows = len(df)

    # Remove rows with missing essential values
    df = df.dropna(subset=["date"] + numeric_columns)

    # Remove duplicate daily records
    df = df.drop_duplicates(
        subset=["latitude", "longitude", "date"]
    )

    # Validate temperature measurements
    df = df[
        (df["min_temperature"] <= df["avg_temperature"]) &
        (df["avg_temperature"] <= df["max_temperature"])
    ]

    # Remove invalid negative precipitation and wind values
    df = df[
        (df["precipitation"] >= 0) &
        (df["max_wind_speed"] >= 0)
    ]

    # Create a new calculated feature
    df["temperature_range"] = (
        df["max_temperature"] - df["min_temperature"]
    )

    # Sort records chronologically
    df = df.sort_values("date").reset_index(drop=True)

    # Ensure valid data remains after cleaning
    if df.empty:
        raise ValueError("No valid weather records remaining")

    # Log data cleaning results
    logging.info(f"Initial records: {initial_rows}")
    logging.info(f"Valid records: {len(df)}")
    logging.info(f"Removed records: {initial_rows - len(df)}")

    return df