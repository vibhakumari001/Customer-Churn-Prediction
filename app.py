from flask import Flask, render_template, request
import numpy as np
import joblib

app = Flask(__name__)

# Load model and scaler
model = joblib.load("customer_churn_model.pkl")
scaler = joblib.load("scaler.pkl")


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():

    try:

        # ------------------------
        # Mapping dictionaries
        # ------------------------


        yes_no = {
            "No": 0,
            "Yes": 1
        }

        multiple_map = {
            "No": 0,
            "No phone service": 1,
            "Yes": 2
        }

        internet_map = {
            "DSL": 0,
            "Fiber optic": 1,
            "No": 2
        }

        online_map = {
            "No": 0,
            "No internet service": 1,
            "Yes": 2
        }

        contract_map = {
            "Month-to-month": 0,
            "One year": 1,
            "Two year": 2
        }

        payment_map = {
            "Bank transfer (automatic)": 0,
            "Credit card (automatic)": 1,
            "Electronic check": 2,
            "Mailed check": 3
        }

        # ------------------------
        # Read form values
        # ------------------------

      

        senior = int(request.form["SeniorCitizen"])

        partner = yes_no[request.form["Partner"]]

        dependents = yes_no[request.form["Dependents"]]

        tenure = int(request.form["tenure"])

        phone = yes_no[request.form["PhoneService"]]

        multiple = multiple_map[request.form["MultipleLines"]]

        internet = internet_map[request.form["InternetService"]]

        security = online_map[request.form["OnlineSecurity"]]

        backup = online_map[request.form["OnlineBackup"]]

        protection = online_map[request.form["DeviceProtection"]]

        support = online_map[request.form["TechSupport"]]

        tv = online_map[request.form["StreamingTV"]]

        movies = online_map[request.form["StreamingMovies"]]

        contract = contract_map[request.form["Contract"]]

        paperless = yes_no[request.form["PaperlessBilling"]]

        payment = payment_map[request.form["PaymentMethod"]]

        monthly = float(request.form["MonthlyCharges"])

        total = float(request.form["TotalCharges"])

        # ------------------------
        # Create feature array
        # ------------------------

        features = np.array([[
            
            senior,
            partner,
            dependents,
            tenure,
            phone,
            multiple,
            internet,
            security,
            backup,
            protection,
            support,
            tv,
            movies,
            contract,
            paperless,
            payment,
            monthly,
            total
        ]])

        # Scale features
        features = scaler.transform(features)

        # Prediction
        prediction = model.predict(features)[0]

        probability = model.predict_proba(features)[0][1]

        if prediction == 1:
            result = "⚠ Customer is likely to Churn"
        else:
            result = "✅ Customer is NOT likely to Churn"

        return render_template(
            "index.html",
            prediction_text=result,
            probability=round(probability * 100, 2)
        )

    except Exception as e:
        return render_template(
            "index.html",
            prediction_text=f"Error: {e}"
        )


if __name__ == "__main__":
    app.run(debug=True)