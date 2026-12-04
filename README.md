# Egypt Electricity Consumption & Weather Analytics

## 📌 Project Overview

This project focuses on analyzing electricity consumption patterns across Egyptian governorates by combining electricity, weather, population, and calendar data.

The project uses data engineering and machine learning techniques to process and analyze the data, build a structured data warehouse, and provide interactive visualizations through Power BI.

## 🎯 Project Objectives

- Analyze monthly electricity consumption across Egyptian governorates.
- Explore the relationship between weather conditions and electricity consumption.
- Organize processed data into a structured data warehouse.
- Apply machine learning techniques for electricity consumption forecasting.
- Build interactive dashboards to support data analysis and decision-making.

## 🛠️ Technologies Used

- Python
- PySpark
- Azure Data Lake Storage
- Azure Databricks
- SQL
- Power BI
- Machine Learning
- GitHub

## 🏗️ Project Workflow

The project consists of the following stages:

1. **Data Generation:** Creating synthetic datasets for Egyptian governorates, electricity consumption, weather conditions, population, and calendar information.

2. **Data Storage:** Uploading the generated raw datasets to Azure Storage.

3. **Data Cleaning:** Processing and cleaning the raw datasets using PySpark on Azure Databricks.

4. **Data Modeling:** Creating dimension tables and fact tables to organize the processed data.

5. **Data Export:** Exporting the modeled datasets into CSV format.

6. **Machine Learning:** Developing a forecasting model to analyze and predict electricity consumption.

7. **Data Visualization:** Building interactive Power BI dashboards to explore electricity consumption and related factors.

8. **Data Orchestration:** Azure Data Factory integration is planned as the next development stage.

## 📊 Dataset Description

The project uses synthetic datasets covering Egyptian governorates and monthly observations.

The datasets include:

- Governorates
- Electricity Consumption
- Weather Conditions
- Population
- Calendar

**Note:** The datasets are synthetically generated for educational and analytical purposes and do not represent official electricity measurements.

## 🗄️ Data Warehouse

The data warehouse includes:

- `dim_governorates`
- `dim_calendar`
- `fact_energy_monthly`

An additional dataset, `merged_monthly_for_model`, is exported for machine learning purposes.

## 🤖 Machine Learning

A machine learning forecasting model is developed to analyze electricity consumption patterns and generate predictions.

## 📈 Power BI Dashboard

The project includes four interactive dashboard pages designed to visualize electricity consumption and explore relevant patterns.

### Dashboard Preview

#### Dashboard Page 1
![Dashboard Page 1](dashborads/Screenshot%202026-12-04%20031644.png)

#### Dashboard Page 2
![Dashboard Page 2](dashborads/Screenshot%202026-12-04%20031738.png)

#### Dashboard Page 3
![Dashboard Page 3](dashborads/Screenshot%202026-12-04%20031847.png)

#### Dashboard Page 4
![Dashboard Page 4](dashborads/Screenshot%202026-12-04%20031922.png)

The Power BI report file is available in the `dashborads` directory.

## 📁 Repository Structure

```text
Depi-Final-Project/
│
├── Ai model/
├── cleaning/
├── dashborads/
├── data warehouse/
├── python generate data/
├── CSV Export.ipynb
└── README.md
```

## 👥 Team Members

This project was developed collaboratively as part of the Digital Egypt Pioneers Initiative (DEPI).

## 🚀 Future Improvements

- Implementing Azure Data Factory pipelines for data orchestration.
- Improving the forecasting model.
- Enhancing dashboard capabilities and analytical insights.

---

**Developed as part of the Digital Egypt Pioneers Initiative (DEPI).**
