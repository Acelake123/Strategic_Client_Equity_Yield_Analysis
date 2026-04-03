import streamlit as st
import pandas as pd
import pickle

st.set_page_config(page_title="Client Equity Forecast", layout="wide")

st.title("Strategic Client Equity & Yield Simulator")
st.markdown("This executive tool forecasts the long-term equity (Customer Lifetime Value) of policyholders.")
st.divider()

try:
    @st.cache_resource
    def load_model():

        model_path = r'D:\OneDrive\Desktop\Strategic_Client_Equity_Yield_Analysis\model\equity_yield_model.pkl'
        with open(model_path, 'rb') as file:
            return pickle.load(file)

    model = load_model()

    st.success("Predictive Model connected successfully.") 

except Exception as e:
    st.error("🚨 CRITICAL ERROR: The app crashed while trying to load the model.")
    st.info(f"Technical Details: {e}")
    st.markdown("If the error says `ModuleNotFoundError: No module named 'sklearn'`, open your terminal and run `pip install scikit-learn`.")
    st.stop() # Stops the page from loading so you can read the error

st.sidebar.header("Client Profile Parameters")

st.sidebar.subheader("Financial & Risk Metrics")
monthly_premium = st.sidebar.number_input("Monthly Premium Auto ($)", min_value=50, max_value=500, value=100)
total_claim_amount = st.sidebar.number_input("Total Claim Amount ($)", min_value=0, max_value=3000, value=400)
income = st.sidebar.number_input("Annual Income ($)", min_value=0, max_value=250000, value=55000)

st.sidebar.subheader("Policy Profile")
number_of_policies = st.sidebar.slider("Number of Policies", min_value=1, max_value=10, value=2)
coverage = st.sidebar.selectbox("Coverage Tier", ["Basic", "Extended", "Premium"])
vehicle_class = st.sidebar.selectbox("Vehicle Class", ["Two-Door Car", "Four-Door Car", "SUV", "Luxury SUV", "Luxury Car", "Sports Car"])
renew_offer_type = st.sidebar.selectbox("Renew Offer Type", ["Offer1", "Offer2", "Offer3", "Offer4"])

st.sidebar.subheader("Demographics")
employment_status = st.sidebar.selectbox("Employment Status", ["Employed", "Unemployed", "Medical Leave", "Disabled", "Retired"])
marital_status = st.sidebar.selectbox("Marital Status", ["Married", "Single", "Divorced"])
education = st.sidebar.selectbox("Education Level", ["High School or Below", "College", "Bachelor", "Master", "Doctor"])

input_dict = {
    'Monthly Premium Auto': [monthly_premium],
    'Total Claim Amount': [total_claim_amount],
    'Income': [income],
    'Number of Policies': [number_of_policies],
    'Coverage': [coverage],
    'Vehicle Class': [vehicle_class],
    'Renew Offer Type': [renew_offer_type],
    'EmploymentStatus': [employment_status],
    'Marital Status': [marital_status],
    'Education': [education]
}

input_df = pd.DataFrame(input_dict)

col1, col2 = st.columns([2, 1])

with col1:
    st.subheader("Current Input Profile")
    st.dataframe(input_df, hide_index=True)

with col2:
    st.subheader("Prediction Engine")
    if st.button("Calculate Client Equity", type="primary", use_container_width=True):
        try:
            prediction = model.predict(input_df)
            yield_value = prediction[0]
            
            st.success("Analysis Complete")
            st.metric(label="Forecasted Client Equity (Yield)", value=f"${yield_value:,.2f}")
            
        except Exception as e:
            st.error("Error executing prediction.")
            st.info(f"Technical details: {e}")