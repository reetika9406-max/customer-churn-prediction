import streamlit as st
import pandas as pd
import joblib


# Load the trained model
model = joblib.load("saved_model/customer_churn_model.pkl")

# Load training columns
x_train = joblib.load("models/X_train.pkl")

# Title

st.title("Customer Churn Prediction")
st.write(
    "Enter the customer details below to predict whether "
    "the customer is likely to churn."
)


# ------------------------
# User Inputs
# ------------------------

# Numerical Features
tenure = st.number_input(
    "Tenure (Months)",
    min_value=0,
    value=1
)

monthly_charges = st.number_input(
    "Monthly Charges",
    min_value=0.0,
    value=0.0
)

total_charges = st.number_input(
    "Total Charges",
    min_value=0.0,
    value=0.0
)

senior_citizen = st.selectbox(
    "Senior Citizen",
    ["No", "Yes"]
)

gender = st.selectbox(
    "Gender",
    ["Female", "Male"]
)

partner = st.selectbox(
    "Partner",
    ["No", "Yes"]
)

dependents = st.selectbox(
    "Dependents",
    ["No", "Yes"]
)

phone_service = st.selectbox(
    "Phone Service",
    ["No", "Yes"]
)

multiple_lines = st.selectbox(
    "Multiple Lines",
    ["No", "Yes"]
)

internet_service = st.selectbox(
    "Internet Service",
    [
        "DSL",
        "Fiber optic",
        "No"
    ]
)

online_security = st.selectbox(
    "Online Security",
    ["No", "Yes"]
)

online_backup = st.selectbox(
    "Online Backup",
    ["No", "Yes"]
)

device_protection = st.selectbox(
    "Device Protection",
    ["No", "Yes"]
)

tech_support = st.selectbox(
    "Tech Support",
    ["No", "Yes"]
)

streaming_tv = st.selectbox(
    "Streaming TV",
    ["No", "Yes"]
)

streaming_movies = st.selectbox(
    "Streaming Movies",
    ["No", "Yes"]
)

contract = st.selectbox(
    "Contract Type",
    [
        "Month-to-month",
        "One year",
        "Two year"
    ]
)

paperless_billing = st.selectbox(
    "Paperless Billing",
    ["No", "Yes"]
)

payment_method = st.selectbox(
    "Payment Method",
    [
        "Bank transfer (automatic)",
        "Credit card (automatic)",
        "Electronic check",
        "Mailed check"
    ]
)


# ------------------------
# Prediction Button
# ------------------------

if st.button("Predict"):

    customer = {}

    # Numerical Features
    customer["tenure"] = tenure
    customer["MonthlyCharges"] = monthly_charges
    customer["TotalCharges"] = total_charges
    customer["SeniorCitizen"] = (
        1 if senior_citizen == "Yes" else 0
    )

    # Binary Features
    customer["gender_Male"] = (
        1 if gender == "Male" else 0
    )

    customer["Partner_Yes"] = (
        1 if partner == "Yes" else 0
    )

    customer["Dependents_Yes"] = (
        1 if dependents == "Yes" else 0
    )

    customer["PhoneService_Yes"] = (
        1 if phone_service == "Yes" else 0
    )

    customer["MultipleLines_Yes"] = (
        1 if multiple_lines == "Yes" else 0
    )

    customer["OnlineSecurity_Yes"] = (
        1 if online_security == "Yes" else 0
    )

    customer["OnlineBackup_Yes"] = (
        1 if online_backup == "Yes" else 0
    )

    customer["DeviceProtection_Yes"] = (
        1 if device_protection == "Yes" else 0
    )

    customer["TechSupport_Yes"] = (
        1 if tech_support == "Yes" else 0
    )

    customer["StreamingTV_Yes"] = (
        1 if streaming_tv == "Yes" else 0
    )

    customer["StreamingMovies_Yes"] = (
        1 if streaming_movies == "Yes" else 0
    )

    customer["PaperlessBilling_Yes"] = (
        1 if paperless_billing == "Yes" else 0
    )

    # Internet Service
    customer["InternetService_Fiber optic"] = (
        1 if internet_service == "Fiber optic"
        else 0
    )

    customer["InternetService_No"] = (
        1 if internet_service == "No"
        else 0
    )

    # Contract Type
    customer["Contract_One year"] = (
        1 if contract == "One year"
        else 0
    )

    customer["Contract_Two year"] = (
        1 if contract == "Two year"
        else 0
    )

    # Payment Method
    customer[
        "PaymentMethod_Credit card (automatic)"
    ] = (
        1 if payment_method ==
        "Credit card (automatic)"
        else 0
    )

    customer[
        "PaymentMethod_Electronic check"
    ] = (
        1 if payment_method ==
        "Electronic check"
        else 0
    )

    customer[
        "PaymentMethod_Mailed check"
    ] = (
        1 if payment_method ==
        "Mailed check"
        else 0
    )


    # Convert to DataFrame
    new_df = pd.DataFrame([customer])


    # Match columns with training data
    new_df = new_df.reindex(
        columns=x_train.columns,
        fill_value=0
    )


    # Prediction
    prediction = model.predict(new_df)


    # Result
    st.write("---")

    if prediction[0] == 1:

        st.error(
            "Customer is likely to CHURN."
        )

    else:

        st.success(
            "Customer is NOT likely to CHURN."
        )
