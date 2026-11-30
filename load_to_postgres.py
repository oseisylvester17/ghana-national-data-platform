
import os
from pathlib import Path

import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import create_engine, URL, text


# -----------------------------------------
# 1. Define project directories
# -----------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parent

PROCESSED_DATA_DIR = PROJECT_ROOT / "data" / "processed"


# -----------------------------------------
# 2. Load database credentials
# -----------------------------------------

load_dotenv(PROJECT_ROOT / ".env")

connection_url = URL.create(
    drivername="postgresql+psycopg",
    username=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    host=os.getenv("DB_HOST"),
    port=int(os.getenv("DB_PORT")),
    database=os.getenv("DB_NAME")
)


# -----------------------------------------
# 3. Create database engine
# -----------------------------------------

engine = create_engine(connection_url)


# -----------------------------------------
# 4. Define datasets and tables
# -----------------------------------------

datasets = {
    "population": "ghana_population.csv",
    "gdp_growth": "ghana_gdp_growth.csv",
    "school_enrolment": "ghana_school_enrolment.csv"
}

required_columns = [
    "country_code",
    "year",
    "value",
    "source",
    "indicator_code"
]


try:

    # -----------------------------------------
    # 5. Read and check all CSV files first
    # -----------------------------------------

    dataframes = {}

    for table_name, file_name in datasets.items():

        file_path = PROCESSED_DATA_DIR / file_name

        print(f"Reading {file_name}...")

        df = pd.read_csv(file_path)

        if list(df.columns) != required_columns:
            raise ValueError(
                f"Unexpected columns in {file_name}."
            )

        if df.empty:
            raise ValueError(
                f"{file_name} contains no records."
            )

        if df["country_code"].isna().any():
            raise ValueError(
                f"{file_name} contains missing country codes."
            )

        if not df["country_code"].eq("GHA").all():
            raise ValueError(
                f"{file_name} contains records outside Ghana."
            )

        if df["year"].isna().any():
            raise ValueError(
                f"{file_name} contains missing years."
            )

        if df.duplicated(
            subset=["country_code", "year", "indicator_code"]
        ).any():
            raise ValueError(
                f"{file_name} contains duplicate records."
            )

        dataframes[table_name] = df

    # -----------------------------------------
    # 6. Refresh all staging tables
    # -----------------------------------------

    print("\nStarting database transaction...")

    with engine.begin() as connection:

        # Clear existing records
        for table_name in datasets:

            connection.execute(
                text(f"DELETE FROM staging.{table_name}")
            )

            print(f"Cleared staging.{table_name}")

        # Insert the latest records
        for table_name, df in dataframes.items():

            df.to_sql(
                name=table_name,
                con=connection,
                schema="staging",
                if_exists="append",
                index=False,
                method="multi",
                chunksize=1000
            )

            print(
                f"Loaded {len(df)} records into staging.{table_name}"
            )

    print("\nTransaction committed successfully!")
    print("All staging tables have been refreshed.")

except Exception as error:

    print("\nData loading failed.")
    print("The database transaction was rolled back.")
    print(error)

    raise

finally:

    engine.dispose()
