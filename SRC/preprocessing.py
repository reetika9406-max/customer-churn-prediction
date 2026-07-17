import joblib
from sklearn.model_selection import train_test_split
import pandas as pd
import os

df = pd.read_csv("DATA/WA_Fn-UseC_-Telco-Customer-Churn_cleaned.csv")

# MISSING VALUES 
print(df.isnull().sum())

# DATATYPES
print("Dataset INFORMATION")
(df.info)

# convert target variable to numerical
df["Churn"] = df["Churn"].map(
    {
        "No" : 0,
        "Yes" : 1
    }
)
#Encode Categoral Value
df=pd.get_dummies(
    df,
    drop_first =True
)
# Separate features and target variable
X = df.drop(
    "Churn",
    axis=1
)

y = df["Churn"]


# Split the dataset
X_train, X_test, y_train, y_test = train_test_split(

    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y

)


# Display shapes
print("\nTraining Data Shape:")
print(X_train.shape)

print("\nTesting Data Shape:")
print(X_test.shape)

joblib.dump(
    X_train,
    "models/X_train.pkl"
)

joblib.dump(
    X_test,
    "models/X_test.pkl"
)

joblib.dump(
    y_train,
    "models/y_train.pkl"
)

joblib.dump(
    y_test,
    "models/y_test.pkl"
)


print("\nFiles Saved Successfully!")
print("\nPreprocessing Completed Successfully!")
