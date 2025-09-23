import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import RandomForestClassifier
import joblib

df = pd.read_excel("Telco_customer_churn.xlsx")

df["Total Charges"] = pd.to_numeric(df["Total Charges"], errors="coerce").fillna(0)

drop_cols = ["CustomerID","Lat Long","City","State","Country","Zip Code","Churn Label","Churn Reason"]
df = df.drop(columns=drop_cols, errors="ignore")

X = df.drop("Churn Value", axis=1)
y = df["Churn Value"]

X_enc = pd.get_dummies(X)

X_train, X_test, y_train, y_test = train_test_split(X_enc, y, test_size=0.2, random_state=42)

model = RandomForestClassifier(n_estimators=200, random_state=42)
model.fit(X_train, y_train)

joblib.dump((model, X_enc.columns), "model.pkl")
print("Model saved.")
