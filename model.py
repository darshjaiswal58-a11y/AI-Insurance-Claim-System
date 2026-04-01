import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

# ---------------- Load Dataset ----------------
data = pd.read_csv("insurance_claims.csv")

# ---------------- Select Important Columns ----------------
data = data[[
    "age",
    "months_as_customer",
    "policy_state",
    "incident_type",
    "incident_severity",
    "total_claim_amount",
    "number_of_vehicles_involved",
    "fraud_reported"
]]

# ---------------- Convert Target ----------------
data["fraud_reported"] = data["fraud_reported"].map({"Y": 1, "N": 0})

# ---------------- Encode Categorical ----------------
data["policy_state"] = data["policy_state"].astype("category").cat.codes
data["incident_type"] = data["incident_type"].astype("category").cat.codes
data["incident_severity"] = data["incident_severity"].astype("category").cat.codes

# ---------------- Clean Data ----------------
data = data.dropna()

# ---------------- Split Data ----------------
X = data.drop("fraud_reported", axis=1)
y = data["fraud_reported"]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

# ---------------- Model ----------------
model = RandomForestClassifier()
model.fit(X_train, y_train)

# ---------------- Accuracy ----------------
y_pred = model.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)

# ---------------- Prediction ----------------
def predict_claim(features):
    prediction = model.predict([features])[0]
    probability = model.predict_proba([features])[0][1]
    return prediction, probability

def get_accuracy():
    return accuracy

def get_data():
    return data