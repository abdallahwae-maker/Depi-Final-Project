import pandas as pd
import os

# Generate monthly dates
dates = pd.date_range(
    start="2022-01-01",
    end="2026-05-01",
    freq="MS"
)

# Determine season
def get_season(month):

    if month in [12, 1, 2]:
        return "Winter"

    elif month in [3, 4, 5]:
        return "Spring"

    elif month in [6, 7, 8]:
        return "Summer"

    else:
        return "Autumn"


# Generate calendar records
calendar_data = []

for date_id, date in enumerate(dates, start=1):

    year = date.year
    month = date.month
    season = get_season(month)

    calendar_data.append(
        (date_id, year, month, season)
    )


# Create DataFrame
columns = [
    "Date_ID",
    "Year",
    "Month",
    "Season"
]

df = pd.DataFrame(calendar_data, columns=columns)


# Save Excel file in the same folder
output_path = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "calendar.xlsx"
)

df.to_excel(output_path, index=False)


# Display results
print("Calendar Dataset Generated Successfully!")
print(df)

print("\nTotal Rows:", len(df))
