
import json
from pathlib import Path

import requests
import pandas as pd


# --------------------------------------------------
# 1. Define project directories
# --------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parents[2]

RAW_DATA_DIR = PROJECT_ROOT / "data" / "raw" / "world_bank"
RAW_DATA_DIR.mkdir(parents=True, exist_ok=True)

PROCESSED_DATA_DIR = PROJECT_ROOT / "data" / "processed"
PROCESSED_DATA_DIR.mkdir(parents=True, exist_ok=True)


# --------------------------------------------------
# 2. Create the World Bank data ingestion function
# --------------------------------------------------

def fetch_world_bank_data(indicator_code, dataset_name):

    # Construct the World Bank API URL
    api_url = (
        f"https://api.worldbank.org/v2/country/GHA/"
        f"indicator/{indicator_code}?format=json&per_page=100"
    )

    # Send a request to the World Bank API
    response = requests.get(api_url, timeout=30)

    # Check whether the request was successful
    response.raise_for_status()

    print(f"\nSuccessfully retrieved {dataset_name} data.")

    # Convert the API response into JSON
    try:
        data = response.json()
    except ValueError as error:
        raise ValueError(
            "The World Bank API did not return valid JSON."
        ) from error

    # --------------------------------------------------
    # 3. Save the original API response as raw JSON
    # --------------------------------------------------

    raw_file = RAW_DATA_DIR / f"ghana_{dataset_name}_raw.json"

    raw_file.write_text(
        json.dumps(data, indent=4, ensure_ascii=False),
        encoding="utf-8"
    )

    print(f"Raw data saved to: {raw_file}")

    # Check whether the API returned observations
    if (
        not isinstance(data, list)
        or len(data) < 2
        or data[1] is None
        or not data[1]
    ):
        raise ValueError(
            f"No observations returned for {dataset_name}."
        )

    records = data[1]

    # --------------------------------------------------
    # 4. Convert API records into a Pandas DataFrame
    # --------------------------------------------------

    df = pd.DataFrame(records)

    # Select the relevant columns
    df = df[
        [
            "countryiso3code",
            "date",
            "value"
        ]
    ]

    # Rename columns
    df = df.rename(
        columns={
            "countryiso3code": "country_code",
            "date": "year"
        }
    )

    # Convert year to a numeric data type
    df["year"] = pd.to_numeric(
        df["year"],
        errors="coerce"
    ).astype("Int64")

    # Convert indicator values to numeric
    df["value"] = pd.to_numeric(
        df["value"],
        errors="coerce"
    )

    # Add source information
    df["source"] = "World Bank"

    # Add indicator code
    df["indicator_code"] = indicator_code

    # Sort records from earliest to latest year
    df = df.sort_values(
        by="year"
    ).reset_index(drop=True)

    # --------------------------------------------------
    # 5. DATA VALIDATION
    # --------------------------------------------------

    print(f"\nValidating {dataset_name} data...")

    # Check country codes
    if not df["country_code"].eq("GHA").all():
        raise ValueError(
            f"{dataset_name} contains records outside Ghana."
        )

    # Check missing or invalid years
    if df["year"].isna().any():
        raise ValueError(
            f"{dataset_name} contains missing or invalid years."
        )

    # Check duplicate records
    duplicate_count = df.duplicated(
        subset=["country_code", "year", "indicator_code"]
    ).sum()

    if duplicate_count > 0:
        raise ValueError(
            f"{dataset_name} contains {duplicate_count} duplicate records."
        )

    # Check negative values for indicators that cannot be negative
    if indicator_code in ["SP.POP.TOTL", "SE.PRM.ENRR"]:

        negative_count = df["value"].lt(0).sum()

        if negative_count > 0:
            raise ValueError(
                f"{dataset_name} contains {negative_count} negative values."
            )

    # GDP growth is allowed to be negative.
    # Missing values are also allowed and are preserved.

    print("All validation checks passed.")

    # --------------------------------------------------
    # 6. Save the validated dataset as CSV
    # --------------------------------------------------

    output_file = (
        PROCESSED_DATA_DIR / f"ghana_{dataset_name}.csv"
    )

    df.to_csv(output_file, index=False)

    print(f"Processed data saved to: {output_file}")

    # --------------------------------------------------
    # 7. Display data quality information
    # --------------------------------------------------

    print(f"\nDataset: {dataset_name}")

    print("Total records:", len(df))

    print("Missing values:", df["value"].isna().sum())

    print(
        "Duplicate records:",
        df.duplicated(
            subset=["country_code", "year", "indicator_code"]
        ).sum()
    )

    print("Negative values:", df["value"].lt(0).sum())

    print("Earliest year:", df["year"].min())

    print("Latest year:", df["year"].max())

    print("\nFirst five records:")
    print(df.head())

    return df


# --------------------------------------------------
# 8. Retrieve Ghana's socioeconomic datasets
# --------------------------------------------------

# Population data
population_df = fetch_world_bank_data(
    "SP.POP.TOTL",
    "population"
)

# GDP growth data
gdp_growth_df = fetch_world_bank_data(
    "NY.GDP.MKTP.KD.ZG",
    "gdp_growth"
)

# Primary school enrolment data
school_enrolment_df = fetch_world_bank_data(
    "SE.PRM.ENRR",
    "school_enrolment"
)
