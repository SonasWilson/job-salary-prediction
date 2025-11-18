# scripts/preprocess.py
import os
import pandas as pd

DATA_PATH = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "data", "salaries.csv"))
OUT_PATH = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "data", "clean_salaries.csv"))

def run():
    df = pd.read_csv(DATA_PATH)
    # Basic cleaning (example)
    # Drop impossible years_experience if any and reset index
    df = df[df.years_experience >= 0].copy()
    df = df.reset_index(drop=True)
    # Save cleaned
    df.to_csv(OUT_PATH, index=False)
    print("Saved cleaned dataset to:", OUT_PATH)

if __name__ == "__main__":
    run()
