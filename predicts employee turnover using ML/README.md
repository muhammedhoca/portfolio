# 👥 Employee Attrition Prediction

A machine learning project that predicts employee turnover (churn) using HR dataset. Built for AI course Unit 3 end project — demonstrates the full data science workflow from exploration to model deployment recommendations.

![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=flat&logo=python&logoColor=white)
![Scikit-learn](https://img.shields.io/badge/scikit--learn-ML-FF9F43?style=flat&logo=scikit-learn&logoColor=white)
![Jupyter](https://img.shields.io/badge/Jupyter-Notebook-F37626?style=flat&logo=jupyter&logoColor=white)

---

## 📋 Overview

This project analyzes HR data to predict which employees are likely to leave the company. By identifying at-risk employees early, HR can proactively intervene with retention strategies. The solution compares three classification models and selects the best performer based on **Recall** — prioritizing the ability to catch employees who will leave.

---

## ✨ Features

- **Exploratory Data Analysis** — Visualizations and insights from ~15,000 employee records
- **Data Preprocessing** — Encoding, scaling, and handling class imbalance with SMOTE
- **Multi-Model Comparison** — Logistic Regression, Random Forest, Gradient Boosting
- **5-Fold Cross-Validation** — Robust performance evaluation
- **Evaluation Metrics** — Accuracy, Precision, Recall, F1-Score, AUC-ROC, confusion matrices
- **Turnover Probability** — Predict likelihood of employee churn for actionable HR decisions

---

## 📊 Dataset

**Source:** `my_dataset.csv` (HR/Employee Attrition dataset)

| Feature | Description |
|---------|-------------|
| `satisfaction_level` | Employee satisfaction (0–1) |
| `last_evaluation` | Last performance evaluation score |
| `number_project` | Number of projects involved in |
| `average_montly_hours` | Average monthly working hours |
| `time_spend_company` | Years at the company |
| `Work_accident` | Whether employee had a work accident |
| `left` | **Target** — 1 = left, 0 = stayed |
| `promotion_last_5years` | Promotion in last 5 years |
| `sales` | Department |
| `salary` | Salary level (low/medium/high) |

---

## 🛠️ Tech Stack

- **Python 3.x**
- **pandas** — Data manipulation
- **NumPy** — Numerical computing
- **Matplotlib & Seaborn** — Visualization
- **scikit-learn** — Models, preprocessing, metrics
- **imbalanced-learn** — SMOTE for class imbalance

---

## 📦 Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/employee-attrition-prediction.git
   cd employee-attrition-prediction
   ```

2. **Create a virtual environment (recommended)**
   ```bash
   python -m venv venv
   venv\Scripts\activate   # Windows
   source venv/bin/activate  # macOS/Linux
   ```

3. **Install dependencies**
   ```bash
   pip install pandas numpy matplotlib seaborn scikit-learn imbalanced-learn jupyter
   ```

4. **Run the notebook**
   ```bash
   jupyter notebook
   ```
   Open`predicts employee turnover using ML`.

---

## 🚀 Project Workflow

1. **Load & Explore** — Load dataset, inspect structure, check for missing values
2. **EDA** — Visualize distributions, correlations, and class imbalance
3. **Preprocessing** — Label encoding, StandardScaler, train/test split (80/20)
4. **SMOTE** — Oversample minority class to balance training data
5. **Model Training** — Train Logistic Regression, Random Forest, Gradient Boosting with 5-fold CV
6. **Evaluation** — Classification reports, confusion matrices, ROC curves, AUC comparison
7. **Best Model Selection** — Choose model with highest Recall (critical for attrition use case)
8. **Turnover Probability** — Predict churn probability for test data

---

## 📁 Project Structure

```
Mohammad Alkhoja Unit 3 Course End Project/
├── Mohammad Alkhoja Unit 3 Course End Project.ipynb   # Main notebook
├── Mohammad alkhoja 3. unit course end project.ipynb  # Alternate notebook
├── v2.ipynb                                           # Version 2
├── my_dataset.csv                                     # HR dataset
└── README.md
```

---

## 📈 Models Evaluated

| Model | Purpose |
|-------|---------|
| **Logistic Regression** | Baseline interpretable classifier |
| **Random Forest** | Ensemble method, handles non-linearity |
| **Gradient Boosting** | Sequential boosting for strong performance |

**Metric Priority:** Recall is prioritized for this use case — we want to maximize identification of employees who will leave, even if it means some false positives.

---


## 👤 Author

**Mohammad Alkhoja**  
[GitHub](https://github.com/muhammedhoca) · [LinkedIn](https://www.linkedin.com/in/mohammad-alkhoja-0b7883213/) · [Portfolio](https://github.com/muhammedhoca/portfolio)

---

*AI Course Unit 3 End Project — Part of my data science and machine learning portfolio.*
