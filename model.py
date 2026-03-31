import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

# Load dataset
data = pd.read_csv("claims.csv")

# Features and target
X = data.drop("Fraud", axis=1)
y = data["Fraud"]

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

# Model creation
model = LogisticRegression()
model.fit(X_train, y_train)

# Accuracy calculation
y_pred = model.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)

# Prediction function
def predict_claim(features):
    prediction = model.predict([features])[0]
    probability = model.predict_proba([features])[0][1]
    return prediction, probability

# Accuracy getter
def get_accuracy():
    return accuracy

# Data getter
def get_data():
    return data