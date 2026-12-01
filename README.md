# Ghana National Data Platform

**An Automated Data Engineering and Analytics Warehouse**

## 1. Project Overview

The Ghana National Data Platform is an independent Data Engineering and Analytics Engineering portfolio project designed to collect, process, validate, transform and analyse socioeconomic data about Ghana.

The platform integrates data from external sources into a centralised PostgreSQL data warehouse and prepares analytical datasets for research, trend analysis and evidence-based decision-making.

This project is an independent prototype and is not an official Ghana Government data platform.

## 2. Problem Statement

Socioeconomic data about Ghana is published by different organisations and often comes in different formats. Bringing these datasets together for consistent analysis can be challenging.

This project addresses this challenge by developing an automated and reproducible data pipeline that collects, validates, stores and transforms socioeconomic data into structured analytical datasets.

## 3. Project Objectives

- Collect socioeconomic data from reliable public sources.
- Automate data ingestion using Python.
- Preserve original source data for traceability.
- Validate incoming datasets and identify data quality issues.
- Store structured data in a centralised PostgreSQL warehouse.
- Transform data into analytical models using dbt.
- Orchestrate pipeline execution using Prefect.
- Develop dashboards for exploring socioeconomic trends.

## 4. Project Scope

The initial implementation focuses on three socioeconomic domains:

- **Population:** Total population of Ghana.
- **Economy:** GDP growth (annual percentage).
- **Education:** Gross primary school enrolment.

The current implementation uses World Bank Open Data. Ghana Statistical Service has also been identified as a future data source for additional integration.

## 5. Data Sources

### World Bank Open Data

The World Bank API is currently used to retrieve the following indicators:

| Domain | Indicator | Indicator Code |
|---|---|---|
| Population | Total population | SP.POP.TOTL |
| Economy | GDP growth (annual %) | NY.GDP.MKTP.KD.ZG |
| Education | School enrolment, primary (% gross) | SE.PRM.ENRR |

**Data coverage:** 1960–2025, subject to indicator availability.

Source: https://data.worldbank.org/country/ghana

### Ghana Statistical Service

Identified for future integration:

- https://statsbank.statsghana.gov.gh/
- https://ghin.statsghana.gov.gh/

## 6. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Data ingestion and pipeline development |
| Pandas | Data manipulation and processing |
| Requests | API communication |
| PostgreSQL | Data warehouse |
| SQL | Data querying and analysis |
| dbt | Data transformation and testing |
| Prefect | Pipeline orchestration |
| Docker | Running the Metabase service |
| Metabase | Data visualisation and dashboards |
| Git and GitHub | Version control and project management |

## 7. System Architecture

The platform follows this data flow:

**Data Sources → Python Ingestion → Raw and Processed Data → PostgreSQL Warehouse → dbt Transformations → Analytics Models → Metabase Dashboards**

Prefect orchestrates the ingestion, loading, transformation and testing tasks.

### Pipeline Components

1. **Data Extraction:** Python Requests retrieves socioeconomic data from the World Bank API.
2. **Raw Storage:** Original API responses are saved as JSON files.
3. **Data Processing:** Pandas converts API observations into structured CSV datasets.
4. **Data Validation:** Checks identify missing values, duplicate records, invalid country codes and other quality issues.
5. **Data Loading:** Processed datasets are loaded into PostgreSQL staging tables.
6. **Data Transformation:** dbt creates staging views and analytical tables.
7. **Data Testing:** dbt tests verify important data quality rules.
8. **Orchestration:** Prefect coordinates the pipeline tasks.
9. **Visualisation:** Metabase connects to the warehouse and presents analytical dashboards.

## 8. Data Warehouse Design

The PostgreSQL database is organised into three schemas:

| Schema | Purpose |
|---|---|
| raw | Intended for original source data storage |
| staging | Stores structured ingested datasets |
| analytics | Contains transformed datasets prepared for analysis |

The current staging layer contains:

- population
- gdp_growth
- school_enrolment

The dbt project creates three staging views and two analytical tables:

- stg_population
- stg_gdp_growth
- stg_school_enrolment
- population_economy
- population_education

The analytical tables combine related socioeconomic indicators using country code and year.

## 9. Data Quality and Validation

Data quality is an important part of this project.

The ingestion pipeline and dbt tests implement checks including:

- Country code validation.
- Missing year checks.
- Duplicate record checks.
- Negative population and school enrolment checks.
- Analytical model uniqueness checks.
- Preservation of missing observations as NULL.

