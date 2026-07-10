from src.config import (
    INPUT_PATH,
    CSV_OUTPUT_PATH,
    DATABASE_PATH,
    TABLE_NAME,
)

from src.logger import logger

from src.load_data import load_data
from src.clean_data import clean_data
from src.feature_engineering import create_features
from src.export_data import export_data
from src.export_sqlite import export_to_sqlite
from src.sql_queries import run_sql_queries


def main():
    logger.info("Starting ETL pipeline...")

    # Load
    logger.info("Loading data...")
    df = load_data(INPUT_PATH)
    logger.info(f"{len(df)} records loaded successfully.")

    # Clean
    logger.info("Cleaning data...")
    df = clean_data(df)
    logger.info("Data cleaned successfully.")

    # Feature Engineering
    logger.info("Creating features...")
    df = create_features(df)
    logger.info("Feature engineering completed.")

    # Export CSV
    logger.info("Exporting cleaned data to CSV...")
    export_data(df, CSV_OUTPUT_PATH)
    logger.info("CSV exported successfully.")

    # Export SQLite
    logger.info("Exporting cleaned data to SQLite...")
    export_to_sqlite(df, DATABASE_PATH, TABLE_NAME)
    logger.info("SQLite database exported successfully.")

    # Run SQL Queries
    logger.info("Running SQL queries...")
    query_results = run_sql_queries(DATABASE_PATH)
    logger.info("SQL queries executed successfully.")

    # Display Results
    for query_name, result in query_results.items():
        print(f"\n--- {query_name} ---")
        print(result)

    logger.info("Pipeline completed successfully!")


if __name__ == "__main__":
    main()