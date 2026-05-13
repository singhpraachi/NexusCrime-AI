import pandas as pd

# READ TAB-SEPARATED FILE
df = pd.read_csv(
    "data/original_crime_data.csv",
    sep="\t",
    engine="python"
)

# KEEP IMPORTANT COLUMNS
df = df[[
    "Latitude",
    "Longitude",
    "Primary Type",
    "Date"
]]

# RENAME COLUMNS
df.columns = [
    "latitude",
    "longitude",
    "crime_type",
    "date"
]

# REMOVE EMPTY VALUES
df = df.dropna()

# OPTIONAL: TAKE SMALLER SAMPLE
df = df.sample(min(10000, len(df)))

# SAVE CLEAN FILE
df.to_csv(
    "data/crime_data.csv",
    index=False
)

print(df.head())

print("\n✅ Clean dataset created successfully!")