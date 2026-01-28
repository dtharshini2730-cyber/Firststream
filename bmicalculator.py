import streamlit as st  
import pandas as pd
st.title("BMI CALCULATOR APP")
st.write("This app calculates your Body Mass Index (BMI).") 
# Phase 1 : INPUT WEIGHT AND HEIGHT
st.subheader("Phase 1 : INPUT WEIGHT AND HEIGHT")
weight = st.number_input("Enter your weight in kilograms (kg):", min_value=1.0, max_value=500.0, value=70.0)
height = st.number_input("Enter your height in meters (m):", min_value=1.0, max_value=3.0, value=1.75)
# Phase 2 : CALCULATE BMI   
st.subheader("Phase 2 : CALCULATE BMI")
if st.button("Calculate BMI"):  
    bmi = weight / (height ** 2)
    st.write(f"Your BMI is: {bmi:.2f}")
    if bmi < 18.5:
        st.write("You are underweight.")
    elif 18.5 <= bmi < 24.9:
        st.write("You have a normal weight.")
    elif 25 <= bmi < 29.9:
        st.write("You are overweight.")
    else:
        st.write("You are obese.")
# Phase 3 : DISPLAY BMI CATEGORY
st.subheader("Phase 3 : BMI CATEGORY")
bmi_data = {
    "Category": ["Underweight", "Normal weight", "Overweight", "Obesity"],
    "BMI Range": ["< 18.5", "18.5 - 24.9", "25 - 29.9", "30 and above"]

}
bmi_df = pd.DataFrame(bmi_data)
st.table(bmi_df)
st.write("Refer to the table below for BMI categories and their corresponding ranges.")

