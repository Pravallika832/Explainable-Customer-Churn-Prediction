# 🏦 Explainable Bank Customer Churn Prediction System

## 🚀 Live Application

🌐 **Live App:** https://explainable-churn-prediction.onrender.com/

---

## 📌 Project Overview

The **Explainable Bank Customer Churn Prediction System** is an end-to-end machine learning application that predicts whether a bank customer is likely to leave the bank. The system not only provides churn predictions but also explains the factors influencing each prediction using **SHAP (SHapley Additive exPlanations)**, enabling better decision-making and improving customer retention strategies.

---

## ✨ Features

* Predicts whether a bank customer is likely to churn.
* Interactive and user-friendly Streamlit web application.
* Displays the probability of customer churn.
* Provides prediction explanations using SHAP.
* Performs real-time predictions based on user inputs.
* Trained on the Bank Customer Churn dataset.

---

## 🛠️ Technologies Used

* Python
* Streamlit
* Pandas
* NumPy
* Scikit-learn
* Gradient Boosting Classifier
* SHAP (Explainable AI)
* Joblib
* Matplotlib
* Imbalanced-learn (SMOTE)

---

## 🤖 Machine Learning Pipeline

### Data Preprocessing

* Handled missing and categorical values.
* Encoded categorical features.
* Applied **StandardScaler** for feature scaling.
* Used **SMOTE** to balance the training dataset.
* Performed Train-Test Split for model evaluation.

### Model

* **Algorithm:** Gradient Boosting Classifier

### Explainability

* **SHAP (SHapley Additive exPlanations)** is used to explain the contribution of each feature to the model's predictions, making the results transparent and interpretable.

---

## 📊 Model Performance

| Metric   | Value   |
| -------- | ------- |
| Accuracy | **81%** |

---

## 📂 Project Structure

```text
Explainable-Bank-Customer-Churn-Prediction/
│── app.py
│── churn_model.pkl
│── scaler.pkl
│── Churn_Modelling.csv
│── Bank_ChurnPrediction.ipynb
│── requirements.txt
│── README.md
```

---

## ▶️ Installation

### 1. Clone the Repository

```bash
git clone <repository-url>
```

### 2. Navigate to the Project Folder

```bash
cd Explainable-Bank-Customer-Churn-Prediction
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Application

```bash
streamlit run app.py
```

---

## 📂 Dataset

* **Dataset:** Bank Customer Churn Dataset (`Churn_Modelling.csv`)
* The dataset contains customer demographic and banking information used to predict customer churn.

---

## 🎯 Future Improvements

* Improve prediction accuracy using advanced ensemble models.
* Add support for batch predictions.
* Integrate a database to manage customer records.
* Implement user authentication.
* Add downloadable prediction reports.
* Deploy using Docker and cloud services for scalability.

---

## 👩‍💻 Author

**Pravallika Chitturi**

Computer Science Engineering Student

Passionate about Machine Learning

---

## ⭐ Support

If you found this project helpful, please consider giving it a **⭐ Star** on GitHub.
