# 📊 Customer Churn Prediction using Machine Learning

## 🚀 Project Overview

Customer churn is one of the biggest challenges for telecom companies. This project builds an end-to-end machine learning system that predicts whether a customer is likely to leave the service.

The project includes:

- Data validation and cleaning
- Exploratory Data Analysis (EDA)
- Feature engineering
- Multiple machine learning model comparison
- Model evaluation
- Best model selection
- Feature importance analysis
- Interactive Streamlit prediction dashboard


---

# 🎯 Business Problem

Telecom companies lose revenue when customers discontinue their services.

The goal of this project is to:

- Identify customers at high risk of churn
- Estimate churn probability
- Help businesses take preventive retention actions


---

# 📂 Dataset

Dataset:
IBM Telco Customer Churn Dataset

Records:
7043 customers

Features:
20 customer attributes after preprocessing

Target:
`Churn`

Classes:

- Yes → Customer churned
- No → Customer stayed


---

# 🏗️ Project Architecture

```
customer-churn-prediction/

│
├── data/
│   └── raw/
│
├── models/
│   └── churn_model.pkl
│
├── reports/
│   └── feature_importance/
│
├── src/
│   ├── preprocessing.py
│   ├── feature_engineering.py
│   ├── model_training.py
│   ├── evaluation.py
│   ├── feature_importance.py
│   └── save_model.py
│
├── app.py
├── train.py
├── requirements.txt
└── README.md
```


---

# 🤖 Machine Learning Pipeline

## 1. Data Processing

Performed:

- Missing value handling
- Duplicate checking
- Data type conversion
- Feature cleaning


## 2. Feature Engineering

Used:

- Numerical feature handling
- Categorical encoding
- Scikit-learn Pipeline


## 3. Model Training

Models evaluated:

| Model | ROC-AUC |
|---|---|
| Logistic Regression | 0.836 |
| Decision Tree | 0.663 |
| Random Forest | 0.814 |
| Gradient Boosting | 0.839 |
| XGBoost | 0.812 |


---

# 🏆 Best Model

Selected Model:

## Gradient Boosting Classifier


Performance:

| Metric | Score |
|-|-|
| Accuracy | 79.67% |
| ROC-AUC | 83.87% |


---

# 📊 Feature Importance

The model identifies important factors influencing churn:

- Contract type
- Tenure
- Monthly charges
- Internet service
- Technical support


---

# 🌐 Streamlit Application

The project includes an interactive dashboard where users can:

- Enter customer details
- Predict churn probability
- View customer risk level


Run application:

```bash
streamlit run app.py
```


---

# ⚙️ Installation


Clone repository:

```bash
git clone https://github.com/Shreya-2904/customer-churn-prediction.git
```

Move into project:

```bash
cd customer-churn-prediction
```


Create environment:

```bash
python3 -m venv .venv
```

Activate:

Mac/Linux:

```bash
source .venv/bin/activate
```


Install dependencies:

```bash
pip install -r requirements.txt
```


Train model:

```bash
python3 train.py
```


Run dashboard:

```bash
streamlit run app.py
```


---

# 🛠️ Technologies Used

Programming:
- Python

Libraries:

- Pandas
- NumPy
- Scikit-learn
- XGBoost
- Matplotlib
- Streamlit
- Joblib


---

# 👨‍💻 Author

Shreya

GitHub:
https://github.com/Shreya-2904


---

# ⭐ Future Improvements

- Deploy using Streamlit Cloud
- Add SHAP explainability
- Add customer retention recommendations
- Add automated model retraining pipeline