import pandas as pd
from app.db.database import engine

# Load CSV file
file_path = "data/healthcare_dataset.csv"
df = pd.read_csv(file_path)

# Optional: create age groups
def age_group(age):
    if age < 20:
        return "0-20"
    elif age < 40:
        return "20-40"
    elif age < 60:
        return "40-60"
    else:
        return "60+"

df['age_group'] = df['Age'].apply(age_group)

# Fill missing values
df.fillna({'Gender': 'Unknown', 'Medication': 'Unknown'}, inplace=True)

# Write to SQLite
df.to_sql("patients", engine, if_exists="replace", index=False)
print("Data loaded into database!")