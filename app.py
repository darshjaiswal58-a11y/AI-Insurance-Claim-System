import streamlit as st
import matplotlib.pyplot as plt
import pandas as pd
from model import predict_claim, get_accuracy, get_data

# ---------------- Session State ----------------
if "data" not in st.session_state:
    st.session_state.data = get_data()

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

if "last_result" not in st.session_state:
    st.session_state.last_result = None

# ---------------- Title ----------------
st.title("AI Insurance Claim System")

# ---------------- Accuracy ----------------
st.write("Model Accuracy:", round(get_accuracy()*100, 2), "%")

# ---------------- Dashboard ----------------
st.subheader("📊 Claim Analysis Dashboard")

data = st.session_state.data
fraud_counts = data["Fraud"].value_counts().reindex([0,1], fill_value=0)

fig, ax = plt.subplots()
ax.bar(["Genuine", "Fraud"], fraud_counts)
ax.set_ylabel("Number of Claims")
ax.set_title("Fraud vs Genuine Claims")

st.pyplot(fig)

# ---------------- Input Section ----------------
st.subheader("Enter Claim Details")

amount = st.number_input("Enter Claim Amount")

claim_type = st.selectbox("Claim Type", ["Accident", "Theft"])
time = st.selectbox("Time", ["Day", "Night"])
previous_claims = st.number_input("Previous Claims")
location = st.selectbox("Location Risk", ["Low", "High"])

# Convert to numeric
type_val = 1 if claim_type == "Theft" else 0
time_val = 1 if time == "Night" else 0
loc_val = 1 if location == "High" else 0

# ---------------- Prediction ----------------
if st.button("Submit"):
    features = [amount, type_val, time_val, previous_claims, loc_val]
    result, prob = predict_claim(features)

    st.session_state.last_result = result

    new_row = {
        "Amount": amount,
        "Type": type_val,
        "Time": time_val,
        "PreviousClaims": previous_claims,
        "LocationRisk": loc_val,
        "Fraud": result
    }

    st.session_state.data = pd.concat(
        [st.session_state.data, pd.DataFrame([new_row])],
        ignore_index=True
    )

    if result == 0:
        st.success(f"Claim Approved ✅ (Fraud Probability: {round(prob*100,2)}%)")
    else:
        st.error(f"Fraud Detected ⚠️ (Fraud Probability: {round(prob*100,2)}%)")

# ---------------- Hybrid Chatbot ----------------
st.subheader("🤖 AI Claim Assistant (Hybrid Mode)")

user_query = st.text_input("Ask anything about your claim:")

def hybrid_response(query):
    query = query.lower()

    # -------- Rule-Based --------
    if "why" in query and ("reject" in query or "rejected" in query):
        if st.session_state.last_result == 1:
            return "Your claim was flagged as fraud due to high-risk factors such as high claim amount, theft type, multiple previous claims, or high-risk location."
        else:
            return "Your claim was approved because it shows low-risk characteristics."

    elif "improve" in query or "approve" in query:
        return "To improve approval chances: keep claim amount reasonable, avoid frequent claims, and provide accurate information."

    elif "fraud" in query:
        return "Fraud is detected using patterns like repeated claims, high claim amount, risky location, and suspicious timing."

    elif "hello" in query or "hi" in query:
        return "Hello! I can help you understand your claim decision and how to improve it."

    elif "feature" in query or "factor" in query:
        return "Important factors include claim amount, type of claim, time of incident, previous claims, and location risk."

    # -------- Smart Fallback --------
    else:
        return f"""
        Based on your query: "{query}"

        In this system, insurance claims are evaluated using risk analysis.

        Key factors include:
        - Claim amount
        - Claim type
        - Previous claims history
        - Location risk

        Please try asking:
        - Why was my claim rejected?
        - How can I improve approval chances?
        """

# Chat button
if st.button("Ask AI"):
    if user_query:
        with st.spinner("Thinking..."):
            reply = hybrid_response(user_query)

        st.session_state.chat_history.append(("You", user_query))
        st.session_state.chat_history.append(("AI", reply))

# Display chat
for sender, message in st.session_state.chat_history:
    if sender == "You":
        st.markdown(f"**You:** {message}")
    else:
        st.markdown(f"**AI:** {message}")