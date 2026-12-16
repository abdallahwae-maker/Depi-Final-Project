# 🇪🇬 Egypt Energy Pulse
### End-to-End Data Engineering & Analytics Project

Egypt Energy Pulse is an end-to-end data engineering and analytics project focused on exploring electricity consumption patterns across Egypt's 27 governorates.

The project demonstrates a complete data workflow, starting with synthetic data generation and data cleaning, followed by data warehousing, feature engineering, machine learning forecasting, and interactive Power BI dashboards.

> **Data Disclaimer:** All datasets used in this project are synthetically generated for educational and analytical purposes. They do not represent official Egyptian government statistics or actual national electricity consumption figures.

---

## 📌 Project Overview

The project integrates five datasets covering electricity, weather, population, governorates, and calendar information to build an analytical platform for exploring electricity consumption patterns.

### Project Objectives

- Generate synthetic datasets representing Egypt's governorates.
- Store and process data using Azure Data Lake Storage Gen2 and Azure Databricks.
- Clean and transform datasets using PySpark.
- Design a dimensional data warehouse using a Star Schema.
- Engineer features for electricity consumption forecasting.
- Evaluate a machine learning forecasting model.
- Develop interactive Power BI dashboards.

---

## 🏗️ Data Pipeline Architecture

The project follows a multi-stage data engineering workflow:

```text
Python Data Generation
        |
        v
Azure Data Lake Storage Gen2
        |
        v
Databricks - PySpark
   Data Cleaning
        |
        v
   Data Modeling
     Star Schema
        |
        v
    Data Export
        |
        +-------------------+
        |                   |
        v                   v
   Power BI            Machine Learning
   Dashboards           Forecasting
```

---

## 🛠️ Technology Stack

| Category | Technologies |
|---|---|
| Programming | Python |
| Data Processing | PySpark, Pandas |
| Cloud Storage | Azure Data Lake Storage Gen2 |
| Data Processing Platform | Azure Databricks |
| Data Warehousing | Star Schema, Dimensional Modeling |
| Machine Learning | Scikit-learn |
| Data Visualization | Microsoft Power BI |
| Version Control | Git & GitHub |

---

## 📊 Dataset Information

The project uses five synthetically generated datasets:

| Dataset | Description |
|---|---|
| Governorates | Information about Egypt's 27 governorates, including regions and areas |
| Population | Population-related records |
| Weather | Weather-related measurements |
| Electricity | Monthly electricity consumption records |
| Calendar | Calendar and time-related attributes |

### Dataset Coverage

- **Geographical Coverage:** 27 Egyptian governorates.
- **Time Period:** January 2022 – June 2026.
- **Monthly Records:** 1,458 governorate-month records.
- **Calendar Coverage:** 54 months.

The generated datasets intentionally contain data quality issues to simulate real-world data cleaning scenarios.

---

## 🧹 Data Cleaning & Processing

The raw datasets are processed using Databricks and PySpark.

The cleaning workflow includes:

- Handling missing values.
- Treating invalid records and outliers.
- Recovering and validating data keys.
- Addressing data inconsistencies.
- Applying imputation techniques.
- Maintaining data quality and audit information.

The cleaned datasets are then prepared for analytical modeling.

---

## ⭐ Data Warehouse & Modeling

The project implements a Star Schema consisting of one fact table and two dimension tables.

### Dimension Tables

**`dim_governorates`**

- Governorate ID
- Governorate name
- Region
- Area

**`dim_calendar`**

- Date ID
- Date
- Year
- Month
- Additional calendar attributes

### Fact Table

**`fact_energy_monthly`**

The fact table stores electricity information at the following grain:

**One record per governorate per month.**

The logical composite key is:

`(governorate_id, date_id)`

### Feature Engineering

An additional dataset named `merged_monthly_for_model` is prepared for machine learning and includes:

- Lag features.
- Rolling averages.
- Growth rates.
- Load factor.
- Population density.
- Per-capita features.
- Cyclical time features.

---

## 🤖 Machine Learning & Forecasting

A Linear Regression model was selected for electricity consumption forecasting after evaluating alternative approaches.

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

The model generated a six-month forecasting scenario for July–December 2026, with estimated total consumption of approximately **24.7 million MWh**.

A **11.9% planning safety margin** was also considered.

> These results are based on synthetic data and represent the model's evaluation within this project. They should not be interpreted as official forecasts of Egypt's actual electricity consumption.

---

## 📈 Power BI Dashboard

The Power BI report consists of four interactive pages designed to analyze electricity consumption patterns across Egypt's governorates.

### Dashboard 1

![Dashboard 1](06_Power_BI_Dashboard/Screenshots/dashboard_1.png)

### Dashboard 2

![Dashboard 2](06_Power_BI_Dashboard/Screenshots/dashboard_2.png)

### Dashboard 3

![Dashboard 3](06_Power_BI_Dashboard/Screenshots/dashboard_3.png)

### Dashboard 4

![Dashboard 4](06_Power_BI_Dashboard/Screenshots/dashboard_4.png)

The complete Power BI report is available here:

[Open Power BI Report](06_Power_BI_Dashboard/bi.pbix)

---

## 📂 Repository Structure

```text
Egypt-Energy-Pulse/
│
├── 01_Data_Generation/
│   ├── calendar_dataset.py
│   ├── electricity.py
│   ├── governorates.py
│   ├── population.py
│   └── weather.py
│
├── 02_Data_Cleaning/
│   └── Cleaning.ipynb
│
├── 03_Data_Warehouse/
│   └── Modeling.ipynb
│
├── 04_Data_Export/
│   └── CSV Export.ipynb
│
├── 05_Machine_Learning/
│   └── Model_depi.ipynb
│
├── 06_Power_BI_Dashboard/
│   ├── Screenshots/
│   │   ├── dashboard_1.png
│   │   ├── dashboard_2.png
│   │   ├── dashboard_3.png
│   │   └── dashboard_4.png
│   │
│   └── bi.pbix
│
└── README.md
```

---

## 📚 Documentation & Deliverables

- **Project Documentation:** [View Documentation](https://drive.google.com/file/d/1rn_daHbkdWQrExWAP-dnTGiWRVaGJ23c/view?usp=sharing)
- **Project Presentation (PDF):** [View Presentation](https://drive.google.com/file/d/1IUy6SfELWtRUpzixAfxFgqjCqOXxrfMP/view?usp=sharing)
- **Project Demonstration Video:** [Watch Demo](https://drive.google.com/file/d/1eKzRYUc4b2Ja-QTQ0FlLhUZ3Ytj5l8MK/view?usp=sharing)

---

## 👥 Team Members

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

## ⚠️ Scope & Limitations

- All datasets are synthetic.
- Forecasting results are based on generated data.
- Azure Data Factory, Azure Synapse Analytics, and Azure SQL Database were not implemented in the delivered workflow.
- The project is an educational demonstration of data engineering, analytics, and forecasting concepts.

---

## 🚀 Future Improvements

- Integrate official real-world datasets.
- Implement automated pipeline orchestration.
- Deploy the dimensional model to a managed analytical database.
- Improve data quality monitoring and pipeline observability.
- Evaluate additional forecasting models.
- Automate dashboard refreshes.

---

## 🙏 Acknowledgments

Developed as part of the **Digital Egypt Pioneers Initiative (DEPI)**.

Special thanks to our mentor and all team members for their collaboration and contributions throughout this project.

---

**Egypt Energy Pulse — Turning Data into Energy Insights.**
