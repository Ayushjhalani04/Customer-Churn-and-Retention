🧮 Customer Churn & Retention Dashboard

An interactive Streamlit web application to analyze customer churn,
visualize retention trends, and predict the likelihood of customer
attrition—both for individual customers and in bulk.

📂 Project Structure

customer-churn-app/ │ ├─ app.py # Streamlit dashboard ├─ model.pkl #
Trained Random Forest model & columns ├─ Telco_customer_churn.xlsx #
Original dataset (for evaluation) ├─ requirements.txt # Python
dependencies └─ README.md # This file

🚀 Features

-   Key Metrics: Overall retention rate and average monthly charges.
-   Visual Insights:
    -   Churn distribution (pie/bar chart)
    -   Churn by contract type
    -   Top 10 feature importances.
-   Single-Customer Prediction: Input customer details to predict churn
    probability.
-   Batch Upload Prediction: Upload a CSV of new customers and download
    churn predictions.
-   Model Evaluation: Displays classification report on a test split.

🛠️ Installation

1.  Clone or Download this repository: git clone
    https://github.com/yourusername/customer-churn-app.git cd
    customer-churn-app

2.  Create a virtual environment (recommended): python -m venv venv
    source venv/bin/activate # macOS/Linux venv# Windows

3.  Install dependencies: pip install -r requirements.txt > If you don’t
    have a requirements.txt, you can install directly: pip install
    streamlit pandas scikit-learn matplotlib seaborn openpyxl joblib

▶️ Running the App

streamlit run app.py

🧩 Preparing Data for Batch Prediction

When uploading a CSV for batch prediction: * Include columns similar to
the original Telco dataset (e.g., Gender, Senior Citizen, Tenure Months,
Monthly Charges, etc.). * Column names must match exactly.

Example minimal CSV: Gender,Senior Citizen,Tenure Months,Monthly
Charges,Total Charges,Contract,Payment Method,Paperless Billing
Male,No,12,70.35,840.50,Month-to-month,Electronic check,Yes
Female,Yes,60,85.10,5000.00,Two year,Credit card (automatic),No

🧮 Model Training (Optional)

If you want to retrain: from sklearn.ensemble import
RandomForestClassifier # Load and clean Telco_customer_churn.xlsx # Fit
RandomForestClassifier # joblib.dump((model, encoded_columns),
“model.pkl”) The app expects a model.pkl storing a tuple (model,
column_list).

📊 Screenshots

Dashboard showing metrics, charts, and prediction forms (add screenshots
here).

📝 License

This project is open source under the MIT License.

🙌 Credits

Dataset: Telco Customer Churn (IBM).
Developed with Streamlit and scikit-learn.
