import pandas as pd

df = pd.read_csv("DATA/WA_Fn-UseC_-Telco-Customer-Churn.csv")

# Check data types 
#print(df.dtypes)

# Converting 'TotalCharges' to numeric, coercing errors to NaN
df["TotalCharges"] = pd.to_numeric(df["TotalCharges"], errors='coerce')

#print('\n Missing Values after conversion')
#print(df.isnull().sum())

# Filling missing values in 'TotalCharges' with the median value
df["TotalCharges"].fillna(df["TotalCharges"].median(), inplace=True)
print('\n Missing Values after filling')
print(df.isnull().sum())

df = df.drop("customerID",axis=1)  
print('\n Dataset shape after dropping customerID column' )
print(df.shape)

df.to_csv("DATA/WA_Fn-UseC_-Telco-Customer-Churn_cleaned.csv", index=False)
