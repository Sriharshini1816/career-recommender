import pandas as pd
from flask import Flask, jsonify
from flask_cors import CORS
import os
import subprocess

# Paths
DATA_PATH = r"C:\Users\ponna\OneDrive\projects\fullstack\backend11\recommender-service\cleaned_career_education_dataset.csv"
PREPARE_SCRIPT = r"C:\Users\ponna\OneDrive\projects\fullstack\backend11\recommender-service\prepare_dataset.py"

# --- Ensure dataset exists ---
print("📂 Looking for dataset at:", DATA_PATH)
if not os.path.exists(DATA_PATH):
    print("⚠️ Cleaned dataset not found. Running prepare_dataset.py...")
    subprocess.run(["python", PREPARE_SCRIPT], check=True)

print("📂 File exists?", os.path.exists(DATA_PATH))

# --- Load dataset ---
df = pd.read_csv(DATA_PATH)
print("📂 Columns in dataset:", df.columns.tolist())
print("🔎 Sample rows:")
print(df.head())

# --- Check for CareerOption column ---
if "CareerOption" in df.columns:
    print("✅ Career column detected: CareerOption")
else:
    print("❌ ERROR: CareerOption column not found. Please ensure the dataset has a column named 'CareerOption'.")

# --- Flask app ---
app = Flask(__name__)
CORS(app)

@app.route("/")
def root():
    return {"message": "Career Recommender API is running (Flask)"}

@app.route("/careers", methods=["GET"])
def get_all_careers():
    """Return all unique careers"""
    print("🔎 DEBUG: Columns in df ->", df.columns.tolist())  # Debug line
    if "CareerOption" not in df.columns:
        return jsonify({"error": "CareerOption column not found in dataset"}), 500
    
    careers = df["CareerOption"].dropna().unique().tolist()
    print("🔎 DEBUG: Careers extracted ->", careers)  # Debug line
    return jsonify({"total": len(careers), "careers": careers})

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=8000, debug=True)
