# dashboard/app.py
import streamlit as st
import os
import joblib
import pandas as pd

project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
model_path = os.path.join(project_root, "models", "salary_pipeline.pkl")

st.set_page_config(page_title="Job Salary Predictor", layout="centered")

st.title("💼 Job Salary Prediction")
st.write("Enter job details and get an estimated salary (synthetic model).")

if not os.path.exists(model_path):
    st.error("Model not found. Run `python scripts/train_model.py` first.")
else:
    pipeline = joblib.load(model_path)

    # Input widgets
    job_title = st.selectbox("Job Title", ["Data Scientist", "Data Engineer", "Machine Learning Engineer",
                                           "ML Researcher", "Data Analyst", "Business Intelligence Analyst",
                                           "Research Scientist", "AI Engineer", "Software Engineer", "Backend Engineer"])
    years_exp = st.slider("Years of Experience", 0, 30, 3)
    exp_level = st.selectbox("Experience Level", ["EN", "MI", "SE", "EX"])
    employment = st.selectbox("Employment Type", ["FT", "PT", "CT", "FL"])
    comp_size = st.selectbox("Company Size", ["S", "M", "L", "XL"])
    location = st.selectbox("Company Location", ["US", "UK", "DE", "FI", "IN", "CA", "AU", "SG"])
    remote = st.select_slider("Remote Ratio", [0.0, 0.25, 0.5, 0.75, 1.0], value=0.5)

    if st.button("Predict Salary"):
        row = pd.DataFrame([{
            "job_title": job_title,
            "years_experience": years_exp,
            "experience_level": exp_level,
            "employment_type": employment,
            "company_size": comp_size,
            "company_location": location,
            "remote_ratio": remote
        }])
        pred = pipeline.predict(row)[0]
        st.success(f"Estimated salary: **${pred:,.2f} USD**")
        st.caption("This is a synthetic model for demonstration and portfolio purposes.")
