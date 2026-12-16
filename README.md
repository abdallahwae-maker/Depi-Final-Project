# 🇪🇬 Egypt Energy Pulse
### An End-to-End Data Engineering & Analytics Project

Egypt Energy Pulse is a data engineering and analytics project that explores electricity consumption patterns across Egypt's 27 governorates. It demonstrates an end-to-end data workflow, from synthetic data generation and cloud-based storage to data cleaning, dimensional modeling, machine learning, and interactive Power BI dashboards.

> **Data Disclaimer:** This project uses synthetically generated data for educational and analytical purposes. The datasets do not represent official electricity consumption, population, or weather statistics published by Egyptian government entities.

---

## 📌 Project Overview

The project aims to build an analytical data platform that organizes electricity, weather, population, governorate, and calendar data into a structured model.

The resulting datasets support:
- Electricity consumption analysis across Egyptian governorates.
- Regional and monthly consumption comparisons.
- Exploration of weather and population-related patterns.
- Identification of unusual consumption behavior.
- Electricity consumption forecasting.

## 🎯 Project Objectives

- Generate structured datasets representing Egypt's governorates and electricity-related information.
- Build a cloud-based data storage and processing workflow.
- Clean and transform raw datasets using PySpark.
- Design a dimensional data model using a Star Schema.
- Engineer features for time-series forecasting.
- Develop interactive Power BI dashboards.
- Evaluate a machine learning model for electricity consumption forecasting.

---

## 🏗️ Data Architecture

The project follows this workflow:

1. **Data Generation:** Generate synthetic datasets using Python.
2. **Raw Data Storage:** Upload generated datasets to Azure Data Lake Storage Gen2.
3. **Data Cleaning:** Process and clean raw datasets using Databricks and PySpark.
4. **Data Modeling:** Build dimensional tables and a monthly electricity fact table.
5. **Feature Engineering:** Prepare additional features for forecasting.
6. **Machine Learning:** Train and evaluate electricity consumption forecasting models.
7. **Visualization:** Build interactive Power BI dashboards.

### Architecture Flow

```text
Python Synthetic Data Generation
              |
              v
Azure Data Lake Storage Gen2
          (Raw Layer)
              |
              v
Databricks - PySpark
       (Cleaning Layer)
              |
              v
      Data Modeling
       (Star Schema)
              |
       +------+------+
       |             |
       v             v
  Power BI       ML Forecasting
  Dashboards       Model
```

---

## 🛠️ Technology Stack

| Category | Technologies |
|---|---|
| Programming | Python |
| Data Processing | PySpark |
| Cloud Storage | Azure Data Lake Storage Gen2 |
| Data Processing Platform | Azure Databricks |
| Data Visualization | Power BI |
| Machine Learning | Scikit-learn |
| Data Manipulation | Pandas |
| Version Control | Git & GitHub |

---

## 📊 Dataset Overview

The project uses five synthetically generated datasets:

| Dataset | Description |
|---|---|
| Governorates | Information about Egypt's 27 governorates, regions, and areas |
| Population | Population-related records |
| Weather | Monthly weather-related measurements |
| Electricity | Monthly electricity consumption records |
| Calendar | Time and calendar attributes |

### Dataset Coverage

- **Geographical Coverage:** 27 Egyptian governorates.
- **Time Period:** January 2022 – June 2026.
- **Monthly Records:** 1,458 governorate-month records.
- **Calendar Coverage:** 54 months.

The generated datasets intentionally include missing values, inconsistencies, and other data quality issues to simulate real-world data cleaning scenarios.

---

## 🧹 Data Cleaning & Processing

Raw datasets are processed using Databricks and PySpark.

The cleaning workflow includes:

- Handling missing values.
- Removing or treating invalid records and outliers.
- Recovering and validating data keys.
- Addressing inconsistencies across datasets.
- Applying suitable imputation techniques.
- Maintaining cleaning and audit information.

The cleaned datasets are then prepared for analytical modeling.

---

## ⭐ Data Modeling

The project uses a Star Schema consisting of one fact table and two dimension tables.

### Dimension Tables

**1. `dim_governorates`**
- Governorate ID
- Governorate name
- Region
- Area

**2. `dim_calendar`**
- Date ID
- Date
- Year
- Month
- Additional calendar attributes

### Fact Table

**`fact_energy_monthly`**

The fact table stores monthly electricity information at the following grain:

> One record per governorate per month.

The logical composite key is:

`(governorate_id, date_id)`

### Machine Learning Dataset

