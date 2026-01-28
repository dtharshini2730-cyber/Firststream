import streamlit as st
import pandas as pd


st.title("MY IMAGE APP WITH STREAMLIT")
st.write("This app allows you to upload and view images.")
# Phase 1 : IMAGE UPLOAD
st.subheader("Phase 1 : IMAGE UPLOAD") 

from PIL import Image 
img=Image.open("Bitw Dp's Letter - D.jpg")
st.image(img,width=300,caption="Bitw Dp's Letter - D")