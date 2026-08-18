# End-to-End Demand Forecasting Pipeline

An end-to-end data analytics and demand forecasting project built using the Brazilian E-Commerce Public Dataset (Olist). This project transforms raw relational e-commerce data into a business-ready time-series dataset, evaluates multiple forecasting models, generates future demand forecasts, and presents insights through an interactive Tableau dashboard.

## Project Overview

Demand forecasting is critical for inventory planning, supply chain management, and business decision-making. In this project, I built a complete pipeline starting with 9 raw relational datasets containing 100,000+ records and ending with a 60-day category-level revenue forecast.

The project covers the complete data lifecycle:

Raw CSV Data → ETL Pipeline → PostgreSQL → SQL Data Transformation → Time-Series Dataset → Forecasting Models → Model Evaluation → Tableau Dashboard

Rather than starting with a pre-cleaned dataset, the project focuses on building the upstream data pipeline required to transform fragmented transactional data into a dataset suitable for forecasting and business analysis.

## Architecture
```text
┌─────────────────────────────┐
│   Olist E-Commerce Dataset  │
│      9 Relational Tables    │
│        100K+ Records        │
└──────────────┬──────────────┘
               │
               ▼
┌─────────────────────────────┐
│      Python ETL Pipeline    │
│         SQLAlchemy          │
│       ingest_data.py        │
└──────────────┬──────────────┘
               │
               ▼
┌─────────────────────────────┐
│        PostgreSQL           │
│   Relational Data Storage   │
└──────────────┬──────────────┘
               │
               ▼
┌─────────────────────────────┐
│     SQL Data Engineering    │
│  JOINs • Cleaning • Filters │
│       Aggregations          │
└──────────────┬──────────────┘
               │
               ▼
┌─────────────────────────────┐
│ Daily Category-Level Demand │
│       Time-Series Data      │
└──────────────┬──────────────┘
               │
               ▼
┌─────────────────────────────┐
│     Forecasting Models      │
│  ARIMA • Prophet • XGBoost  │
└──────────────┬──────────────┘
               │
               ▼
┌─────────────────────────────┐
│    Model Evaluation &       │
│      60-Day Forecast        │
└──────────────┬──────────────┘
               │
               ▼
┌─────────────────────────────┐
│      Tableau Dashboard      │
│ Business Insights & Trends  │
└─────────────────────────────┘
```

## Phase 1: Data Ingestion and ETL
The original dataset consists of multiple relational CSV files representing different parts of an e-commerce system.
A Python-based ETL pipeline was developed using SQLAlchemy to ingest the raw datasets into a local PostgreSQL database.

**Key Tasks**
* Processed 9 relational datasets
* Ingested 100,000+ records
* Built a reusable Python ingestion script
* Established PostgreSQL as the central relational data layer
* Used batch inserts to efficiently load CSV data into database tables

**Technologies:** Python, Pandas, SQLAlchemy, PostgreSQL

## Phase 2: SQL Data Engineering
The raw data was distributed across multiple relational tables and could not be directly used for forecasting.
SQL transformations were developed to combine transactional and product data into a clean analytical dataset.

**Key Tasks**
* Joined orders, order items, products, and category translation data
* Filtered records based on relevant order statuses
* Removed non-relevant transactions and anomalies
* Aggregated transaction-level records into daily observations
* Grouped revenue by product category
* Created a clean time-series dataset for downstream forecasting

The resulting dataset transformed fragmented e-commerce transactions into a structure suitable for analyzing historical demand patterns.

## Phase 3: Exploratory Data Analysis
Exploratory analysis was performed to understand revenue patterns across product categories and over time.

**Key analyses included:**
* Revenue by product category
* Historical revenue trends
* Category-level demand patterns
* Daily and monthly sales behavior
* Identification of high-revenue product categories

One category, `bed_bath_table`, was selected for the demand forecasting use case.

## Phase 4: Demand Forecasting
Multiple forecasting approaches were developed and compared to evaluate different modeling strategies.

**Models Evaluated**
* ARIMA
* Prophet
* XGBoost

The models were evaluated using a holdout test period to compare forecasting performance.

**Evaluation**
Models were compared using forecasting error metrics, including:
* Mean Absolute Error (MAE)

The model evaluation results were used to understand the relative forecasting performance of statistical, time-series, and machine learning approaches.

## Phase 5: 60-Day Forecast
After model development and evaluation, the selected forecasting workflow was used to generate a 60-day revenue forecast for the `bed_bath_table` category.

The forecast begins immediately after the final available historical observation and provides projected daily revenue values for the following 60 days.

**Example output:**
| Date | Category | Predicted Revenue |
| :--- | :--- | :--- |
| 2018-08-29 | bed_bath_table | 1,226.51 |
| 2018-08-30 | bed_bath_table | 1,442.71 |
| 2018-08-31 | bed_bath_table | 1,509.94 |

## Phase 6: Tableau Dashboard
The final stage of the project presents the analysis and forecasting results through a Tableau dashboard.

**Dashboard Components**
* **Revenue by Category**: Compares total revenue across product categories to identify the highest-performing categories.
* **Historical Demand Trend**: Visualizes changes in revenue over time and highlights long-term demand patterns.
* **Actual vs 60-Day Forecast**: Displays recent historical revenue alongside the 60-day forecast to visualize projected future demand.
* **Model Performance Comparison**: Compares the forecasting performance of ARIMA, Prophet, and XGBoost using test-set MAE.

**Dashboard Preview**
![Demand Forecasting Dashboard](images/dashboard.png)

## Project Structure
```text
olist-demand-forecasting-pipeline/
│
├── README.md
├── requirements.txt
├── .gitignore
│
├── scripts/
│   └── ingest_data.py
│
├── sql/
│   └── data_transformation.sql
│
├── notebooks/
│   ├── 01_eda.ipynb
│   └── 02_demand_forecasting.ipynb
│
├── forecasts/
│   └── bed_bath_table_60_day_forecast.csv
│
├── tableau/
│   └── demand_forecasting_dashboard.twbx
│
└── images/
    └── dashboard.png
```

## Tech Stack
**Data Engineering**
* Python (Pandas, SQLAlchemy)
* PostgreSQL

**Analytics Engineering**
* SQL (Relational Data Modeling, Multi-table JOINs, Aggregations)

**Machine Learning & Forecasting**
* ARIMA, Prophet, XGBoost, Scikit-learn

**Business Intelligence**
* Tableau

## Key Takeaways
This project demonstrates an end-to-end approach to solving a business forecasting problem. Instead of beginning with a prepared machine learning dataset, the workflow starts with raw relational data and includes the data engineering and analytical transformation steps required before modeling.

**Key skills demonstrated include:**
* Building Python-based ETL pipelines
* Working with relational databases
* Writing complex SQL transformations
* Creating analytical time-series datasets
* Performing exploratory data analysis
* Comparing multiple forecasting approaches
* Generating future forecasts
* Communicating results through business dashboards

## Author
**Rishabh Srinivasan**
MS in Information Systems & Artificial Intelligence
University of Maryland, Robert H. Smith School of Business
