# 📘 Job Salary Prediction

A complete machine learning project that predicts **job salaries (in USD)** using job features such as job title, experience level, location, remote ratio, and more.
Includes **data generation, preprocessing, model training, prediction script, and a Streamlit dashboard**.

---

## 🚀 Quick Start

### **1. Install dependencies**

```bash
pip install -r requirements.txt
```

### **2. Generate synthetic dataset**

```bash
python scripts/generate_data.py
```

This creates:

```
data/salaries.csv
```

### **3. (Optional) Clean or inspect the dataset**

```bash
python scripts/preprocess.py
```

### **4. Train the machine learning model**

```bash
python scripts/train_model.py
```

This saves the trained pipeline to:

```
models/salary_pipeline.pkl
```

### **5. Test a single prediction**

```bash
python scripts/predict.py
```

### **6. Launch the interactive dashboard**

```bash
streamlit run dashboard/app.py
```

---

## 📁 Project Structure

```
job-salary-prediction/
├── data/
│   └── salaries.csv        # Synthetic or real dataset
│
├── models/
│   └── salary_pipeline.pkl # Trained ML pipeline
│
├── scripts/
│   ├── generate_data.py    # Creates synthetic dataset
│   ├── preprocess.py       # Optional cleaning/inspection
│   ├── train_model.py      # Trains and saves model
│   └── predict.py          # Tests predictions
│
├── dashboard/
│   └── app.py              # Streamlit dashboard
│
├── requirements.txt
└── README.md
```

---

## 🧠 Model Overview

The ML pipeline includes:

* **OneHotEncoder** for categorical features
* **StandardScaler** for numeric features
* **RandomForestRegressor** for salary prediction

The final reusable model is stored as:

```
models/salary_pipeline.pkl
```

You can load and reuse it in any Python application.

---

## 📌 Notes

* The dataset is **synthetic**, created for demonstration and portfolio use.
* You may replace it with real salary data (e.g., Kaggle datasets) without modifying the project structure.
* The project is designed for:

  * Learning ML workflows
  * Showcasing portfolio skills
  * Demonstrating data → model → dashboard pipeline

