
import streamlit as st
import joblib
import pandas as pd

model = joblib.load("startup_success_model.pkl")

st.title("Startup Success Prediction")

state_code = st.number_input("State Code", min_value=0)
latitude = st.number_input("Latitude")
longitude = st.number_input("Longitude")
city = st.number_input("City", min_value=0)

if st.button("Predict"):

    sample = pd.DataFrame({
        'state_code':[state_code],
        'latitude':[latitude],
        'longitude':[longitude],
        'city':[city]
    })

    prediction = model.predict(sample)

    if prediction[0] == 1:
        st.success("Startup is likely to be Successful")
    else:
        st.error("Startup is likely to Fail")
