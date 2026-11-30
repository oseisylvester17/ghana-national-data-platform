
import subprocess
from pathlib import Path

from prefect import flow, task


# Locate the main project directory
PROJECT_ROOT = Path(__file__).resolve().parents[2]


@task(name="Extract World Bank Data")
def extract_data():
    """Retrieve Ghana's socioeconomic data from the World Bank API."""

    subprocess.run(
        ["python", "world_bank.py"],
        cwd=PROJECT_ROOT / "ingestion" / "sources",
        check=True
    )


@task(name="Load Data into PostgreSQL")
def load_data():
    """Load the processed CSV datasets into PostgreSQL."""

    subprocess.run(
        ["python", "load_to_postgres.py"],
        cwd=PROJECT_ROOT,
        check=True
    )


@task(name="Run dbt Transformations and Tests")
def transform_and_test():
    """Build dbt models and execute their data quality tests."""

    subprocess.run(
        ["dbt", "build"],
        cwd=PROJECT_ROOT / "ghana_national_dbt",
        check=True
    )


@flow(name="Ghana National Data Pipeline")
def ghana_data_pipeline():
    """Coordinate the complete Ghana National Data Platform pipeline."""

    extract_data()

    load_data()

    transform_and_test()


if __name__ == "__main__":
    ghana_data_pipeline()
