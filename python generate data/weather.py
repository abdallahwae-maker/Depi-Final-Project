import pandas as pd
import random
import os
import math

random.seed(42)

script_folder = os.path.dirname(os.path.abspath(__file__))

governorates_path = os.path.join(
    script_folder,
    "..",
    "governorates",
    "governorates.xlsx"
)

governorates_df = pd.read_excel(governorates_path)

region_temperature = {
    "Greater Cairo": 1,
    "Delta": -1,
    "Canal": 0,
    "Sinai": -1,
    "Red Sea": 2,
    "Upper Egypt": 4,
    "Western Desert": 3
}

region_rainfall = {
    "Greater Cairo": 5,
    "Delta": 15,
    "Canal": 8,
    "Sinai": 7,
    "Red Sea": 3,
    "Upper Egypt": 2,
    "Western Desert": 1
}

data = []

for _, row in governorates_df.iterrows():

    governorate_id = row["Governorate_id"]
    region = row["Region"]

    for year in range(2022, 2027):

        for month in range(1, 13):

            if year == 2026 and month > 6:
                continue

            seasonal_temperature = (
                23 + 9 * math.sin((month - 4) * math.pi / 6)
            )

            temperature = (
                seasonal_temperature
                + region_temperature[region]
                + random.uniform(-2, 2)
            )

            seasonal_rainfall = max(
                0,
                18 * math.cos((month - 1) * math.pi / 6)
            )

            precipitation = (
                seasonal_rainfall
                + region_rainfall[region]
                + random.uniform(0, 8)
            )

            data.append({
                "Governorate_ID": governorate_id,
                "Year": year,
                "Month": month,
                "Avg_Temperature_C": round(temperature, 2),
                "Total_Precipitation_mm": round(precipitation, 2)
            })

df = pd.DataFrame(data)

dirty_df = df.copy()

for column in [
    "Year",
    "Month",
    "Avg_Temperature_C",
    "Total_Precipitation_mm"
]:
    dirty_df[column] = dirty_df[column].astype(object)

affected_count = round(len(dirty_df) * 0.25)

affected_indices = random.sample(
    list(dirty_df.index),
    affected_count
)

issue_types = [
    "missing_temperature",
    "missing_precipitation",
    "temperature_outlier",
    "negative_precipitation",
    "wrong_temperature",
    "wrong_precipitation",
    "invalid_month",
    "invalid_year",
    "duplicate"
]

for index, issue in zip(
    affected_indices,
    random.choices(
        issue_types,
        weights=[20, 20, 10, 10, 10, 10, 5, 5, 10],
        k=affected_count
    )
):

    if issue == "missing_temperature":
        dirty_df.loc[index, "Avg_Temperature_C"] = None

    elif issue == "missing_precipitation":
        dirty_df.loc[index, "Total_Precipitation_mm"] = None

    elif issue == "temperature_outlier":
        dirty_df.loc[index, "Avg_Temperature_C"] = random.choice(
            [85, -60, 120, -100]
        )

    elif issue == "negative_precipitation":
        dirty_df.loc[index, "Total_Precipitation_mm"] = -random.randint(10, 100)

    elif issue == "wrong_temperature":
        dirty_df.loc[index, "Avg_Temperature_C"] = "Unknown"

    elif issue == "wrong_precipitation":
        dirty_df.loc[index, "Total_Precipitation_mm"] = "N/A"

    elif issue == "invalid_month":
        dirty_df.loc[index, "Month"] = random.choice([0, 13, 15])

    elif issue == "invalid_year":
        dirty_df.loc[index, "Year"] = "20XX"

    elif issue == "duplicate":
        source_index = random.choice(list(df.index))
        dirty_df.loc[index] = df.loc[source_index].values

output_path = os.path.join(script_folder, "weather.csv")

dirty_df.to_csv(output_path, index=False)


print("Original Rows:", len(df))
print("Final Rows:", len(dirty_df))
