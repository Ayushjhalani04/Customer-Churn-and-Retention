# app.py
import streamlit as st
import pandas as pd
import joblib
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.metrics import classification_report

st.set_page_config(page_title="Customer Churn & Retention Dashboard",
                   layout="wide")

st.title("📊 Customer Churn & Retention Dashboard")

# ---------------------------
# Load data and model
# ---------------------------
@st.cache_data
def load_data():
    df = pd.read_excel("Telco_customer_churn.xlsx", engine="openpyxl")
    df["Total Charges"] = pd.to_numeric(df["Total Charges"], errors="coerce").fillna(0)
    return df

@st.cache_resource
def load_model():
    return joblib.load("model.pkl")  # (model, columns)

df = load_data()
model, cols = load_model()

retention_rate = 1 - df["Churn Value"].mean()

# ---------------------------
# Key Metrics Row
# ---------------------------
st.subheader("Key Metrics")
col1, col2, col3 = st.columns(3)
col1.metric("Current Retention Rate", f"{retention_rate*100:.2f}%")
col2.metric("Avg Monthly Charges (Retained)",
            f"${df.loc[df['Churn Value']==0,'Monthly Charges'].mean():.2f}")
col3.metric("Avg Monthly Charges (Churned)",
            f"${df.loc[df['Churn Value']==1,'Monthly Charges'].mean():.2f}")

# ---------------------------
# Visual Insights
# ---------------------------
st.subheader("Churn Insights")

# Churn distribution
c1, c2 = st.columns(2)
with c1:
    fig1, ax1 = plt.subplots()
    sns.countplot(x="Churn Value", data=df, ax=ax1, palette="pastel")
    ax1.set_xticklabels(["Retained","Churned"])
    ax1.set_ylabel("Customers")
    ax1.set_title("Overall Churn Distribution")
    st.pyplot(fig1)

# Churn by Contract
with c2:
    fig2, ax2 = plt.subplots()
    sns.countplot(x="Contract", hue="Churn Value", data=df,
                  ax=ax2, palette="Set2")
    ax2.set_ylabel("Customers")
    ax2.set_title("Churn by Contract Type")
    st.pyplot(fig2)

# ---------------------------
# Single-Customer Prediction
# ---------------------------
st.header("🔮 Predict a Single Customer")
with st.form("single_prediction"):
    user_input = {}
    user_input["Gender"] = st.selectbox("Gender", ["Male", "Female"])
    user_input["Senior Citizen"] = st.selectbox("Senior Citizen", ["Yes", "No"])
    user_input["Tenure Months"] = st.slider("Tenure Months", 0, 72, 12)
    user_input["Monthly Charges"] = st.number_input("Monthly Charges", 0.0, 200.0, 70.0)
    user_input["Total Charges"] = st.number_input("Total Charges", 0.0, 10000.0, 500.0)
    user_input["Contract"] = st.selectbox("Contract", df["Contract"].unique())
    user_input["Payment Method"] = st.selectbox("Payment Method", df["Payment Method"].unique())
    user_input["Paperless Billing"] = st.selectbox("Paperless Billing", ["Yes", "No"])
    submitted = st.form_submit_button("Predict")
    if submitted:
        single_df = pd.DataFrame([user_input])
        single_df_enc = pd.get_dummies(single_df).reindex(columns=cols, fill_value=0)
        pred = model.predict(single_df_enc)[0]
        prob = model.predict_proba(single_df_enc)[0][1]
        st.success("✅ Likely to Stay" if pred==0 else "❌ Likely to Churn")
        st.write(f"Churn probability: {prob:.2%}")

# ---------------------------
# Batch Upload & Prediction
# ---------------------------
st.header("📂 Batch Prediction")
file = st.file_uploader("Upload CSV of new customers", type="csv")
if file:
    new_df = pd.read_csv(file)
    new_df_enc = pd.get_dummies(new_df).reindex(columns=cols, fill_value=0)
    preds = model.predict(new_df_enc)
    probs = model.predict_proba(new_df_enc)[:,1]
    new_df["Predicted_Churn"] = preds
    new_df["Churn_Prob"] = probs
    st.dataframe(new_df.head())
    st.download_button("Download Results",
                       new_df.to_csv(index=False).encode("utf-8"),
                       "churn_predictions.csv",
                       "text/csv")

# ---------------------------
# Model Evaluation
# ---------------------------
st.header("🧮 Model Evaluation")
# Quick train/test split to report metrics
from sklearn.model_selection import train_test_split
X = df.drop(columns=["CustomerID","Lat Long","City","State","Country",
                     "Zip Code","Churn Label","Churn Reason"],
            errors="ignore")
X = X.drop("Churn Value", axis=1)
X = pd.get_dummies(X)
y = df["Churn Value"]
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
report = classification_report(y_test, model.predict(X_test))
st.text(report)

# Feature importance (RandomForest only)
if hasattr(model, "feature_importances_"):
    st.subheader("Top 10 Important Features")
    fi = pd.Series(model.feature_importances_, index=cols).sort_values(ascending=False)[:10]
    fig3, ax3 = plt.subplots()
    fi.plot(kind="barh", ax=ax3)
    ax3.invert_yaxis()
    st.pyplot(fig3)
