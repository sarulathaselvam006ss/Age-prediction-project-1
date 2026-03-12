import streamlit as st

st.set_page_config(page_title="Age Predictor", page_icon="🎂")

st.title("🎂 Age Prediction ")

name = st.text_input("Enter Your Name")

if st.button("Predict Age"):
    if name:
        age = len(name) + 18
        st.success(f"Predicted Age: {age}")
        st.balloons()
    else:
        st.warning("Please enter a name!")
