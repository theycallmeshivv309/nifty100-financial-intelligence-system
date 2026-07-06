# Nifty100 Financial Intelligence System

## Project Overview

Nifty100 Financial Intelligence System is an end-to-end financial analytics platform built to analyze financial performance of Nifty 100 companies.

This project integrates data engineering, analytics, machine learning, business intelligence, and web development into one portfolio project.

The system ingests raw financial datasets, transforms them into analytics-ready warehouse tables, performs KPI analysis, builds interactive dashboards, generates ML-based financial health scores, and serves insights through a Django web application and REST APIs.

---

## Objectives

* Build a complete data analytics pipeline
* Perform financial KPI analysis
* Visualize business insights using Power BI
* Score company financial health using machine learning
* Serve analytics through web application and APIs

---

## Tech Stack

### Data Engineering

* Python
* Pandas
* NumPy
* SQLAlchemy
* psycopg2

### Database

* PostgreSQL
* pgAdmin

### Analytics & Visualization

* SQL
* Power BI
* Matplotlib

### Machine Learning

* Scikit-learn

### Web Development

* Django
* HTML
* REST API

---

## Dataset

Financial data of Nifty 100 companies including:

* Company metadata
* Balance sheets
* Profit & loss statements
* Cash flow statements
* Shareholding patterns
* Quarterly results
* Annual reports

---

## Project Architecture

Raw CSV Files
→ Python ETL
→ PostgreSQL Data Warehouse
→ SQL Analytics
→ Power BI Dashboards
→ Machine Learning Health Scoring
→ Django Web App
→ REST APIs

---

## Data Warehouse Tables

### Dimension Table

* dim_company

### Fact Tables

* fact_profit_loss
* fact_ml_scores

### SQL View

* vw_company_kpis

---

## Features

### ETL Pipeline

* Raw data extraction
* Data cleaning
* Missing value handling
* Financial metric engineering
* Warehouse loading

### SQL Analytics

* Revenue analysis
* Profit margin analysis
* Growth analysis
* KPI ranking queries
* Financial performance comparison

### Power BI Dashboards

* Revenue Overview Dashboard
* Profitability Dashboard
* Growth Dashboard

### Machine Learning

Financial health scoring model using:

* Sales
* Operating profit
* Net profit
* Net profit margin
* Operating margin

Health categories:

* EXCELLENT
* GOOD
* AVERAGE
* WEAK
* POOR

### Django Web Application

Pages:

* Home page
* Company list
* Company detail page
* Dashboard gallery

### REST APIs

* /api/companies/
* /api/company/<symbol>/

---

## Sample Dashboards

# Dashboard Screenshots

## Revenue Dashboard

![Revenue Dashboard](docs/revenue_dashboard.png)

## Profitability Dashboard

![Profitability Dashboard](docs/profitability_dashboard.png)

## Growth Dashboard

![Growth Dashboard](docs/growth_dashboard.png)

---

## Future Improvements

* Live dashboard embedding
* Interactive chart visualizations
* Company comparison tools
* Advanced ML forecasting

---

## Author

Shivam Shrivastava
B.Tech Engineering Student
Aspiring Data Analyst / Data Engineer



