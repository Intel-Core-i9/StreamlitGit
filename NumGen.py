import random
import streamlit as st

st.title("The Awesome Number Generator")

if st.button("Generate Random Number"):
  number = random.randint(1, 10)
  st.header("Your number is:"+ str(number))