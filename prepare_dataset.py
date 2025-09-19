import pandas as pd
import os

RAW_DATA_PATH = r"C:\Users\ponna\OneDrive\projects\fullstack\backend11\recommender-service\sampledata\career_education_dataset.csv"
CLEANED_DATA_PATH = r"C:\Users\ponna\OneDrive\projects\fullstack\backend11\recommender-service\cleaned_career_education_dataset.csv"

# Check if raw dataset exists
if not os.path.exists(RAW_DATA_PATH):
    raise FileNotFoundError(f"Raw dataset not found at {RAW_DATA_PATH}")

# Load raw dataset
df = pd.read_csv(RAW_DATA_PATH)

# --- Cleaning steps ---
df = df.drop_duplicates()
df = df.dropna(how="all")
df.columns = [c.strip().lower().replace(" ", "_") for c in df.columns]
df = df.reset_index(drop=True)

# ✅ Ensure correct career column name
if "career" in df.columns:
    df = df.rename(columns={"career": "CareerOption"})

# Save cleaned dataset
df.to_csv(CLEANED_DATA_PATH, index=False)

print(f"✅ Cleaned dataset saved at {CLEANED_DATA_PATH}")
