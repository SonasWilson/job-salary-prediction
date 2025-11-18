# scripts/generate_data.py
import os
import numpy as np
import pandas as pd

os.makedirs(os.path.join(os.path.dirname(__file__), "..", "data"), exist_ok=True)
data_folder = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "data"))
file_path = os.path.join(data_folder, "salaries.csv")

np.random.seed(42)
n = 7000

job_titles = [
    "Data Scientist", "Data Engineer", "Machine Learning Engineer", "ML Researcher",
    "Data Analyst", "Business Intelligence Analyst", "Research Scientist",
    "AI Engineer", "Software Engineer", "Backend Engineer"
]

experience_levels = ["EN", "MI", "SE", "EX"]  # Entry, Mid, Senior, Executive
employment_types = ["FT", "PT", "CT", "FL"]   # Full-time, Part-time, Contract, Freelance
company_sizes = ["S", "M", "L", "XL"]         # small, medium, large, enterprise
locations = ["US", "UK", "DE", "FI", "IN", "CA", "AU", "SG"]

rows = []
for i in range(n):
    title = np.random.choice(job_titles, p=[0.18,0.15,0.12,0.05,0.2,0.12,0.03,0.05,0.06,0.04])
    exp_yrs = max(0, int(np.random.normal(4 + job_titles.index(title)*0.5, 3)))
    level = np.random.choice(experience_levels, p=[0.25,0.45,0.25,0.05])
    emp = np.random.choice(employment_types, p=[0.85,0.05,0.08,0.02])
    csize = np.random.choice(company_sizes, p=[0.35,0.35,0.2,0.1])
    loc = np.random.choice(locations, p=[0.25,0.15,0.12,0.05,0.18,0.12,0.07,0.06])
    remote_ratio = np.random.choice([0.0, 0.25, 0.5, 0.75, 1.0], p=[0.2,0.2,0.2,0.2,0.2])
    # Base salary per location & title (synthetic)
    base_loc = {"US":90000,"UK":65000,"DE":60000,"FI":55000,"IN":20000,"CA":70000,"AU":65000,"SG":70000}[loc]
    title_multiplier = {
        "Data Scientist":1.0,"Data Engineer":1.0,"Machine Learning Engineer":1.1,"ML Researcher":1.15,
        "Data Analyst":0.75,"Business Intelligence Analyst":0.8,"Research Scientist":1.2,
        "AI Engineer":1.2,"Software Engineer":1.0,"Backend Engineer":0.95
    }[title]
    level_multiplier = {"EN":0.75,"MI":1.0,"SE":1.4,"EX":2.0}[level]
    size_multiplier = {"S":0.9,"M":1.0,"L":1.05,"XL":1.1}[csize]
    remote_bonus = 1.0 + remote_ratio * 0.05
    # years experience effect
    exp_factor = 1 + (exp_yrs * 0.03)
    noise = np.random.normal(0, 8000)
    salary = base_loc * title_multiplier * level_multiplier * size_multiplier * remote_bonus * exp_factor + noise
    salary = max(8000, round(salary, 2))
    rows.append({
        "job_title": title,
        "years_experience": exp_yrs,
        "experience_level": level,
        "employment_type": emp,
        "company_size": csize,
        "company_location": loc,
        "remote_ratio": remote_ratio,
        "salary_usd": salary
    })

df = pd.DataFrame(rows)
df.to_csv(file_path, index=False)
print("Saved synthetic dataset to:", file_path)
