import streamlit as st
import joblib

# Streamlit Page Configuration
st.set_page_config(page_title="Fraud Detection App🚨", layout="centered")

st.markdown("""
    <style>
    body {
        background-color: #f0f2f6;
    }
    .big-font {
        font-size:30px !important;
        font-weight: bold;
        color: white; /* Title text white */
        text-align: center;
    }
    .sub-font {
        font-size:18px !important;
        color: white; /* Subheading text white */
        text-align: center;
    }
    div[data-baseweb="input"] input {
        background-color: #ffffff;
        color: #000000;
        border-radius: 10px;
        padding: 10px;
        border: 1px solid #d3d3d3;
    }
    div[data-baseweb="select"] > div {
        background-color: #ffffff;
        color: #000000;
        border-radius: 10px;
        padding: 10px;
        border: 1px solid #d3d3d3;
    }
    div.stButton > button {
        background-color: #ff4b4b;
        color: white;
        padding: 10px 20px;
        border: none;
        border-radius: 10px;
        font-size: 18px;
        font-weight: bold;
        transition: background-color 0.3s;
    }
    div.stButton > button:hover {
        background-color: #e04343;
    }
    </style>
""", unsafe_allow_html=True)
st.markdown("""
    <style>
    body {
        background-color: #f0f2f6;
    }
    .big-font {
        font-size:30px !important;
        font-weight: bold;
        color: white; /* Title text white */
        text-align: center;
    }
    .sub-font {
        font-size:18px !important;
        color: white; /* Subheading text white */
        text-align: center;
    }
    div[data-baseweb="input"] input {
        background-color: #ffffff;
        color: #000000;
        border-radius: 10px;
        padding: 10px;
        border: 1px solid #d3d3d3;
    }
    div[data-baseweb="select"] > div {
        background-color: #ffffff;
        color: #000000;
        border-radius: 10px;
        padding: 10px;
        border: 1px solid #d3d3d3;
    }
    div.stButton > button {
        background-color: #ff4b4b;
        color: white;
        padding: 10px 20px;
        border: none;
        border-radius: 10px;
        font-size: 18px;
        font-weight: bold;
        transition: background-color 0.3s;
    }
    div.stButton > button:hover {
        background-color: #e04343;
    }
    </style>
""", unsafe_allow_html=True)


# Title
st.markdown('<p class="big-font">Mobile Transaction Fraud Detection App🚨🕵️‍♂️</p>', unsafe_allow_html=True)
st.markdown('<p class="sub-font">Welcome! Enter transaction details to predict whether it is Fraud or Not Fraud. 🚀</p>', unsafe_allow_html=True)

# Load Model and Scaler
@st.cache_resource()
def load_model_and_scaler():
    model = joblib.load("random_forest_fraud_model.joblib")
    scaler = joblib.load("robust_scaler.joblib")
    return model, scaler

model, scaler = load_model_and_scaler()

# Input Section
st.subheader("Enter Transaction Details💸:")

with st.form("input_form"):
    col1, col2 = st.columns(2)
    
    with col1:
        amount = st.text_input("💸 Transaction Amount", placeholder="e.g., 10000")
        oldbalanceOrg = st.text_input("🏦 Old Balance Origin", placeholder="e.g., 50000")
        oldbalanceDest = st.text_input("🏦 Old Balance Destination", placeholder="e.g., 20000")
    
    with col2:
        newbalanceOrig = st.text_input("🏦 New Balance Origin", placeholder="e.g., 40000")
        newbalanceDest = st.text_input("🏦 New Balance Destination", placeholder="e.g., 25000")
        transaction_type = st.selectbox("💳 Transaction Type", ["CASH_OUT", "TRANSFER", "PAYMENT", "CASH_IN", "DEBIT"])

    submitted = st.form_submit_button("Predict Transaction🔍")

if submitted:
    try:
        # Convert user inputs to float
        amount = float(amount)
        oldbalanceOrg = float(oldbalanceOrg)
        newbalanceOrig = float(newbalanceOrig)
        oldbalanceDest = float(oldbalanceDest)
        newbalanceDest = float(newbalanceDest)

        # Encoding transaction type
        type_mapping = {
            "TRANSFER": 0,
            "CASH_OUT": 1,
            "PAYMENT": 2,
            "DEBIT": 3,
            "CASH_IN": 4
        }
        type_encoded = type_mapping.get(transaction_type, 0)

        # Prepare input
        input_data = [[type_encoded, amount, oldbalanceOrg, newbalanceOrig, oldbalanceDest, newbalanceDest]]

        # Scale input
        scaled_input = scaler.transform(input_data)

        # Prediction
        prediction = model.predict(scaled_input)
        st.markdown(prediction)

        # Display Result
        if prediction[0] == 1:
            st.markdown(
                """
                <div style="padding:20px; background-color:#ffcccc; border-radius:10px; text-align:center;">
                <h2 style="color:red;">🚨Fraudulent Transaction Detected!🚨</h2>
                </div>
                """,
                unsafe_allow_html=True
            )
        else:
            st.markdown(
                """
                <div style="padding:20px; background-color:#d4edda; border-radius:10px; text-align:center;">
                <h2 style="color:green;">Transaction is Safe✅</h2>
                </div>
                """,
                unsafe_allow_html=True
            )
            st.snow()

    except ValueError:
        st.warning("⚠️ Please enter valid numeric values in all fields⚠️")

# Footer
st.markdown("---")
st.markdown('<p style="text-align:center;">Made  ❤️ by Mohammed Adil Ansari</p>', unsafe_allow_html=True)
