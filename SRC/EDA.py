import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
df = pd.read_csv("DATA/WA_Fn-UseC_-Telco-Customer-Churn_cleaned.csv")


# improve style of the plots
sns.set(style="whitegrid")
print(df["Churn"].value_counts())
 
# Distribution of Churn
 
plt.figure(figsize=(6, 4))
sns.countplot(x="Churn", data=df)
plt.title("Distribution of Churn")
plt.savefig("images/Churn_Distribution.png")
plt.show()


# Churn by Contract Type
plt.figure(figsize=(10, 6))
sns.countplot(x='Churn', hue='Contract', data=df)
plt.title("Churn by Contract Type")
plt.savefig("images/Churn_by_Contract.png")
plt.show()

# Monthly Charges by Churn

plt.figure(figsize=(6, 4))
sns.boxplot(x='Churn', y='MonthlyCharges', data=df)
plt.title("Monthly Charges by Churn")
plt.savefig("images/MonthlyCharges_by_Churn.png")
plt.xlabel("Churn")
plt.ylabel("Monthly Charges")
plt.show()

# Tenure by Churn
plt.figure(figsize=(6, 4))
sns.boxplot(x='Churn', y='tenure', data=df)
plt.title("Tenure by Churn")
plt.savefig("images/Tenure_by_Churn.png")
plt.xlabel("Churn")
plt.ylabel("tenure")
plt.show()

# InternetService Vs Churn
plt.figure(figsize=(8,5))

sns.countplot(
    data=df,
    x="InternetService",
    hue="Churn"
)

plt.title("Internet Service vs Churn")
plt.xlabel("Internet Service")
plt.ylabel("Number of Customers")

plt.savefig("images/internet_service_vs_churn.png")
plt.show()

# Payment Method vs Churn
plt.figure(figsize=(10,6))
sns.countplot(
    data = df,
    x =  "PaymentMethod",
   hue = "Churn"
)
plt.title("Payment Method Vs Churn")
plt.xlabel("Payment Method")
plt.ylabel("Churn")
plt.savefig("images/payment_method_vs_churn.png")
plt.show()


# Monthly Charges Vs Total Charges
plt.figure(figsize=(10,8))
sns.scatterplot(
    data = df,
    x = "MonthlyCharges",
    y = "TotalCharges",
    hue = "Churn",
    alpha = 0.5 ,
    s = 30
)
plt.xlabel("Monthly Charges")
plt.ylabel("Total Charges ") 
plt.title(" Monthly Charges Vs Total Charges")
plt.savefig("images/MonthlyCharges_Vs_Total Charges.png") 
plt.tight_layout
plt.show()

# Correlation Heatmap

num_df = df.select_dtypes( include= ["int64" , "float64"])
plt.figure(figsize=(10,6))
sns.heatmap(num_df.corr(), annot= True , cmap = "coolwarm", fmt = ".2f")

plt.title("Correlation Heatmap")
plt.savefig("images/Correlation_Heatmap.png" )
plt.show() 







