# Customer Churn & Retention Dashboard

An interactive Streamlit app to analyze churn, visualize retention trends, and predict attrition for single customers and bulk CSV uploads using a trained Random Forest model.
For checking live work, click - [Launch Streamlit App](https://custumerchurnandretention-yptvo9ekx43ruqkzeeqwxw.streamlit.app/)
![Python](https://img.shields.io/badge/Python-3.9%2B-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-App-red)
![scikit-learn](https://img.shields.io/badge/scikit--learn-ML-orange)
![License](https://img.shields.io/badge/License-MIT-green)

## Features

- **Key Metrics**: Retention rate and average monthly charges displayed on the dashboard
- **Visual Insights**: Churn distribution, churn by contract type, and top 10 feature importances
- **Single-Customer Prediction**: Form-based input with churn probability output
- **Batch Prediction**: Upload CSV and download churn predictions for all rows
- **Model Evaluation**: Classification report on a held-out test split

## Project Structure

```text
customer-churn-app/
├── app.py                    # Streamlit UI and inference pipeline
├── model.pkl                 # Trained Random Forest + encoded columns
├── Telco_customer_churn.xlsx # Original dataset for evaluation
├── requirements.txt          # Python dependencies
└── README.md                 # This file
```

## Quick Start

```bash
# 1) Clone the repository
git clone https://github.com/yourusername/customer-churn-app.git
cd customer-churn-app

# 2) Create virtual environment
python -m venv venv

# Activate virtual environment
# macOS/Linux:
source venv/bin/activate
# Windows:
# venv\Scripts\activate

# 3) Install dependencies
pip install -r requirements.txt

# If requirements.txt is missing, install directly:
# pip install streamlit pandas scikit-learn matplotlib seaborn openpyxl joblib

# 4) Run the application
streamlit run app.py
```

## CSV Format for Batch Upload

Columns must follow the Telco schema exactly. Required columns include:
- Gender, Senior Citizen, Tenure Months, Monthly Charges, Total Charges
- Contract, Payment Method, Paperless Billing

### Example CSV:
```csv
Gender,Senior Citizen,Tenure Months,Monthly Charges,Total Charges,Contract,Payment Method,Paperless Billing
Male,No,12,70.35,840.50,Month-to-month,Electronic check,Yes
Female,Yes,60,85.10,5000.00,Two year,Credit card automatic,No
```

## Retrain the Model (Optional)

```python
# Load and clean Telco_customer_churn.xlsx
# Fit a RandomForestClassifier
# Persist with joblib as tuple: (model, encoded_columns)

import joblib
# Example:
# joblib.dump((rf_model, encoded_cols), "model.pkl")
```

## Screenshots

*Add dashboard images showing metrics, charts, and prediction forms in this section.*

## Roadmap

- [ ] Add SHAP explanations for per-feature impact analysis
- [ ] Dockerfile for containerized deployment
- [ ] CI/CD pipeline for linting and testing model loading

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

Please include screenshots for any UI changes.

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Acknowledgments

- **Dataset**: IBM Telco Customer Churn
- **Built with**: Streamlit and scikit-learn
- **ML Framework**: Random Forest Classification

---

**Happy analyzing! 📊**
