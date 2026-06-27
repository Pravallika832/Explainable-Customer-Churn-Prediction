# 🏦 Explainable Customer Churn Prediction System

## 📌 Project Overview

The Explainable Customer Churn Prediction System is a machine learning application that predicts whether a bank customer is likely to leave the bank. In addition to the prediction, the system provides an explanation of the factors influencing the decision, helping businesses identify customers at risk and improve customer retention strategies.

---

## 🚀 Features

* Predicts customer churn using Machine Learning
* Interactive Streamlit web application
* User-friendly input form
* Displays churn probability
* Provides explainable predictions
* Trained using the Bank Customer Churn dataset

---

## 🛠️ Technologies Used

* Python
* Streamlit
* Pandas
* NumPy
* Scikit-learn
* Joblib
* SHAP
* Matplotlib
* Imbalanced-learn (SMOTE)

---

## 🤖 Machine Learning Model

**Algorithm:** Gradient Boosting Classifier

### Data Preprocessing

* Handled categorical variables
* Feature scaling using StandardScaler
* Applied SMOTE to balance the training dataset
* Train-Test Split

---

## 📊 Model Performance

* **Accuracy:** 81%

---

## 📁 Project Structure

```
ChurnPrediction/
│── app.py
│── churn_model.pkl
│── scaler.pkl
│── Churn_Modelling.csv
│── Bank_ChurnPrediction.ipynb
│── requirements.txt
│── README.md
```

---

## ▶️ How to Run the Project

1. Clone the repository

```
git clone <repository-url>
```

2. Install dependencies

```
pip install -r requirements.txt
```

3. Run the Streamlit application

```
streamlit run app.py
```

---

## 📂 Dataset

Dataset: Churn_Modelling.csv

---

## 🎯 Future Improvements

* Deploy the application online
* Improve model performance
* Add more explainability features
* Integrate a database for customer records

---

## 👩‍💻 Author

Pravallika Chitturi

