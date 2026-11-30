# Ghana National Data Platform

**An Automated Data Engineering and Analytics Warehouse**

## 1. Project Overview

The Ghana National Data Platform is a Data Engineering and Analytics Engineering project designed to collect, integrate, process and analyse socioeconomic data about Ghana.

The platform aims to bring data from different sources into a centralised data warehouse, making it easier to access, understand and use for research and decision-making.

## 2. Problem Statement

Socioeconomic data about Ghana is published by different organisations and often comes in different formats. Bringing these datasets together for consistent analysis can be challenging.

This project aims to address this challenge by developing an automated and reproducible data pipeline.

## 3. Project Objectives

- Collect data from reliable sources.
- Clean and validate incoming datasets.
- Integrate related socioeconomic information.
- Store processed data in a centralised data warehouse.
- Prepare reliable datasets for analysis.
- Build dashboards to communicate important findings.

## 4. Project Scope

The initial implementation focuses on three areas:

- **Population:** Population size and growth.
- **Economy:** GDP growth and other economic indicators.
- **Education:** School enrolment and related indicators.

## 5. Data Sources

- Ghana Statistical Service (GSS)
- World Bank Open Data

## 6. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Data ingestion and processing |
| Pandas | Data manipulation |
| PostgreSQL | Data storage |
| SQL | Data querying and analysis |
| dbt | Data transformation and testing |
| Prefect | Pipeline orchestration |
| Docker | Containerisation |
| Metabase / Power BI | Data visualisation |
| Git / GitHub | Version control |

## 7. Proposed Architecture

Data Sources → Data Ingestion → Data Warehouse → Data Transformation → Orchestration → Analytics and Dashboards.

## 8. Project Status

Currently in the initial implementation stage. Project planning and initial data discovery have been completed.

## 9. Author

**Sylvester Osei**

BSc Statistical Data Science, First Class Honours  
University of Mines and Technology (UMaT), Ghana.

**Career Focus:** Data Engineering and Analytics Engineering.
