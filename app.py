import streamlit as st
from main import crew

st.title("💰 Fin-Agent AI")

company = st.text_input("Enter Company Name")

if st.button("Analyze"):
    if company:
        result = crew.kickoff(inputs={"company": company})
        st.write(result)