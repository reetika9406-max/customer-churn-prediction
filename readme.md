# Customer Churn Prediction using Machine Learning

## Overview

Customer churn prediction is an important business problem that helps companies identify customers who are likely to discontinue their services. This project uses Machine Learning techniques to predict whether a telecom customer will churn based on customer demographics, subscription details, and billing information.

The project includes:
- Exploratory Data Analysis (EDA)
- Data Preprocessing
- Feature Engineering
- Multiple Machine Learning Models
- Model Evaluation and Comparison
- Customer Churn Prediction
- Streamlit Web Application Deployment


---

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Joblib
- Streamlit


---

## Dataset Features

The dataset contains the following customer information:

- Gender
- Senior Citizen
- Partner
- Dependents
- Tenure
- Phone Service
- Multiple Lines
- Internet Service
- Online Security
- Online Backup
- Device Protection
- Tech Support
- Streaming TV
- Streaming Movies
- Contract Type
- Paperless Billing
- Payment Method
- Monthly Charges
- Total Charges
- Churn Status


### Target Variable

| Value | Meaning |
|-------|---------|
| 0 | Customer will NOT Churn |
| 1 | Customer is likely to Churn |


---

## Project Workflow

```text
Dataset
   ↓
EDA
   ↓
Data Preprocessing
   ↓
One-Hot Encoding
   ↓
Train-Test Split
   ↓
Model Training
   ↓
(Logistic Regression)
(Decision Tree)
(Random Forest)
   ↓
Model Evaluation
   ↓
Best Model Selection
   ↓
Save Model (.pkl)
   ↓
Customer Prediction
   ↓
Streamlit Deployment
```


---

## Exploratory Data Analysis

The following visualizations were created:

- Churn Distribution
- Churn by Contract Type
- Monthly Charges by Churn
- Tenure by Churn
- Internet Service vs Churn
- Payment Method vs Churn
- Monthly Charges vs Total Charges
- Correlation Heatmap


---

## Machine Learning Models Used

- Logistic Regression
- Decision Tree Classifier
- Random Forest Classifier


---

## Evaluation Metrics

The models were evaluated using:

- Accuracy Score
- Confusion Matrix
- Precision
- Recall
- F1 Score
- Classification Report


---

## Model Performance

| Model | Accuracy |
|-------|----------|
| Logistic Regression | 80.41% |
| Decision Tree | 74.16% |
| Random Forest | 78.64% |


### Best Performing Model

```text
Logistic Regression

Accuracy : 80.41%
```


---

## Project Structure

```text

CUSTOMER_CHURN_PREDICTION

│
├── DATA/
│
├── images/
│
├── models/
│      X_train.pkl
│      X_test.pkl
│      y_train.pkl
│      y_test.pkl
│
├── saved_model/
│      customer_churn_model.pkl
│
├── EDA.py
├── preprocessing.py
├── train.py
├── predict.py
├── app.py
│
├── requirements.txt
├── README.md
└── .gitignore

```


---

## How to Run the Project

### Clone the Repository

```bash
git clone YOUR_REPOSITORY_LINK
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run EDA

```bash
python EDA.py
```

### Run Preprocessing

```bash
python preprocessing.py
```

### Train Models

```bash
python train.py
```

### Run Prediction Script

```bash
python predict.py
```

### Run Streamlit Application

```bash
streamlit run app.py
```


---

## Prediction Pipeline

```text
Customer Details
        ↓
Preprocessing
        ↓
Load Saved Model
        ↓
Prediction
        ↓
Will Customer Churn?
       /     \
     Yes      No
```


---

## Future Improvements

The project can be further enhanced by:

- Hyperparameter Tuning
- Feature Scaling
- Cross Validation
- Probability Prediction
- Streamlit Cloud Deployment
- API Deployment using Flask or FastAPI
- Real-Time Customer Predictions


---

## Learning Outcomes

Through this project, I learned:

- Data Cleaning
- Exploratory Data Analysis
- Feature Engineering
- One-Hot Encoding
- Train-Test Data Splitting
- Machine Learning Model Training
- Model Evaluation Techniques
- Saving and Loading Models using Joblib
- Building Prediction Pipelines
- Developing Streamlit Applications
- Writing Technical Documentation


---

## Author

### Reetika Kumari

- B.Tech CSE (AI & ML)
- Interested in Data Science, Machine Learning, and AI Engineering.
- Open to Data Science and AI/ML Internship Opportunities.


---

## License

This project is intended for educational and portfolio purposes.
