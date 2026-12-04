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

region_factors = {
    "Greater Cairo": 1.5,
    "Delta": 1.2,
    "Canal": 0.9,
    "Sinai": 0.6,
    "Red Sea": 0.7,
    "Upper Egypt": 1.1,
    "Western Desert": 0.5
}

data = []

for _, row in governorates_df.iterrows():

    governorate_id = row["Governorate_id"]
    region = row["Region"]

    base_consumption = random.randint(70000, 180000)
    region_factor = region_factors[region]

    for year in range(2022, 2027):

        for month in range(1, 13):

            if year == 2026 and month > 6:
                continue

            seasonal_factor = (
                1 + 0.25 * math.sin((month - 4) * math.pi / 6)
            )

            yearly_factor = 1.03 ** (year - 2022)

            consumption = (
                base_consumption
                * region_factor
                * seasonal_factor
                * yearly_factor
                * random.uniform(0.9, 1.1)
            )

            peak_load = consumption / random.uniform(120, 160)

            data.append({
                "Governorate_ID": governorate_id,
                "Year": year,
                "Month": month,
                "Consumption_MWh": round(consumption, 2),
                "Peak_Load_MW": round(peak_load, 2)
            })

df = pd.DataFrame(data)

dirty_df = df.copy()

for column in [
    "Year",
    "Month",
    "Consumption_MWh",
    "Peak_Load_MW"
]:
    dirty_df[column] = dirty_df[column].astype(object)

affected_count = round(len(dirty_df) * 0.25)

affected_indices = random.sample(
    list(dirty_df.index),
    affected_count
)

issue_types = [
    "missing_consumption",
    "missing_peak_load",
    "negative_consumption",
    "negative_peak_load",
    "consumption_outlier",
    "peak_load_outlier",
    "wrong_consumption",
    "wrong_peak_load",
    "invalid_month",
    "invalid_year",
    "duplicate"
]

for index, issue in zip(
    affected_indices,
    random.choices(
        issue_types,
        weights=[15, 10, 10, 5, 10, 5, 10, 10, 5, 5, 15],
        k=affected_count
    )
):

    if issue == "missing_consumption":
        dirty_df.loc[index, "Consumption_MWh"] = None

    elif issue == "missing_peak_load":
        dirty_df.loc[index, "Peak_Load_MW"] = None

    elif issue == "negative_consumption":
        dirty_df.loc[index, "Consumption_MWh"] = -50000

    elif issue == "negative_peak_load":
        dirty_df.loc[index, "Peak_Load_MW"] = -1000

    elif issue == "consumption_outlier":
        dirty_df.loc[index, "Consumption_MWh"] = 99999999

    elif issue == "peak_load_outlier":
        dirty_df.loc[index, "Peak_Load_MW"] = 999999

    elif issue == "wrong_consumption":
        dirty_df.loc[index, "Consumption_MWh"] = "Unknown"

    elif issue == "wrong_peak_load":
        dirty_df.loc[index, "Peak_Load_MW"] = "N/A"

    elif issue == "invalid_month":
        dirty_df.loc[index, "Month"] = random.choice([0, 13, 15])

    elif issue == "invalid_year":
        dirty_df.loc[index, "Year"] = "20XX"

    elif issue == "duplicate":
        source_index = random.choice(list(df.index))
        dirty_df.loc[index] = df.loc[source_index].values

output_folder = os.path.join(
    script_folder,
    "..",
    "..",
    "Data Sets",
    "Electricity"
)

os.makedirs(output_folder, exist_ok=True)

output_path = os.path.join(output_folder, "electricity.csv")

dirty_df.to_csv(output_path, index=False)


print("Original Rows:", len(df))
print("Final Rows:", len(dirty_df))

