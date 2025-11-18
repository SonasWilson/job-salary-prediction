# scripts/train_model.py
import os
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error
import joblib

project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
data_path = os.path.join(project_root, "data", "salaries.csv")
model_dir = os.path.join(project_root, "models")
os.makedirs(model_dir, exist_ok=True)
model_path = os.path.join(model_dir, "salary_pipeline.pkl")

df = pd.read_csv(data_path)

# Features and target
X = df.drop(columns=["salary_usd"])
y = df["salary_usd"].astype(float)

# columns
numeric_features = ["years_experience", "remote_ratio"]
categorical_features = ["job_title", "experience_level", "employment_type", "company_size", "company_location"]

numeric_transformer = Pipeline(steps=[
    ("scaler", StandardScaler())
])

categorical_transformer = Pipeline(steps=[
    ("ohe", OneHotEncoder(handle_unknown="ignore"))
])

preprocessor = ColumnTransformer(transformers=[
    ("num", numeric_transformer, numeric_features),
    ("cat", categorical_transformer, categorical_features)
])

pipeline = Pipeline(steps=[
    ("preprocessor", preprocessor),
    ("regressor", RandomForestRegressor(n_estimators=150, n_jobs=-1, random_state=42))
])

# Train/test
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.20, random_state=42)

print("Training model... (this may take a moment)")
pipeline.fit(X_train, y_train)

# Eval
y_pred = pipeline.predict(X_test)
rmse = np.sqrt(mean_squared_error(y_test, y_pred))
print(f"RMSE on test set: {rmse:.2f} USD")

# Save pipeline
joblib.dump(pipeline, model_path)
print("Saved pipeline to:", model_path)