### Initial Dataset Summary

| Dataset | Records | Missing Values |
|---|---:|---:|
| Population | 66 | 0 |
| GDP Growth | 66 | 1 |
| Primary School Enrolment | 66 | 15 |
| **Total** | **198** | **16** |

Negative GDP growth values are retained because they can represent economic contraction. Gross school enrolment values above 100% are also retained because they can be valid.

**dbt testing:** 12 tests passed during the implemented pipeline build.

## 10. Pipeline Orchestration

Prefect coordinates the main pipeline through three tasks:

1. Extract World Bank data.
2. Load processed data into PostgreSQL.
3. Run dbt transformations and tests.

The pipeline has been executed successfully, with all three tasks completing.

## 11. Analytics and Visualisation

Metabase is used to explore the analytical datasets and develop dashboards.

The dashboard work focuses on:

- Ghana's population trends.
- GDP growth trends.
- Primary school enrolment trends.
- Population and economic comparisons.
- Historical socioeconomic records.

An interactive year filter allows users to explore data for selected years.

### Dashboard Preview

![Ghana National Data Platform Dashboard](docs/images/ghana_dashboard.png)


## 12. Repository Structure

```text
ghana-national-data-platform/
│
├── dashboards/
├── data/
│   ├── raw/
│   │   └── world_bank/
│   └── processed/
│
├── docs/
│   └── project_plan.md
│
├── ingestion/
│   └── sources/
│       └── world_bank.py
│
├── orchestration/
│   └── flows/
│       └── ghana_data_pipeline.py
│
├── sql/
│   └── 01_staging_quality_checks.sql
│
├── tests/
├── transformations/
│
├── ghana_national_dbt/
│   ├── models/
│   │   ├── staging/
│   │   └── analytics/
│   └── tests/
│
├── load_to_postgres.py
├── test_connection.py
├── requirements.txt
├── .gitignore
└── README.md
```

## 13. Running the Pipeline

### Prerequisites

- Python
- PostgreSQL
- dbt Core with the PostgreSQL adapter
- Prefect
- Required Python dependencies

### Setup

Clone the repository:

```bash
git clone https://github.com/oseisylvester17/ghana-national-data-platform.git

cd ghana-national-data-platform
```

Create and activate a virtual environment:

```bash
python3 -m venv .venv

source .venv/bin/activate
```

Install the project dependencies:

```bash
pip install -r requirements.txt
```

Configure the PostgreSQL connection using environment variables in a local `.env` file. Configure the dbt connection profile separately in `~/.dbt/profiles.yml`.

Do not commit passwords or other credentials to GitHub.

### Execute the pipeline

From the project root, with the virtual environment activated:

```bash
python orchestration/flows/ghana_data_pipeline.py
```

This executes the extraction, database loading, dbt transformation and testing tasks through Prefect.



### Starting Metabase with Docker Compose

Docker and Docker Compose must be installed before starting Metabase.

The project uses Docker Compose to manage the Metabase application.

The existing Metabase Docker volume must be available:

`metabase-practice_metabase_data`

Start Metabase:

```bash
docker compose up -d
```

Check the container:

```bash
docker compose ps
```

Open Metabase:

http://localhost:3000

Stop Metabase:

```bash
docker compose stop
```

**Note:** PostgreSQL runs separately on the Ubuntu host. The Docker configuration does not containerise PostgreSQL or the complete data pipeline.



## 14. Current Project Status

Completed implementation:

- Project planning and data discovery.
- World Bank API data ingestion.
- Raw JSON and processed CSV storage.
- Data validation and quality checks.
- PostgreSQL warehouse setup.
- Data loading into staging tables.
- SQL quality checks.
- dbt staging and analytics models.
- dbt tests.
- Prefect pipeline orchestration.
- Metabase database integration and dashboard development.

Further improvements:

- Integrate additional Ghana Statistical Service datasets.
- Expand the socioeconomic indicators.
- Complete and refine dashboard visualisations.
- Develop reproducible Docker configuration for the wider pipeline.
- Implement scheduled pipeline execution.
- Add automated monitoring and logging.
- Expand analytical models and documentation.

## 15. Author

**Sylvester Osei**

BSc Statistical Data Science | University of Mines and Technology (UMaT), Ghana.

First Class Honours

**Career Focus:** Data Engineering and Analytics Engineering.
