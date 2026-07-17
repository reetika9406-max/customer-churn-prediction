import pandas as pd

df = pd.read_csv("DATA/WA_Fn-UseC_-Telco-Customer-Churn.csv")
print(df.head())

print("\n Dataset Information ")
print(df.info())

print("\n Dataset shape ")
print(df.shape)

print("\n Missing Values")
print(df.isnull().sum())
