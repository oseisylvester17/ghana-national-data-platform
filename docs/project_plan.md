# Project Plan and Data Discovery

## 1. Project Overview

The Ghana National Data Platform is an automated Data Engineering and Analytics Engineering project designed to integrate socioeconomic data about Ghana into a centralised data warehouse.

## 2. Problem Statement

Socioeconomic data about Ghana is published by different organisations and in different formats, making integration and analysis challenging.

This project aims to simplify this process through automated data collection, processing, storage and analytics.

## 3. Project Objectives

- Collect data from reliable sources.
- Clean and validate incoming data.
- Integrate related datasets.
- Store data in PostgreSQL.
- Prepare analytical datasets.
- Develop interactive dashboards.

## 4. Initial Project Scope

The project initially covers three domains:

- Population
- Economy
- Education

## 5. Data Sources

- Ghana Statistical Service (GSS)
- World Bank Open Data

## 6. Initial Data Discovery

Three datasets were retrieved from the World Bank API:

| Indicator | Code | Coverage |
|---|---|---|
| Total population | SP.POP.TOTL | 1960–2025 |
| GDP growth | NY.GDP.MKTP.KD.ZG | 1960–2025 |
| Primary school enrolment | SE.PRM.ENRR | 1960–2025 |

Each dataset contains 66 observations.

Initial missing-value assessment:

- Population: 0 missing values.
- GDP growth: 1 missing value.
- Primary school enrolment: 15 missing values.

Missing observations will be preserved as missing data rather than automatically replaced with zero.

## 7. Proposed Technology Stack

- Python and Pandas
- PostgreSQL and SQL
- dbt
- Prefect
- Docker
- Metabase and Power BI
- Git and GitHub

## 8. Proposed Data Workflow

Data Sources → Ingestion → Storage → Transformation → Orchestration → Analytics and Visualisation.

## 9. Current Status

Project planning and initial data discovery are complete. The implementation environment and initial project structure have been created.

## 10. Future Development

The next stages will include automated data ingestion, PostgreSQL warehouse development, data quality testing, dbt transformations, Prefect orchestration and dashboard development.