An additional dataset, `merged_monthly_for_model`, is prepared for forecasting and includes engineered features such as:

- Lag features.
- Rolling averages.
- Growth rates.
- Load factor.
- Population density.
- Per-capita features.
- Cyclical time features.

---

## 🤖 Machine Learning & Forecasting

A Linear Regression model was selected for electricity consumption forecasting after evaluating it against alternative approaches.

### Model Evaluation

| Metric | Result |
|---|---:|
| R² Score | 0.950 |
| RMSE | 13,098 MWh |
| MAPE | 6.92% |

### Baseline Comparison

| Baseline | MAPE |
|---|---:|
| Lag 12 | 7.76% |
| Lag 1 | 10.25% |

### Forecasting Results

The model produced a six-month forecasting scenario for July–December 2026, with an estimated total consumption of approximately 24.7 million MWh.

A 11.9% planning safety margin was also considered.

> **Important:** These metrics and forecasts are based on synthetic data. They represent model evaluation within this project and should not be interpreted as validated predictions of Egypt's actual electricity consumption.

---

## 📈 Power BI Dashboard

The Power BI report contains four analytical pages:

### 1. Energy Overview
Provides a high-level view of electricity consumption and key performance indicators.

### 2. Regional Analysis
Explores electricity consumption patterns across Egypt's regions and governorates.

### 3. Drivers & Anomalies
Examines potential consumption drivers and highlights unusual consumption patterns.

### 4. Energy Forecasting
Presents electricity consumption forecasting and future trend analysis.

---

## 📂 Project Structure

The following is the recommended repository structure:

```text
Egypt-Energy-Pulse/
│
├── data/
│   ├── raw/
│   ├── cleaned/
│   └── modeled/
│
├── scripts/
│   └── data_generation/
│
├── notebooks/
│   ├── Cleaning.ipynb
│   ├── Modeling.ipynb
│   └── CSV Export.ipynb
│
├── models/
│   └── forecasting/
│
├── dashboards/
│   └── bi.pbix
│
├── docs/
│   ├── project_documentation.pdf
│   ├── presentation.pdf
│   └── erd/
│
├── screenshots/
│   ├── energy_overview.png
│   ├── regional_analysis.png
│   ├── drivers_anomalies.png
│   └── energy_forecasting.png
│
├── requirements.txt
├── .gitignore
└── README.md
```

*This structure is a suggested organization. Adjust it to match the actual files included in the repository.*

---

## 👥 Team & Responsibilities

This project was developed collaboratively as part of the Digital Egypt Pioneers Initiative (DEPI).

| Team Member | Responsibility |
|---|---|
| Abdallah Wael | Data Generation & Team Leadership |
| Hossam Hamdy | Data Cleaning & Processing |
| Malak Maged | Azure & Data Engineering |
| Jessica Magdy | Database Design & ERD |
| Menna Osama | Power BI Dashboard Development |
| Ereny Saber | Machine Learning & Forecasting |

**Mentor:** Ataa Mohamed

---

## 📚 Project Documentation & Deliverables

- [Project Documentation](https://drive.google.com/file/d/1rn_daHbkdWQrExWAP-dnTGiWRVaGJ23c/view?usp=sharing)
- [Project Presentation (PDF)](https://drive.google.com/file/d/1IUy6SfELWtRUpzixAfxFgqjCqOXxrfMP/view?usp=sharing)
- [Project Demonstration Video](https://drive.google.com/file/d/1eKzRYUc4b2Ja-QTQ0FlLhUZ3Ytj5l8MK/view?usp=sharing)

---

## ⚠️ Project Scope & Limitations

- All generated datasets are synthetic.
- Forecasting results are based on the generated data and are not official national electricity forecasts.
- Azure Data Factory, Azure Synapse Analytics, and Azure SQL Database were not implemented as part of the delivered workflow.
- The project is an educational demonstration of data engineering, analytics, and forecasting concepts.

---

## 🚀 Future Improvements

- Integrate additional real-world and officially published datasets.
- Implement automated orchestration using Azure Data Factory or Apache Airflow.
- Deploy the dimensional model to a managed analytical database.
- Improve data quality monitoring and pipeline observability.
- Evaluate additional forecasting models using time-based validation.
- Automate dashboard data refreshes.

---

## 🙏 Acknowledgments

Special thanks to the Digital Egypt Pioneers Initiative (DEPI), our mentor, and all team members for their collaboration and contributions throughout this project.

---

**Egypt Energy Pulse — Turning Data into Energy Insights.**
