import pandas as pd
import random
import os

random.seed(42)

script_folder = os.path.dirname(os.path.abspath(__file__))

governorates_path = os.path.join(
    script_folder,
    "..",
    "governorates",
    "governorates.xlsx"
)

governorates_df = pd.read_excel(governorates_path)

population_ranges = {
    "Greater Cairo": (3000000, 11000000),
    "Delta": (1000000, 7500000),
    "Canal": (500000, 2000000),
    "Sinai": (200000, 1000000),
    "Red Sea": (300000, 1200000),
    "Upper Egypt": (1000000, 6000000),
    "Western Desert": (100000, 1000000)
}

data = []
population_id = 1

for index, row in governorates_df.iterrows():

    governorate_id = row["Governorate_id"]
    region = row["Region"]

    min_population, max_population = population_ranges[region]

    base_population = random.randint(
        min_population,
        max_population
    )

    for year in range(2022, 2027):

        population = int(
            base_population * (1.02 ** (year - 2022))
        )

        data.append({
            "Population_ID": population_id,
            "Governorate_ID": governorate_id,
            "Year": year,
            "Population_Count": population
        })

        population_id += 1

df = pd.DataFrame(data)

dirty_df = df.copy()

dirty_df["Population_Count"] = dirty_df["Population_Count"].astype(object)
dirty_df["Year"] = dirty_df["Year"].astype(object)

for index in random.sample(list(dirty_df.index), 6):
    dirty_df.loc[index, "Population_Count"] = None

duplicates = dirty_df.sample(4, random_state=10)
dirty_df = pd.concat([dirty_df, duplicates], ignore_index=True)

for index in random.sample(list(dirty_df.index), 2):
    dirty_df.loc[index, "Population_Count"] = -50000

for index in random.sample(list(dirty_df.index), 3):
    dirty_df.loc[index, "Population_Count"] = 99999999

for index in random.sample(list(dirty_df.index), 4):
    dirty_df.loc[index, "Population_Count"] = "Unknown"

for index in random.sample(list(dirty_df.index), 5):
    value = dirty_df.loc[index, "Population_Count"]

    try:
        dirty_df.loc[index, "Population_Count"] = f"{int(float(value)):,}"
    except (ValueError, TypeError):
        pass

for index in random.sample(list(dirty_df.index), 2):
    dirty_df.loc[index, "Year"] = "20XX"

output_path = os.path.join(script_folder, "population.csv")

dirty_df.to_csv(output_path, index=False)

print("Population Dataset Generated Successfully!")
print("Original Rows:", len(df))
print("Final Rows:", len(dirty_df))
print("File Saved:", output_path)
