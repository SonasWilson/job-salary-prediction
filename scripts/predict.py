# scripts/predict.py
import os
import joblib
import pandas as pd

project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
model_path = os.path.join(project_root, "models", "salary_pipeline.pkl")

if not os.path.exists(model_path):
    raise FileNotFoundError("Model not found. Run scripts/train_model.py first.")

pipeline = joblib.load(model_path)
print("Loaded model:", model_path)

# Example prediction: change values here or wire to CLI/Flask later
sample = {
    "job_title": "Data Scientist",
    "years_experience": 2,
    "experience_level": "EN",   # EN, MI, SE, EX
    "employment_type": "PT",    # FT, PT, CT, FL
    "company_size": "S",        # S, M, L, XL
    "company_location": "IN",   # e.g., US, UK, DE, FI, IN
    "remote_ratio": 0.5
}

df = pd.DataFrame([sample])
pred = pipeline.predict(df)[0]
print(f"Predicted salary (USD): ${pred:,.2f}")
