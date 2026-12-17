import os
import logging
from datetime import date
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.engine import URL

from extract import extract
from transform import transform
from load import load


# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def main():

    # Load environment variables
    load_dotenv()

    # Create the database connection URL
    connection_url = URL.create(
        drivername="postgresql+psycopg2",
        username=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        host=os.getenv("DB_HOST"),
        port=int(os.getenv("DB_PORT")),
        database=os.getenv("DB_NAME")
    )

    # Create the SQLAlchemy engine
    engine = create_engine(connection_url)

    try:

        # Get user input
        city = input("City: ").strip()
        start_date = date.fromisoformat(
            input("Start date (YYYY-MM-DD): ")
        )
        end_date = date.fromisoformat(
            input("End date (YYYY-MM-DD): ")
        )

        # Validate user input
        if not city or start_date > end_date or end_date >= date.today():
            raise ValueError("Invalid city or date range")

        # EXTRACT
        logging.info("Extracting weather data")

        location, daily = extract(
            city,
            start_date.isoformat(),
            end_date.isoformat()
        )

        # TRANSFORM
        logging.info("Transforming weather data")

        df = transform(location, daily)

        # LOAD
        logging.info("Loading data into PostgreSQL")

        load(df, engine)

        logging.info("ETL pipeline completed successfully")

    except Exception:
        logging.exception("ETL pipeline failed")
        raise

    finally:
        # Release database resources
        engine.dispose()


# Run the pipeline
if __name__ == "__main__":
    main()