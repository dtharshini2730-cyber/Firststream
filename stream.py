import streamlit as st
import pandas as pd
st.title("FIRST STREAMLIT")
st.write("Welcome")

# Phase 1 : LOGIN
st.subheader("Phase 1 : LOGIN")
username = st.text_input("Username")
password = st.text_input("Password", type="password")
st.button("Login")
st.success(f"Welcome, {username}!")         
   