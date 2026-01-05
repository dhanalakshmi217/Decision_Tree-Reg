import streamlit as st
import joblib
import pandas as pd

model = joblib.load("model.pkl")

st.title("🏦 Bank Loan Prediction")

Age = st.number_input("Age", 18, 100)
Experience = st.number_input("Experience", 0, 40)
Income = st.number_input("Income", 0, 500)
Family = st.number_input("Family", 1, 5)
CCAvg = st.number_input("CCAvg", 0.0, 20.0)
Education = st.selectbox("Education", [1, 2, 3])
Mortgage = st.number_input("Mortgage", 0, 1000)
Securities_Account = st.selectbox("Securities Account", [0, 1])
CD_Account = st.selectbox("CD Account", [0, 1])
Online = st.selectbox("Online", [0, 1])
CreditCard = st.selectbox("Credit Card", [0, 1])

if st.button("Predict Loan Status"):

    input_df = pd.DataFrame([[
        Age, Experience, Income, Family, CCAvg,
        Education, Mortgage, Securities_Account,
        CD_Account, Online, CreditCard
    ]], columns=[
        'Age', 'Experience', 'Income', 'Family', 'CCAvg',
        'Education', 'Mortgage', 'Securities.Account',
        'CD.Account', 'Online', 'CreditCard'
    ])

    prediction = model.predict(input_df)

    if prediction[0] == 1:
        st.success("✅ Loan Approved")
    else:
        st.error("❌ Loan Not Approved")
