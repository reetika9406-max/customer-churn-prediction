import joblib
import pandas as pd


# Load the saved model
model = joblib.load(
    "saved_model/customer_churn_model.pkl"
)

# Load X_train to get column names
x_train = joblib.load(
    "models/X_train.pkl"
)


# Create an empty dictionary
customer = {}

print("\nEnter Customer Details:\n")


# Numerical Features
customer["tenure"] = int(input("Enter Tenure : "))
customer["MonthlyCharges"] = float(
    input("Enter Monthly Charges : ")
)
customer["TotalCharges"] = float(
    input("Enter Total Charges : ")
)
customer["SeniorCitizen"] = int(
    input("Senior Citizen (1 = Yes, 0 = No) : ")
)


# Binary Features
customer["gender_Male"] = int(
    input("Gender (Male = 1, Female = 0) : ")
)

customer["Partner_Yes"] = int(
    input("Partner (Yes = 1, No = 0) : ")
)

customer["Dependents_Yes"] = int(
    input("Dependents (Yes = 1, No = 0) : ")
)

customer["PhoneService_Yes"] = int(
    input("Phone Service (Yes = 1, No = 0) : ")
)

customer["MultipleLines_Yes"] = int(
    input("Multiple Lines (Yes = 1, No = 0) : ")
)

customer["OnlineSecurity_Yes"] = int(
    input("Online Security (Yes = 1, No = 0) : ")
)

customer["OnlineBackup_Yes"] = int(
    input("Online Backup (Yes = 1, No = 0) : ")
)

customer["DeviceProtection_Yes"] = int(
    input("Device Protection (Yes = 1, No = 0) : ")
)

customer["TechSupport_Yes"] = int(
    input("Tech Support (Yes = 1, No = 0) : ")
)

customer["StreamingTV_Yes"] = int(
    input("Streaming TV (Yes = 1, No = 0) : ")
)

customer["StreamingMovies_Yes"] = int(
    input("Streaming Movies (Yes = 1, No = 0) : ")
)

customer["PaperlessBilling_Yes"] = int(
    input("Paperless Billing (Yes = 1, No = 0) : ")
)


# Internet Service
internet = int(input(
    "\nInternet Service\n"
    "1 = Fiber Optic\n"
    "2 = No\n"
    "3 = DSL\n"
    "Enter Choice : "
))

customer["InternetService_Fiber optic"] = 0
customer["InternetService_No"] = 0

if internet == 1:
    customer["InternetService_Fiber optic"] = 1

elif internet == 2:
    customer["InternetService_No"] = 1


# Contract Type
contract = int(input(
    "\nContract Type\n"
    "1 = Month-to-month\n"
    "2 = One Year\n"
    "3 = Two Year\n"
    "Enter Choice : "
))

customer["Contract_One year"] = 0
customer["Contract_Two year"] = 0

if contract == 2:
    customer["Contract_One year"] = 1

elif contract == 3:
    customer["Contract_Two year"] = 1


# Payment Method
payment = int(input(
    "\nPayment Method\n"
    "1 = Electronic Check\n"
    "2 = Credit Card (Automatic)\n"
    "3 = Mailed Check\n"
    "4 = Bank Transfer (Automatic)\n"
    "Enter Choice : "
))

customer["PaymentMethod_Electronic check"] = 0
customer["PaymentMethod_Credit card (automatic)"] = 0
customer["PaymentMethod_Mailed check"] = 0

# Bank Transfer is the dropped column.

if payment == 1:
    customer["PaymentMethod_Electronic check"] = 1

elif payment == 2:
    customer["PaymentMethod_Credit card (automatic)"] = 1

elif payment == 3:
    customer["PaymentMethod_Mailed check"] = 1


# Convert to DataFrame
new_df = pd.DataFrame(
    [customer]
)


# Match training columns
new_df = new_df.reindex(
    columns=x_train.columns,
    fill_value=0
)


# Prediction
prediction = model.predict(
    new_df
)


# Output
print("\n" + "=" * 50)

if prediction[0] == 1:

    print("Customer is likely to CHURN.")

else:

    print("Customer is NOT likely to CHURN.")

print("=" * 50)