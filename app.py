import streamlit as st
from model import predict_claim, get_accuracy

# ---------------- Page Config ----------------
st.set_page_config(page_title="AI Insurance System", layout="centered")

# ---------------- Title ----------------
st.markdown("<h1 style='text-align: center;'>AI Insurance Claim System</h1>", unsafe_allow_html=True)

# ---------------- Accuracy ----------------
st.markdown(f"<p style='text-align: center; color:lightgreen;'>Model Accuracy: {round(get_accuracy()*100,2)}%</p>", unsafe_allow_html=True)

# ---------------- Divider ----------------
st.markdown("---")

# ---------------- Input Section ----------------
st.subheader("📋 Enter Claim Details")

col1, col2 = st.columns(2)

with col1:
    age = st.number_input("Age", 18, 100, 30)
    months = st.number_input("Months as Customer", 0, 500, 100)
    policy_state = st.selectbox("Policy State", ["OH", "IL", "IN"])
    vehicles = st.number_input("Vehicles Involved", 1, 5, 1)

with col2:
    incident_type = st.selectbox("Incident Type", [
        "Single Vehicle Collision",
        "Multi-vehicle Collision",
        "Parked Car",
        "Vehicle Theft"
    ])
    severity = st.selectbox("Incident Severity", [
        "Minor Damage",
        "Major Damage",
        "Total Loss"
    ])
    amount = st.number_input("Claim Amount", 0, 100000, 5000)

# ---------------- Encoding ----------------
state_map = {"OH": 0, "IL": 1, "IN": 2}

incident_map = {
    "Single Vehicle Collision": 0,
    "Multi-vehicle Collision": 1,
    "Parked Car": 2,
    "Vehicle Theft": 3
}

severity_map = {
    "Minor Damage": 0,
    "Major Damage": 1,
    "Total Loss": 2
}

# ---------------- Prediction ----------------
st.markdown("---")

if st.button("🚀 Analyze Claim"):
    features = [
        age,
        months,
        state_map[policy_state],
        incident_map[incident_type],
        severity_map[severity],
        amount,
        vehicles
    ]

    result, prob = predict_claim(features)
    st.session_state.last_result = result

    if result == 0:
        st.markdown(
            f"""
            <div style='background-color:#0f5132; padding:15px; border-radius:10px;'>
                <h3 style='color:white;'>✅ Claim Approved</h3>
                <p style='color:white;'>Fraud Probability: {round(prob*100,2)}%</p>
            </div>
            """,
            unsafe_allow_html=True
        )
    else:
        st.markdown(
            f"""
            <div style='background-color:#842029; padding:15px; border-radius:10px;'>
                <h3 style='color:white;'>⚠️ Fraud Detected</h3>
                <p style='color:white;'>Fraud Probability: {round(prob*100,2)}%</p>
            </div>
            """,
            unsafe_allow_html=True
        )

# ---------------- Chatbot ----------------
st.markdown("---")
st.subheader("🤖 AI Claim Assistant")

query = st.text_input("Ask about your claim:")

def hybrid_response(q):
    q = q.lower()

    if "why" in q and ("reject" in q or "rejected" in q):
        if st.session_state.get("last_result") == 1:
            return "Your claim was flagged due to high risk factors like claim amount, severity, or multiple vehicles."
        else:
            return "Your claim was approved due to low risk profile."

    elif "improve" in q:
        return "Reduce claim amount, avoid repeated claims, and provide accurate details."

    elif "fraud" in q:
        return "Fraud is detected using patterns like severity, claim history, and unusual behavior."

    else:
        return "Ask about claim approval, fraud reasons, or improvements."

if st.button("Ask AI"):
    if query:
        reply = hybrid_response(query)

        if "chat_history" not in st.session_state:
            st.session_state.chat_history = []

        st.session_state.chat_history.append(("You", query))
        st.session_state.chat_history.append(("AI", reply))

# Display chat
if "chat_history" in st.session_state:
    for sender, msg in st.session_state.chat_history:
        st.markdown(f"**{sender}:** {msg}")