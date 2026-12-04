# 🇪🇬 Egypt Electricity Consumption & Weather Analytics

## 📌 Project Overview

This project focuses on analyzing electricity consumption patterns across Egyptian governorates by combining electricity, weather, population, and calendar data.

The project applies data engineering and machine learning techniques to generate, process, clean, and model data, build a structured data warehouse, and provide interactive visualizations through Power BI.

The main goal is to explore how weather conditions and population relate to electricity consumption across different governorates in Egypt.

## 🎯 Project Objectives

- Analyze monthly electricity consumption across Egyptian governorates.
- Explore the relationship between weather conditions and electricity consumption.
- Organize processed data into a structured data warehouse.
- Apply machine learning techniques for electricity consumption forecasting.
- Build interactive dashboards to support data analysis and decision-making.
- Develop a scalable data pipeline using cloud technologies.

## 🛠️ Technologies Used

- **Python** – Synthetic data generation and data processing.
- **PySpark** – Data cleaning and transformation.
- **Azure Data Lake Storage** – Cloud data storage.
- **Azure Databricks** – Data processing and transformation.
- **SQL** – Data modeling and querying.
- **Power BI** – Data visualization and dashboard development.
- **Machine Learning** – Electricity consumption forecasting.
- **GitHub** – Version control and project collaboration.

## 🏗️ Project Workflow

The project consists of the following stages:

### 1. Data Generation
Creating synthetic datasets for:
- Egyptian governorates.
- Electricity consumption.
- Weather conditions.
- Population.
- Calendar information.

### 2. Data Storage
Uploading the generated raw datasets to Azure Storage.

### 3. Data Cleaning
Processing and cleaning the raw datasets using PySpark on Azure Databricks.

### 4. Data Modeling
Designing a structured data warehouse using dimension tables and fact tables.

### 5. Data Export
Exporting the modeled datasets into CSV format for further analysis and machine learning.

### 6. Machine Learning
Developing a forecasting model to analyze electricity consumption patterns and generate predictions.

### 7. Data Visualization
Building interactive Power BI dashboards to explore electricity consumption and related factors.

### 8. Data Orchestration
Azure Data Factory integration is planned as a future development stage to automate and orchestrate the data pipeline.

## 📊 Dataset Description

The project uses synthetic datasets covering Egyptian governorates and monthly observations.

The datasets include:

| Dataset | Description |
|---|---|
| Governorates | Information about Egyptian governorates and their regions. |
| Electricity Consumption | Monthly electricity consumption data. |
| Weather | Weather conditions and related measurements. |
| Population | Population data across governorates. |
| Calendar | Date-related information used for analysis. |

**Note:** The datasets are synthetically generated for educational and analytical purposes and do not represent official electricity measurements.

## 🗄️ Data Warehouse

The data warehouse is designed using a dimensional modeling approach.

It includes the following tables:

- `dim_governorates`
- `dim_calendar`
- `fact_energy_monthly`

An additional dataset, `merged_monthly_for_model`, is exported for machine learning purposes.

This structure helps organize the data and makes analytical queries easier and more efficient.

## 🤖 Machine Learning

A machine learning forecasting model is developed to analyze electricity consumption patterns and generate predictions.

The model uses the prepared dataset to explore consumption trends and support future forecasting.

## 📈 Power BI Dashboard

The project includes four interactive Power BI dashboard pages designed to visualize electricity consumption and explore relevant patterns.

### Dashboard Preview

#### Dashboard Page 1
![Dashboard Page 1](06_Power_BI_Dashboard/Screenshots/dashboard_1.png)

#### Dashboard Page 2
![Dashboard Page 2](06_Power_BI_Dashboard/Screenshots/dashboard_2.png)

#### Dashboard Page 3
![Dashboard Page 3](06_Power_BI_Dashboard/Screenshots/dashboard_3.png)

#### Dashboard Page 4
![Dashboard Page 4](06_Power_BI_Dashboard/Screenshots/dashboard_4.png)

The Power BI report file is available here:

`06_Power_BI_Dashboard/bi.pbix`

## 📁 Repository Structure

```text
Depi-Final-Project/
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
│   └── ereny_forecast.py
│
├── 06_Power_BI_Dashboard/
│   ├── Screenshots/
│   │   ├── dashboard_1.png
│   │   ├── dashboard_2.png
│   │   ├── dashboard_3.png
│   │   └── dashboard_4.png
│   └── bi.pbix
│
└── README.md
```

## 👥 Team Members

This project was developed collaboratively as part of the **Digital Egypt Pioneers Initiative (DEPI)**.

Each team member contributed to a different stage of the project, including data generation, data cleaning, data warehousing, machine learning, and data visualization.

## 🚀 Future Improvements

- Implementing Azure Data Factory pipelines for data orchestration and automation.
- Improving the electricity consumption forecasting model.
- Enhancing dashboard capabilities and analytical insights.
- Expanding the datasets to include additional variables and observations.

---

**Developed as part of the Digital Egypt Pioneers Initiative (DEPI).**
