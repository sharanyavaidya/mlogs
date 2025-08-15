import streamlit as st
import requests
mathmark=st.number_input("Enter maths marks ")
scimark=st.number_input("Enter science marks")
engmark=st.number_input("Enter english marks")
marks=[mathmark,scimark,engmark]
if st.button("Pridict Result"):
    respones=requests.post("http://localhost:8000/predict",json={"marks":marks})
    if respones.status_code==200
    result=respones.json().get("prediction")
    if result==1:
        st.success("passed")
        else:
            st.error("fail")
