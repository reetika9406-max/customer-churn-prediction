import os
import joblib 
import pandas as pd

from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier

from sklearn.metrics import (
    accuracy_score,
    confusion_matrix,
    classification_report
)

x_train = joblib.load("models/X_train.pkl")
x_test = joblib.load("models/X_test.pkl")
y_train = joblib.load("models/y_train.pkl")
y_test = joblib.load("models/y_test.pkl")
print()

def evaluate_model (name , model):
    #Training
    model.fit( x_train, y_train)
    
    #predict
    y_pred = model.predict(x_test)
            
    #Accuracy Score
    accuracy = accuracy_score(y_test, y_pred)    
    print("\n" + "="*50)
    print(f"{name}")
    print("\n" + "="*50)
    
    print("Accuracy Score")
    print(accuracy)
    
    print("\n Confusion Matrix")
    print(confusion_matrix(y_test , y_pred))
    
    print("\n Classification_Report")
    print(classification_report(y_test, y_pred))
    
    return accuracy,model

# LOGISTIC REGRESSION
log_model= LogisticRegression(
    max_iter=1000
)
log_accuracy , log_model= evaluate_model(
    "LogisticRegression",
    log_model
)

# DECISION TREE
tree_model = DecisionTreeClassifier(
    random_state=42
)
tree_accuracy, tree_model = evaluate_model(
    "Decision Tree",
    tree_model
)


# -------------------------
# Random Forest
# -------------------------

rf_model = RandomForestClassifier(
    random_state=42
)

rf_accuracy, rf_model = evaluate_model(
    "Random Forest",
    rf_model
)

# Compare Accuracy
# -------------------------

print("\n" + "="*50)
print("MODEL COMPARISON")
print("="*50)

print(f"Logistic Regression : {log_accuracy:.4f}")
print(f"Decision Tree       : {tree_accuracy:.4f}")
print(f"Random Forest       : {rf_accuracy:.4f}")


# -------------------------
# Save Best Model
# -------------------------

best_accuracy = max(
    log_accuracy,
    tree_accuracy,
    rf_accuracy
)

os.makedirs(
    "saved_model",
    exist_ok=True
)


if best_accuracy == log_accuracy:

    joblib.dump(
        log_model,
        "saved_model/customer_churn_model.pkl"
    )

    print("\nBest Model Saved : Logistic Regression")


elif best_accuracy == tree_accuracy:

    joblib.dump(
        tree_model,
        "saved_model/customer_churn_model.pkl"
    )

    print("\nBest Model Saved : Decision Tree")


else:

    joblib.dump(
        rf_model,
        "saved_model/customer_churn_model.pkl"
    )

    print("\nBest Model Saved : Random Forest")     