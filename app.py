import streamlit as st
import pandas as pd
import joblib

try:
    model = joblib.load("churn_model.pkl")
    scaler = joblib.load("scaler.pkl")
    st.success("Model loaded successfully!")
except Exception as e:
    st.error(e)
    st.stop()
# Title
st.title("🏦 Explainable Customer Churn Prediction System")
st.write("AI-Powered Customer Retention Analytics")

# Inputs
credit_score = st.number_input("Credit Score", 300, 900, 650)

gender = st.selectbox(
    "Gender",
    ["Male", "Female"]
)

age = st.number_input(
    "Age",
    min_value=18,
    max_value=100,
    value=35
)

tenure = st.number_input(
    "Tenure",
    min_value=0,
    max_value=10,
    value=5
)

balance = st.number_input(
    "Balance",
    min_value=0.0,
    value=50000.0
)
num_products = st.selectbox(
    "Number of Products",
    [1, 2, 3, 4]
)
has_card = st.selectbox(
    "Has Credit Card",
    ["Yes", "No"]
)
active_member = st.selectbox(
    "Active Member",
    ["Yes", "No"]
)
salary = st.number_input(
    "Estimated Salary",
    min_value=0.0,
    value=50000.0
)
country = st.selectbox(
    "Country",
    ["France", "Germany", "Spain"]
)

# Prediction Button
if st.button("Predict"):
    # Encoding
    gender_encoded = 1 if gender == "Male" else 0
    has_card_encoded = 1 if has_card == "Yes" else 0
    active_member_encoded = 1 if active_member == "Yes" else 0

    geo_germany = 1 if country == "Germany" else 0
    geo_spain = 1 if country == "Spain" else 0

    # Create DataFrame
    customer = pd.DataFrame({
        "CreditScore": [credit_score],
        "Gender": [gender_encoded],
        "Age": [age],
        "Tenure": [tenure],
        "Balance": [balance],
        "NumOfProducts": [num_products],
        "HasCrCard": [has_card_encoded],
        "IsActiveMember": [active_member_encoded],
        "EstimatedSalary": [salary],
        "Geography_Germany": [geo_germany],
        "Geography_Spain": [geo_spain]
    })

    # Scale Data
    customer_scaled = scaler.transform(customer)

    # Prediction
    prediction = model.predict(customer_scaled)[0]

    # Probability
    probability = model.predict_proba(customer_scaled)

    churn_prob = probability[0][1] * 100
    stay_prob = probability[0][0] * 100

    # Result
    st.subheader("🎯 Prediction Result")

    if prediction == 1:
        st.error("🚨 Customer Will Churn")
    else:
        st.success("✅ Customer Will Stay")

    st.write(f"**Churn Probability:** {churn_prob:.2f}%")
    st.write(f"**Stay Probability:** {stay_prob:.2f}%")

    # Reasons
    st.subheader("🧠 Reasons")
    reasons = []
    if prediction == 1:
        if active_member_encoded == 0:
            reasons.append("Customer is not actively using bank services.")
        if age > 50:
            reasons.append("Customer age is relatively high.")
        if num_products >= 3:
            reasons.append(
                "Customer has multiple banking products.")
        if balance == 0:
            reasons.append(
                "Customer has no account balance.")
        if country == "Germany":
            reasons.append(
                "Customer belongs to a region with higher churn.")
        if tenure < 3:
            reasons.append(
                "Customer has a short relationship with the bank.")
        if credit_score < 600:
            reasons.append("Customer has a low credit score.")
        if len(reasons) == 0:
            reasons.append(
                "Customer profile is similar to previously churned customers.")
    else:
        if active_member_encoded == 1:
            reasons.append("Customer is actively using bank services.")
        if credit_score > 700:
            reasons.append("Customer has a good credit score.")
        if tenure >= 5:
            reasons.append("Customer has been with the bank for a long time.")
        if balance > 0:
            reasons.append("Customer maintains a positive account balance.")
        if num_products <= 2:
            reasons.append("Customer has a stable product usage pattern.")
        if has_card_encoded == 1:
            reasons.append("Customer owns a credit card.")
        if len(reasons) == 0:
            reasons.append("Customer profile is similar to retained customers.")
    for reason in reasons:
        st.write("•", reason)
    st.subheader("📌 Conclusion")
    if prediction == 1:
        st.warning("The customer may leave the bank. The bank can take retention actions such as personalized offers and customer engagement.")
    else:
        st.success("The customer is likely to continue using the bank's services based on the current profile.")