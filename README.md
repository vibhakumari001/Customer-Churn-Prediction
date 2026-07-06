# 📊 Customer Churn Prediction using Machine Learning

A Machine Learning web application that predicts whether a customer is likely to churn based on customer information. The project uses **Logistic Regression** for prediction and **Flask** for deploying the trained model as a web application.

---

## 📌 Project Overview

Customer churn refers to customers leaving a company's service. Predicting churn helps businesses identify customers who are likely to leave and take preventive actions such as offering discounts, personalized services, or loyalty programs.

This project takes customer information as input and predicts whether the customer is likely to churn.

---

## 🚀 Features

- Predict customer churn using Machine Learning
- User-friendly Flask web application
- Professional Bootstrap-based interface
- Real-time prediction
- Model saved using Joblib
- Data preprocessing with Label Encoding and StandardScaler

---

## 🛠 Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Flask
- HTML5
- CSS3
- Bootstrap 5
- Joblib

---

## 📂 Project Structure

```
Customer-Churn-Prediction/
│
├── app.py
├── customer_churn.csv
├── customer_churn_model.pkl
├── scaler.pkl
├── requirements.txt
├── README.md
│
├── templates/
│     └── index.html
│
├── static/
│     └── style.css
│
└── notebook/
      └── Customer_Churn_Prediction.ipynb
```

---

## 📊 Dataset

The project uses the **Telco Customer Churn Dataset**.

### Features

- SeniorCitizen
- Partner
- Dependents
- tenure
- PhoneService
- MultipleLines
- InternetService
- OnlineSecurity
- OnlineBackup
- DeviceProtection
- TechSupport
- StreamingTV
- StreamingMovies
- Contract
- PaperlessBilling
- PaymentMethod
- MonthlyCharges
- TotalCharges

### Target Variable

- Churn

---

## ⚙ Machine Learning Workflow

1. Data Collection
2. Data Cleaning
3. Exploratory Data Analysis (EDA)
4. Data Preprocessing
5. Feature Encoding
6. Train-Test Split
7. Feature Scaling
8. Model Training
9. Model Evaluation
10. Model Saving
11. Flask Deployment

---

## 🤖 Machine Learning Model

Algorithm Used:

- Logistic Regression

Performance Metrics:

- Accuracy Score
- Confusion Matrix
- Classification Report

---

## 📈 Model Accuracy

The Logistic Regression model achieved an accuracy of approximately **80%** on the test dataset.

*(Replace this with your actual accuracy if different.)*

---

## ▶️ Installation

### Clone the repository

```bash
git clone https://github.com/yourusername/customer-churn-prediction.git
```

Move into the project directory

```bash
cd customer-churn-prediction
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run the Flask application

```bash
python app.py
```

Open your browser and visit

```
http://127.0.0.1:5000/
```

---

## 💻 How to Use

1. Open the web application.
2. Enter the customer information.
3. Click on **Predict Customer Churn**.
4. The application displays whether the customer is likely to churn.

---

## 📷 Application Preview

Add screenshots of your application here.

Example:

```
Home Page Screenshot

Prediction Result Screenshot
```

---

## 📦 Required Libraries

```
Flask
numpy
pandas
scikit-learn
joblib
```

---

## 📌 Future Improvements

- Deploy the application on Render or Railway.
- Use XGBoost or Random Forest for better accuracy.
- Add SHAP for model explainability.
- Connect with a database.
- Improve UI with charts and analytics.
- Add user authentication.

---

## 👨‍💻 Author

**Vibha Kumari**

Engineering Student | Machine Learning Enthusiast

LinkedIn: *Add your LinkedIn URL*

GitHub: *Add your GitHub URL*

---

## ⭐ If you like this project

Give this repository a ⭐ on GitHub.

---

## 📜 License

This project is created for educational and learning purposes.